# Strategic Evaluation Examples

These are worked examples from past sessions showing how to evaluate Eugene's ideas using the framework in SKILL.md.

---

## Session 13 Evaluation (April 2026)

Eugene's ideas and the assessment given:

### Eugene AI as centrepiece with tabs + pre-scripted prompts — BUILD
Moving basic output tools into Eugene AI as clickable prompts removes friction entirely. Instead of navigating to a separate page, the user clicks a prompt and gets personalised output using their profile data. Faster, simpler, makes Eugene AI feel like a real business partner rather than a tool menu.

### Chat history sidebar (ChatGPT-style) — BUILD
Users return to previous conversations, which means more engagement and more context. Each session gets an auto-generated title. Every session is personalised from the start because Eugene AI reads profile data on every message.

### B2C / B2B business type personas — BUILD
One field on the profile changes how Eugene AI frames every single response. High leverage, low complexity.

### Affiliate Manager Phase 1 — BUILD (with caveat)
Referral links, signup tracking, and a commission dashboard are all buildable now. However, automated payouts require a payment method decision first. Build the tracking and display; defer the payout automation.

### New user workbook gate — BUILD (simplified)
Rather than checking workbook completion percentage (which requires a cron job), ask the experience level question on the first onboarding screen. Complete Beginners get redirected to the Starter Pack. Simpler and more reliable.

### Admin question intelligence — ALREADY BUILT
The `getTopAiQuestions` procedure with LLM-based semantic clustering was already in the codebase. No work needed.

### Full automation without human intervention — DEFER
The goal is right but the sequence matters. Automate what is already systematised. Build the tools first, observe which steps users repeat most, then automate those specific steps. Trying to automate before having user data results in automating the wrong things.

### AI Graphics Generator — DEFER
Users need leads before they need graphics. Add in Month 2 once Eugene AI is actively used and users are getting results.

---

## Evaluation Template

Use this structure when presenting evaluations to Eugene:

```
## Strategic Evaluation

### STRONG IDEAS — Build these
[idea name] — [one sentence on why it's high leverage]

### IDEAS TO REFINE — Build with changes
[idea name] — [what needs to change and why]

### IDEAS TO DEFER — Not yet
[idea name] — [what needs to be true before this makes sense]

### IDEAS TO SKIP — Not worth it
[idea name] — [why the complexity outweighs the value]

## Build Order (Starting Now)
1. [highest leverage item]
2. [second item]
...
```
