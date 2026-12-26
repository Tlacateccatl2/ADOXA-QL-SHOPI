#!/usr/bin/env python3
"""
Adoxa — A Life in Weeks Print-Ready Vector PDF Generator (v2.1)
Gelato Specs:
  - 100% Vector PDF, embedded Lato commercial-safe fonts
  - 4 mm full bleed on all 4 sides, zero crop marks
  - >= 47 mm bottom / >= 52 mm top safe margins (clears 35 mm magnetic wooden hanger)
  - Swiss grid-aligned footer + native vector Adoxa 3x3 Weeks Matrix + ADOXA.APP
  - Uncoated-matte dot-gain calibration on Dark theme (#8594A6 @ 1.05pt hollow strokes)
  - Supports: blank, generic-filled, time-budget, personalized
  - Optional: --legend (none|side|top), --qr-url (e.g. https://adoxa.app/p)

Quick setup (once):
  pip install reportlab segno

Examples:
  # Blank Hollow Light 18x24":
  python3 generate_adoxa_poster.py --mode blank --theme light --size 18x24in

  # Generic-Filled Age 25 Terracotta Light 50x70cm with side key:
  python3 generate_adoxa_poster.py --mode generic-filled --age 25 --remaining-style terracotta --theme light --size 50x70cm --legend side

  # Time-Budget (White Hollow Free + Slate Sleep + Red Screens) Age 25:
  python3 generate_adoxa_poster.py --mode time-budget --age 25 --tb-palette signature --legend side --theme light --size 18x24in

  # Personalized Dark 18x24" with QR colophon:
  python3 generate_adoxa_poster.py --mode personalized --dob 1996-08-14 --subtitle "UNITED STATES" --theme dark --size 18x24in --qr-url https://adoxa.app/p
"""
import argparse
import math
from datetime import date, datetime
from pathlib import Path
from typing import List, Optional, Tuple

from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

try:
    import segno
except ImportError:
    segno = None

BLEED_MM = 4.0

SIZES = {
    "12x18in": {"trim_w": 304.8, "trim_h": 457.2},
    "18x24in": {"trim_w": 457.2, "trim_h": 609.6},
    "50x70cm": {"trim_w": 500.0, "trim_h": 700.0},
    "24x36in": {"trim_w": 609.6, "trim_h": 914.4},
    "60x90cm": {"trim_w": 600.0, "trim_h": 900.0},
    "36x48in": {"trim_w": 914.4, "trim_h": 1219.2},
}

THEMES = {
    "light": {
        "bg": "#FFFFFF",            # Pure raw paper white (0% background ink coverage under pens)
        "title": "#141414",
        "decade": "#4E4A44",
        "footer": "#33302C",
        "footer_muted": "#6E6962",
        "brand_icon": "#141414",
        "legend_text": "#3A3733",
        "blank_hollow_stroke": "#726C64",
        "blank_hollow_pt": 0.95,
        "blank_solid": "#CBC5BC",
        "lived": "#141414",
        "current": "#C96A4B",
        "future_mid": "#C7C1B8",
        "future_late": "#5E68B8",
        "future_final": "#B84C27",
    },
    "dark": {
        "bg": "#0D1014",            # Obsidian gallery dark (uncoated-matte dot-gain calibrated)
        "title": "#F2F1EE",
        "decade": "#A4AEBC",        # Lifted for uncoated matte legibility
        "footer": "#C8CED6",
        "footer_muted": "#8A93A0",
        "brand_icon": "#EFECE6",
        "legend_text": "#A8B2BF",
        "blank_hollow_stroke": "#8594A6",  # Dot-gain calibrated lift for matte black ink
        "blank_hollow_pt": 1.05,           # Slightly bolder vector stroke prevents ink choke
        "blank_solid": "#36404D",
        "lived": "#EFECE6",
        "current": "#E0822D",
        "future_mid": "#17522E",
        "future_late": "#6977D6",
        "future_final": "#C85A32",
    },
}

REMAINING_PALETTES = {
    "sage":       {"light": "#93C5A8", "dark": "#1D6843"},
    "amber":      {"light": "#DFB05A", "dark": "#C88A24"},
    "slate":      {"light": "#8A95CF", "dark": "#5A6AC8"},
    "terracotta": {"light": "#D4886E", "dark": "#BD5A36"},
    "stone":      {"light": "#CBC5BC", "dark": "#36404D"},
}

TIME_BUDGET_PALETTES = {
    "signature": {
        "light": {"work": "#DFB05A", "sleep": "#5E68B8", "screens": "#C95238"},
        "dark":  {"work": "#C88A24", "sleep": "#6977D6", "screens": "#D65A38"},
    },
    "red-shock": {
        "light": {"work": "#DFB05A", "sleep": "#CBC5BC", "screens": "#C8472E"},
        "dark":  {"work": "#C88A24", "sleep": "#3A4452", "screens": "#D94D34"},
    },
    "soft-gallery": {
        "light": {"work": "#DFB05A", "sleep": "#8A95CF", "screens": "#D4886E"},
        "dark":  {"work": "#C88A24", "sleep": "#5A6AC8", "screens": "#BD5A36"},
    },
}

