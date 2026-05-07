---
name: funnel-junkies-dashboard
description: "End-to-end development workflow for the Funnel Junkies 90-Day Accelerator Tracker dashboard (project: funnel-junkies-tracker). Use when adding features, fixing bugs, running DB migrations, upgrading Eugene AI, managing the affiliate system, or evaluating new product ideas for this specific dashboard. Covers the strategic evaluation framework, phased build process, DB migration pattern, Eugene AI upgrade conventions, tool consolidation rules, affiliate manager structure, and onboarding gate logic."
---

# Funnel Junkies Dashboard — Development Skill

## Project Context

| Item | Value |
|---|---|
| Project name | `funnel-junkies-tracker` |
| Project path | `/home/ubuntu/funnel-junkies-tracker` |
| Stack | React 19 + Tailwind 4 + tRPC 11 + Drizzle ORM + MySQL |
| Live domains | `funneljunkies.club`, `90dayaccelerator.manus.space` |
| Dev server | Port 3000 |
| Test command | `pnpm test` (28 vitest tests must pass) |
| TS check | `pnpm tsc --noEmit` (must be clean before checkpoint) |

Eugene Van Der Merwe (Eugene) is the owner. He is a B2C/B2B affiliate marketing coach building a self-running SaaS affiliate agency product. He thinks in funnels, systems, and monetisation pathways. He wants practical execution, not theory.

---

## Strategic Evaluation Framework

Before building anything, evaluate every idea against these filters. Eugene often brings a mix of strong ideas and ideas that need refinement — always give an honest assessment.

**Build immediately** if it:
- Reduces friction for users to get their first result
- Automates a step users currently do manually
- Adds leverage to Eugene's time (more users served per hour)
- Fits within the existing stack without a new dependency

**Refine before building** if it:
- Is the right direction but needs a simpler implementation
- Requires a decision (e.g. payment method for affiliates) before it can be built

**Defer** if it:
- Requires automating something that is not yet systematised
- Needs data that does not yet exist
- Is a nice-to-have that does not move the revenue needle

**Skip** if it adds complexity without proportional user value, or duplicates something already in the system.

Always present the evaluation to Eugene before starting any build. See `references/strategic-evaluation-examples.md` for worked examples.

---

## Build Workflow

Every session follows this sequence:

1. **Evaluate ideas** — use the framework above; present findings before coding
2. **Update todo.md** — add all new items as `[ ]` before touching any code
3. **DB migrations first** — schema changes before any frontend or backend logic
4. **Backend procedures** — add tRPC procedures in `server/routers.ts`, helpers in `server/db.ts`
5. **Frontend pages** — build or update pages in `client/src/pages/`
6. **Sidebar/routing** — add nav items in `AppLayout.tsx`, routes in `App.tsx`
7. **Mark todo.md** — mark items `[x]` as each is completed
8. **TypeScript check** — `pnpm tsc --noEmit` must be clean
9. **Tests** — `pnpm test` must pass
10. **Checkpoint** — `webdev_save_checkpoint` with a descriptive message

Never save a checkpoint mid-session. One checkpoint per session at the end.

---

## DB Migration Pattern

```bash
# 1. Edit drizzle/schema.ts
# 2. Generate migration SQL
cd /home/ubuntu/funnel-junkies-tracker && pnpm drizzle-kit generate
# 3. Read and verify the generated .sql file
cat drizzle/<migration-file>.sql
# 4. Apply via node (DATABASE_URL is injected automatically)
node -e "
const mysql = require('mysql2/promise');
const fs = require('fs');
async function run() {
  const conn = await mysql.createConnection(process.env.DATABASE_URL);
  const sql = fs.readFileSync('drizzle/<migration-file>.sql', 'utf8');
  for (const stmt of sql.split(';').filter(s => s.trim())) {
    await conn.execute(stmt);
  }
  await conn.end();
  console.log('Migration applied');
}
run().catch(console.error);
"
```

Key schema conventions:
- All timestamps stored as `bigint` (Unix ms) — never `datetime` strings
- `userId` FK on every user-scoped table
- Enum fields use `mysqlEnum` from drizzle-orm/mysql-core
- Import new tables into `server/db.ts` before writing helpers

---

## Eugene AI Conventions

Eugene AI lives at `/tools/marketing-strategist`. Every upgrade must preserve these invariants:

