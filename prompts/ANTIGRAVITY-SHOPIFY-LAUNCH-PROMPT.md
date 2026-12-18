# Antigravity Cloud Master Prompt — Adoxa Shopify Theme Fast-Launch (Pass 1)

Before editing any file, inspect this Shopify theme repository structure (`layout/`, `templates/`, `sections/`, `snippets/`, `assets/`, `config/`) and read `AGENTS.md` completely.

## Brand & Store Context
We are launching **Adoxa — A Life in Weeks**, a minimalist gallery poster store fulfilled locally across the USA, Europe, and OECD countries via Gelato.
The store sells **2 Editions x 3 Physical Formats**:
- **Generic Blank Edition** (4,160 hollow week squares on uncoated matte paper, ready to fill by hand every Sunday)
- **Personalized Edition** (pre-filled week grid based on buyer's birth date, country/subtitle, and dark/light theme — fulfilled via Gelato Manual Approval using Shopify Line Item Properties)
Across **3 Physical Tiers**:
1. **Poster Paper** (170-200 gsm uncoated archival matte paper)
2. **With Magnetic Wood Hanger** (natural/black/white/dark pine magnetic rails — Most Popular)
3. **Wooden Frame** (ready-to-hang gallery wooden frame with shatterproof plexiglass)

## Tasks to Execute Cleanly (Do NOT Break Native Shopify Cart/Checkout)

### 1. Adoxa Design System (`assets/adoxa-custom.css` + `config/settings_data.json`)
- Create `assets/adoxa-custom.css` and load it cleanly in `layout/theme.liquid`.
- Style the store in Adoxa's calm architectural gallery aesthetic:
  - Background `#F8F7F4`, primary ink `#141414`, subtle hairline borders `#E6E2D8`, warm muted secondary text `#66625B`, dark accent cards `#0E1114`.
  - Wide-tracked uppercase micro-headings (`letter-spacing: 0.14em`), sharp minimal buttons (`border-radius: 2px`), generous breathing room.
  - Clean sticky minimal header (Adoxa wordmark left, 3 links center: `Personalized`, `Blank Edition`, `How It Works`, cart icon right) and stripped-down footer (Shipping, Returns & Free Reprint Guarantee, Privacy, Contact).

### 2. Custom Personalized Product Template (`templates/product.personalized.json` + `snippets/adoxa-personalization-fields.liquid`)
- Use/refine `snippets/adoxa-personalization-fields.liquid` and wire a native theme block inside the main product section so it ONLY appears on `templates/product.personalized.json` (leaving `templates/product.json` clean for Generic Blank posters).
- The personalization block MUST attach inputs to Shopify's native `product_form_id` using `name="properties[...]"` (zero paid apps) for:
  1. `properties[Birth Date]` (required `<input type="date">` with clean min/max validation `1920-01-01` to today)
  2. `properties[Style Theme]` (visual radio pills: `Dark Gallery` | `Light Archival`)
  3. `properties[Life Span]` (radio pills: `80 Years (4,160 weeks)` | `90 Years (4,680 weeks)`)
  4. `properties[Country / Subtitle]` (optional text input, max 32 chars, placeholder `"e.g. UNITED STATES"`, helper note explaining it prints at the bottom left: `BORN 2001 · UNITED STATES`)
  5. `properties[Custom Title]` (optional text input, max 32 chars, default `"A LIFE IN WEEKS"`)
- Add lightweight vanilla JS validation (`assets/adoxa-personalization.js`) that:
  - Prevents adding a Personalized poster to cart if `Birth Date` is empty (shows a crisp inline error message in the user's tone, no ugly browser `alert()`).
  - Displays a live mini text summary right below the inputs showing the exact bottom caption preview (e.g., `BORN 2001 · UNITED STATES — Dark Gallery · 80 Years`) so buyers verify spelling before clicking Add to Cart.
- Confirm that both the **Cart Drawer** and **`/cart` page** cleanly display these line item properties under each personalized item.

### 3. High-Conversion Homepage (`templates/index.json` + Custom Sections)
Create clean, editable Online Store 2.0 sections with schema settings so text/images can also be tweaked in Shopify's Theme Editor:
1. **`sections/adoxa-hero.liquid`**: Split gallery hero — crisp headline (`"Your Entire Life, Framed in Weeks."`), concise subcopy mentioning both Personalized and Blank fillable editions printed locally in the US & Europe, dual CTAs (`Create Personalized Poster` -> personalized product, `Shop Blank Poster` -> blank product), and a clean image slot for the framed poster mockup.
2. **`sections/adoxa-edition-compare.liquid`**: Side-by-side 2-card comparison (`Personalized Edition` vs `Generic Blank Edition`) explaining the difference clearly with direct CTAs.
3. **`sections/adoxa-tier-showcase.liquid`**: Clean 3-column showcase for the 3 physical formats (`1. Archival Matte Paper`, `2. Magnetic Wood Hanger [Most Popular]`, `3. Gallery Wooden Frame`) with key specs (170-200 gsm uncoated matte, ready to hang, local printing).
4. **`sections/adoxa-local-shipping-bar.liquid`**: Subtle 4-item trust strip: `Printed Locally in US & EU (32 Countries)` · `3-7 Day Tracked Delivery` · `No Surprise Customs Fees` · `Free Replacement if Damaged`.
5. **`sections/adoxa-faq.liquid`**: Clean accordion answering 6 key buyer questions (How personalization works, Can I write on the blank poster with pens?, Where do posters print & ship from?, Framing & hanger dimensions, How long does delivery take?, Damaged print replacement guarantee).

### 4. Product Page Trust & Delivery Block (`snippets/adoxa-product-trust.liquid`)
- Add a sleek, minimal trust block directly beneath the Add to Cart / Dynamic Checkout buttons on both product templates showing:
  - Payment clarity (`Apple Pay · Google Pay · Cards via Secure Checkout`)
  - Local fulfillment reassurance (`Printed locally in USA, Europe, UK, Canada & Australia · Ships in 3-7 business days`)
  - Free damaged reprint guarantee.

## Verification Gate (Run Before Finishing)
1. Validate EVERY `.json` file in `templates/`, `config/`, and `locales/` is 100% valid JSON with zero trailing commas or broken section types.
2. Confirm every `{% render %}` and asset reference (`adoxa-custom.css`, `adoxa-personalization.js`) exists at the exact path.
3. Verify that `templates/product.json` does NOT render personalization inputs, while `templates/product.personalized.json` DOES render them and binds `form="{{ product_form_id }}"`.
4. Summarize every file created/modified and give me the exact 3 clicks needed in Shopify Admin to assign `personalized` template to my Personalized product(s) and preview the theme.
