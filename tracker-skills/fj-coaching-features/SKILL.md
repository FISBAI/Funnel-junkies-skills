---
name: fj-coaching-features
description: "Reusable implementation patterns for three Funnel Junkies coaching platform features: (1) My Profile and Plan — combined tab page with personality assessment (MBTI/DISC/Archetype), 90-day plan, and 28-day quiz; (2) Ask Eugene AI — profile-aware coaching chatbot with branded persona and offer-matching system; (3) Admin Panel — participant management, AI usage analytics, coaching notes, announcements, and stage auto-advance. Use when building or extending any coaching or accelerator web app that needs these features."
---

# Funnel Junkies Coaching Features Skill

Three self-contained feature modules that can be ported to any new tRPC + Drizzle + React project.

---

## Feature 1 — My Profile and Plan

A single tabbed page at `/my-profile` hosting three sub-sections:

| Tab | URL hint | What it does |
|---|---|---|
| My Profile | `?tab=profile` | 24-question personality assessment → MBTI type, DISC profile, Entrepreneur Archetype; Eugene AI advice generated on completion |
| My Plan | `?tab=plan` | Today's stage-aware daily task + 90-day progress timeline |
| 28-Day Quiz | `?tab=quiz` | Guided quiz that builds niche, offer statement, lead magnet, and 28-day action plan |

### Database schema fields (add to `profiles` table)

```ts
mbtiType: varchar("mbtiType", { length: 8 }),
discProfile: varchar("discProfile", { length: 4 }),
entrepreneurArchetype: varchar("entrepreneurArchetype", { length: 64 }),
personalityCompletedAt: bigint("personalityCompletedAt", { mode: "number" }),
personalityRawScores: text("personalityRawScores"), // JSON string
```

### Key procedures (add to `profile` router)

```ts
savePersonalityResults: protectedProcedure
  .input(z.object({
    mbtiType: z.string(),
    discProfile: z.string(),
    entrepreneurArchetype: z.string(),
    rawScores: z.string(),
  }))
  .mutation(async ({ ctx, input }) => {
    await savePersonalityResults(ctx.user.id, input);
    return { ok: true };
  }),

getPersonalityAdvice: protectedProcedure
  .input(z.object({ mbtiType: z.string(), discProfile: z.string(), archetype: z.string() }))
  .mutation(async ({ ctx, input }) => {
    const response = await invokeLLM({ messages: [
      { role: "system", content: "You are Eugene AI. Give personalised business coaching advice for this personality type." },
      { role: "user", content: `MBTI: ${input.mbtiType}, DISC: ${input.discProfile}, Archetype: ${input.archetype}` },
    ]});
    return { advice: response.choices[0].message.content };
  }),
```

### Dashboard card pattern

When `profile.mbtiType` is set, render a compact ProfileCard showing MBTI/DISC/Archetype with a link to `/my-profile`. When not set, render a dashed CtaCard:

```tsx
{(() => {
  const p = profile as { mbtiType?: string; discProfile?: string; entrepreneurArchetype?: string } | null;
  if (p?.mbtiType) {
    return <ProfileCard mbti={p.mbtiType} disc={p.discProfile} archetype={p.entrepreneurArchetype} />;
  }
  return <CtaCard href="/my-profile" label="Take the Personality Assessment" />;
})()}
```

### Back to Dashboard button

Add to both the results phase and the Eugene AI advice phase:

```tsx
<Button variant="ghost" onClick={() => navigate("/")}>
  <ChevronLeft className="w-4 h-4 mr-1" /> Back to Dashboard
</Button>
```

---

## Feature 2 — Ask Eugene AI

A profile-aware coaching chatbot that responds as Eugene Van Der Merwe. The system prompt injects the participant's niche, offer, stage, and personality type to personalise every response.

### Procedure pattern

