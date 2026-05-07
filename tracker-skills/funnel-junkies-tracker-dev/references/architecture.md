# Architecture Reference

## Table of Contents
1. Router structure
2. Stage system
3. Personality profile schema
4. Admin guard pattern
5. Navigation conventions
6. AI tools page categories

---

## 1. Router Structure

`server/routers.ts` exports an `appRouter` composed of these sub-routers:

| Router | Key procedures |
|---|---|
| `auth` | `me`, `logout` |
| `profile` | `get`, `save`, `updateStage`, `updateBusinessType` |
| `program` | `phases`, `modules`, `tasks` |
| `tasks` | `myCompletions`, `toggle` |
| `scorecard` | `submit`, `getByDate`, `recent` |
| `weeklyLeads` | `getAll`, `upsert` |
| `milestones` | `getAll`, `toggle` |
| `gamification` | `myXp`, `myBadges`, `leaderboard` |
| `leaderboard` | `topStreaks` |
| `notifications` | `today`, `dismiss` |
| `weeklyBrief` | `getCurrent`, `generate`, `dismiss` |
| `outreach` | `getAll`, `upsert`, `delete` |
| `tools` | `getContactContext`, `getDmCloser`, `getLeadCoach`, `getOfferBuilder`, `getContentIdeas`, `getHashtags`, `getReelScript`, `getHookGenerator`, `getEmailSequence`, `getObjHandling`, `getAffiliatePitch`, `getMarketingStrategist` |
| `admin` | `participants`, `participantDetail`, `resolveFlag`, `runFlagCheck`, `stageAutoAdvance`, `setPlanTier`, `updateParticipantCohort`, `cohortSummary`, `addCoachingNote`, `getCoachingNotes`, `deleteCoachingNote`, `createAnnouncement`, `getAllAnnouncements`, `guaranteeReport`, `deactivateAnnouncement`, `getAiUsageStats`, `getAiTokenStats`, `getAiDailyUsage` |
| `announcements` | `getActive` |
| `dashboard` | `briefing` |
| `system` | `notifyOwner` |
| `affiliates` | `getOrCreate`, `getStats`, `recordReferral` |
| `personality` | `save` |
| `aiUsage` | `log`, `getStats` |

**Naming convention:** `router.procedure` maps to `trpc.router.procedure` on the frontend.

---

## 2. Stage System

Stages are stored as `currentStage` (int 1–5) on the `profiles` table.

| Stage | Name | Daily focus | Lead threshold |
|---|---|---|---|
| 1 | Setup | Complete 3-Day Workbook | 10 leads → Stage 2 |
| 2 | Attract | Post daily content | 25 leads → Stage 3 |
| 3 | Convert | Run DM outreach | 50 leads → Stage 4 |
| 4 | Close | Book and close calls | 100 leads → Stage 5 |
| 5 | Scale | Delegate and systematise | — |

Stage definitions (name, emoji, colors, tools, daily actions, next step CTA) live in the `STAGES` array at the top of `client/src/pages/Dashboard.tsx`.

`stageAutoAdvanceAll()` in `server/db.ts` uses `STAGE_THRESHOLDS = { 1: 10, 2: 25, 3: 50, 4: 100 }`.

---

## 3. Personality Profile Schema

Fields on the `profiles` table:

| Field | Type | Description |
|---|---|---|
| `mbtiType` | varchar | e.g. `"ENTP"` |
| `discProfile` | varchar | e.g. `"D"` |
| `entrepreneurArchetype` | varchar | e.g. `"The Visionary"` |
| `personalityRawScores` | json | Raw dimension scores from the 24-question assessment |
| `personalityCompletedAt` | bigint | Unix ms timestamp; null if not taken |

The assessment logic, MBTI/DISC/Archetype data maps (colors, strengths, blind spots, affiliate advice), and scoring algorithm all live in `client/src/pages/PersonalityProfile.tsx`.

`savePersonalityProfile()` in `server/db.ts` writes these fields. Exposed via `trpc.personality.save` mutation.

---

## 4. Admin Guard Pattern

```ts
// Defined once at the top of server/routers.ts
const adminProcedure = protectedProcedure.use(({ ctx, next }) => {
  if (ctx.user.role !== "admin") throw new TRPCError({ code: "FORBIDDEN" });
  return next({ ctx });
});
```

Use `adminProcedure` for any operation that should be restricted to the owner/admin. The `users` table has a `role` enum: `"admin" | "user"`. Promote a user by updating the `role` field directly in the database.

---

## 5. Navigation Conventions

**AppLayout** (`client/src/components/AppLayout.tsx`) is used for all participant-facing pages. It renders the sidebar with `TOP_NAV` and `BOTTOM_NAV` arrays. To add a sidebar link, append an entry to the relevant array:

```ts
{ href: "/my-page", label: "My Page", icon: MyIcon }
```

**AdminDashboard** (`client/src/pages/AdminDashboard.tsx`) is a standalone page (no AppLayout). Admin action buttons are grouped in the header row alongside "Run Flag Check" and "Run Stage Auto-Advance".

**Tools page** (`client/src/pages/Tools.tsx`) uses four category arrays:
- `ATTRACT_TOOLS` — content, hooks, hashtags, reels
- `QUALIFY_TOOLS` — DM scripts, lead coach, contact context
- `CONVERT_TOOLS` — email sequences, offer builder
- `UPSELL_TOOLS` — objection handling, affiliate pitch, DM conversation closer

Each entry: `{ href, label, desc, icon, badge? }`.

---

## 6. AI Tools Page Categories

The Tools page organises tools into four sections matching the Leads Attraction Framework:

| Section | Purpose | Example tools |
|---|---|---|
| Attract | Generate attention and content | Content Ideas, Hook Generator, Reel Script, Hashtags |
| Qualify | Filter and engage leads | Lead Coach, DM Script, Contact Context |
| Convert | Move leads to purchase | Email Sequence, Offer Builder |
| Upsell & Close | Close and ascend | Objection Handling, Affiliate Pitch, DM Conversation Closer |

Each tool page follows the same layout: header with icon + description, input form (textarea + optional selects), submit button, and a result card rendered with `<Streamdown>` for markdown streaming.
