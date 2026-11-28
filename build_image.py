#!/usr/bin/env python3
"""Render the 28 November 2026 world-news cover into entry.png.

Economist-style full-bleed cover: cream page, red masthead, huge date,
one lead story with a drawn scene, then a two-column grid of the day's
other consequential stories, plus a footer ticker of further items.

Deterministic: fixed fonts, fixed layout, no randomness, no network.
Two runs must produce byte-identical PNGs.
"""

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))

# ---- canvas ---------------------------------------------------------------
W, H = 1024, 1024
CREAM = (248, 244, 233)
INK = (26, 22, 18)
RED = (178, 0, 0)
RED_DARK = (140, 0, 0)
GREY = (96, 90, 80)
RULE = (190, 182, 168)
SKY_TOP = (58, 74, 110)
SKY_MID = (96, 78, 96)
SKY_LOW = (214, 138, 74)

FONT_DIR = "/usr/share/fonts/truetype"
SERIF_B = os.path.join(FONT_DIR, "liberation", "LiberationSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "liberation", "LiberationSerif-Regular.ttf")
SERIF_I = os.path.join(FONT_DIR, "liberation", "LiberationSerif-Italic.ttf")
SANS_B = os.path.join(FONT_DIR, "liberation", "LiberationSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "liberation", "LiberationSans-Regular.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def centre(draw, y, text, fnt, fill, x0=0, x1=W):
    w = draw.textlength(text, font=fnt)
    draw.text(((x0 + x1 - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def draw_scene(draw, x0, y0, x1, y1):
    """Stylised dusk scene: mountain ridges, a small schoolhouse, a blast burst."""
    # sky bands
    bands = [SKY_TOP, SKY_MID, SKY_LOW]
    bh = (y1 - y0) // 3
    for i, col in enumerate(bands):
        draw.rectangle([x0, y0 + i * bh, x1, y0 + (i + 1) * bh], fill=col)
    draw.rectangle([x0, y0 + 2 * bh, x1, y1], fill=SKY_LOW)
    # far ridge
    draw.polygon(
        [(x0, y1), (x0, y0 + 62), (x0 + 180, y0 + 30), (x0 + 340, y0 + 58),
         (x0 + 520, y0 + 22), (x0 + 700, y0 + 55), (x1, y0 + 28), (x1, y1)],
        fill=(52, 48, 62),
    )
    # near ridge
    draw.polygon(
        [(x0, y1), (x0, y0 + 78), (x0 + 150, y0 + 52), (x0 + 320, y0 + 80),
         (x0 + 480, y0 + 50), (x0 + 660, y0 + 82), (x1, y0 + 58), (x1, y1)],
        fill=(34, 30, 40),
    )
    # schoolhouse, left of centre
    sx, sy = x0 + 120, y1 - 52
    draw.rectangle([sx, sy, sx + 110, y1], fill=(232, 222, 200))
    draw.polygon([(sx - 8, sy), (sx + 55, sy - 26), (sx + 118, sy)],
                 fill=(140, 0, 0))
    draw.rectangle([sx + 46, sy + 22, sx + 64, y1], fill=(60, 40, 30))
    for wx in (sx + 12, sx + 82):
        draw.rectangle([wx, sy + 10, wx + 16, sy + 24], fill=(40, 50, 70))
    # flag pole on the roof
    draw.line([sx + 55, sy - 26, sx + 55, sy - 48], fill=INK, width=2)
    draw.polygon([(sx + 55, sy - 48), (sx + 78, sy - 42), (sx + 55, sy - 36)],
                 fill=RED)
    # blast burst, right of centre: jagged starburst, not a sun
    import math
    bx, by = x0 + 660, y0 + 52
    # smoke puffs rising above the burst
    for sx2, sy2, r in ((bx - 34, by - 52, 14), (bx - 6, by - 62, 18),
                        (bx + 26, by - 50, 12)):
        draw.ellipse([sx2 - r, sy2 - r, sx2 + r, sy2 + r], fill=(70, 64, 70))
    for outer, col in ((58, (255, 176, 32)), (44, (255, 120, 20)),
                       (30, (255, 214, 90))):
        pts = []
        for k in range(24):
            a = k * math.pi / 12
            r = outer if k % 2 == 0 else outer * 0.55
            pts.append((bx + r * math.cos(a), by + r * math.sin(a)))
        draw.polygon(pts, fill=col)
    draw.ellipse([bx - 14, by - 14, bx + 14, by + 14], fill=(255, 240, 180))
    # debris dots
    for dx2, dy2 in ((bx - 70, by - 20), (bx + 72, by - 28), (bx + 60, by + 34)):
        draw.ellipse([dx2 - 2, dy2 - 2, dx2 + 2, dy2 + 2], fill=(40, 34, 40))


def story_cell(draw, x, y, w, kicker, headline, deck):
    """One grid story: red kicker, bold serif headline, one-line deck."""
    kf = font(SANS_B, 14)
    hf = font(SERIF_B, 21)
    df = font(SANS, 15)
    draw.text((x, y), kicker, font=kf, fill=RED)
    lines = wrap(draw, headline, hf, w)[:2]
    ty = y + 19
    for ln in lines:
        draw.text((x, ty), ln, font=hf, fill=INK)
        ty += 25
    draw.text((x, ty + 1), deck, font=df, fill=GREY)


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    m = 28  # margin

    # red frame
    d.rectangle([0, 0, W - 1, H - 1], outline=RED, width=6)

    # ---- masthead ------------------------------------------------------
    d.rectangle([6, 6, W - 7, 82], fill=RED)
    centre(d, 16, "THE WORLD TODAY", font(SERIF_B, 50), (255, 255, 255))

    # ---- date ----------------------------------------------------------
    centre(d, 96, "SATURDAY 28 NOVEMBER 2026", font(SERIF_B, 42), INK)
    centre(d, 146, "THE DAY'S NEWS IN ONE PAGE",
           font(SANS_B, 15), GREY)

    # ---- rules ---------------------------------------------------------
    d.line([m, 178, W - m, 178], fill=INK, width=2)
    d.line([m, 182, W - m, 182], fill=RED, width=1)

    # ---- lead story ----------------------------------------------------
    lx, ly = m, 196
    lw = W - 2 * m
    d.text((lx, ly), "AFGHANISTAN  \u2014  THE LEAD STORY",
           font=font(SANS_B, 15), fill=RED)
    head = "School blast kills seven pupils in Kunar"
    hf = font(SERIF_B, 44)
    lines = wrap(d, head, hf, lw)
    ty = ly + 24
    for ln in lines:
        d.text((lx, ty), ln, font=hf, fill=INK)
        ty += 50
    deck = ("An explosion at an explosives depot beside a middle school in "
            "Asadabad kills at least 7 students and wounds nearly 100.")
    df = font(SERIF, 20)
    for ln in wrap(d, deck, df, lw):
        d.text((lx, ty + 2), ln, font=df, fill=(60, 54, 46))
        ty += 26

    # scene strip under the lead text
    sy0 = 372
    draw_scene(d, lx, sy0, lx + lw, 470)
    d.rectangle([lx, sy0, lx + lw, 470], outline=INK, width=1)

    # ---- grid of ten more stories -------------------------------------
    stories = [
        ("UKRAINE WAR",
         "Record drone night over Russia",
         "Moscow claims 1,246 drones downed; Kyiv offers a Black Sea truce."),
        ("THE GULF",
         "Missile aimed at Riyadh shot down",
         "Third Houthi weapon in 72 hours; US disables a ship off Oman."),
        ("GAZA",
         "Strike kills two MSF aid workers",
         "Israeli strike outside a Gaza City clinic; army acknowledges it."),
        ("TAIWAN",
         "Taiwan votes as China circles",
         "Local polls and a nuclear vote; 33 warplanes fly near the island."),
        ("AUSTRALIA",
         "Victoria turns conservative",
         "Landslide ends 12 years of Labor rule; Jess Wilson to lead."),
        ("SPAIN",
         "Spain votes tomorrow",
         "Final polls put the People's Party ahead, Vox close behind."),
        ("GERMANY",
         "Berlin passes record budget",
         "\u20ac556 billion for 2027, with \u20ac210 billion in new borrowing."),
        ("KENYA",
         "Cult leader guilty over 123 deaths",
         "Paul Mackenzie convicted over the Shakahola fasting deaths."),
        ("MARKETS",
         "Stocks post best week in a year",
         "S&P 500 up 1.6% as Black Friday shopping gets under way."),
        ("MYANMAR",
         "Airstrike hits a wedding",
         "About 20 killed at a wedding venue, witnesses say."),
    ]
    gx0, gx1 = m, W - m
    col_w = (gx1 - gx0 - 24) // 2
    gy = 492
    row_h = 92
    for i, (kick, head, deck) in enumerate(stories):
        row, col = divmod(i, 2)
        cx = gx0 + col * (col_w + 24)
        cy = gy + row * row_h
        story_cell(d, cx, cy, col_w, kick, head, deck)
        if row < 4:
            d.line([gx0, cy + row_h - 12, gx1, cy + row_h - 12],
                   fill=RULE, width=1)
    d.line([gx0 + col_w + 12, gy, gx0 + col_w + 12, gy + 5 * row_h - 14],
           fill=RULE, width=1)

    # ---- footer ticker -------------------------------------------------
    fy = 962
    d.line([m, fy, W - m, fy], fill=INK, width=2)
    ticker = ("ALSO: Peru helicopter crash kills 8  \u2022  Argentina bans "
              "money-printing  \u2022  N. Korea hackers launder $6.3bn crypto")
    centre(d, fy + 10, ticker, font(SERIF_I, 16), GREY)
    centre(d, fy + 34, "All stories as reported on Saturday 28 November 2026",
           font(SANS, 12), GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, format="PNG")
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
