# Adoxa v2 — Product Copy, Gelato SKU Map & Shopify Markets / Shipping Guide

Updated for the **v2 Launch Lineup**:
1. **Generic-Filled (Milestone Age Edition)** *(Hero Automated SKU — Ages 20, 25, 30, 35, 40 × 6 Colorways)*
2. **Generic Blank Edition** *(Crisp Hollow Outlined — 80 Years / 4,160 Weeks)*
3. **Time-Budget Edition** *(White Hollow Free Weeks + Colored Sleep & Screen Time — with Right-Margin Key)*
4. **Personalized Edition** *(Exact Birth Date + Custom Title/Subtitle — Gelato Manual Approval)*

---

## 1. Retail Pricing & Margin Matrix (USD / EUR — 18"×24" & 50×70 cm Base)

| Edition | Basic — Archival Paper | Mid — Magnetic Wood Hanger *(Most Popular)* | Premium — Wooden Frame | Larger Size Step-Up (`24"×36"` / `60×90 cm`) |
| :--- | :---: | :---: | :---: | :---: |
| **Generic Blank (Hollow)** | **$29** *(€29)* | **$49** *(€49)* | **$79** *(€79)* | **+$12** *(Paper)* · **+$18** *(Hanger)* · **+$30** *(Frame)* |
| **Generic-Filled (Milestone Age)** | **$32** *(€32)* | **$52** *(€52)* | **$84** *(€84)* | **+$12** *(Paper)* · **+$18** *(Hanger)* · **+$30** *(Frame)* |
| **Time-Budget (Sleep & Screens)** | **$32** *(€32)* | **$52** *(€52)* | **$84** *(€84)* | **+$12** *(Paper)* · **+$18** *(Hanger)* · **+$30** *(Frame)* |
| **Personalized (Custom Birth Date)** | **$39** *(€39)* | **$59** *(€59)* | **$92** *(€92)* | **+$12** *(Paper)* · **+$18** *(Hanger)* · **+$30** *(Frame)* |

> **Estimated Gross Margin Check (after Gelato print + local shipping + Stripe 2.9% + $0.30):**
> - **Paper (`$29–$39` + flat shipping):** Gelato base ~$11–$14 → **~55–62% gross margin**
> - **Magnetic Wood Hanger (`$49–$59` + flat shipping):** Gelato base ~$21–$26 → **~50–55% gross margin**
> - **Wooden Frame (`$79–$92` + flat shipping):** Gelato base ~$35–$46 → **~45–52% gross margin**
> *(Always verify your exact live Gelato cost per country inside Gelato → Product Editor before publishing.)*

---

## 2. Shopify Markets + Legacy Flat Shipping Profile Setup (10 Minutes)

Because Shopify Basic uses **Legacy Shipping Profiles** (no live carrier rates), activate these 4 clean Markets in **Shopify Admin → Settings → Markets** and set flat rates in **Settings → Shipping and delivery → General shipping rates**:

| Market / Shipping Zone | Countries Included | Standard Tracked Shipping | Free Shipping Threshold | Local Gelato Hub? |
| :--- | :--- | :---: | :---: | :--- |
| **United States** *(Primary)* | United States | **$6.95 USD** | Free over **$95 USD** | Yes (US hubs — 3–6 biz days) |
| **European Union & UK** | DE, FR, ES, IT, NL, BE, AT, SE, DK, IE, PT, PL, FI, CZ + **United Kingdom**, CH, NO | **€6.95 / £5.95** | Free over **€95 / £85** | Yes (EU & UK hubs — 3–6 biz days, zero customs) |
| **Canada** | Canada | **$8.95 USD** | Free over **$110 USD** | Yes (CA hub — 4–7 biz days) |
| **Australia, NZ & OECD** | AU, NZ, JP, KR, SG, MX | **$9.95 USD** | Free over **$120 USD** | Yes (AU/JP/local + fast OECD hubs — 4–8 biz days) |

> **Important Check:** Currently only Mexico is active in your Shopify Markets — make sure **United States**, **European Union**, **United Kingdom**, **Canada**, and **Australia / OECD** are toggled **Active** and that every Shipping Zone above has at least one active shipping rate (otherwise Shopify checkout blocks buyers in those countries with *"Shipping not available"*).

---

## 3. Gelato Upload & Variant Mapping Cheat Sheet

For **every** Gelato product:
1. **Paper Selection:** Choose **200 gsm Premium Matte** or **250 gsm Museum-Quality Uncoated Matte** (*never* Semi-Gloss — pens smudge on coated paper).
2. **Exact Aspect-Ratio File Mapping (Zero Cropping):** Inside Gelato Product Editor, click **"Edit print file per size"** and upload the exact matching PDF:
   - `18" × 24"` (US/CA, 3:4) → `*-18x24in-4mm-bleed.pdf`
   - `50 × 70 cm` (EU/Global, 5:7) → `*-50x70cm-4mm-bleed.pdf`
   - `24" × 36"` (US/CA, 2:3) → `*-24x36in-4mm-bleed.pdf`
   - `60 × 90 cm` (EU/Global, 2:3) → `*-60x90cm-4mm-bleed.pdf`
