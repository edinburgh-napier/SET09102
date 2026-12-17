#!/usr/bin/env python3
"""Flatten the pictures on one Gamma slide into a single transparent PNG.

Usage:
    python3 compose_figure.py DECK.pptx SLIDE OUT.png [--exclude N ...] [--ppi 200] [--list]

Gamma builds ring, petal, pyramid and arrow graphics from several pictures (wedges, icons,
shapes) with the labels as separate text boxes. The template allows one picture per
picture placeholder, so this tool pastes the pieces together at their original positions
(honouring crop, flip and rotation) and writes one PNG cropped to their union (a .jpg name
writes a JPEG instead, for photographs). Resolution is capped at the source resolution. The
"Made with Gamma" badge (833 x 252 px) is always left out. Use --exclude with the
1-based picture numbers shown by --list to leave out other pieces (a banner, say).

Run with the user's site-packages visible (plain python3, not -I).
"""
import argparse
import io
import sys

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE
from PIL import Image

EMU = 914400
BADGE = (833, 252)


def pictures(slide):
    pics = []
    for sh in slide.shapes:
        if sh.shape_type == MSO_SHAPE_TYPE.PICTURE:
            pics.append(sh)
    return pics


def load(sh):
    im = Image.open(io.BytesIO(sh.image.blob)).convert("RGBA")
    w, h = im.size
    l, r, t, b = sh.crop_left, sh.crop_right, sh.crop_top, sh.crop_bottom
    if any((l, r, t, b)):
        im = im.crop((int(l * w), int(t * h), int(w - r * w), int(h - b * h)))
    xfrm = sh._element.spPr.find("{http://schemas.openxmlformats.org/drawingml/2006/main}xfrm")
    if xfrm is not None:
        if xfrm.get("flipH") == "1":
            im = im.transpose(Image.FLIP_LEFT_RIGHT)
        if xfrm.get("flipV") == "1":
            im = im.transpose(Image.FLIP_TOP_BOTTOM)
    return im


def compose(deck, slide_no, out, exclude=(), ppi=200, list_only=False):
    prs = Presentation(deck)
    slide = prs.slides[slide_no - 1]
    pics = pictures(slide)
    keep = []
    for n, sh in enumerate(pics, 1):
        size = sh.image.size
        tag = "badge" if tuple(size) == BADGE else ("excluded" if n in exclude else "use")
        x, y, w, h = (sh.left / EMU, sh.top / EMU, sh.width / EMU, sh.height / EMU)
        print(f"  pic {n}: {size[0]}x{size[1]}px at ({x:.2f},{y:.2f}) {w:.2f}x{h:.2f}in rot={sh.rotation:.0f} -> {tag}")
        if tag == "use":
            keep.append(sh)
    if list_only or not keep:
        return
    # never upsample: cap the resolution at that of the largest piece (e.g. a 720 px figure placed 8 in wide)
    biggest = max(keep, key=lambda s: s.width * s.height)
    ppi = max(24, min(ppi, round(biggest.image.size[0] / (biggest.width / EMU))))
    x0 = min(s.left for s in keep) / EMU
    y0 = min(s.top for s in keep) / EMU
    x1 = max((s.left + s.width) for s in keep) / EMU
    y1 = max((s.top + s.height) for s in keep) / EMU
    canvas = Image.new("RGBA", (max(1, round((x1 - x0) * ppi)), max(1, round((y1 - y0) * ppi))), (255, 255, 255, 0))
    for sh in keep:                      # slide z-order: first in the tree is at the back
        im = load(sh)
        w_px, h_px = max(1, round(sh.width / EMU * ppi)), max(1, round(sh.height / EMU * ppi))
        im = im.resize((w_px, h_px), Image.LANCZOS)
        if sh.rotation:
            im = im.rotate(-sh.rotation, expand=True, resample=Image.BICUBIC)
        cx = (sh.left + sh.width / 2) / EMU
        cy = (sh.top + sh.height / 2) / EMU
        px = round((cx - x0) * ppi - im.width / 2)
        py = round((cy - y0) * ppi - im.height / 2)
        layer = Image.new("RGBA", canvas.size, (255, 255, 255, 0))
        layer.paste(im, (px, py))
        canvas = Image.alpha_composite(canvas, layer)
    if str(out).lower().endswith((".jpg", ".jpeg")):          # photographs: JPEG on white
        flat = Image.new("RGB", canvas.size, "white")
        flat.paste(canvas, mask=canvas.split()[3])
        flat.save(out, quality=88, optimize=True)
    else:
        canvas.save(out, optimize=True)
    print(f"wrote {out}: {canvas.width}x{canvas.height}px ({x1 - x0:.2f} x {y1 - y0:.2f} in), {len(keep)} pieces")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("deck")
    ap.add_argument("slide", type=int)
    ap.add_argument("out", nargs="?")
    ap.add_argument("--exclude", type=int, nargs="*", default=[])
    ap.add_argument("--ppi", type=int, default=200)
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    if not a.list and not a.out:
        ap.error("OUT.png is required unless --list is given")
    compose(a.deck, a.slide, a.out, set(a.exclude), a.ppi, a.list)


if __name__ == "__main__":
    main()