SPECTRUM_PALETTES = {
    "classic": {
        "label": "01 · Classic Indigo & Terracotta",
        "light": {"sleep": "#5E68B8", "screens": "#B84C27"},
        "dark":  {"sleep": "#6977D6", "screens": "#C85A32"},
    },
    "nordic-amber": {
        "label": "02 · Nordic Steel & Warm Ochre",
        "light": {"sleep": "#4B6B8A", "screens": "#D4953B"},
        "dark":  {"sleep": "#5B84AA", "screens": "#DF9F42"},
    },
    "sage-terracotta": {
        "label": "03 · Botanical Sage & Clay",
        "light": {"sleep": "#67997D", "screens": "#C86246"},
        "dark":  {"sleep": "#4F8E6E", "screens": "#D66C4E"},
    },
    "stone-crimson": {
        "label": "04 · Warm Stone & Signal Crimson",
        "light": {"sleep": "#ACA69D", "screens": "#C83E2B"},
        "dark":  {"sleep": "#525C69", "screens": "#DF4B36"},
    },
    "midnight-copper": {
        "label": "05 · Midnight Navy & Copper",
        "light": {"sleep": "#2D4263", "screens": "#C66E3D"},
        "dark":  {"sleep": "#486899", "screens": "#D67C49"},
    },
    "moss-rust": {
        "label": "06 · Muted Olive & Deep Rust",
        "light": {"sleep": "#748560", "screens": "#A9482E"},
        "dark":  {"sleep": "#6B8053", "screens": "#C45638"},
    },
    "cobalt-vermilion": {
        "label": "07 · Bauhaus Cobalt & Vermilion",
        "light": {"sleep": "#325AA0", "screens": "#D6452C"},
        "dark":  {"sleep": "#4A78C8", "screens": "#E6553C"},
    },
    "periwinkle-gold": {
        "label": "08 · Soft Slate & Ochre Gold",
        "light": {"sleep": "#8694CC", "screens": "#DDA73C"},
        "dark":  {"sleep": "#6D7EC4", "screens": "#E3B04B"},
    },
    # --- Missing combos using existing Adoxa core colors ---
    "sage-amber": {
        "label": "09 · Botanical Sage & Warm Amber",
        "light": {"sleep": "#67997D", "screens": "#DFB05A"},
        "dark":  {"sleep": "#4F8E6E", "screens": "#D9A441"},
    },
    "slate-sage": {
        "label": "10 · Slate Indigo & Botanical Sage",
        "light": {"sleep": "#5E68B8", "screens": "#67997D"},
        "dark":  {"sleep": "#6977D6", "screens": "#4F8E6E"},
    },
    "amber-terracotta": {
        "label": "11 · Warm Amber & Burnt Terracotta",
        "light": {"sleep": "#DFB05A", "screens": "#B84C27"},
        "dark":  {"sleep": "#D9A441", "screens": "#C85A32"},
    },
    "stone-sage": {
        "label": "12 · Warm Stone & Botanical Sage",
        "light": {"sleep": "#ACA69D", "screens": "#5D8A72"},
        "dark":  {"sleep": "#525C69", "screens": "#4F8E6E"},
    },
    # --- High-converting commercial wall-art bestseller combos ---
    "charcoal-gold": {
        "label": "13 · Graphite Charcoal & Warm Gold",
        "light": {"sleep": "#5F636B", "screens": "#C89B3C"},
        "dark":  {"sleep": "#525A66", "screens": "#DBA943"},
    },
    "eucalyptus-rose": {
        "label": "14 · Eucalyptus & Dusty Rose",
        "light": {"sleep": "#5E8B7E", "screens": "#C97A7E"},
        "dark":  {"sleep": "#4D8576", "screens": "#D48287"},
    },
    "teal-coral": {
        "label": "15 · Deep Teal & Coral Terracotta",
        "light": {"sleep": "#2A6F7B", "screens": "#D96B52"},
        "dark":  {"sleep": "#358796", "screens": "#E3755B"},
    },
    "plum-sand": {
        "label": "16 · Dusty Plum & Warm Sand",
        "light": {"sleep": "#6D4C6E", "screens": "#CFA77A"},
        "dark":  {"sleep": "#8A628C", "screens": "#D9B284"},
    },
    "forest-ochre": {
        "label": "17 · Forest Pine & Burnt Ochre",
        "light": {"sleep": "#2D5A47", "screens": "#C77B30"},
        "dark":  {"sleep": "#3B7A60", "screens": "#D6893B"},
    },
    "steel-blush": {
        "label": "18 · Steel Blue & Blush Clay",
        "light": {"sleep": "#4E6E8E", "screens": "#D48A7C"},
        "dark":  {"sleep": "#6186AB", "screens": "#DF9587"},
    },
    "mist-cobalt": {
        "label": "19 · Cool Mist & Swiss Cobalt",
        "light": {"sleep": "#9DA2AA", "screens": "#2552B8"},
        "dark":  {"sleep": "#555F6D", "screens": "#3D6EE0"},
    },
    "espresso-mustard": {
        "label": "20 · Espresso & Mid-Century Mustard",
        "light": {"sleep": "#6E4F3A", "screens": "#D4A035"},
        "dark":  {"sleep": "#8C654B", "screens": "#E0AC40"},
    },
}


