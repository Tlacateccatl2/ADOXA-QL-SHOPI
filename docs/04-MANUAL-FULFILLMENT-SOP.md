# 04 — 2-Minute Fulfillment SOP (Personalized Orders via Gelato Manual Approval)

Until order volume justifies switching to the automated Cloudflare + Gelato API v4 pipeline (`adoxa-poster-store-kit-v2`), this manual workflow lets you launch immediately with **zero paid Shopify apps** and **zero risk of printing the wrong poster**.

## Generic (Blank) Orders
- **Time required:** 0 seconds (100% automated).
- Shopify sends the order to Gelato -> Gelato prints your uploaded Blank file locally and pushes tracking back to Shopify automatically.

## Personalized Orders (Manual Approval ON in Gelato)
When a Personalized order arrives (~2 minutes per order):

1. **Read the Buyer's Personalization Properties in Shopify Admin:**
   - Open the order in **Shopify Admin -> Orders**.
   - Directly under the product title, read the Line Item Properties:
     - `Birth Date` (e.g., `2001-04-12`)
     - `Color Theme` (`Dark Gallery` or `Light Archival`)
     - `Life Span` (`80 Years` or `90 Years`)
     - `Country / Subtitle` (e.g., `UNITED STATES`)
     - `Custom Title` (e.g., `A LIFE IN WEEKS`)
   - Note the ordered **size** (`18"x24"` or `50x70 cm`) and **tier** (`Paper`, `Hanger`, or `Frame`).

2. **Generate the Exact Print File (30 seconds):**
   - Generate the buyer's exact high-res poster PNG/PDF (300 DPI, **4 mm bleed**, **no crop marks**, **>= 35 mm top/bottom safe margin** if ordered with the Magnetic Wood Hanger!).
   - Quick sanity check: verify the year in `BORN YYYY` and spelling of the subtitle match the Shopify order verbatim.

3. **Swap Artwork & Approve in Gelato (60 seconds):**
   - Open **Gelato Dashboard -> Orders** and find the paused order (status: *Pending Approval*).
   - Click **Edit artwork / Replace file**, upload the buyer's custom PDF/PNG, and verify Gelato's preflight indicator shows **High Resolution / Good**.
   - Click **Approve Order**.
   - Gelato prints locally near the customer and automatically sends the tracking number back to Shopify (which emails the buyer automatically!).

## When to Upgrade to Full Automation (`adoxa-poster-store-kit-v2`)
Once you are consistently fulfilling **10+ personalized posters per week** (or want instant in-app one-tap checkout directly from Adoxa), deploy `adoxa-poster-store-kit-v2` to automate PDF rendering and drop the monthly Shopify subscription.
