#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news image (variant D: climate & economy).

Renders a 1024x1024 newspaper-style infographic with PIL and writes
entry.png next to this file. All artwork is drawn in code; no external
images are used. Run:  python3 draw.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))

NAVY = (14, 42, 71)
NAVY2 = (24, 64, 104)
PAPER = (247, 243, 234)
INK = (24, 24, 22)
RED = (178, 34, 34)
TEAL = (15, 118, 110)
GOLD = (201, 141, 32)
GREEN = (46, 125, 50)
SKY = (125, 180, 214)
SEA = (52, 120, 178)
MUTED = (96, 96, 92)
CARD = (255, 255, 255)
LINE = (200, 192, 176)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap, returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, fill, max_w, leading=None):
    """Draw wrapped text, return y after the last line."""
    leading = leading or int(fnt.size * 1.25)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def draw_globe(draw, cx, cy, r):
    """Stylised Earth: blue disc, green land blobs, grey smoke wisps."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SEA, outline=NAVY, width=4)
    # land masses (abstract continents)
    draw.ellipse([cx - r * 0.72, cy - r * 0.55, cx - r * 0.05, cy + r * 0.05],
                 fill=GREEN)
    draw.ellipse([cx + r * 0.05, cy - r * 0.15, cx + r * 0.70, cy + r * 0.45],
                 fill=(56, 142, 60))
    draw.ellipse([cx - r * 0.35, cy + r * 0.35, cx + r * 0.30, cy + r * 0.75],
                 fill=(67, 160, 71))
    draw.ellipse([cx - r * 0.55, cy - r * 0.85, cx - r * 0.10, cy - r * 0.55],
                 fill=(56, 142, 60))
    # ice caps: small white bands at the poles
    draw.ellipse([cx - r * 0.55, cy - r - 6, cx + r * 0.55, cy - r * 0.42],
                 fill=(240, 248, 255))
    draw.ellipse([cx - r * 0.45, cy + r * 0.45, cx + r * 0.45, cy + r + 6],
                 fill=(240, 248, 255))
    # smoke wisps rising from the top
    for i, (sx, sy, sr) in enumerate([(cx - 26, cy - r - 14, 11),
                                     (cx + 14, cy - r - 26, 14),
                                     (cx + 44, cy - r - 10, 9)]):
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr],
                     fill=(150, 150, 148, 255), outline=None)
    # crack across the disc
    draw.line([(cx - r * 0.55, cy + r * 0.10), (cx - r * 0.15, cy + r * 0.35),
               (cx + r * 0.10, cy + r * 0.15), (cx + r * 0.45, cy + r * 0.40)],
              fill=(90, 30, 20), width=4)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------- masthead ----------
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 154], fill=GOLD)
    d.text((40, 22), "THE WORLD IN ONE PICTURE", font=font(SANS_B, 30), fill=(255, 255, 255))
    d.text((40, 62), "THURSDAY  3  DECEMBER  2026", font=font(SANS_B, 44), fill=GOLD)
    d.text((40, 116), "Climate  •  Markets  •  The day the world digested COP31",
           font=font(SANS, 22), fill=(200, 215, 230))

    # ---------- main headline ----------
    y = 176
    y = text_block(d, 40, y, "COP31 COLLAPSES WITH NO",
                   font(SERIF_B, 52), INK, 944, leading=58)
    y = text_block(d, 40, y, "FOSSIL-FUEL DEAL", font(SERIF_B, 52), RED, 944, leading=58)
    y = text_block(d, 40, y + 6,
                   "Nearly 200 nations leave Antalya without a cover decision — the first COP "
                   "to fail on a political deal since Copenhagen in 2009.",
                   font(SANS, 24), (60, 60, 58), 944, leading=31)

    # ---------- left panel: globe + story ----------
    d.rounded_rectangle([40, 386, 620, 700], radius=14, fill=CARD, outline=LINE, width=2)
    draw_globe(d, 185, 492, 86)
    d.text((296, 418), "ANTALYA, TÜRKİYE", font=font(SANS_B, 25), fill=NAVY)
    text_block(d, 296, 452,
               "Talks ran 44+ hours overtime — the longest COP ever — and ended with "
               "no agreement even to mention coal, oil or gas.",
               font(SANS, 20), INK, 304, leading=26)
    d.text((64, 612), "UN chief António Guterres: “The climate crisis", font=font(SANS_B, 21), fill=RED)
    d.text((64, 640), "will not wait for governments.”", font=font(SANS_B, 21), fill=RED)
    d.text((64, 670), "Next stop: COP32, Addis Ababa, 2027.", font=font(SANS, 19), fill=MUTED)

    # ---------- right panel: markets ----------
    d.rounded_rectangle([644, 386, 984, 700], radius=14, fill=CARD, outline=LINE, width=2)
    d.text((668, 404), "MARKETS: 6TH DAY UP", font=font(SANS_B, 24), fill=NAVY)
    text_block(d, 668, 436,
               "Asian stocks climb again — but Fed hike fears temper the mood",
               font(SANS, 18), MUTED, 296, leading=22)
    # bar chart: six days of gains, last bar a touch lower (fatigue)
    base_y, max_h = 588, 92
    heights = [34, 48, 55, 66, 80, 70]
    bx = 668
    for i, h in enumerate(heights):
        x0 = bx + i * 52
        d.rectangle([x0, base_y - h, x0 + 36, base_y], fill=TEAL if i < 5 else GOLD)
    d.line([(660, base_y), (984 - 24, base_y)], fill=INK, width=2)
    d.text((668, 596), "Day 1", font=font(SANS, 16), fill=MUTED)
    d.text((908, 596), "Day 6", font=font(SANS, 16), fill=MUTED)
    d.text((668, 624), "MSCI Asia +1.0%",
           font=font(SANS_B, 19), fill=INK)
    d.text((668, 650), "Nikkei +1.6%  •  Kospi +2.4%",
           font=font(SANS_B, 19), fill=INK)
    d.text((668, 676), "Fed odds 92.1%  •  Dollar 105.04",
           font=font(SANS, 18), fill=MUTED)

    # ---------- bottom strip: the numbers ----------
    d.text((40, 726), "THE NUMBERS THAT MATTER", font=font(SANS_B, 26), fill=NAVY)
    stats = [
        ("1.43°C", "2025 warming above\npre-industrial levels"),
        ("2.8°C", "warming this century\non current policies"),
        ("$88m", "new pledges to Brazil's\nforest fund — $2.2bn short"),
        ("+76,000", "US private-sector jobs\nadded in November (ADP)"),
    ]
    x = 40
    for big, small in stats:
        d.rounded_rectangle([x, 764, x + 224, 924], radius=12, fill=CARD, outline=LINE, width=2)
        d.text((x + 16, 782), big, font=font(SANS_B, 40), fill=RED if big != "+76,000" else TEAL)
        text_block(d, x + 16, 838, small.replace("\n", " "), font(SANS, 19), INK, 192, leading=24)
        x += 240

    # ---------- footer ----------
    d.line([(40, 952), (984, 952)], fill=LINE, width=2)
    d.text((40, 964), "Sources: Reuters, Carbon Brief, UN — reported 3 December 2026  •  Drawn for make.fun",
           font=font(SANS, 18), fill=MUTED)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
