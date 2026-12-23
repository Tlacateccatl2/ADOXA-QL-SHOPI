#!/usr/bin/env python3
"""
Adoxa — A Life in Weeks Print-Ready Vector PDF Generator (Gelato 4mm Bleed + 35mm Hanger Safe)

Quick setup (once):
  pip install reportlab

Examples:
  # Personalized Dark 18x24" poster:
  python3 generate_adoxa_poster.py --mode personalized --dob 1996-08-14 --subtitle "UNITED STATES" --theme dark --size 18x24in

  # Personalized Light 50x70cm 90-year poster with custom title:
  python3 generate_adoxa_poster.py --mode personalized --dob 1992-03-22 --subtitle "MADRID" --theme light --size 50x70cm --years 90 --title "MARIA'S LIFE IN WEEKS"

  # Blank 24x36" poster:
  python3 generate_adoxa_poster.py --mode blank --theme light --size 24x36in
"""
import argparse
import math
from datetime import date, datetime
from pathlib import Path

from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

BLEED_MM = 4.0

SIZES = {
    "18x24in": {"trim_w": 457.2, "trim_h": 609.6},
    "50x70cm": {"trim_w": 500.0, "trim_h": 700.0},
    "24x36in": {"trim_w": 609.6, "trim_h": 914.4},
    "60x90cm": {"trim_w": 600.0, "trim_h": 900.0},
}

THEMES = {
    "light": {
        "bg": "#FFFFFF",
        "title": "#141414",
        "decade": "#66625B",
        "footer": "#47443E",
        "blank_cell": "#C7C1B8",
        "blank_stroke": "#4A4742",
        "lived": "#141414",
        "current": "#C96A4B",
        "future_mid": "#C7C1B8",
        "future_late": "#5E68B8",
        "future_final": "#B84C27",
    },
    "dark": {
        "bg": "#0D1014",
        "title": "#F2F1EE",
        "decade": "#8E96A2",
        "footer": "#A9B1BC",
        "blank_cell": "#353E49",
        "blank_stroke": "#6E7886",
        "lived": "#EFECE6",
        "current": "#E0822D",
        "future_mid": "#17522E",
        "future_late": "#6977D6",
        "future_final": "#C85A32",
    },
}

def register_fonts():
    here = Path(__file__).resolve().parent / "fonts"
    reg = here / "Lato-Regular.ttf"
    semi = here / "Lato-Semibold.ttf"
    if reg.exists() and semi.exists():
        pdfmetrics.registerFont(TTFont("Lato-Regular", str(reg)))
        pdfmetrics.registerFont(TTFont("Lato-Semibold", str(semi)))
        return "Lato-Regular", "Lato-Semibold"
    return "Helvetica", "Helvetica-Bold"

def draw_tracked_text(c, text, x, y, font_name, font_size, tracking_pt, color_hex, align="left"):
    c.saveState()
    c.setFillColor(HexColor(color_hex))
    c.setFont(font_name, font_size)
    widths = [pdfmetrics.stringWidth(ch, font_name, font_size) for ch in text]
    total_w = sum(widths) + tracking_pt * max(0, len(text) - 1)
    cur_x = x - total_w / 2.0 if align == "center" else (x - total_w if align == "right" else x)
    for i, ch in enumerate(text):
        c.drawString(cur_x, y, ch)
        cur_x += widths[i] + tracking_pt
    c.restoreState()

