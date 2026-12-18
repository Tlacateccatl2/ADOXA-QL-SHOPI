# AGENTS.md — Adoxa Shopify Theme Engineering Guardrails

This repository is synced live to a Shopify Online Store 2.0 theme (Dawn / Horizon) via **Shopify GitHub Integration**. Every push to `main` syncs automatically to Shopify Admin.

## Non-Negotiable Shopify & Gelato Invariants
1. **Never Break Variant Selection or Gelato Fulfillment Mapping:**
   - Do NOT alter variant IDs, option names, SKU attributes, or the native Shopify `<product-form>` submission mechanics. Gelato maps orders strictly by Shopify product/variant IDs.
2. **Use Native Shopify Line Item Properties (Zero Paid Apps):**
   - Personalization inputs (`Birth Date`, `Country / Subtitle`, `Color Theme`, `Life Span`, `Custom Headline`) MUST be submitted as standard Shopify Line Item Properties (`name="properties[...]"`) linked to the product form via `form="{{ product_form_id }}"`.
   - Ensure Cart Drawer, Cart Page, and Order Summary cleanly display all `item.properties` (excluding keys starting with `_`).
3. **Separate Templates for Personalized vs Generic Products:**
   - Keep `templates/product.json` clean for **Generic (Blank)** posters (zero personalization inputs).
   - Create `templates/product.personalized.json` (assigned in Shopify Admin to Personalized poster products) that renders the `adoxa-personalization-fields` block right above the Buy Buttons.
4. **Never Touch Checkout / Payment Scripts:**
   - Do NOT inject external checkout redirects, fake urgency timers, intrusive popups, or third-party tracking scripts.
5. **Adoxa Brand Visual System (Architectural Gallery Minimalism):**
   - Light canvas: `#F8F7F4` (Warm Alabaster) | Dark gallery surface: `#0E1114` | Primary ink: `#141414` | Muted text: `#66625B` | Subtle border: `#E6E2D8` | Accent: `#C2593F` (Terracotta) or `#141414`.
   - Typography: Clean geometric sans-serif (`Inter` / `DM Sans` / Shopify system sans) with wide-tracked uppercase small labels (`0.14em` letter-spacing) matching the `A LIFE IN WEEKS` poster headers.
   - Zero visual clutter, generous whitespace, sharp 2px-4px border radius, crisp 1px borders.
6. **Strict Liquid & Asset Hygiene:**
   - Validate JSON templates (`templates/*.json`, `config/settings_data.json`) so Shopify GitHub Sync never rejects a commit for malformed JSON or missing section references.
   - All custom CSS scoped under `.adoxa-*` classes in `assets/adoxa-custom.css` so theme upgrades remain clean.
   - Never hardcode API keys, Stripe secrets, or private tokens anywhere in theme files (Shopify themes are public client-side code).

## Verification Before Finishing Any Task
- Validate every modified `.json` file parses cleanly (`node -e` or `jq`).
- Check every `{% render '...' %}` references an existing file in `snippets/`.
- Check mobile viewport (`390px`) and desktop viewport (`1440px`) CSS for zero horizontal overflow.
