# GHL Export Reference

## Why React Bundles Fail in GHL

GHL's Custom Code block renders HTML server-side and does not execute React JavaScript bundles. A React app requires JS to run before any content appears in the DOM — so GHL receives an empty `<div id="root"></div>` and renders a blank page.

**Solution**: Export the page as pure static HTML + CSS + vanilla JavaScript. No React, no build tools, no dependencies.

## Export Script

The `build_ghl_static.py` script in `scripts/` generates a GHL-compatible static HTML file from scratch. It does NOT attempt to inline the React build — it rebuilds the page as plain HTML.

```bash
python /home/ubuntu/skills/high-converting-landing-page-builder/scripts/build_ghl_static.py \
  --source-content /home/ubuntu/fj_content.md \
  --output /home/ubuntu/project_GHL_static.html
```

The output file is a single self-contained `.html` file with all CSS and JS inlined. It contains no external dependencies except Google Fonts CDN and the video CDN URL.

## GHL Import — Method 1 (Custom Code Element)

This is the recommended method for VanX Funnels / GHL page builder.

1. Open the funnel step in the GHL/VanX page builder
2. Add a **Custom HTML/Javascript** element to the canvas (search "custom" in the elements panel)
3. Double-click the element to open the code editor
4. Select all existing content (Ctrl+A) and delete it
5. Open the exported `.html` file in Notepad, select all (Ctrl+A), copy (Ctrl+C)
6. Paste into the GHL code editor (Ctrl+V)
7. Click **Save**
8. Open in a new tab to preview

**Important**: The GHL code editor runs inside a cross-origin iframe. Manus cannot programmatically inject code into it. The user must paste manually.

## GHL Import — Method 2 (Page-Level Custom Code)

Some GHL versions support page-level custom code injection:

1. In the page builder, click the **Settings** or **Tracking Code** icon in the toolbar
2. Paste the full HTML into the **Header** or **Body** custom code field
3. Save and preview

## GHL Import — Method 3 (Redirect / Embed)

The cleanest approach — publish the Manus-hosted page and redirect GHL to it:

1. Publish the Manus webdev project (click Publish in Management UI)
2. Point a custom domain to the Manus page (e.g. `challenge.funneljunkies.co.za`)
3. In GHL, set the funnel step URL to redirect to the Manus domain
4. GHL handles CRM, tagging, and automations; Manus handles the page

This preserves all React features (calculator, exit popup, countdown) that may not work in GHL's Custom Code block.

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| Page renders blank | React bundle pasted instead of static HTML | Use the `build_ghl_static.py` script to generate plain HTML |
| Styles missing | CSS not inlined | Ensure the export script inlines all `<style>` blocks |
| Countdown not working | JS not executing | Check GHL hasn't stripped `<script>` tags — use Method 3 if so |
| Video not playing | CDN URL blocked | Upload video to YouTube and use YouTube embed instead |
| Fonts not loading | Google Fonts CDN blocked | Inline the font-face declarations using base64 |
| Page cuts off halfway | GHL character limit on Custom Code | Split into multiple Custom Code elements stacked vertically |

## Replacing the Checkout URL

The static HTML file contains `CHECKOUT_URL` as a placeholder in all CTA button `href` attributes. Before pasting into GHL:

1. Open the file in Notepad
2. Press Ctrl+H (Find and Replace)
3. Find: `CHECKOUT_URL`
4. Replace with: the actual GHL order form / payment link URL
5. Click Replace All
6. Save the file, then copy and paste into GHL