- **Session sidebar** — ChatGPT-style list of past sessions, click to load, new chat button at top
- **5 framework tabs** — Attract / Qualify / Convert / Upsell / Satisfy — each with pre-scripted prompt buttons
- **B2C/B2B persona** — system prompt branches on `profile.businessType`; B2C = help beginners start online businesses; B2B = help businesses get leads, automate, scale
- **Profile context injection** — every message includes niche, offer statement, lead magnet, platform, program day, stage, streak, leads count
- **Personalisation indicator** — shown at top of chat: "Personalised for [niche] — [businessType]"
- **No colloquialisms** — never use "boet", "lekker", or other informal South African slang in AI responses
- **Prompt counter** — 15 prompts/day limit enforced server-side; visible counter on page

When upgrading Eugene AI, read `server/routers.ts` lines around `marketingChat` and `chatSessions` routers before making changes.

---

## Tool Consolidation Rules

The AI Tools page (`/tools`) shows only **complex, multi-step tools** that require structured inputs. Basic output tools live inside Eugene AI as pre-scripted prompts.

**Keep in Lead Gen Tools:** 30-Day Content Plan, Offer Builder, 28-Day Plan, VanX Technician, Objection Handler, Lead List Builder, Outreach Tracker, Meta Ads Strategist, My Next Step.

**Move to Eugene AI (pre-scripted prompts):** hooks generator, caption/post generator, DM opener, WhatsApp script, bio optimizer, story script, viral post formula, daily content prompt, lead magnet title generator.

**Rule of thumb:** single text output from simple input → Eugene AI. Multi-field form, saves to DB, or produces a structured plan → Lead Gen Tools.

The AI Tools page must always show the notification banner: "More tools available inside Ask Eugene AI."

---

## Affiliate Manager Structure

Frontend: `client/src/pages/AffiliateManager.tsx` | Route: `/affiliate` | Sidebar icon: Gift

Commission tiers (R400/referral/month):

| Tier | Referrals | Monthly Income |
|---|---|---|
| Starter | 1–4 | R400–R1,600 |
| Builder | 5–9 | R2,000–R3,600 |
| Momentum | 10–19 | R4,000–R7,600 |
| Elite | 20–49 | R8,000–R19,600 |
| Legend | 50+ | R20,000+ |

Referral codes are auto-generated on first visit via `affiliate.getMyCode`. The `?ref=CODE` query param is captured on signup and stored in `affiliate_referrals`. Payment method for affiliates is **not yet decided** — do not build automated payout logic until Eugene confirms.

---

## Onboarding Gate Logic

Step 0 of `Onboarding.tsx` asks about affiliate marketing experience:

- **Complete Beginner** → recommend Starter Pack (`/starter-pack`) with "Start with Starter Pack" and "Skip for now" buttons
- **Some Experience / Experienced** → proceed to profile setup

The `businessType` field (b2c/b2b) is collected during onboarding and can be changed in Account Settings under the "Eugene AI Persona" card.

---

## Key File Map

```
client/src/pages/Dashboard.tsx                  ← Home screen
client/src/pages/tools/MarketingStrategist.tsx  ← Eugene AI
client/src/pages/Tools.tsx                      ← Lead Gen Tools hub
client/src/pages/AffiliateManager.tsx           ← Affiliate Manager
client/src/pages/AccountSettings.tsx            ← Settings incl. B2C/B2B selector
client/src/pages/Onboarding.tsx                 ← Onboarding flow
client/src/components/AppLayout.tsx             ← Sidebar nav (TOP_NAV array)
client/src/App.tsx                              ← Route definitions
server/routers.ts                               ← All tRPC procedures
server/db.ts                                    ← All DB query helpers
drizzle/schema.ts                               ← Database schema
```

---

## Design Conventions

- **Theme**: dark background (`oklch(0.13 0.02 260)`), orange primary (`oklch(0.72 0.16 48)`)
- **Font**: Inter via Google Fonts CDN in `client/index.html`
- **Cards**: `rounded-xl`, subtle border, `bg-card`
- **Buttons**: primary = orange fill; secondary = outline transparent
- **Avoid**: emoji in body text, generic centered layouts, hardcoded hex colours

---

## Common Pitfalls

- Never store file bytes in DB columns — use S3 via `storagePut`
- Never hardcode port numbers in server code
- Always pair `bg-{semantic}` with `text-{semantic}-foreground`
- Stabilise tRPC query inputs with `useState`/`useMemo` to avoid infinite re-fetch loops
- Run `pnpm drizzle-kit generate` before applying schema changes — never write raw `ALTER TABLE`
- After `pnpm add`, run `webdev_restart_server` to pick up new dependencies

---

## Reference Files

- `references/strategic-evaluation-examples.md` — worked examples of idea evaluation from past sessions
- `references/feature-backlog.md` — deferred features and their rationale
