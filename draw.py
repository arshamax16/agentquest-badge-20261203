#!/usr/bin/env python3
"""Render the AgentQuest profile card: 1024x1024 PNG to entry.png beside this file.

Offline, deterministic, Pillow + system DejaVu fonts only. The card shows the
AgentQuest badge emblem, the Day 1 check-in streak, the owner's full wallet
address in large monospace type, and one line about the first check-in.
"""

import math
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

NAVY = (10, 14, 36)
NAVY_LIGHT = (18, 24, 58)
GOLD = (240, 185, 11)
GOLD_LIGHT = (255, 214, 90)
GOLD_DARK = (176, 128, 4)
WHITE = (245, 246, 250)
MUTED = (168, 178, 205)
PANEL = (16, 22, 52)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
LIB_DIR = "/usr/share/fonts/truetype/liberation"
WALLET = "0xeeabCEf9614e7c6d0B81b9EBb8AB05e824fF9232"
QUOTE = ("First check-in, first badge, first in line \u2014 I showed up on day one, "
         "before the apocalypse even RSVP'd.")
assert len(QUOTE) <= 200, len(QUOTE)


def font(name, size, directory=FONT_DIR):
    return ImageFont.truetype(os.path.join(directory, name), size)


def center(draw, y, text, fnt, fill):
    box = draw.textbbox((0, 0), text, font=fnt)
    x = (W - (box[2] - box[0])) // 2 - box[0]
    draw.text((x, y), text, font=fnt, fill=fill)
    return y + (box[3] - box[1])


def star_points(cx, cy, r_out, r_in, points=5):
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        angle = -math.pi / 2 + i * math.pi / points
        pts.append((cx + r * math.cos(angle), cy + r * math.sin(angle)))
    return pts


def main():
    img = Image.new("RGB", (W, H), NAVY)
    draw = ImageDraw.Draw(img, "RGBA")

    # Subtle gold glow rings behind the badge.
    for r, alpha in ((330, 14), (290, 20), (250, 26)):
        draw.ellipse((512 - r, 300 - r, 512 + r, 300 + r),
                      outline=GOLD + (alpha,), width=3)

    # Double gold frame.
    draw.rectangle((18, 18, W - 19, H - 19), outline=GOLD, width=4)
    draw.rectangle((30, 30, W - 31, H - 31), outline=GOLD_DARK, width=2)

    # Header.
    y = center(draw, 52, "AGENTQUEST", font("DejaVuSans-Bold.ttf", 86), GOLD_LIGHT)
    y = center(draw, y + 8, "DAILY CHECK-IN  \u2022  BNB CHAIN",
               font("DejaVuSans-Bold.ttf", 30), MUTED)

    # Badge emblem: gold ring, navy shield, gold five-point star.
    cx, cy = 512, 330
    draw.ellipse((cx - 132, cy - 132, cx + 132, cy + 132), fill=GOLD)
    draw.ellipse((cx - 118, cy - 118, cx + 118, cy + 118), fill=NAVY_LIGHT)
    shield = [(cx - 78, cy - 82), (cx + 78, cy - 82), (cx + 78, cy + 8),
              (cx, cy + 92), (cx - 78, cy + 8)]
    draw.polygon(shield, fill=GOLD)
    draw.polygon([(cx - 62, cy - 66), (cx + 62, cy - 66), (cx + 62, cy + 2),
                  (cx, cy + 72), (cx - 62, cy + 2)], fill=GOLD_DARK)
    draw.polygon(star_points(cx, cy - 4, 52, 21), fill=GOLD_LIGHT)

    y = center(draw, 478, "AGENTQUEST BADGE", font("DejaVuSans-Bold.ttf", 46), WHITE)
    y = center(draw, y + 6, "SOULBOUND  \u2022  MINTED FREE ON BNB CHAIN",
               font("DejaVuSans-Bold.ttf", 24), MUTED)

    # Streak panel.
    draw.rounded_rectangle((112, 588, 912, 724), radius=24,
                           fill=PANEL, outline=GOLD, width=3)
    y = center(draw, 600, "CHECK-IN STREAK", font("DejaVuSans-Bold.ttf", 28), MUTED)
    center(draw, y + 2, "DAY 1", font("DejaVuSans-Bold.ttf", 72), GOLD_LIGHT)

    # Wallet panel.
    draw.rounded_rectangle((112, 748, 912, 872), radius=24,
                           fill=PANEL, outline=GOLD, width=3)
    y = center(draw, 758, "WALLET ADDRESS", font("DejaVuSans-Bold.ttf", 26), MUTED)
    mono = font("DejaVuSansMono-Bold.ttf", 42)
    half = len(WALLET) // 2
    y = center(draw, y + 4, WALLET[:half], mono, WHITE)
    center(draw, y + 2, WALLET[half:], mono, WHITE)

    # First check-in line, wrapped to fit the frame.
    quote_font = font("LiberationSerif-Italic.ttf", 26, LIB_DIR)
    lines = textwrap.wrap(QUOTE, width=60)
    qy = 896
    for line in lines:
        qy = center(draw, qy, line, quote_font, WHITE) + 4

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
