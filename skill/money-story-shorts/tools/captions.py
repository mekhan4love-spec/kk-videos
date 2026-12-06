#!/usr/bin/env python3
"""Burn word-by-word captions + the page handle onto rendered frames, inside the Reels/Shorts safe zone.

usage: python3 captions.py frames_raw frames work/captions.json [--handle @1minfinance007]

Style (locked for @1minfinance007): Poppins Bold 96 px, white words, the word being spoken in yellow #FFD84A
with a small pop (118 % -> 100 % over 4 frames), 8 px black stroke, centred at y=1390 (two rows when wider
than 900 px). The handle sits top-left at (84, 236), clear of the IG top bar.
Safe zone for 1080x1920: keep text inside x 84..996, y 220..1480 (the bottom ~440 px hold the IG caption/buttons).
"""
import argparse, json, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = [os.path.join(HERE, "..", "fonts", "Poppins-Bold.ttf"), "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"]
FONT = next(p for p in FONTS if os.path.exists(p))
YEL, WHITE = (255, 216, 74), (255, 255, 255)

ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("dst"); ap.add_argument("captions")
ap.add_argument("--handle", default="@1minfinance007")
ap.add_argument("--y", type=int, default=1390)
a = ap.parse_args()
LINES = json.load(open(a.captions))
os.makedirs(a.dst, exist_ok=True)
base = ImageFont.truetype(FONT, 96)
handle = ImageFont.truetype(FONT, 34)
sizes = {}
def font(s):
    if s not in sizes:
        sizes[s] = ImageFont.truetype(FONT, s)
    return sizes[s]

n = 0
for name in sorted(os.listdir(a.src)):
    if not name.endswith(".jpg"):
        continue
    f = int(name[1:5])
    im = Image.open(os.path.join(a.src, name)).convert("RGB")
    d = ImageDraw.Draw(im)
    if a.handle:
        d.text((84, 236), a.handle, font=handle, fill=WHITE, stroke_width=4, stroke_fill=(0, 0, 0))
    for fa, fb, words in LINES:
        if not (fa <= f < fb):
            continue
        shown = [(w, t) for w, t in words if f >= t - 1]
        if not shown:
            continue
        cur = max(shown, key=lambda x: x[1])[0]
        sp = base.getlength(" ") + 26  # room for the 8 px stroke + the pop-in scale
        widths = [base.getlength(w) for w, _ in words]
        total = sum(widths) + sp * (len(words) - 1)
        if total > 900:
            if len(words) > 1 and sum(widths[:-1]) + sp * (len(words) - 2) <= 900:
                rows = [list(range(len(words) - 1)), [len(words) - 1]]
            else:
                rows = [[i] for i in range(len(words))]
        else:
            rows = [list(range(len(words)))]
        y0 = a.y - (len(rows) - 1) * 56
        for ri, row in enumerate(rows):
            tw = sum(widths[i] for i in row) + sp * (len(row) - 1)
            x = 540 - tw / 2
            for i in row:
                w, t = words[i]
                if f >= t - 1:
                    k = min(1.0, (f - t + 1) / 4)
                    scale = 1.18 - 0.18 * k
                    if widths[i] * scale > 960:  # very long single word: shrink to fit
                        scale = 960 / widths[i]
                    cx, cy = x + widths[i] / 2, y0 + ri * 120
                    d.text((cx, cy), w, font=font(int(96 * scale)), fill=YEL if w == cur else WHITE, anchor="mm",
                           stroke_width=8, stroke_fill=(0, 0, 0))
                x += widths[i] + sp
    im.save(os.path.join(a.dst, name), quality=95)
    n += 1
print("captioned", n)
