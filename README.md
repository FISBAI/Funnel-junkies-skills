# Funnel Junkies — Manus Skills Suite

This repository contains the full suite of modular Manus Skills for the **Funnel Junkies Social Media Agent**. Each skill is a self-contained playbook that extends Manus's capabilities as a performance marketing operator.

---

## Skill Index

| Skill | Purpose |
|---|---|
| `meta-ads-performance-analyst` | Analyze campaign, ad set, and ad-level performance. Surface winners, losers, anomalies, fatigue, and budget inefficiencies. |
| `creative-strategist` | Turn campaign goals into image concepts, ad angles, and creative test matrices. |
| `ad-copywriter` | Write primary text, headlines, descriptions, retargeting copy, and conversion-focused variations. |
| `funnel-message-match-auditor` | Compare ad copy, landing page, form, thank-you page, and sales script to flag disconnects. |
| `landing-page-cro-analyst` | Review landing page structure and identify test ideas to improve conversion rates. |
| `ghl-funnel-inspector` | Connect to GoHighLevel, inspect funnels, pages, forms, workflows, and conversion data. |
| `split-test-evaluator` | Compare ad and landing page variants to determine likely winners and stop premature conclusions. |
| `qualified-lead-scoring` | Score leads based on quality signals and connect ad source to booking and sales quality. |
| `daily-growth-operator` | Run the daily review workflow, keep a prioritized improvement queue, and monitor unresolved issues. |
| `performance-reporting` | Produce clean daily and weekly reports and summarize what to do next. |

---

## Repository Structure

Each skill follows this structure:

```
skill-name/
├── SKILL.md              # Required: Instructions and workflow for Manus
├── checklists/           # Step-by-step review checklists
├── templates/            # Output templates for reports, briefs, and documents
├── scripts/              # (Optional) Python or Bash scripts
├── prompts/              # (Optional) AI generation prompts
├── api/                  # (Optional) API reference documentation
├── scoring-models/       # (Optional) Lead scoring frameworks
└── automations/          # (Optional) Automation and task management guides
```

---

## Usage
Load any skill by reading its `SKILL.md` file. Manus will follow the instructions and use the bundled resources as needed.
