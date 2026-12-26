# Adoxa Poster Store — Complete Launch & Operations Playbook (v3.1)

**Single Source of Truth** for launching and running the **Adoxa — A Life in Weeks** Shopify + Gelato store with **\$0 in paid Shopify apps**, **Free Tracked Local Shipping baked into every price**, **4 physical budget tiers (`170–200 g/m²`)**, **EN/ES bilingual storefront**, and **v3.1 wall-legible print-ready PDFs**.

---

## 1. Where Every Asset Lives

- **Shopify Theme GitHub Repo (auto-syncs `main` → Shopify Admin):** `https://github.com/Tlacateccatl2/ADOXA-QL-SHOPI`
- **v3.1 Print-Ready Posters (Google Drive):**
  - **Path:** `Mi unidad > | BUSINESS > PROJECT MOMENTO | ADOXA > store v0 (Shoptify) > MAIN FAST LAUNCH > adoxa-print-ready-posters-v3`
  - **Link:** https://drive.google.com/drive/folders/1oG8bpDx27UmwGWYWoCbVJUewNqr63c0Y
  - **Contents:**
    - `00-spectrum-v3-batch1-01-to-08.png` & `00-spectrum-v3-batch2-09-to-20.png` — Framed contact sheets for all 20 Hollow-Free Spectrum palettes
    - `00-detail-closeup-hollow-and-80-axis.png` — 1:1 typography & `0–80` axis verification (`18×24″` + `12×18″`)
    - `01-preview-pngs/` — Individual high-res PNGs for all 20 palettes (`01`–`20`)
    - `02-spectrum-hollow-18x24in-pdfs/` — Direct drag-and-drop `18×24″` vector PDFs for all 20 palettes
    - `03-blank-hollow-v3-with-80-axis/` — Blank Hollow Light & Dark across all 6 sizes (with `0–80` axis)
    - `adoxa-v3-all-6-sizes-132-pdfs.zip` (`31.8 MB`) — All **132 vector PDFs** across **`12×18″`, `18×24″`, `50×70 cm`, `24×36″`, `60×90 cm`, `36×48″`**
- **v2 Studio Mockups & QR Link Hub (Google Drive):** `MAIN FAST LAUNCH > adoxa-launch-kit-v2`
- **Gelato Pricing CSVs & Product Specs (Google Drive):** `MAIN FAST LAUNCH > POSTER DETAILS AND PRICES`
- **Generator Script (Repo, v2.3):** `adoxa-print-ready-posters-pack/03-personalized-generator-script/generate_adoxa_poster.py`

---

## 2. Print Specifications (v3.1 Wall-Legible Standard)

Every PDF in `v3` is a **100% vector PDF** with embedded **Lato** fonts, **4 mm bleed on all 4 sides**, **zero crop marks**, `#FFFFFF` pure white interiors inside hollow squares, and hanger/frame-safe margins (`>= 50 mm` top / `>= 47 mm` bottom on `18×24″+`):

- **Left Year Axis:** `0, 10, 20, 30, 40, 50, 60, 70, 80` (and `90` on 90-year personalized grids)
- **Wall-Legible Typography (`18×24″` baseline, scaled proportionally across all 6 sizes):**
  - Title (`A LIFE IN WEEKS`): **28 pt (`7.1 mm`)** Semibold
  - Top Micro-Legend (`■ LIVED · □ FREE · ■ SLEEP · ■ SCREENS`): **11.5 pt (`2.9 mm`)** Semibold (`#3A3733`)
  - Left Year Axis (`0–80`): **11 pt (`2.8 mm`)** (`#4E4A44`)
  - Footer (`AGE 30 · 2,600 WEEKS AHEAD` / `ADOXA.APP`): **13 pt (`3.3 mm`)** (`#33302C`)
  - Hollow Free Squares: `4.44 mm` (`18×24″`) to `6.74 mm` (`24×36″`) with `0.34–0.45 mm` crisp outlines

### All 20 Hollow-Free Spectrum Palettes (`01`–`20`)
*(Time Passed = `#141414` solid black · Free Time = `#FFFFFF` hollow fillable squares · Sleep & Screens = colored bands)*

