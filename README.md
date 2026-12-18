# Adoxa Poster Store — Shopify + Gelato Fast-Launch Kit

Launch the **Adoxa — A Life in Weeks** poster store on Shopify + Gelato in 24-48 hours with **$0 in paid Shopify apps**, using **Antigravity Cloud** synced to your Shopify theme's GitHub repository.

## What's Inside
```text
adoxa-shopify-fastlaunch-kit/
├── README.md                                   <- Start here
├── AGENTS.md                                   <- Copy to the ROOT of your Shopify theme GitHub repo
├── prompts/
│   ├── ANTIGRAVITY-SHOPIFY-LAUNCH-PROMPT.md    <- Master prompt for Antigravity Cloud (Pass 1)
│   └── ANTIGRAVITY-PASS2-POLISH-AND-QA.md      <- Mobile/Cart/Checkout QA prompt (Pass 2)
├── snippets/
│   └── adoxa-personalization-fields.liquid     <- Drop-in Liquid snippet for Birth Date / Theme / Country (no paid apps)
└── docs/
    ├── 01-SHOPIFY-GELATO-SETUP-CHECKLIST.md    <- 60-minute click-by-click Shopify + Gelato + Stripe setup
    ├── 02-PRODUCT-COPY-AND-PRICING-PACK.md     <- Ready-to-paste EN/ES copy, specs, flat shipping & pricing
    ├── 03-LEGAL-AND-TRUST-POLICIES.md          <- Shipping, Free Damaged Reprint & Privacy policies (Stripe/EU ready)
    └── 04-MANUAL-FULFILLMENT-SOP.md            <- 2-minute SOP to fulfill Personalized orders via Gelato Manual Approval
```

## 5-Minute Workflow to Get Antigravity Cloud Editing Your Store
1. Create your 2nd Shopify store under your Shopify login (`Stores -> Create another store`).
2. In Shopify Admin -> **Online Store -> Themes**, download the **Dawn** (or **Horizon**) theme ZIP, unzip it, and push it to a new private GitHub repo (e.g., `adoxa-shopify-theme`).
3. Drop `AGENTS.md` and `snippets/adoxa-personalization-fields.liquid` into that repo (and commit).
4. In Shopify Admin -> **Online Store -> Themes -> Add theme -> Connect from GitHub**, connect `adoxa-shopify-theme` (`main` branch).
5. Open **Antigravity Cloud** on `adoxa-shopify-theme` and paste `prompts/ANTIGRAVITY-SHOPIFY-LAUNCH-PROMPT.md`. Every commit Antigravity pushes automatically syncs to your Shopify preview theme!