3. **Approval Mode:**
   - **Blank**, **Generic-Filled (Milestone Age)**, and **Time-Budget**: **Auto-Fulfillment ON** (0 seconds manual work).
   - **Personalized**: **Manual Approval ON** (run `generate_adoxa_poster.py --mode personalized ...`, swap file in Gelato, click Approve).

---

## 4. Ready-to-Paste Shopify Product Copy (English & Spanish)

### A. Generic-Filled — Milestone Age Edition *(Hero Product)*
**Titles:**
- `A Life in Weeks — Milestone Age Matte Art Print`
- `A Life in Weeks — Milestone Age Poster with Magnetic Wood Hanger`
- `A Life in Weeks — Milestone Age Framed Wooden Poster`

**English Description:**
> **Your lived years already filled in. Every week ahead in plain sight.**
>
> Designed by Adoxa, the Milestone Age Edition starts your 80-year calendar (4,160 weeks) cleanly at Age 20, 25, 30, 35, or 40 — saving you from hand-coloring over a thousand past squares on Day 1. Choose **Hollow Fillable** to mark each passing Sunday by hand, or pick an architectural colorway (**Terracotta**, **Slate Blue**, **Sage**, **Amber Gold**, or **Adoxa Spectrum**) for ready-to-hang gallery minimalism.
>
> **Specs & Details**
> - **Paper:** 200–250 gsm uncoated archival matte paper (zero glare, pen-friendly)
> - **Recommended Pens (for Hollow Fillable):** Any black fine-liner on Light (`Sakura Pigma Micron`, `Staedtler Pigment Liner`); opaque white or metallic gold gel pen on Dark (`Sakura Gelly Roll White 08`, `Posca PC-1M`)
> - **Sizes:** 18" × 24" · 50 × 70 cm · 24" × 36" · 60 × 90 cm
> - **Local Printing:** Printed & shipped locally in the US, Europe, UK, Canada & Australia (3–7 business days, zero surprise customs)
> - **Damage Guarantee:** Arrives bent or damaged? Send a quick photo and we'll reprint & reship free.

**Spanish Description:**
> **Tus años vividos ya marcados. Cada semana por delante a la vista.**
>
> Diseñado por Adoxa, la Edición Edad (20, 25, 30, 35 o 40 años) presenta tus semanas vividas ya rellenas sobre una retícula arquitectónica de 80 años (4,160 semanas). Elige el formato **Rellenable** para marcar cada domingo a mano, o cualquiera de nuestros tonos de galería (**Terracota**, **Azul Pizarra**, **Salvia**, **Ámbar** o **Espectro Adoxa**). Impreso localmente en papel mate sin recubrimiento de 200–250 g/m² en EE. UU., Europa y países de la OCDE (envío rastreado en 3–7 días hábiles).

---

### B. Generic Blank Edition — Crisp Hollow Outlined
**Titles:**
- `A Life in Weeks — Blank Fillable Matte Art Print`
- `A Life in Weeks — Blank Fillable Poster with Magnetic Wood Hanger`
- `A Life in Weeks — Blank Fillable Framed Wooden Poster`

**English Description:**
> **One square. One week. A quiet Sunday ritual.**
>
> Our purest architectural edition: 80 years (4,160 crisp hollow week squares) printed on thick, uncoated archival matte paper — zero background ink inside each square so fine-liner pens glide cleanly without smudging. Built to hang in an oak frame or magnetic pine hanger for decades.
>
> **Specs & Details**
> - **Paper:** 200–250 gsm uncoated museum-grade matte paper (zero glare, pen & marker friendly)
> - **Pen Guide:** Works with any fine-liner on Light (`Micron 05`, `Staedtler`, `Sharpie Ultra-Fine`); use white/gold opaque gel pen on Dark (`Sakura Gelly Roll White`)
> - **Sizes:** 18" × 24" · 50 × 70 cm · 24" × 36" · 60 × 90 cm
> - **Local Fulfillment:** Printed closest to you across 32+ countries (US, EU, UK, CA, AU) in 3–7 business days.

---

### C. Time-Budget Edition — Free Weeks vs. Sleep & Screen Time
**Title:** `A Life in Weeks — Time-Budget Edition (Free Weeks vs. Sleep & Screens)`

**English Description:**
> **How many truly awake, unblocked weeks do you have left?**
>
> Built from the Adoxa app's signature insight, the Time-Budget Edition maps your lived years in charcoal, your projected **Sleep** (8 hrs/day) and **Screen Time** (4 hrs/day) in gallery color at the bottom, and leaves your **truly free awake weeks** as crisp hollow white squares — ready to reclaim and mark by hand. Complete with a subtle right-margin key so every visitor understands the grid in two seconds.
