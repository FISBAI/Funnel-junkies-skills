---
name: funnel-junkies-tracker-dev
description: "End-to-end development workflow for the Funnel Junkies 90-Day Accelerator Tracker web app (project: funnel-junkies-tracker, path: /home/ubuntu/funnel-junkies-tracker). Use when adding features, fixing bugs, building new pages, extending the backend, or running admin operations on this specific project. Covers the tRPC + Drizzle + React stack, session conventions, todo.md tracking, and the stage/personality/tools architecture."
---

# Funnel Junkies Tracker — Developer Skill

## Project Snapshot

| Item | Value |
|---|---|
| Project path | `/home/ubuntu/funnel-junkies-tracker` |
| Stack | React 19 + Tailwind 4 + tRPC 11 + Express 4 + Drizzle ORM + MySQL |
| Auth | Manus OAuth — `protectedProcedure` / `adminProcedure` |
| Dev URL | `https://3000-imzohksaaa5s3wvprktv8-2d48a984.us2.manus.computer` |
| Domains | `funneljunkies.club`, `90dayaccelerator.manus.space` |
| Key files | `drizzle/schema.ts`, `server/db.ts`, `server/routers.ts`, `client/src/App.tsx`, `client/src/pages/`, `todo.md` |

## Four-Touch-Point Build Loop

Every feature follows this sequence — do not skip steps:

1. **Schema** — edit `drizzle/schema.ts`, run `pnpm drizzle-kit generate`, read the generated `.sql` file, apply via `webdev_execute_sql`.
2. **DB helpers** — add query functions to `server/db.ts` (return raw Drizzle rows).
3. **Procedures** — add tRPC procedures to `server/routers.ts`; import new helpers at the top of the file.
4. **Frontend** — create/update page under `client/src/pages/`, register route in `client/src/App.tsx`, call via `trpc.*.useQuery/useMutation`.

## Session Workflow

Each development session follows this pattern:

1. Read `todo.md` to identify deferred or pending items.
2. Add new `- [ ]` items to `todo.md` **before** writing any code.
3. Implement features in the four-touch-point order above.
4. Run `pnpm test` — all 28+ tests must pass.
5. Run `npx tsc --noEmit` — zero errors required.
6. Mark completed items `[x]` in `todo.md`.
7. Call `webdev_save_checkpoint` with a descriptive session label.

## Architecture Reference

See `references/architecture.md` for:
- Full router structure and naming conventions
- Stage system (1–5) with lead-count thresholds
- Personality profile schema and MBTI/DISC/Archetype data maps
- Admin procedures and `adminProcedure` guard pattern
- AppLayout / DashboardLayout navigation conventions
- AI tools page structure (Attract / Qualify / Convert / Upsell categories)

## Common Patterns

### Adding a new AI tool page

1. Create `client/src/pages/tools/ToolName.tsx` — use `DmConversationCloser.tsx` as the reference template (textarea input → select → tRPC mutation → streamed result card).
2. Add a procedure to the `tools` router in `server/routers.ts` using `invokeLLM`.
3. Add a route in `client/src/App.tsx`: `<Route path="/tools/tool-name" component={ToolName} />`.
4. Add the tool to the relevant category array in `client/src/pages/Tools.tsx`.

### Adding an admin mutation

```ts
// server/routers.ts — inside admin: router({ ... })
myAdminAction: adminProcedure.mutation(async () => {
  return myDbHelper();
}),
```

Add a button to `AdminDashboard.tsx` following the `runFlagCheck` / `stageAutoAdvance` pattern.

### Extending the profile schema

Add fields to `profiles` in `drizzle/schema.ts`, generate + apply migration, add a helper in `db.ts`, expose via a `protectedProcedure` mutation, then read the field via `trpc.profile.get.useQuery()` on the frontend (the query returns the full row).

### Dashboard profile-driven card pattern

The home Dashboard (`client/src/pages/Dashboard.tsx`) uses an IIFE pattern to conditionally render a compact card when a profile field is set, or a dashed CTA card when it is not. Follow this pattern for any new profile-driven widget:

```tsx
{(() => {
  const p = profile as { myField?: string } | null;
  if (p?.myField) {
    return <CompletedCard value={p.myField} />;
  }
  return <CtaCard href="/my-feature" />;
})()}
```

## Stage System

| Stage | Name | Lead threshold to advance |
|---|---|---|
| 1 | Setup | 10 leads |
| 2 | Attract | 25 leads |
| 3 | Convert | 50 leads |
| 4 | Close | 100 leads |
| 5 | Scale | — |

`stageAutoAdvanceAll()` in `server/db.ts` iterates all participants and advances stages. Trigger via `admin.stageAutoAdvance` mutation or extend `startAutomationScheduler()` in `server/automations.ts` for a cron-based run.

## Testing Conventions

- Test files live in `server/*.test.ts`.
- Use `server/auth.logout.test.ts` as the reference pattern.
- Every new procedure that guards by role or validates input should have a corresponding test.
- Run `pnpm test` — currently 4 test files, 28 tests.

## Checkpoint & Delivery

- Save **one checkpoint per session** at the end, not during development.
- Checkpoint description format: `Session N: <comma-separated feature list>`.
- After checkpoint, deliver `manus-webdev://<version_id>` as attachment.
- To publish: instruct Eugene to click the Publish button in the Management UI.
