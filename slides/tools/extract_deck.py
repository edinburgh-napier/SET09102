#!/usr/bin/env python3
"""Dump a Gamma-exported deck (and optionally its speaker-notes .docx) as readable text.

Usage:
    python3 extract_deck.py DECK.pptx [--notes NOTES.docx] [--media-dir DIR]

Gamma decks have no placeholders: every title and body is a free text box and every
slide has its own layout. This tool recovers reading order from shape positions and
reports, per slide:

  T  text box   (font size, B = bold, M = monospace) followed by its paragraphs
  P  picture    (size in pixels, position/size in inches, alt text, and a verdict)

Picture verdicts are a heuristic to speed up manual triage, not a decision:
  badge   the repeated 833x252 px branding picture
  panel   a tall side panel (>= 5 in high)
  banner  a full-width strip (>= 15 in wide)
  icon    a small square picture (<= 1 in)
  step    a ~5 in square infographic frame
  review  anything else (could be a real figure, so look at it)

With --media-dir, each picture is also written to DIR as sNN_pMM.<ext> so a contact
sheet can be made. Run with the user's site-packages visible (plain python3, not -I).
"""
import argparse
import re
import sys
from pathlib import Path

EMU = 914400
MONO = {"Courier New", "Consolas", "Menlo", "Monaco"}


def para_info(shape):
    """[(text, size_pt, bold, mono)] per paragraph, using the first run of each paragraph."""
    out = []
    if not shape.has_text_frame:
        return out
    for p in shape.text_frame.paragraphs:
        text = "".join(r.text for r in p.runs)
        if not p.runs:
            out.append(("", None, False, False))
            continue
        r = p.runs[0]
        size = r.font.size.pt if r.font.size else None
        mono = any((rr.font.name or "") in MONO for rr in p.runs)
        bold = bool(r.font.bold)
        out.append((text, size, bold, mono))
    return out


def verdict(w_in, h_in, px, descr):
    if px == (833, 252):
        return "badge"
    if h_in >= 5 and w_in <= 8:
        return "panel"
    if w_in >= 15:
        return "banner"
    if max(w_in, h_in) <= 1.0:
        return "icon"
    if 4.5 <= w_in <= 5.5 and 4.5 <= h_in <= 5.5:
        return "step"
    return "review"


def slide_shapes(slide):
    """Top-level shapes in reading order (top to bottom in 0.3 in bands, then left to right)."""
    shapes = list(slide.shapes)
    return sorted(shapes, key=lambda s: (round((s.top or 0) / EMU / 0.3), s.left or 0))


def dump_deck(path, media_dir=None):
    from pptx import Presentation
    from pptx.enum.shapes import MSO_SHAPE_TYPE

    prs = Presentation(str(path))
    print(f"# {Path(path).name}: {len(prs.slides)} slides, "
          f"{prs.slide_width / EMU:.2f} x {prs.slide_height / EMU:.2f} in\n")
    for n, slide in enumerate(prs.slides, 1):
        print(f"## Slide {n}")
        pic_no = 0
        for sh in slide_shapes(slide):
            x, y = (sh.left or 0) / EMU, (sh.top or 0) / EMU
            w, h = (sh.width or 0) / EMU, (sh.height or 0) / EMU
            if sh.shape_type == MSO_SHAPE_TYPE.PICTURE:
                pic_no += 1
                img = sh.image
                px = (img.size[0], img.size[1])
                descr = sh._element.xpath(".//p:cNvPr/@descr")
                descr = descr[0] if descr else ""
                v = verdict(w, h, px, descr)
                tag = f"s{n:02d}_p{pic_no:02d}.{img.ext}"
                if media_dir:
                    Path(media_dir).mkdir(parents=True, exist_ok=True)
                    (Path(media_dir) / tag).write_bytes(img.blob)
                print(f"  P  {tag} {px[0]}x{px[1]}px at ({x:.1f},{y:.1f}) {w:.1f}x{h:.1f}in "
                      f"{len(img.blob) // 1024}KB alt={descr[:40]!r} -> {v}")
                continue
            paras = para_info(sh)
            if not any(t.strip() for t, *_ in paras):
                continue
            first = next(p for p in paras if p[0].strip())
            size = f"{first[1]:.0f}pt" if first[1] else "?pt"
            flags = ("B" if first[2] else "") + ("M" if any(p[3] for p in paras) else "")
            print(f"  T  ({x:.1f},{y:.1f}) {w:.1f}x{h:.1f}in {size} {flags}")
            for t, sz, b, m in paras:
                print(f"       {'|' if m else ' '} {t}")
        print()


def dump_notes(path):
    from docx import Document

    doc = Document(str(path))
    print(f"# Notes: {Path(path).name}\n")
    for p in doc.paragraphs:
        text = p.text.strip()
        if not text:
            continue
        style = p.style.name if p.style is not None else ""
        mark = "##" if re.match(r"^Slide\s+\d+", text) else ("**" if style.startswith("Heading") else "  ")
        print(f"{mark} [{style}] {text}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("deck", nargs="?")
    ap.add_argument("--notes")
    ap.add_argument("--media-dir")
    a = ap.parse_args()
    if a.deck:
        dump_deck(a.deck, a.media_dir)
    if a.notes:
        dump_notes(a.notes)
    if not a.deck and not a.notes:
        ap.print_help()
        sys.exit(2)


if __name__ == "__main__":
    main()
