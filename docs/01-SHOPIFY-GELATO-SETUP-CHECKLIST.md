# 01 — 60-Minute Shopify + Gelato Fast-Launch Checklist

Follow these steps in order so your store is live, accepting payments, and synced with Antigravity Cloud without breaking anything.

## Step 1: Create Your 2nd Shopify Store (5 min)
1. Log into your existing Shopify Admin -> click your store switcher (top left) -> **Stores** -> **Create another store**.
2. Name it **Adoxa** (or **Adoxa Prints**).
3. Claim the trial / $1-for-3-months Basic plan offer so you can remove the storefront password when ready to launch.

## Step 2: Connect Gelato & Publish Your 6 Options (15 min)
1. In Shopify Admin -> **Apps**, install **Gelato: Print on Demand** and sign in with your existing Gelato account.
2. You have two clean catalog layouts—pick **Option A (Recommended — cleanest UX)**:
   - **Product 1: `A Life in Weeks — Generic Blank Poster`**
     - Publish from Gelato using your blank artwork (`life-calendar-blank-print-18x24`, 300 DPI PNG/PDF with 4mm bleed).
     - Create 3 presentation tiers (or 3 clean listings if Gelato separates Paper / Hanger / Framed products into separate Shopify listings):
       - `Generic Blank — Archival Matte Paper` (170-200 gsm uncoated matte)
       - `Generic Blank — With Magnetic Wood Hanger` (Natural, Black, White, Dark Wood)
       - `Generic Blank — Gallery Wooden Frame` (Natural, Black, White, Dark Wood)
     - Leave **Auto-fulfillment ON** in Gelato -> 100% automated from Day 1!
   - **Product 2: `A Life in Weeks — Personalized Poster`**
     - Publish the exact same 3 Gelato formats (`Paper`, `Magnetic Wood Hanger`, `Wooden Frame`) using your sample dark/light artwork as placeholder artwork in Gelato.
     - **CRITICAL STEP:** In Gelato Dashboard -> **Stores -> [Adoxa Store] -> Products**, set your Personalized product(s) to **Order approval: Manual** (or enable Store-level Manual Approval for Personalized SKUs).
     - Why? When a buyer checks out, Gelato receives the order & shipping address immediately and **pauses it** so you can upload their custom generated PDF/PNG (takes ~2 minutes) and click **Approve**.

> **Pro Tip on Gelato Product Structure:** Because Gelato treats Paper, Poster with Hanger, and Framed Poster as distinct base products, the cleanest Shopify catalog is **6 individual products** grouped into two collections (`Personalized` and `Blank Edition`), OR **2 hero products** on the homepage linking into the 3 tiers. Having 6 clean products maps 1-to-1 to Gelato with zero SKU mapping headaches!

## Step 3: Set Flat Regional Shipping Rates on Shopify Basic (10 min)
Shopify's Basic plan does not include live third-party carrier rate calculation, so configure clean flat rates in **Settings -> Shipping and delivery -> General shipping rates**:
- **United States:** Standard Tracked ($5.95 Paper / $7.95 Hanger / $9.95 Frame — or one simple flat rate of **$6.95**, free shipping over $95)
- **European Union & UK:** Flat **$6.95 / €6.95** (Gelato prints locally in EU/UK!)
- **Canada, Australia, New Zealand, Japan, OECD:** Flat **$8.95**
- Check Gelato's live shipping table for your exact 18"x24" / 50x70 cm SKUs and ensure your flat rate covers Gelato's average shipping cost.

## Step 4: Connect Stripe Payments & Store Policies (10 min)
1. **Settings -> Payments:** Connect your new **Adoxa** Stripe account (enable Credit/Debit Cards, Apple Pay, Google Pay, Link, Klarna, iDEAL).
2. **Settings -> Policies:** Paste the Shipping, Refund/Damaged Reprint, and Privacy policies from `docs/03-LEGAL-AND-TRUST-POLICIES.md`.
3. **Settings -> Domains:** Connect your custom subdomain (`shop.yourdomain.com` or `posters.yourdomain.com`) via Cloudflare DNS (`CNAME -> shops.myshopify.com`, proxy set to **DNS Only / Grey Cloud** — Shopify requires grey cloud for SSL provisioning!).

## Step 5: Connect Theme to GitHub & Run Antigravity Cloud (15 min)
1. **Online Store -> Themes:** Download **Dawn** (or **Horizon**) theme ZIP -> unzip -> push to a new private GitHub repo (`adoxa-shopify-theme`).
2. Add `AGENTS.md` (repo root) and `snippets/adoxa-personalization-fields.liquid` to that repo and push.
3. **Online Store -> Themes -> Add theme -> Connect from GitHub** -> link `adoxa-shopify-theme` (`main`).
4. Open **Antigravity Cloud** on `adoxa-shopify-theme`, paste `prompts/ANTIGRAVITY-SHOPIFY-LAUNCH-PROMPT.md`, let it push commits, and preview the synced theme in Shopify Admin.
5. In Shopify Admin -> **Products**, open each **Personalized** product, scroll to **Theme template** (bottom right), and switch it from `Default product` to **`personalized`**.
6. Run `prompts/ANTIGRAVITY-PASS2-POLISH-AND-QA.md` to verify mobile layout and line item properties in the cart.

## Step 6: 5-Minute Pre-Launch Test Order
1. Preview your synced theme, open a Personalized poster, enter a test Birth Date + Theme + Country, and click **Add to Cart**.
2. Confirm the Cart Drawer displays `Birth Date`, `Color Theme`, `Life Span`, and `Country / Subtitle`.
3. Create a 100% test discount code (or enable Stripe Test Mode briefly), run 1 test order, confirm the line item properties appear on the Shopify Order page, and confirm Gelato pauses the personalized order for Manual Approval.
4. Publish the theme, remove the storefront password, and you are **LIVE**.