def register_fonts():
    here = Path(__file__).resolve().parent / "fonts"
    reg = here / "Lato-Regular.ttf"
    semi = here / "Lato-Semibold.ttf"
    if reg.exists() and semi.exists():
        if "Lato-Regular" not in pdfmetrics.getRegisteredFontNames():
            pdfmetrics.registerFont(TTFont("Lato-Regular", str(reg)))
        if "Lato-Semibold" not in pdfmetrics.getRegisteredFontNames():
            pdfmetrics.registerFont(TTFont("Lato-Semibold", str(semi)))
        return "Lato-Regular", "Lato-Semibold"
    return "Helvetica", "Helvetica-Bold"


def draw_tracked_text(c, text, x_pt, y_pt, font_name, font_size, tracking_pt, color_hex, align="left"):
    c.saveState()
    c.setFillColor(HexColor(color_hex))
    c.setFont(font_name, font_size)
    widths = [pdfmetrics.stringWidth(ch, font_name, font_size) for ch in text]
    total_w = sum(widths) + tracking_pt * max(0, len(text) - 1)
    if align == "center":
        cur_x = x_pt - total_w / 2.0
    elif align == "right":
        cur_x = x_pt - total_w
    else:
        cur_x = x_pt
    for i, ch in enumerate(text):
        c.drawString(cur_x, y_pt, ch)
        cur_x += widths[i] + tracking_pt
    c.restoreState()
    return total_w


def draw_adoxa_matrix_icon(c, x_pt, y_pt, size_pt, color_hex, filled_count=4):
    """Draw native vector Adoxa 3x3 Weeks Matrix symbol (4 filled + 5 hollow rounded squares)."""
    c.saveState()
    gap_ratio = 0.24
    cell = size_pt / (3.0 + 2.0 * gap_ratio)
    gap = cell * gap_ratio
    radius = cell * 0.22
    stroke_w = max(0.45, cell * 0.145)

    c.setFillColor(HexColor(color_hex))
    c.setStrokeColor(HexColor(color_hex))
    c.setLineWidth(stroke_w)

    idx = 0
    for row in range(3):
        cy = y_pt + (2 - row) * (cell + gap)
        for col in range(3):
            cx = x_pt + col * (cell + gap)
            if idx < filled_count:
                c.roundRect(cx, cy, cell, cell, radius, stroke=0, fill=1)
            else:
                inset = stroke_w / 2.0
                c.roundRect(
                    cx + inset,
                    cy + inset,
                    cell - stroke_w,
                    cell - stroke_w,
                    max(0.2, radius - inset * 0.6),
                    stroke=1,
                    fill=0,
                )
            idx += 1
    c.restoreState()


def draw_vector_qr(c, url: str, x_pt: float, y_pt: float, size_pt: float, color_hex: str, rounded: bool = True):
    """Draw crisp 100% vector QR code with rounded modules matching the week grid aesthetic."""
    if segno is None:
        raise RuntimeError("Install 'segno' (pip install segno) to enable --qr-url")
    qr = segno.make(url, error="m")
    matrix = list(qr.matrix)
    n = len(matrix)
    mod = size_pt / n
    rad = mod * 0.24 if rounded else 0.0

    c.saveState()
    c.setFillColor(HexColor(color_hex))
    for r_idx, row in enumerate(matrix):
        py = y_pt + (n - 1 - r_idx) * mod
        for c_idx, val in enumerate(row):
            if val:
                px = x_pt + c_idx * mod
                if rounded:
                    c.roundRect(px, py, mod * 0.96, mod * 0.96, rad, stroke=0, fill=1)
                else:
                    c.rect(px, py, mod, mod, stroke=0, fill=1)
    c.restoreState()


