# Antigravity Cloud Prompt — Pass 2: Theme QA, Mobile Polish & Cart Verification

Read `AGENTS.md` and audit all custom Liquid sections, snippets, CSS, and JS created in Pass 1.

## Audit & Fix Checklist
1. **Line Item Properties End-to-End Check:**
   - Trace the exact `product_form_id` variable in `sections/main-product.liquid` (Dawn/Horizon versions sometimes differ in how `product_form_id` is constructed). Verify every input inside `snippets/adoxa-personalization-fields.liquid` binds to the EXACT `id` of the `<form action="/cart/add">` element.
   - Check that clicking both **Add to Cart** AND **Buy it Now** (Shopify Dynamic Checkout / Shop Pay / Apple Pay) includes the `properties[...]` fields in the submitted payload.
   - Verify `snippets/cart-drawer.liquid` and `sections/main-cart-items.liquid` render `property.first` and `property.last` cleanly without overflow on 390px mobile screens.
2. **Shopify GitHub Sync Safety Check:**
   - Run a JSON validation check across all `*.json` files.
   - Verify all Liquid section `{% schema %}` blocks have valid JSON, valid setting types, and no duplicate setting IDs (which cause Shopify GitHub Sync to fail silently or reject the branch).
   - Check that no section references a missing snippet or nonexistent image asset.
3. **Mobile UX Polish (`390px` viewport):**
   - Ensure hero padding, 3-tier cards, comparison cards, and personalization form inputs stack cleanly with zero horizontal scroll.
   - Ensure date input and text inputs use `font-size: 16px` minimum on mobile so iOS Safari does NOT auto-zoom the page when tapping a field.
4. **Performance & SEO:**
   - Ensure hero image uses `fetchpriority="high"` and below-the-fold images use `loading="lazy"`.
   - Confirm clean `<title>` and meta descriptions for Adoxa Life in Weeks posters.

Report PASS/FAIL for each item and list any fixes committed.