| # | Palette ID | Name | Sleep | Screens | Category |
| :-: | :--- | :--- | :---: | :---: | :--- |
| 01 | `classic` | Classic Indigo & Terracotta | `#5E68B8` | `#B84C27` | Core Adoxa |
| 02 | `nordic-amber` | Nordic Steel & Warm Ochre | `#4B6B8A` | `#D4953B` | Editorial |
| 03 | `sage-terracotta` | Botanical Sage & Clay | `#67997D` | `#C86246` | Core / Oak Frame |
| 04 | `stone-crimson` | Warm Stone & Signal Crimson | `#ACA69D` | `#C83E2B` | High-Impact |
| 05 | `midnight-copper` | Midnight Navy & Copper | `#2D4263` | `#C66E3D` | Studio / Executive |
| 06 | `moss-rust` | Muted Olive & Deep Rust | `#748560` | `#A9482E` | Earthy / Kinfolk |
| 07 | `cobalt-vermilion` | Bauhaus Cobalt & Vermilion | `#325AA0` | `#D6452C` | Swiss / Bauhaus |
| 08 | `periwinkle-gold` | Soft Slate & Ochre Gold | `#8694CC` | `#DDA73C` | Light Gallery |
| 09 | `sage-amber` | Botanical Sage & Warm Amber | `#67997D` | `#DFB05A` | Missing Core Pair |
| 10 | `slate-sage` | Slate Indigo & Botanical Sage | `#5E68B8` | `#67997D` | Missing Core Pair |
| 11 | `amber-terracotta` | Warm Amber & Burnt Terracotta | `#DFB05A` | `#B84C27` | Missing Core Pair |
| 12 | `stone-sage` | Warm Stone & Botanical Sage | `#ACA69D` | `#5D8A72` | Missing Core Pair |
| 13 | `charcoal-gold` | Graphite Charcoal & Warm Gold | `#5F636B` | `#C89B3C` | Bestseller (Black Metal) |
| 14 | `eucalyptus-rose` | Eucalyptus & Dusty Rose | `#5E8B7E` | `#C97A7E` | Bestseller (Gift / Decor) |
| 15 | `teal-coral` | Deep Teal & Coral Terracotta | `#2A6F7B` | `#D96B52` | Bestseller (Mid-Century) |
| 16 | `plum-sand` | Dusty Plum & Warm Sand | `#6D4C6E` | `#CFA77A` | Bestseller (Editorial) |
| 17 | `forest-ochre` | Forest Pine & Burnt Ochre | `#2D5A47` | `#C77B30` | Bestseller (Study) |
| 18 | `steel-blush` | Steel Blue & Blush Clay | `#4E6E8E` | `#D48A7C` | Bestseller (Japandi) |
| 19 | `mist-cobalt` | Cool Mist & Swiss Cobalt | `#9DA2AA` | `#2552B8` | Bestseller (Black Metal) |
| 20 | `espresso-mustard` | Espresso & Mid-Century Mustard | `#6E4F3A` | `#D4A035` | Bestseller (Warm Wood) |

---

## 3. Initial 4-Tier Gelato Product Offering & Paper Note

| Tier | Role | Gelato Product (from Drive CSVs) | Paper Weight | Fulfillment Notes |
| :---: | :--- | :--- | :---: | :--- |
| **01** | Entry / Cheapest | Classic Paper Poster (*no frame/hanger*) | **170 g/m²** | Rolled shipping · Fastest margins |
| **02** | Budget Hang *(Most Popular)* | Classic Paper Poster + Magnetic Wood Hanger (`White, Black, Natural, Dark Wood`) | **170 g/m²** | Open surface for marking weeks |
| **03** | Mid Gallery | Classic Paper Poster + Wooden Frame (`White, Black, Wood, Dark Wood` · Ready-to-Hang) | **170 g/m²** | Solid wood + plexiglass + hardware |
| **04** | Flagship / Premium | Premium Paper Poster + Black Aluminum Metal Frame (Ready-to-Hang) | **200 g/m²** | Heavier 200g paper + sleek metal |

> **Important Paper Finish Note (`Semibrillante / Silk` vs `Mate / Uncoated Matte`):**
> Your initial Gelato CSVs selected **Semibrillante (`coated-silk`)**. If buyers fill in hollow squares by hand:
> - On **Coated Silk (`semibrillante`)**, recommend permanent fine-tip markers (**Sharpie Ultra-Fine**) — water-based gel pens may smudge.
> - Switching to **Gelato Classic Matte 170 g/m²** + **Premium Matte 200 g/m²** (`uncoated-matte`) makes regular fine-liners (`Micron`, `Staedtler`) 100% smudge-free at virtually the same Gelato cost.

> **Important Size Note:** `36×48″` is **not offered** on these 4 Gelato SKUs (the largest available across all 4 is `28×40″` / `70×100 cm`). Launch with **`12×18″`, `18×24″`, `20×28″ (50×70 cm)`, and `24×36″ (60×90 cm)`** — all 4 have exact aspect-ratio 4 mm bleed PDFs in `adoxa-v3-all-6-sizes-132-pdfs.zip`.

