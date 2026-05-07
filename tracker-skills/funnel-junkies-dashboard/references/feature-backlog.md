# Feature Backlog — Deferred Items

These features have been evaluated and deferred. Include the rationale so future sessions do not re-evaluate them from scratch.

---

## Deferred — Requires Decision First

### Affiliate Payout Automation
**What it is:** Automatically pay affiliates when they hit a commission milestone.
**Why deferred:** Payment method not decided. Options are manual bank transfer, Stripe Connect, or PayFast. Eugene needs to confirm before any payout logic is built.
**What is already built:** Referral tracking, stats, tier progress display. Only the payout trigger is missing.

---

## Deferred — Requires More User Data

### Stage Auto-Advance Logic
**What it is:** Automatically move a user from Stage 1 to Stage 2 when they hit a lead count milestone.
**Why deferred:** Requires a webhook or cron trigger on lead count milestones. The lead tracking data exists but the auto-advance logic has not been systematised yet. Build after observing how users actually progress through stages.
**Schema note:** `profiles.currentStage` field exists. `profile.updateStage` mutation exists. Only the trigger is missing.

### Full Business Automation (no human intervention)
**What it is:** The system runs a user's entire affiliate business without them needing to do anything manually.
**Why deferred:** Must systematise before automating. The current phase is getting users to their first result using the tools. Once enough users have gone through the system, the repeatable steps become clear and can be automated.

---

## Deferred — Month 2 Features

### AI Graphics Generator
**What it is:** Generate social media graphics from within the dashboard.
**Why deferred:** Users need leads before they need graphics. Priority is Eugene AI quality and organic lead generation. Revisit after Month 1 retention data is available.

### DM Conversation Closer
**What it is:** Paste a DM conversation, select the lead's current status, get the ideal next message to send.
**Why deferred:** High value but requires careful prompt engineering to avoid generic responses. Needs a dedicated page at `/tools/dm-conversation-closer`. Park until Eugene AI core is fully stable.

### Inbound Call System
**What it is:** AI-powered inbound call handling for affiliate leads.
**Why deferred:** Requires Twilio Voice integration and a call script engine. Complex infrastructure. Revisit in Month 3.

---

## Completed — Previously Deferred

### Eugene AI Chat History Sidebar — COMPLETED Session 13
### B2C/B2B Persona — COMPLETED Session 13
### Affiliate Manager Phase 1 — COMPLETED Session 13
### New User Onboarding Gate — COMPLETED Session 13
