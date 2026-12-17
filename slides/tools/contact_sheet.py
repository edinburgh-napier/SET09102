#!/usr/bin/env python3
"""Tile rendered slide PNGs into labelled contact sheets.

Usage: contact_sheet.py DIR PREFIX PER_SHEET COLS
Reads DIR/PREFIX-NN.png and writes DIR/PREFIX-sheetN.png.
"""
import sys, glob
from PIL import Image, ImageDraw
d, prefix, per, cols = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
files = sorted(glob.glob(f"{d}/{prefix}-[0-9][0-9].png"))
w, h = Image.open(files[0]).size
for s in range(0, len(files), per):
    chunk = files[s:s+per]; rows = -(-len(chunk)//cols)
    sheet = Image.new("RGB", (cols*w + (cols+1)*8, rows*(h+22)+8), "white")
    dr = ImageDraw.Draw(sheet)
    for i, f in enumerate(chunk):
        x = 8 + (i % cols)*(w+8); y = 8 + (i//cols)*(h+22)
        sheet.paste(Image.open(f).convert("RGB"), (x, y+14)); dr.text((x, y), f"slide {s+i+1}", fill="black")
    out = f"{d}/{prefix}-sheet{s//per+1}.png"; sheet.save(out); print(out, sheet.size)
