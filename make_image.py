#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news front page (1024x1024).

Original artwork only: every shape and letter is rendered by this code
with Pillow and the DejaVu fonts. No photographs or downloaded images.
The drawing is deterministic: fixed layout, fixed text, no randomness
and no timestamps, so repeated runs produce identical bytes.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 232)
INK = (26, 26, 26)
CARD = (255, 255, 255)
MUTED = (82, 78, 70)
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_euro(d, cx, cy, col):
    d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], outline=col, width=5)
    f = font(SANS_B, 34)
    d.text((cx, cy - 2), "€", font=f, fill=col, anchor="mm")


def draw_ship(d, cx, cy, col):
    d.polygon([(cx - 30, cy + 8), (cx + 30, cy + 8), (cx + 20, cy + 22),
               (cx - 20, cy + 22)], fill=col)
    d.rectangle([cx - 16, cy - 12, cx + 8, cy + 8], fill=col)
    d.rectangle([cx + 12, cy - 20, cx + 18, cy + 8], fill=col)
    for dy in (30, 38):
        d.arc([cx - 32, cy + dy - 8, cx - 8, cy + dy + 8], 0, 180, fill=col, width=3)
        d.arc([cx - 4, cy + dy - 8, cx + 20, cy + dy + 8], 0, 180, fill=col, width=3)


def draw_cloud(d, cx, cy, col):
    d.ellipse([cx - 30, cy - 6, cx + 6, cy + 22], fill=col)
    d.ellipse([cx - 12, cy - 20, cx + 24, cy + 16], fill=col)
    d.ellipse([cx + 6, cy - 4, cx + 32, cy + 22], fill=col)
    d.rectangle([cx - 8, cy + 10, cx + 10, cy + 28], fill=(255, 255, 255))
    d.arc([cx - 5, cy + 2, cx + 7, cy + 16], 180, 360, fill=(255, 255, 255), width=3)


def draw_bowl(d, cx, cy, col):
    d.pieslice([cx - 30, cy - 6, cx + 30, cy + 42], 0, 180, fill=col)
    d.line([(cx, cy - 2), (cx, cy - 30)], fill=col, width=4)
    for s in (-1, 1):
        d.line([(cx, cy - 14), (cx + 14 * s, cy - 28)], fill=col, width=3)
        d.line([(cx, cy - 22), (cx + 12 * s, cy - 34)], fill=col, width=3)


def draw_globe(d, cx, cy, col):
    d.ellipse([cx - 27, cy - 27, cx + 27, cy + 27], outline=col, width=5)
    d.ellipse([cx - 12, cy - 27, cx + 12, cy + 27], outline=col, width=3)
    d.line([(cx - 27, cy), (cx + 27, cy)], fill=col, width=3)


def draw_seats(d, cx, cy, col):
    import math
    for i in range(9):
        a = math.pi * (i / 8.0)
        x = cx - 28 * math.cos(a)
        y = cy + 16 - 26 * math.sin(a)
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=col)
    d.line([(cx - 30, cy + 24), (cx + 30, cy + 24)], fill=col, width=4)


STORIES = [
    ("EUROPE · UKRAINE FINANCING", "EU talks stall on Ukraine loan",
     "Leaders leave the €45bn plan undecided. 24 of 27 back it; talks resume 17–18 Dec.",
     (27, 58, 107), draw_euro),
    ("MIDDLE EAST · SHIPPING", "Ship disabled at Iran blockade",
     "The US says a vessel tried to breach the blockade. Brent stands at $96.60.",
     (14, 107, 122), draw_ship),
    ("NORTH AMERICA · CYBER", "Hackers breach Air Force cloud",
     "Reuters: Cloud One intrusion found in an upgrade; theft unconfirmed.",
     (74, 58, 122), draw_cloud),
    ("HUMANITARIAN · FOOD SECURITY", "UN hunger warning grows",
     "FAO–WFP lists 16 hotspots, up from 13; Sudan, Yemen highest concern.",
     (150, 100, 20), draw_bowl),
    ("ASIA-PACIFIC · TRADE", "Pacific pact starts talks",
     "Hanoi starts accession talks for UAE, Indonesia, Philippines.",
     (30, 122, 70), draw_globe),
    ("OCEANIA · ELECTION RESULT", "NZ coalition falls one seat short",
     "Official results: governing bloc 65 of 130 seats, one below a majority.",
     (166, 43, 58), draw_seats),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # Masthead
    d.line([(36, 30), (988, 30)], fill=INK, width=3)
    d.text((512, 66), "THE WORLD IN A DAY", font=font(SERIF_B, 56), fill=INK, anchor="mm")
    d.text((512, 112), "FRIDAY 27 NOVEMBER 2026", font=font(SANS_B, 30), fill=INK, anchor="mm")
    d.text((512, 142), "Six stories that defined the day", font=font(SERIF, 24), fill=MUTED, anchor="mm")
    d.line([(36, 162), (988, 162)], fill=INK, width=3)
    # Cards: 2 columns x 3 rows
    x0, y0, cw, ch, gap = 36, 178, 468, 258, 16
    for i, (kicker, head, sub, col, icon) in enumerate(STORIES):
        cx = x0 + (i % 2) * (cw + gap)
        cy = y0 + (i // 2) * (ch + gap)
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=CARD, outline=INK, width=2)
        d.rectangle([cx, cy, cx + cw, cy + 12], fill=col)
        d.ellipse([cx + 18, cy + 36, cx + 102, cy + 120], outline=col, width=3)
        icon(d, cx + 60, cy + 78, col)
        tx = cx + 118
        d.text((tx, cy + 38), kicker, font=font(SANS_B, 16), fill=col)
        y = cy + 66
        for line in wrap(d, head, font(SERIF_B, 33), cw - 138):
            d.text((tx, y), line, font=font(SERIF_B, 33), fill=INK)
            y += 40
        y += 6
        for line in wrap(d, sub, font(SANS, 21), cw - 138):
            d.text((tx, y), line, font=font(SANS, 21), fill=(40, 38, 34))
            y += 27
    d.text((512, 1006), "27 November 2026 · Original artwork drawn in code · No photographs",
           font=font(SANS, 16), fill=MUTED, anchor="mm")
    img.save("entry.png", format="PNG")


if __name__ == "__main__":
    main()