---

## 4. Safe Baked-In Free Shipping Retail Pricing (Zero Margin Loss)

Shipping is **baked into every retail price** so you configure **Free Tracked Local Shipping (\$0)** across all Shopify Markets. Real Gelato US totals below include **product + US shipping + \$0.40 carrier surcharge** (Ready-to-Hang frames; highest wood finish for hangers). Net profit estimates are after Gelato + Stripe (`2.9% + \$0.30`):

| Tier | Size | Real Gelato Total | **Blank / Spectrum Retail** *(Free Ship)* | **Personalized Retail** *(Free Ship)* | Est. Net Profit (Blank / Pers.) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **01 · Classic Paper (170g)** | `12×18″` (`30×45`) | \$11.79 | **\$29** | **\$35** | ~\$16 / \$22 |
| | `18×24″` (`45×60`) | \$13.99 | **\$34** | **\$42** | ~\$19 / \$27 |
| | `20×28″` (`50×70`) | \$14.49 | **\$39** | **\$45** | ~\$23 / \$29 |
| | `24×36″` (`60×90`) | \$21.28 | **\$49** | **\$59** | ~\$26 / \$36 |
| **02 · Wood Hanger (170g)** | `12×18″` (`30×45`) | \$25.37 | **\$49** | **\$55** | ~\$22 / \$28 |
| | `18×24″` (`45×60`) | \$29.70 | **\$59** | **\$65** | ~\$27 / \$33 |
| | `20×28″` (`50×70`) | \$31.19 | **\$65** | **\$72** | ~\$32 / \$38 |
| | `24×36″` (`60×90`) | \$37.67 | **\$79** | **\$89** | ~\$39 / \$48 |
| **03 · Wooden Frame (170g)** | `12×18″` (`30×45`) | \$53.56 | **\$89** | **\$99** | ~\$33 / \$42 |
| | `18×24″` (`45×60`) | \$70.77 | **\$119** | **\$129** | ~\$44 / \$54 |
| | `20×28″` (`50×70`) | \$89.36 | **\$149** | **\$159** | ~\$55 / \$65 |
| | `24×36″` (`60×90`) | \$120.95 | **\$189** | **\$199** | ~\$62 / \$72 |
| **04 · Metal Frame (200g)** | `12×18″` (`30×45`) | \$56.10 | **\$99** | **\$109** | ~\$40 / \$49 |
| | `18×24″` (`45×60`) | \$73.75 | **\$129** | **\$139** | ~\$51 / \$61 |
| | `20×28″` (`50×70`) | \$92.67 | **\$159** | **\$169** | ~\$61 / \$71 |
| | `24×36″` (`60×90`) | \$125.47 | **\$199** | **\$215** | ~\$67 / \$83 |

*(With **Gelato+**, product costs drop ~20%, adding **\$3–\$17 extra net profit** per order.)*

---

## 5. Shopify Admin Launch Checklist (Step-by-Step)

### A. Publish Products from Gelato
1. For **every** product in Gelato Product Editor, click **"Edit print file per size"** and map exact PDFs:
   - `12×18″` (`30×45 cm`) → `*-12x18in-4mm-bleed.pdf`
   - `18×24″` (`45×60 cm`) → `*-18x24in-4mm-bleed.pdf`
   - `20×28″` (`50×70 cm`) → `*-50x70cm-4mm-bleed.pdf`
   - `24×36″` (`60×90 cm`) → `*-24x36in-4mm-bleed.pdf` (or `*-60x90cm-4mm-bleed.pdf`)
2. **Approval Modes in Gelato:**
   - **Blank & Ready-to-Ship Spectrum products:** **Auto-Fulfill ON** (0 seconds manual work).
   - **Personalized products:** **Manual Approval ON** (upload 1 placeholder PDF only — never pre-make birth-date/country files!).
3. **Theme Templates in Shopify Admin → Products:**
   - Every **Personalized** product → switch **Theme template** (bottom-right) to **`personalized`** (renders live birth-date grid preview + native Line Item Properties).
   - Every **Blank / Spectrum** product → leave on **`Default product`**.

### B. Create All 6 Collections (Exact Handles Wired Into Theme)
Go to **Shopify Admin → Products → Collections** and verify each URL handle verbatim:
1. `personalized` — **Personalized Edition**
2. `blank-edition` — **Blank Edition**
3. `poster-paper` — **Poster Paper Only** (Tier 1)
4. `wood-hanger` — **Magnetic Wood Hanger** (Tier 2)
5. `wooden-frame` — **Wooden Frame** (Tier 3)
6. `metal-frame` — **Premium Metal Frame** (Tier 4)