def main():
    p = argparse.ArgumentParser(description="Generate print-ready Adoxa Life in Weeks Vector PDF (4mm bleed).")
    p.add_argument("--mode", choices=["blank", "personalized"], default="personalized")
    p.add_argument("--dob", help="Birth date YYYY-MM-DD (required for personalized)")
    p.add_argument("--subtitle", default="", help="Optional bottom-left subtitle (e.g. UNITED STATES)")
    p.add_argument("--title", default="A LIFE IN WEEKS", help="Top poster title")
    p.add_argument("--brand", default="ADOXA", help="Bottom-right brand mark")
    p.add_argument("--theme", choices=["light", "dark"], default="dark")
    p.add_argument("--size", choices=list(SIZES.keys()), default="18x24in")
    p.add_argument("--years", type=int, choices=[80, 90], default=80)
    p.add_argument("--out", help="Output PDF path")
    args = p.parse_args()

    if args.mode == "personalized" and not args.dob:
        p.error("--dob YYYY-MM-DD is required when --mode personalized")

    font_reg, font_semi = register_fonts()
    spec = SIZES[args.size]
    theme = THEMES[args.theme]
    trim_w, trim_h = spec["trim_w"], spec["trim_h"]
    page_w, page_h = trim_w + 2 * BLEED_MM, trim_h + 2 * BLEED_MM

    out_path = args.out or (
        f"adoxa-{args.mode}-{args.dob or args.years}-{args.theme}-{args.size}-4mm-bleed.pdf"
    )

    c = canvas.Canvas(out_path, pagesize=(page_w * mm, page_h * mm))
    c.setFillColor(HexColor(theme["bg"]))
    c.rect(0, 0, page_w * mm, page_h * mm, stroke=0, fill=1)

    scale = trim_w / 457.2
    title_size_pt = round(22.0 * scale, 2)
    title_track_pt = round(4.0 * scale, 2)
    footer_size_pt = round(12.0 * scale, 2)
    footer_track_pt = round(2.0 * scale, 2)
    decade_size_pt = round(8.8 * scale, 2)

    top_title_from_trim = max(50.0, trim_h * 0.076)
    bottom_footer_from_trim = max(43.0, trim_h * 0.064)
    title_y = (page_h - BLEED_MM - top_title_from_trim) * mm
    footer_y = (BLEED_MM + bottom_footer_from_trim) * mm

    gap_below_title = max(19.0, trim_h * 0.032)
    gap_above_footer = max(20.0, trim_h * 0.033)
    grid_top_mm = page_h - BLEED_MM - top_title_from_trim - gap_below_title
    grid_bot_mm = BLEED_MM + bottom_footer_from_trim + gap_above_footer
    avail_h_mm = grid_top_mm - grid_bot_mm
    avail_w_mm = trim_w - 2 * max(44.0, trim_w * 0.12)

    cols, rows = 52, args.years
    decade_breaks = math.ceil(rows / 10) - 1
    gap_ratio, decade_gap_ratio = 0.27, 0.92
    w_units = cols + (cols - 1) * gap_ratio
    h_units = rows + (rows - 1 - decade_breaks) * gap_ratio + decade_breaks * decade_gap_ratio

    cell_mm = min(avail_w_mm / w_units, avail_h_mm / h_units)
    gap_mm = cell_mm * gap_ratio
    decade_gap_mm = cell_mm * decade_gap_ratio
    radius_mm = cell_mm * 0.12
    grid_w_mm, grid_h_mm = w_units * cell_mm, h_units * cell_mm
    grid_x0_mm = BLEED_MM + (trim_w - grid_w_mm) / 2.0
    grid_y_top_mm = grid_bot_mm + (avail_h_mm + grid_h_mm) / 2.0

    draw_tracked_text(c, args.title.upper(), (page_w / 2.0) * mm, title_y, font_semi, title_size_pt, title_track_pt, theme["title"], align="center")

    weeks_lived = 0
    if args.mode == "personalized":
        dob_d = datetime.strptime(args.dob, "%Y-%m-%d").date()
        weeks_lived = max(0, (date.today() - dob_d).days // 7)

    mid_end_week = int(args.years * 0.65 * 52)
    late_end_week = int(args.years * 0.86 * 52)

    blank_stroke_mm = max(0.28, cell_mm * 0.072)
    blank_inset_mm = blank_stroke_mm / 2.0
    blank_box_mm = cell_mm - blank_stroke_mm
    blank_radius_mm = max(0.0, cell_mm * 0.09 - blank_inset_mm * 0.5)

    if args.mode == "blank":
        c.setStrokeColor(HexColor(theme["blank_stroke"]))
        c.setLineWidth(blank_stroke_mm * mm)

    cur_y_top = grid_y_top_mm
    for r in range(rows):
        if r > 0 and r % 10 == 0:
            cur_y_top -= decade_gap_mm
        elif r > 0:
            cur_y_top -= gap_mm
        cell_y = cur_y_top - cell_mm

        if r % 10 == 0:
            c.saveState()
            c.setFillColor(HexColor(theme["decade"]))
            c.setFont(font_reg, decade_size_pt)
            c.drawRightString((grid_x0_mm - max(4.8, cell_mm * 1.15)) * mm, (cell_y + cell_mm * 0.18) * mm, str(r))
            c.restoreState()

        for col in range(cols):
            cell_x = grid_x0_mm + col * (cell_mm + gap_mm)
            if args.mode == "blank":
                c.roundRect(
                    (cell_x + blank_inset_mm) * mm,
                    (cell_y + blank_inset_mm) * mm,
                    blank_box_mm * mm,
                    blank_box_mm * mm,
                    blank_radius_mm * mm,
                    stroke=1,
                    fill=0,
                )
                continue

            week_idx = r * cols + col
            if week_idx < weeks_lived:
                fill_hex = theme["lived"]
            elif week_idx == weeks_lived:
                fill_hex = theme["current"]
            elif week_idx < mid_end_week:
                fill_hex = theme["future_mid"]
            elif week_idx < late_end_week:
                fill_hex = theme["future_late"]
            else:
                fill_hex = theme["future_final"]

            c.setFillColor(HexColor(fill_hex))
            c.roundRect(cell_x * mm, cell_y * mm, cell_mm * mm, cell_mm * mm, radius_mm * mm, stroke=0, fill=1)

        cur_y_top = cell_y

    footer_side_margin = max(36.0, min(grid_x0_mm - BLEED_MM, trim_w * 0.088))
    left_footer_x = (BLEED_MM + footer_side_margin) * mm
    right_footer_x = (page_w - BLEED_MM - footer_side_margin) * mm

    if args.mode == "blank":
        left_footer = f"{args.years} YEARS · {args.years * 52:,} WEEKS"
    else:
        sub = args.subtitle.strip().upper()
        left_footer = f"BORN {args.dob[:4]} · {sub}" if sub else f"BORN {args.dob[:4]}"

    draw_tracked_text(c, left_footer, left_footer_x, footer_y, font_reg, footer_size_pt, footer_track_pt, theme["footer"], align="left")
    draw_tracked_text(c, args.brand.upper(), right_footer_x, footer_y, font_reg, footer_size_pt, footer_track_pt, theme["footer"], align="right")

    c.showPage()
    c.save()
    print(f"Created print-ready vector PDF: {out_path}")

if __name__ == "__main__":
    main()