def generate_poster(
    mode="blank",
    dob=None,
    age=25,
    remaining_style="hollow",
    spectrum_palette="classic",
    spectrum_free_style="hollow",  # "hollow" | "solid"
    tb_palette="signature",
    sleep_hours=8.0,
    screen_hours=4.0,
    include_work=False,
    legend="none",          # "none" | "side" | "top"
    qr_url="",
    mark_current_week=False,
    subtitle="",
    title="A LIFE IN WEEKS",
    brand="ADOXA.APP",
    show_icon=True,
    cell_style="hollow",
    theme_name="light",
    size_name="18x24in",
    years=80,
    out_path=None,
):
    font_reg, font_semi = register_fonts()
    spec = SIZES[size_name]
    theme = THEMES[theme_name]
    spec_pal = SPECTRUM_PALETTES[spectrum_palette][theme_name]
    trim_w, trim_h = spec["trim_w"], spec["trim_h"]
    page_w, page_h = trim_w + 2 * BLEED_MM, trim_h + 2 * BLEED_MM

    if not out_path:
        if mode == "blank":
            tag = f"{years}yrs"
        elif mode == "generic-filled":
            if remaining_style == "spectrum":
                tag = f"age{age}-spectrum-{spectrum_palette}-{spectrum_free_style}"
            else:
                tag = f"age{age}-{remaining_style}"
        elif mode == "time-budget":
            tag = f"age{age}-{tb_palette}" + ("-work" if include_work else "")
        else:
            tag = f"{dob}-{spectrum_palette}" if spectrum_palette != "classic" else dob
        out_path = f"adoxa-{mode}-{tag}-{theme_name}-{size_name}-4mm-bleed.pdf"

    out_file = Path(out_path)
    out_file.parent.mkdir(parents=True, exist_ok=True)

    c = canvas.Canvas(str(out_file), pagesize=(page_w * mm, page_h * mm))
    c.setTitle(f"Adoxa - {title} ({size_name}, {theme_name})")
    c.setAuthor("Adoxa")

    # Full-bleed background
    c.setFillColor(HexColor(theme["bg"]))
    c.rect(0, 0, page_w * mm, page_h * mm, stroke=0, fill=1)

    scale = trim_w / 457.2
    title_size_pt = round(28.0 * scale, 2)
    title_track_pt = round(5.0 * scale, 2)
    footer_size_pt = round(13.0 * scale, 2)
    footer_track_pt = round(2.2 * scale, 2)
    decade_size_pt = round(11.0 * scale, 2)

    is_small = trim_h < 500.0
    top_title_from_trim = max(
        (38.0 if is_small else (50.0 if legend == "top" else 52.0)),
        trim_h * (0.080 if legend == "top" else 0.082),
    )
    bottom_footer_from_trim = max(36.0 if is_small else 47.0, trim_h * 0.072)

    title_y_mm = page_h - BLEED_MM - top_title_from_trim
    footer_y_mm = BLEED_MM + bottom_footer_from_trim

    gap_below_title = max(
        (19.0 if is_small else 26.5) if legend == "top" else (14.0 if is_small else 18.0),
        trim_h * (0.044 if legend == "top" else 0.029),
    )
    gap_above_footer = max(14.0 if is_small else 18.0, trim_h * 0.030)
    grid_top_mm = title_y_mm - gap_below_title
    grid_bot_mm = footer_y_mm + gap_above_footer
    avail_h_mm = grid_top_mm - grid_bot_mm
    avail_w_mm = trim_w - 2 * max(30.0 if trim_w < 360.0 else 44.0, trim_w * 0.115)

    cols, rows = 52, years
    total_weeks = cols * rows
    decade_breaks = math.ceil(rows / 10) - 1
    gap_ratio, decade_gap_ratio = 0.27, 0.92
    w_units = cols + (cols - 1) * gap_ratio
    h_units = rows + (rows - 1 - decade_breaks) * gap_ratio + decade_breaks * decade_gap_ratio

    cell_mm = min(avail_w_mm / w_units, avail_h_mm / h_units)
    gap_mm = cell_mm * gap_ratio
    decade_gap_mm = cell_mm * decade_gap_ratio
    radius_mm = cell_mm * 0.14
    grid_w_mm, grid_h_mm = w_units * cell_mm, h_units * cell_mm

    grid_x0_mm = BLEED_MM + (trim_w - grid_w_mm) / 2.0
    grid_x1_mm = grid_x0_mm + grid_w_mm
    grid_y_top_mm = grid_bot_mm + (avail_h_mm + grid_h_mm) / 2.0

    draw_tracked_text(
        c,
        title.upper(),
        (page_w / 2.0) * mm,
        title_y_mm * mm,
        font_semi,
        title_size_pt,
        title_track_pt,
        theme["title"],
        align="center",
    )

    # Calculate week segments and legend items
    weeks_lived = 0
    tb_ranges: List[Tuple[int, int, str]] = []
    tb_free_weeks = 0
    legend_items: List[Tuple[str, str, bool]] = []  # (label, color_hex, is_hollow)
    free_is_hollow = spectrum_free_style == "hollow"

    if mode == "personalized":
        dob_d = datetime.strptime(dob, "%Y-%m-%d").date()
        weeks_lived = max(0, (date.today() - dob_d).days // 7)
        legend_items = [
            ("LIVED", theme["lived"], False),
            ("FREE", theme["blank_hollow_stroke"] if free_is_hollow else theme["future_mid"], free_is_hollow),
            ("SLEEP", spec_pal["sleep"], False),
            ("SCREENS", spec_pal["screens"], False),
        ]
    elif mode == "generic-filled":
        weeks_lived = max(0, min(years, age)) * 52
        if remaining_style == "hollow":
            legend_items = [("LIVED", theme["lived"], False), ("AHEAD", theme["blank_hollow_stroke"], True)]
        elif remaining_style == "spectrum":
            legend_items = [
                ("LIVED", theme["lived"], False),
                ("FREE", theme["blank_hollow_stroke"] if free_is_hollow else theme["future_mid"], free_is_hollow),
                ("SLEEP", spec_pal["sleep"], False),
                ("SCREENS", spec_pal["screens"], False),
            ]
        else:
            legend_items = [
                ("LIVED", theme["lived"], False),
                ("AHEAD", REMAINING_PALETTES[remaining_style][theme_name], False),
            ]
    elif mode == "time-budget":
        weeks_lived = max(0, min(years, age)) * 52
        rem_total = max(0, total_weeks - weeks_lived)
        pal = TIME_BUDGET_PALETTES[tb_palette][theme_name]
        sleep_wks = int(round(rem_total * (sleep_hours / 24.0)))
        screen_wks = int(round(rem_total * (screen_hours / 24.0)))
        work_wks = int(round(max(0, min(65, years) - age) * 52 * (40.0 / 168.0))) if include_work else 0
        blocked = sleep_wks + screen_wks + work_wks
        tb_free_weeks = max(0, rem_total - blocked)

        cursor = weeks_lived + tb_free_weeks
        legend_items = [("LIVED", theme["lived"], False), ("FREE", theme["blank_hollow_stroke"], True)]
        if include_work and work_wks > 0:
            tb_ranges.append((cursor, cursor + work_wks, pal["work"]))
            cursor += work_wks
            legend_items.append(("WORK", pal["work"], False))
        tb_ranges.append((cursor, cursor + sleep_wks, pal["sleep"]))
        cursor += sleep_wks
        legend_items.append(("SLEEP", pal["sleep"], False))
        tb_ranges.append((cursor, total_weeks, pal["screens"]))
        legend_items.append(("SCREENS", pal["screens"], False))

    mid_end_week = int(years * 0.65 * 52)
    late_end_week = int(years * 0.86 * 52)
    hollow_stroke_pt = max(0.72, round(theme["blank_hollow_pt"] * scale, 2))
    cap_h_mm = (decade_size_pt * 0.716) / mm

    # Optional Top Micro-Legend (wall-legible Semibold)
    if legend == "top" and legend_items:
        leg_size_pt = round(11.5 * scale, 2)
        leg_track_pt = round(1.7 * scale, 2)
        swatch_pt = leg_size_pt * 0.90
        swatch_gap_pt = leg_size_pt * 0.52
        item_gap_pt = leg_size_pt * 1.95
        cap_pt = leg_size_pt * 0.716

        widths = []
        for lbl, _, _ in legend_items:
            tw = sum(pdfmetrics.stringWidth(ch, font_semi, leg_size_pt) for ch in lbl) + leg_track_pt * max(0, len(lbl) - 1)
            widths.append(swatch_pt + swatch_gap_pt + tw)
        total_leg_w = sum(widths) + item_gap_pt * (len(legend_items) - 1)
        leg_y_pt = ((title_y_mm + grid_y_top_mm) / 2.0) * mm - cap_pt / 2.0
        cur_x = (page_w / 2.0) * mm - total_leg_w / 2.0

        for (lbl, col_hex, is_hollow), item_w in zip(legend_items, widths):
            sw_y = leg_y_pt + (cap_pt - swatch_pt) / 2.0
            c.saveState()
            if is_hollow:
                sw_stroke = max(0.85, 1.05 * scale)
                c.setStrokeColor(HexColor(col_hex))
                c.setLineWidth(sw_stroke)
                ins = sw_stroke / 2.0
                c.roundRect(cur_x + ins, sw_y + ins, swatch_pt - sw_stroke, swatch_pt - sw_stroke, swatch_pt * 0.18, stroke=1, fill=0)
            else:
                c.setFillColor(HexColor(col_hex))
                c.roundRect(cur_x, sw_y, swatch_pt, swatch_pt, swatch_pt * 0.18, stroke=0, fill=1)
            c.restoreState()
            draw_tracked_text(c, lbl, cur_x + swatch_pt + swatch_gap_pt, leg_y_pt, font_semi, leg_size_pt, leg_track_pt, theme["legend_text"], align="left")
            cur_x += item_w + item_gap_pt

    # Draw 52 x rows Grid + Decade Labels (0, 10, ..., 70, and final year 80/90)
    cur_y_top = grid_y_top_mm
    label_x_mm = grid_x0_mm - max(5.2, cell_mm * 1.25)
    for r in range(rows):
        if r > 0 and r % 10 == 0:
            cur_y_top -= decade_gap_mm
        elif r > 0:
            cur_y_top -= gap_mm
        cell_y = cur_y_top - cell_mm

        if r % 10 == 0 or r == rows - 1:
            decade_lbl = str(years) if r == rows - 1 else str(r)
            c.saveState()
            c.setFillColor(HexColor(theme["decade"]))
            c.setFont(font_reg, decade_size_pt)
            label_y_mm = cell_y + (cell_mm - cap_h_mm) / 2.0
            c.drawRightString(label_x_mm * mm, label_y_mm * mm, decade_lbl)
            c.restoreState()

        for col in range(cols):
            week_idx = r * cols + col
            cell_x = grid_x0_mm + col * (cell_mm + gap_mm)

            def draw_hollow():
                c.setStrokeColor(HexColor(theme["blank_hollow_stroke"]))
                c.setLineWidth(hollow_stroke_pt)
                inset_pt = hollow_stroke_pt / 2.0
                c.roundRect(
                    cell_x * mm + inset_pt,
                    cell_y * mm + inset_pt,
                    cell_mm * mm - hollow_stroke_pt,
                    cell_mm * mm - hollow_stroke_pt,
                    max(0.2, radius_mm * mm - inset_pt * 0.5),
                    stroke=1,
                    fill=0,
                )

            if mode == "blank":
                if cell_style == "hollow":
                    draw_hollow()
                else:
                    c.setFillColor(HexColor(theme["blank_solid"]))
                    c.roundRect(cell_x * mm, cell_y * mm, cell_mm * mm, cell_mm * mm, radius_mm * mm, stroke=0, fill=1)
            elif mode == "generic-filled":
                if week_idx < weeks_lived:
                    c.setFillColor(HexColor(theme["lived"]))
                    c.roundRect(cell_x * mm, cell_y * mm, cell_mm * mm, cell_mm * mm, radius_mm * mm, stroke=0, fill=1)
                elif mark_current_week and week_idx == weeks_lived:
                    c.setFillColor(HexColor(theme["current"]))
                    c.roundRect(cell_x * mm, cell_y * mm, cell_mm * mm, cell_mm * mm, radius_mm * mm, stroke=0, fill=1)
                elif remaining_style == "hollow":
                    draw_hollow()
                elif remaining_style == "spectrum":
                    if week_idx < mid_end_week:
                        if free_is_hollow:
                            draw_hollow()
                        else:
                            c.setFillColor(HexColor(theme["future_mid"]))
                            c.roundRect(cell_x * mm, cell_y * mm, cell_mm * mm, cell_mm * mm, radius_mm * mm, stroke=0, fill=1)
                    elif week_idx < late_end_week:
                        c.setFillColor(HexColor(spec_pal["sleep"]))
                        c.roundRect(cell_x * mm, cell_y * mm, cell_mm * mm, cell_mm * mm, radius_mm * mm, stroke=0, fill=1)
                    else:
                        c.setFillColor(HexColor(spec_pal["screens"]))
                        c.roundRect(cell_x * mm, cell_y * mm, cell_mm * mm, cell_mm * mm, radius_mm * mm, stroke=0, fill=1)
                else:
                    c.setFillColor(HexColor(REMAINING_PALETTES[remaining_style][theme_name]))
                    c.roundRect(cell_x * mm, cell_y * mm, cell_mm * mm, cell_mm * mm, radius_mm * mm, stroke=0, fill=1)
            elif mode == "time-budget":
                if week_idx < weeks_lived:
                    c.setFillColor(HexColor(theme["lived"]))
                    c.roundRect(cell_x * mm, cell_y * mm, cell_mm * mm, cell_mm * mm, radius_mm * mm, stroke=0, fill=1)
                elif week_idx < weeks_lived + tb_free_weeks:
                    draw_hollow()
                else:
                    fill_hex = tb_ranges[-1][2]
                    for b_start, b_end, b_hex in tb_ranges:
                        if b_start <= week_idx < b_end:
                            fill_hex = b_hex
                            break
                    c.setFillColor(HexColor(fill_hex))
                    c.roundRect(cell_x * mm, cell_y * mm, cell_mm * mm, cell_mm * mm, radius_mm * mm, stroke=0, fill=1)
            else:
                if week_idx < weeks_lived:
                    c.setFillColor(HexColor(theme["lived"]))
                    c.roundRect(cell_x * mm, cell_y * mm, cell_mm * mm, cell_mm * mm, radius_mm * mm, stroke=0, fill=1)
                elif week_idx == weeks_lived:
                    c.setFillColor(HexColor(theme["current"]))
                    c.roundRect(cell_x * mm, cell_y * mm, cell_mm * mm, cell_mm * mm, radius_mm * mm, stroke=0, fill=1)
                elif week_idx < mid_end_week:
                    if free_is_hollow:
                        draw_hollow()
                    else:
                        c.setFillColor(HexColor(theme["future_mid"]))
                        c.roundRect(cell_x * mm, cell_y * mm, cell_mm * mm, cell_mm * mm, radius_mm * mm, stroke=0, fill=1)
                elif week_idx < late_end_week:
                    c.setFillColor(HexColor(spec_pal["sleep"]))
                    c.roundRect(cell_x * mm, cell_y * mm, cell_mm * mm, cell_mm * mm, radius_mm * mm, stroke=0, fill=1)
                else:
                    c.setFillColor(HexColor(spec_pal["screens"]))
                    c.roundRect(cell_x * mm, cell_y * mm, cell_mm * mm, cell_mm * mm, radius_mm * mm, stroke=0, fill=1)

        cur_y_top = cell_y

    # Optional Right-Margin Vertical Legend (balances left decade rail, 100% frame-safe)
    if legend == "side" and legend_items:
        leg_x_mm = grid_x1_mm + max(8.5, cell_mm * 1.9)
        swatch_mm = cell_mm * 0.92
        row_step_mm = max(7.2, cell_mm * 1.65)
        leg_font_pt = round(8.4 * scale, 2)
        leg_track_pt = round(1.4 * scale, 2)
        leg_cap_mm = (leg_font_pt * 0.716) / mm

        for idx, (lbl, col_hex, is_hollow) in enumerate(legend_items):
            sy_mm = grid_y_top_mm - idx * row_step_mm - swatch_mm
            c.saveState()
            if is_hollow:
                sw_pt = max(0.75, 0.88 * scale)
                c.setStrokeColor(HexColor(col_hex))
                c.setLineWidth(sw_pt)
                ins = sw_pt / 2.0
                c.roundRect(leg_x_mm * mm + ins, sy_mm * mm + ins, swatch_mm * mm - sw_pt, swatch_mm * mm - sw_pt, swatch_mm * mm * 0.16, stroke=1, fill=0)
            else:
                c.setFillColor(HexColor(col_hex))
                c.roundRect(leg_x_mm * mm, sy_mm * mm, swatch_mm * mm, swatch_mm * mm, swatch_mm * mm * 0.16, stroke=0, fill=1)
            c.restoreState()

            txt_x_mm = leg_x_mm + swatch_mm + max(2.6, 2.8 * scale)
            txt_y_mm = sy_mm + (swatch_mm - leg_cap_mm) / 2.0
            draw_tracked_text(c, lbl, txt_x_mm * mm, txt_y_mm * mm, font_reg, leg_font_pt, leg_track_pt, theme["legend_text"], align="left")

    # Swiss Grid-Aligned Footer
    left_footer_x_pt = grid_x0_mm * mm
    right_footer_x_pt = grid_x1_mm * mm
    footer_y_pt = footer_y_mm * mm
    footer_cap_pt = footer_size_pt * 0.716

    if mode == "blank":
        left_footer = f"{years} YEARS · {years * 52:,} WEEKS"
    elif mode == "generic-filled":
        rem_weeks = max(0, (years - age) * 52)
        left_footer = subtitle.strip().upper() if subtitle.strip() else f"AGE {age} · {rem_weeks:,} WEEKS AHEAD"
    elif mode == "time-budget":
        left_footer = subtitle.strip().upper() if subtitle.strip() else f"AGE {age} · {tb_free_weeks:,} FREE WEEKS"
    else:
        sub = subtitle.strip().upper()
        left_footer = f"BORN {dob[:4]} · {sub}" if sub else f"BORN {dob[:4]}"

    draw_tracked_text(
        c,
        left_footer,
        left_footer_x_pt,
        footer_y_pt,
        font_reg,
        footer_size_pt,
        footer_track_pt,
        theme["footer"],
        align="left",
    )

    brand_text = brand.strip().upper()
    if qr_url.strip():
        qr_pt = (13.5 * scale) * mm
        qr_x_pt = right_footer_x_pt - qr_pt
        qr_y_pt = footer_y_pt - (qr_pt - footer_cap_pt) * 0.45
        draw_vector_qr(c, qr_url.strip(), qr_x_pt, qr_y_pt, qr_pt, color_hex=theme["footer"], rounded=True)

        text_right_pt = qr_x_pt - (4.2 * scale) * mm
        line1_y = footer_y_pt + 2.6 * scale
        line2_y = footer_y_pt - 8.2 * scale
        txt_w = draw_tracked_text(c, brand_text, text_right_pt, line1_y, font_semi, footer_size_pt * 0.92, footer_track_pt * 0.9, theme["footer"], align="right")
        if show_icon:
            icon_size_pt = (footer_size_pt * 0.92 * 0.716) * 1.54
            icon_y_pt = line1_y + (footer_size_pt * 0.92 * 0.716 - icon_size_pt) / 2.0
            icon_x = text_right_pt - txt_w - footer_size_pt * 0.52 - icon_size_pt
            draw_adoxa_matrix_icon(c, icon_x, icon_y_pt, icon_size_pt, theme["brand_icon"], filled_count=4)
        draw_tracked_text(c, "SCAN TO EXPLORE", text_right_pt, line2_y, font_reg, round(7.2 * scale, 2), round(1.35 * scale, 2), theme["footer_muted"], align="right")
    else:
        txt_w = draw_tracked_text(c, brand_text, right_footer_x_pt, footer_y_pt, font_reg, footer_size_pt, footer_track_pt, theme["footer"], align="right")
        if show_icon:
            icon_size_pt = footer_cap_pt * 1.56
            icon_y_pt = footer_y_pt + (footer_cap_pt - icon_size_pt) / 2.0
            icon_x = right_footer_x_pt - txt_w - footer_size_pt * 0.62 - icon_size_pt
            draw_adoxa_matrix_icon(c, icon_x, icon_y_pt, icon_size_pt, theme["brand_icon"], filled_count=4)

    c.showPage()
    c.save()
    return str(out_file)


def main():
    p = argparse.ArgumentParser(description="Generate print-ready Adoxa Life in Weeks Vector PDF v2.2 (4mm bleed).")
    p.add_argument("--mode", choices=["blank", "generic-filled", "time-budget", "personalized"], default="personalized")
    p.add_argument("--dob", help="Birth date YYYY-MM-DD (required for personalized)")
    p.add_argument("--age", type=int, default=25, help="Milestone age for generic-filled / time-budget")
    p.add_argument("--remaining-style", choices=["hollow", "sage", "amber", "slate", "terracotta", "stone", "spectrum"], default="hollow")
    p.add_argument("--spectrum-palette", choices=list(SPECTRUM_PALETTES.keys()), default="classic")
    p.add_argument("--spectrum-free-style", choices=["hollow", "solid"], default="hollow")
    p.add_argument("--tb-palette", choices=["signature", "red-shock", "soft-gallery"], default="signature")
    p.add_argument("--sleep-hours", type=float, default=8.0)
    p.add_argument("--screen-hours", type=float, default=4.0)
    p.add_argument("--include-work", action="store_true")
    p.add_argument("--legend", choices=["none", "side", "top"], default="none")
    p.add_argument("--qr-url", default="", help="Optional short redirect URL (e.g. https://adoxa.app/p)")
    p.add_argument("--mark-current", action="store_true")
    p.add_argument("--subtitle", default="")
    p.add_argument("--title", default="A LIFE IN WEEKS")
    p.add_argument("--brand", default="ADOXA.APP")
    p.add_argument("--no-icon", action="store_true")
    p.add_argument("--cell-style", choices=["hollow", "solid"], default="hollow")
    p.add_argument("--theme", choices=["light", "dark"], default="dark")
    p.add_argument("--size", choices=list(SIZES.keys()), default="18x24in")
    p.add_argument("--years", type=int, choices=[80, 90], default=80)
    p.add_argument("--out", help="Output PDF path")
    args = p.parse_args()

    if args.mode == "personalized" and not args.dob:
        p.error("--dob YYYY-MM-DD is required when --mode personalized")

    out = generate_poster(
        mode=args.mode,
        dob=args.dob,
        age=args.age,
        remaining_style=args.remaining_style,
        spectrum_palette=args.spectrum_palette,
        spectrum_free_style=args.spectrum_free_style,
        tb_palette=args.tb_palette,
        sleep_hours=args.sleep_hours,
        screen_hours=args.screen_hours,
        include_work=args.include_work,
        legend=args.legend,
        qr_url=args.qr_url,
        mark_current_week=args.mark_current,
        subtitle=args.subtitle,
        title=args.title,
        brand=args.brand,
        show_icon=not args.no_icon,
        cell_style=args.cell_style,
        theme_name=args.theme,
        size_name=args.size,
        years=args.years,
        out_path=args.out,
    )
    print(f"Created print-ready vector PDF: {out}")


if __name__ == "__main__":
    main()