### C. Create the Free Wallpaper Page (App Bridge Lead Magnet)
1. **Shopify Admin → Online Store → Pages → Add page**
2. Title: `Free Wallpaper` · URL handle: `free-wallpaper`
3. **Theme template (bottom-right):** select **`free-wallpaper`** (`templates/page.free-wallpaper.json`) and save.

### D. Navigation Menus (`Content → Menus`)
- **Main menu (`main-menu`):**
  1. `Formats` → `/#adoxa-tiers`
  2. `Personalized` → `/collections/personalized`
  3. `Blank` → `/collections/blank-edition`
  4. `Free Wallpaper` → `/pages/free-wallpaper`
  5. `FAQ` → `/#adoxa-faq`
- **Footer menu (`footer`):**
  1. `Shipping Policy` → `/policies/shipping-policy`
  2. `Returns & Free Reprint` → `/policies/refund-policy`
  3. `Privacy Policy` → `/policies/privacy-policy`
  4. `Contact` → `/pages/contact`

### E. Markets, Free Shipping & Languages (Critical — Don't Skip!)
1. **Settings → Markets:** Activate **United States**, **European Union**, **United Kingdom**, **Mexico**, **Canada**, **Australia / NZ / OECD**, and **Rest of World** (remember previously only Mexico was active!).
2. **Settings → Shipping and delivery → General shipping rates:** Because shipping is baked into every price, add **one simple rate: `Free Tracked Local Shipping` — `\$0.00`** to **every active shipping zone**. Zero checkout blocks!
3. **Settings → Languages:** Ensure **English** (default) and **Spanish** are both **Published** so the header/footer EN/ES switcher translates the entire store automatically.

### F. Payments, Policies & Cloudflare Domain / QR Hub
1. **Settings → Payments:** Verify **Stripe / Shopify Payments** with **Apple Pay, Google Pay, Shop Pay**, and major cards active.
2. **Settings → Policies:** Paste Shipping (Free Tracked Local Shipping), Refund/14-Day Free Damaged Replacement, and Privacy policies from `docs/05-LAUNCH-COPY-PASTE-SHEET.md` (replace `support@adoxa.app` if using another email).
3. **Cloudflare DNS (`shop.adoxa.app`):** Add `CNAME shop → shops.myshopify.com` with **Proxy OFF (Grey Cloud / DNS Only)** so Shopify provisions SSL.
4. **Cloudflare QR Redirect (`adoxa.app/p`):** Add a 302 Redirect Rule `URI Path equals /p → https://shop.adoxa.app` (or deploy `adoxa-launch-kit-v2/03-adoxa-app-link-hub/index.html` on Cloudflare Pages) so poster QR codes work on Day 1.

---

## 6. 60-Second Personalized Order Fulfillment SOP (Gelato Manual Approval)

When a **Personalized** order arrives:
1. Open the order in **Shopify Admin → Orders** and read the native Line Item Properties (`Birth Date`, `Color Theme`, `Life Span`, `Country / Subtitle`, `Custom Title`) + ordered **size** (`12x18in`, `18x24in`, `50x70cm`, `24x36in`, `60x90cm`).
2. Generate the exact 300 DPI vector PDF with `generate_adoxa_poster.py` (v2.3):
   ```bash
   python3 adoxa-print-ready-posters-pack/03-personalized-generator-script/generate_adoxa_poster.py \
     --mode personalized \
     --dob 1996-08-14 \
     --theme light \
     --years 80 \
     --size 18x24in \
     --legend top \
     --spectrum-palette classic \
     --subtitle "UNITED STATES" \
     --qr-url https://adoxa.app/p
   ```
3. Open **Gelato Dashboard → Orders → Pending Approval**, click **Replace File**, upload the generated PDF, verify preflight shows **High Resolution / Good**, and click **Approve Order**. Gelato prints locally and pushes tracking back to Shopify automatically.

---

## 7. 5-Minute Pre-Launch Test & Go Live

1. Preview the synced GitHub theme on desktop (`1440px`) and mobile (`390px`).
2. Open a **Personalized** product → enter a test Birth Date + Theme + Country → verify the live grid updates and Cart Drawer shows the unlocked **Free Tracked Local Shipping** bar + all Line Item Properties.
3. Run **1 test order** using a 100% test discount code → verify properties appear on the Shopify Order page and Gelato pauses the personalized order as *Pending Approval*.
4. **Publish the GitHub-synced theme** and **remove the storefront password** — you are **LIVE**!
