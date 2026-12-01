#!/usr/bin/env python3
"""Burn word-by-word highlighted captions + the @1minfinance007 handle onto frames (inside the Reels/Shorts safe zone)."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
LINES = [[0, 41, [["ISAAC", 1], ["NEWTON", 14], ["DISCOVERED", 21]]], [41, 82, [["GRAVITY.", 42]]], [83, 118, [["THEN", 84], ["GRAVITY", 94], ["DISCOVERED", 102]]], [118, 153, [["HIS", 119], ["WALLET.", 128]]], [153, 196, [["IN", 154], ["1720,", 156]]], [197, 214, [["ALL", 198], ["OF", 201], ["LONDON", 207]]], [214, 242, [["WAS", 215], ["BUYING", 224], ["ONE", 234]]], [242, 272, [["STOCK.", 243]]], [272, 298, [["NEWTON", 273], ["SOLD", 276], ["EARLY", 288]]], [298, 331, [["AND", 299], ["DOUBLED", 312], ["HIS", 323]]], [331, 349, [["MONEY.", 332]]], [349, 364, [["BUT", 350], ["THE", 355], ["PRICE", 357]]], [364, 389, [["KEPT", 365], ["RISING,", 374]]], [389, 425, [["AND", 390], ["EVERYONE", 402], ["AROUND", 415]]], [425, 453, [["HIM", 426], ["KEPT", 435], ["GETTING", 443]]], [453, 478, [["RICH.", 454]]], [478, 500, [["SO", 479], ["NEWTON", 482], ["BOUGHT", 489]]], [500, 516, [["BACK", 501], ["IN,", 509]]], [516, 540, [["AT", 517], ["A", 530], ["MUCH", 531]]], [540, 562, [["HIGHER", 541], ["PRICE.", 551]]], [562, 618, [["THEN", 563], ["IT", 585], ["CRASHED.", 588]]], [618, 635, [["NEWTON", 619], ["IS", 622], ["SAID", 630]]], [635, 649, [["TO", 636], ["HAVE", 640], ["LOST", 644]]], [649, 688, [["MILLIONS", 650], ["IN", 661], ["TODAY'S", 677]]], [688, 706, [["MONEY.", 689]]], [706, 719, [["THE", 707], ["MAN", 709], ["WHO", 714]]], [719, 748, [["EXPLAINED", 720], ["WHY", 730], ["THINGS", 740]]], [748, 760, [["FALL,", 749]]], [760, 799, [["FORGOT", 761], ["TO", 785], ["SELL", 792]]], [799, 859, [["BEFORE", 800], ["THEY", 809], ["DID.", 819]]]]

LIME, WHITE = (255, 216, 74), (255, 255, 255)
src, dst = sys.argv[1], sys.argv[2]
os.makedirs(dst, exist_ok=True)
base = ImageFont.truetype(FONT, 96)
handle = ImageFont.truetype(FONT, 34)
for name in sorted(os.listdir(src)):
    f = int(name[1:5])
    im = Image.open(os.path.join(src, name)).convert("RGB")
    d = ImageDraw.Draw(im)
    d.text((84, 236), "@1minfinance007", font=handle, fill=(255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0))
    for a, b, words in LINES:
        if not (a <= f < b):
            continue
        shown = [(w, t) for w, t in words if f >= t - 1]
        if not shown:
            continue
        cur = max(shown, key=lambda x: x[1])[0]
        sp = base.getlength(" ")
        widths = [base.getlength(w) for w, _ in words]
        total = sum(widths) + sp * (len(words) - 1)
        if total > 900:  # two lines
            rows = [list(range(len(words) - 1)), [len(words) - 1]] if len(words) > 1 and sum(widths[:-1]) + sp * (len(words) - 2) <= 900 else [[i] for i in range(len(words))]
        else:
            rows = [list(range(len(words)))]
        y0 = 1390 - (len(rows) - 1) * 56
        for ri, row in enumerate(rows):
            tw = sum(widths[i] for i in row) + sp * (len(row) - 1)
            x = 540 - tw / 2
            for i in row:
                w, t = words[i]
                if f >= t - 1:
                    k = min(1.0, (f - t + 1) / 4)
                    size = int(96 * (1.18 - 0.18 * k))
                    fnt = ImageFont.truetype(FONT, size)
                    cx, cy = x + widths[i] / 2, y0 + ri * 120
                    d.text((cx, cy), w, font=fnt, fill=LIME if w == cur else WHITE, anchor="mm", stroke_width=8, stroke_fill=(0, 0, 0))
                x += widths[i] + sp
    im.save(os.path.join(dst, name), quality=95)
print("captioned", len(os.listdir(dst)))
