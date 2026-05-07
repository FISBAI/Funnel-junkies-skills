---
name: high-converting-landing-page-builder
description: "End-to-end workflow for rebuilding any existing landing page into a high-converting, conversion-optimised page focused on ticket/event sales or lead generation. Use when asked to rebuild or redesign a landing page, improve conversion rates on an existing page, create a new event/challenge/webinar sales page, or export a landing page to GHL (GoHighLevel / VanX Funnels). Covers content extraction, conversion research, React webdev build, copy optimisation, conversion tech features, and GHL-compatible static HTML export."
---

# High-Converting Landing Page Builder

Full workflow for rebuilding an existing landing page into a conversion-optimised sales page, with optional GHL/VanX Funnels export.

## Phase 1 — Extract Existing Content

Visit the existing landing page URL and extract all content:
- Headline, subheadline, pre-headline
- Event details (dates, times, format, price)
- What's included / schedule / agenda
- Testimonials (names, locations, quotes)
- Guarantee text
- CTA button text and destination URL
- Any existing social proof numbers

Save extracted content to a local markdown file before proceeding.

## Phase 2 — Research Conversion Strategy

Research these three areas before building:

1. **Market context** — current pain points for the target audience (unemployment, cost of living, income anxiety, etc.)
2. **Copy psychology** — power words, objection-crushing frameworks, consequence-of-inaction closing
3. **Page structure** — proven high-converting section order for event/challenge pages

See `references/conversion-research.md` for the proven section order and copy frameworks.

## Phase 3 — Design Philosophy

Follow the `<brainstorm>` procedure from the webdev system. For event/challenge pages targeting SA entrepreneurs:

- **Recommended design**: "Premium Blueprint" — deep navy (`#0F1729`) base, electric gold (`#F5C518`) CTAs, Oswald/Bebas Neue headlines, dark theme
- **Avoid**: purple gradients, Inter-only typography, centered-only layouts, excessive rounded corners
- Generate 3–5 hero images using `generate_image` before writing code

## Phase 4 — Build the React Landing Page

Use `webdev_init_project` (static) and build all sections in order. See `references/page-sections.md` for the full section checklist and conversion notes for each.

### Mandatory Conversion Tech Features

Always implement these 6 features:

| Feature | Implementation |
|---|---|
| Scroll progress bar | Gold bar at top of viewport, updates on `scroll` event |
| Sticky header | Appears after 400px scroll, shows mini countdown + CTA |
| Countdown timer | Targets event date or price-increase deadline |
| Seat scarcity bar | Static or dynamic — "142/200 claimed" progress bar |
| Exit-intent popup | `mouseleave` on `document` with `clientY < 10` check |
| Income calculator | Two range sliders (hours/week × months) → weekly/monthly/total income + ROI vs ticket price |

### CTA Copy Rules

Always use first-person CTA text:
- ✅ `"YES — CLAIM MY R99 SEAT NOW →"`
- ❌ `"Reserve Your Seat"`

### Price Anchoring

Always anchor the ticket price against a familiar cost:
- "Less than a tank of petrol — for a business that can pay you back for life"
- Show crossed-out original price (e.g. ~~R1,900~~ → **R99**)

## Phase 5 — Copy Optimisation

After building the page, rewrite copy using these frameworks. See `references/copy-frameworks.md` for full detail.

Key rewrites to always make:
1. **Headline**: Add "Even With Zero Experience" or "Even If You've Failed Before" to eliminate objection #1
2. **Pain points**: Use raw, market-specific emotional language — not generic descriptions
3. **Objection crusher section**: Surface and kill the 4 real reasons people don't buy
4. **Guarantee**: End with "The only way you lose is by not claiming your seat"
5. **Closing**: Use consequence-of-inaction copy — "A year from now you'll either have X or another year of Y"

## Phase 6 — GHL Static HTML Export

When the user needs the page in GHL/VanX Funnels, run the export script:

```bash
python /home/ubuntu/skills/high-converting-landing-page-builder/scripts/build_ghl_static.py \
  --dist-path /home/ubuntu/{project-name}/dist/public \
  --output /home/ubuntu/{project-name}_GHL_static.html
```

**Critical**: GHL's Custom Code block does NOT execute React bundles — the page will render blank. Always export as pure static HTML + CSS + vanilla JS. The script rebuilds the page from scratch as plain HTML.

See `references/ghl-export.md` for GHL import instructions and troubleshooting.

## Phase 7 — Live Chat Integration

Always recommend and integrate **Tawk.to** (100% free, mobile app available).

Add to `client/index.html` before `</body>`:
```html
<script type="text/javascript">
var Tawk_API=Tawk_API||{}, Tawk_LoadStart=new Date();
(function(){
var s1=document.createElement("script"),s0=document.getElementsByTagName("script")[0];
s1.async=true;
s1.src='https://embed.tawk.to/YOUR_PROPERTY_ID/YOUR_WIDGET_ID';
s1.charset='UTF-8';
s1.setAttribute('crossorigin','*');
s0.parentNode.insertBefore(s1,s0);
})();
</script>
```

User replaces `YOUR_PROPERTY_ID` and `YOUR_WIDGET_ID` from their Tawk.to dashboard → Administration → Chat Widget.

## Delivery Checklist

Before handing off, confirm:
- [ ] All 6 conversion tech features are working
- [ ] Countdown timer targets the correct event date
- [ ] All CTA buttons use first-person copy
- [ ] Price is anchored against a familiar cost
- [ ] Objection crusher section is present
- [ ] Testimonials section has stats bar + carousel
- [ ] GHL static HTML export tested in browser (renders correctly, not blank)
- [ ] Tawk.to script added with placeholder IDs
- [ ] Checkpoint saved
