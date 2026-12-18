# Adoxa — Print-Ready Vector Poster Pack (Gelato Specs)

Every PDF in this pack is a **100% vector PDF** with embedded **Lato** commercial-safe fonts, **4 mm bleed on all four sides**, **no crop marks**, and **>= 43 mm top/bottom safe margins** so the exact same file works safely across **Poster Paper**, **Magnetic Wood Hanger**, and **Wooden Frame** tiers.

## Included Print-Ready Files

### `01-blank-generic-pdfs/` (Upload directly to Gelato for Automated Fulfillment)
| File | Size | Theme | Trim + 4mm Bleed |
| :--- | :--- | :--- | :--- |
| `adoxa-blank-80yrs-light-18x24in-4mm-bleed.pdf` | 18" x 24" (US/CA) | Light | 465.2 x 617.6 mm |
| `adoxa-blank-80yrs-dark-18x24in-4mm-bleed.pdf` | 18" x 24" (US/CA) | Dark | 465.2 x 617.6 mm |
| `adoxa-blank-80yrs-light-50x70cm-4mm-bleed.pdf` | 50 x 70 cm (EU/Global) | Light | 508.0 x 708.0 mm |
| `adoxa-blank-80yrs-dark-50x70cm-4mm-bleed.pdf` | 50 x 70 cm (EU/Global) | Dark | 508.0 x 708.0 mm |
| `adoxa-blank-80yrs-light-24x36in-4mm-bleed.pdf` | 24" x 36" (US/CA) | Light | 617.6 x 922.4 mm |
| `adoxa-blank-80yrs-dark-24x36in-4mm-bleed.pdf` | 24" x 36" (US/CA) | Dark | 617.6 x 922.4 mm |
| `adoxa-blank-80yrs-light-60x90cm-4mm-bleed.pdf` | 60 x 90 cm (EU/Global) | Light | 608.0 x 908.0 mm |
| `adoxa-blank-80yrs-dark-60x90cm-4mm-bleed.pdf` | 60 x 90 cm (EU/Global) | Dark | 608.0 x 908.0 mm |

### `02-personalized-sample-pdfs/` (Use as Placeholder Artwork in Gelato with Manual Approval ON)
- `adoxa-personalized-sample-2001-light-18x24in-4mm-bleed.pdf`
- `adoxa-personalized-sample-2001-dark-18x24in-4mm-bleed.pdf`

### `03-personalized-generator-script/` (10-Second Local Fulfillment for Personalized Orders)
Run once:
```bash
pip install reportlab
```
When a Personalized Shopify order arrives, generate the buyer's exact print-ready PDF:
```bash
python3 generate_adoxa_poster.py \
  --mode personalized \
  --dob 1996-08-14 \
  --subtitle "UNITED STATES" \
  --theme dark \
  --size 18x24in
```
Then upload the generated PDF into that paused order in Gelato and click **Approve**.

## Gelato Upload Tips
1. In Gelato's product editor, assign the **matching ratio PDF to each size variant** (`18x24in` -> 18"x24", `50x70cm` -> 50x70 cm, `24x36in` -> 24"x36", `60x90cm` -> 60x90 cm) using Gelato's **"Edit file per size / Print area"** toggle so nothing gets cropped.
2. Select **200 gsm Premium Matte** or **250 gsm Museum-Quality Uncoated Matte** paper for the best pen/marker feel on Blank posters and deep ink saturation on Dark posters.