```ts
sendMessage: protectedProcedure
  .input(z.object({
    messages: z.array(z.object({ role: z.enum(["user", "assistant"]), content: z.string() })),
  }))
  .mutation(async ({ ctx, input }) => {
    const profile = await getProfile(ctx.user.id);
    const personalityContext = profile?.mbtiType
      ? `Participant MBTI: ${profile.mbtiType}. DISC: ${profile.discProfile}. Adapt coaching style accordingly.`
      : "";
    const systemPrompt = EUGENE_AI_SYSTEM_PROMPT + personalityContext;
    const response = await invokeLLM({
      messages: [{ role: "system", content: systemPrompt }, ...input.messages],
    });
    await saveAiQuestion(ctx.user.id, input.messages.at(-1)?.content ?? "");
    return { reply: response.choices[0].message.content };
  }),
```

### System prompt key sections

Read `references/eugene-ai-system-prompt.md` for the full text. Key sections:

- **Identity**: South African entrepreneur, VanX Funnels / Funnel Junkies, Alex Hormozi-influenced offer strategy
- **Communication style**: Direct, no fluff, South African context (Rand, WhatsApp, Facebook), no slang like "boet"
- **Offer matching rules**: 4 offers — R9 community, R99 3-day training, in-person training, book a call
- **Personality coaching rules**: Adapt tone based on MBTI/DISC (E vs I, D vs S, T vs F, J vs P)
- **Coaching rules**: Always give executable actions, tailor to niche and platform, fix incomplete profiles first

### Frontend

Use the pre-built `AIChatBox` component (`client/src/components/AIChatBox.tsx`). Wire it to the `sendMessage` mutation. Place the trigger as a prominent sidebar button labelled **Ask Eugene AI**.

---

## Feature 3 — Admin Panel

Role-gated dashboard accessible only to users with `role = "admin"` in the `users` table.

### Admin guard pattern

```ts
const adminProcedure = protectedProcedure.use(({ ctx, next }) => {
  if (ctx.user.role !== "admin") throw new TRPCError({ code: "FORBIDDEN" });
  return next({ ctx });
});
```

### Core admin procedures

| Procedure | What it does |
|---|---|
| `admin.participants` | List all participants with stage, leads, flags |
| `admin.participantDetail` | Full profile + weekly entries for one user |
| `admin.createParticipant` | Create participant with email/password (bcrypt hash) |
| `admin.updateParticipant` | Edit name, email, cohort, stage |
| `admin.adminResetPassword` | Reset a participant's password |
| `admin.deleteParticipant` | Hard-delete a participant |
| `admin.addCoachingNote` | Add a private coaching note to a participant |
| `admin.getCoachingNotes` | List coaching notes for a participant |
| `admin.runFlagCheck` | Automated at-risk flag check across all users |
| `admin.stageAutoAdvance` | Advance stages for users who hit lead milestones |
| `admin.getAiQuestions` | All AI questions asked by participants |
| `admin.getTopAiQuestions` | Top 10 most-asked questions grouped by intent via LLM |
| `admin.getAiUsageStats` | Per-user AI prompt usage for today |
| `admin.getOnlineStatus` | Users online within the last 5 minutes |
| `admin.createAnnouncement` | Broadcast announcement to all participants |
| `admin.guaranteeReport` | Participants at risk of missing their guarantee |

### Stage auto-advance thresholds

| Total leads | Advance to stage |
|---|---|
| >= 10 | Stage 2 |
| >= 25 | Stage 3 |
| >= 50 | Stage 4 |
| >= 100 | Stage 5 |

### Admin button pattern

```tsx
const stageAdvance = trpc.admin.stageAutoAdvance.useMutation({
  onSuccess: (data) => toast.success(`Advanced ${data.advanced} participants`),
  onError: () => toast.error("Stage advance failed"),
});
<Button onClick={() => stageAdvance.mutate()} disabled={stageAdvance.isPending}>
  Run Stage Auto-Advance
</Button>
```

### Promote a user to admin

Run via `webdev_execute_sql`:

```sql
UPDATE users SET role = 'admin' WHERE email = 'admin@example.com';
```

---

## References

Read `references/eugene-ai-system-prompt.md` for the full Eugene AI system prompt (use when building or customising the AI persona for a new project).
