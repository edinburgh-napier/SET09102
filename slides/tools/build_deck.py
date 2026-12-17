#!/usr/bin/env python3
"""Build a PowerPoint deck on the Module slide template from a Markdown slide plan.

Usage:
    python3 build_deck.py PLAN.md OUT.pptx

Run with the user's site-packages visible (plain python3, not -I): it needs python-pptx.
The Module template repository supplies the layouts, so its path is set in TEMPLATE_DIR.

Plan format
-----------
    # Unit 1: Code Quality                (ignored title line)
    title: Code Quality                   (file title, File > Properties)

    ## Slide 5: SRP: Problem Example      (slide title = text after the colon)
    layout: Code + Text                   (a layout name from the template)

    ### 10 code                           (placeholder index, then its kind)
    ```java
    public class Invoice { }
    ```

    ### 1 text
    - bullet one
    - bullet two

    ### 30 callout
    First line is the heading (bold, level 1)
    The remaining lines are the body (level 2)

Kinds: text, plain, pill, label, caption, circle, card, dark, callout, info, tip,
success, error, column, code, code_s, tbl, pic.

- text: "- " lines become bullets ("  - " for a sub-bullet); other lines are plain paragraphs.
- card-like kinds (card, dark, callout, info, tip, success, error, column): the first line
  is the heading and the rest is body text; a body line starting "- " gets a bullet.
- code / code_s: content of the fenced block. The font size (16, 14 or 12 pt) is chosen
  to fit the placeholder.
- tbl: a Markdown pipe table; a "widths: 3, 8" line before it sets column widths (inches).
- pic: "file: path/to/image.png", "alt: description" and optional "credit: source" lines.
- Inline **bold** and `code` are honoured in every text kind except code.
- Placeholders that are not mentioned are removed from the slide.
"""
import re
import sys
import tempfile
from pathlib import Path

TEMPLATE_DIR = Path("/Users/briandavison/WebstormProjects/Module/reference/slides")
sys.path.insert(0, str(TEMPLATE_DIR))

from lxml import etree                      # noqa: E402
from pptx import Presentation               # noqa: E402
from pptx.util import Emu, Inches, Pt       # noqa: E402

import build_template as bt                 # noqa: E402

A = "http://schemas.openxmlformats.org/drawingml/2006/main"
CARD_KINDS = {"card", "dark", "callout", "info", "tip", "success", "error", "column"}
INLINE = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`)")


# --------------------------------------------------------------------------- #
# Plan parsing
# --------------------------------------------------------------------------- #

class Slide:
    def __init__(self, number, title):
        self.number, self.title, self.layout = number, title, None
        self.sections = []          # (idx, kind, [lines])


def parse_plan(text):
    meta, slides = {}, []
    cur, sect, fence = None, None, False
    for raw in text.splitlines():
        line = raw.rstrip("\n")
        if line.startswith("```"):
            fence = not fence
            if sect is not None:
                sect[2].append(line)
            continue
        if not fence:
            m = re.match(r"^## Slide (\d+):\s*(.+?)\s*$", line)
            if m:
                cur = Slide(int(m.group(1)), m.group(2))
                slides.append(cur)
                sect = None
                continue
            m = re.match(r"^### (\d+)\s+(\w+)\s*$", line)
            if m and cur is not None:
                sect = (int(m.group(1)), m.group(2), [])
                cur.sections.append(sect)
                continue
            if line.startswith("<!--"):
                continue
            if cur is None:
                m = re.match(r"^(\w+):\s*(.*)$", line)
                if m:
                    meta[m.group(1)] = m.group(2)
                continue
            if sect is None:
                m = re.match(r"^layout:\s*(.+?)\s*$", line)
                if m:
                    cur.layout = m.group(1)
                continue
        if sect is not None:
            sect[2].append(line)
    return meta, slides


# --------------------------------------------------------------------------- #
# Writing text
# --------------------------------------------------------------------------- #

def set_bullet(par, on, level=0):
    ppr = par._p.get_or_add_pPr()
    for ch in list(ppr):
        if etree.QName(ch).localname in ("buChar", "buAutoNum", "buFont", "buNone"):
            ppr.remove(ch)
    if on:
        left = 228600 * (level + 1)
        ppr.set("marL", str(left))
        ppr.set("indent", "-228600")
        etree.SubElement(ppr, "{%s}buFont" % A).set("typeface", "Arial")
        etree.SubElement(ppr, "{%s}buChar" % A).set("char", "•")
    else:
        ppr.set("marL", "0")
        ppr.set("indent", "0")
        etree.SubElement(ppr, "{%s}buNone" % A)


def add_inline(par, text, size=None):
    for part in INLINE.split(text):
        if not part:
            continue
        run = par.add_run()
        if part.startswith("**") and part.endswith("**"):
            run.text = part[2:-2]
            run.font.bold = True
        elif part.startswith("`") and part.endswith("`"):
            run.text = part[1:-1]
            run.font.name = "Courier New"
            run.font.bold = True
        else:
            run.text = part
        if size:
            run.font.size = Pt(size)


def content_lines(lines):
    """Strip blank edge lines and comment lines."""
    out = [l for l in lines if not l.startswith("<!--")]
    while out and not out[0].strip():
        out.pop(0)
    while out and not out[-1].strip():
        out.pop()
    return out


def fill_plain(ph, lines):
    tf = ph.text_frame
    first = True
    for line in content_lines(lines):
        if not line.strip():
            continue
        par = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        add_inline(par, line.strip())
        set_bullet(par, False)


def fill_text(ph, lines):
    tf = ph.text_frame
    first = True
    for line in content_lines(lines):
        if not line.strip():
            continue
        par = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        m = re.match(r"^(\s*)- (.*)$", line)
        if m:
            level = 1 if len(m.group(1)) >= 2 else 0
            par.level = level
            add_inline(par, m.group(2))
            set_bullet(par, True, level)
        else:
            add_inline(par, line.strip())
            set_bullet(par, False)


def fill_card(ph, lines):
    tf = ph.text_frame
    lines = [l for l in content_lines(lines) if l.strip()]
    if not lines:
        return
    par = tf.paragraphs[0]
    par.level = 0
    add_inline(par, lines[0].strip())
    for line in lines[1:]:
        bp = tf.add_paragraph()
        bp.level = 1
        m = re.match(r"^\s*- (.*)$", line)
        if m:
            add_inline(bp, m.group(1))
            set_bullet(bp, True)
        else:
            add_inline(bp, line.strip())


def code_need(lines, size, w_in):
    per = max(1, int((w_in - 0.44) / (size * 0.6 / 72)))
    wraps = [max(1, -(-len(l) // per)) for l in lines]
    n = sum(wraps)
    return n, n * size * 1.15 / 72 + 0.44, sum(w - 1 for w in wraps)


def code_lines(lines):
    body = content_lines(lines)
    if body and body[0].startswith("```"):
        body = body[1:]
    if body and body[-1].startswith("```"):
        body = body[:-1]
    return [l.expandtabs(4) for l in body]


def choose_size(code, w_in, h_in):
    """Largest of 16/14/12 pt that fits the height with no wrapped lines; otherwise the
    size with the fewest wraps that still fits. Returns (size, wrapped_lines, fits)."""
    options = []
    for sz in (16, 14, 12):
        n, need, extra = code_need(code, sz, w_in)
        if need <= h_in + 0.02:
            options.append((sz, extra))
    if not options:
        return 12, code_need(code, 12, w_in)[2], False
    exact = [o for o in options if o[1] == 0]
    sz, extra = (exact or sorted(options, key=lambda o: (o[1], -o[0])))[0]
    return sz, extra, True


def fill_code(ph, lines, size):
    code = code_lines(lines)
    tf = ph.text_frame
    first = True
    for line in code:
        par = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        if line:
            run = par.add_run()
            run.text = line
            if size != 16:
                run.font.size = Pt(size)
        elif size != 16:
            par.font.size = Pt(size)


def fill_table(ph, lines):
    widths = None
    rows = []
    for l in content_lines(lines):
        m = re.match(r"^widths:\s*(.+)$", l)
        if m:
            widths = [float(x) for x in m.group(1).split(",")]
        elif l.strip().startswith("|"):
            cells = [c.strip() for c in l.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                continue
            rows.append(cells)
    if not rows:
        return
    ncol = len(rows[0])
    total = ph.width / bt.EMU
    widths = widths or [total / ncol] * ncol
    gf = ph.insert_table(len(rows), ncol)
    tbl = gf.table
    sid = gf._element.graphic.graphicData.tbl.tblPr.find("{%s}tableStyleId" % A)
    if sid is not None:
        sid.text = bt.TABLE_STYLE_ID
    for i, w in enumerate(widths):
        tbl.columns[i].width = Inches(w)
    for r, row in enumerate(rows):
        tbl.rows[r].height = Inches(0.45)
        for c, val in enumerate(row):
            par = tbl.cell(r, c).text_frame.paragraphs[0]
            add_inline(par, val, size=14)


def fill_pic(slide, ph, lines, base):
    """Place a picture in a picture placeholder, scaled to fit inside it (no cropping) and centred."""
    from PIL import Image
    props = {}
    for l in content_lines(lines):
        m = re.match(r"^(file|alt|credit):\s*(.+)$", l)
        if m:
            props[m.group(1)] = m.group(2).strip()
    path = str((base / props["file"]).resolve())
    iw, ih = Image.open(path).size
    box = (ph.left, ph.top, ph.width, ph.height)
    scale = min(box[2] / iw, box[3] / ih)
    w, h = int(iw * scale), int(ih * scale)
    ph.left, ph.top = Emu(box[0] + (box[2] - w) // 2), Emu(box[1] + (box[3] - h) // 2)
    ph.width, ph.height = Emu(w), Emu(h)
    pic = ph.insert_picture(path)
    pic._element.xpath(".//p:cNvPr")[0].set("descr", props.get("alt", ""))
    return props.get("credit")


# --------------------------------------------------------------------------- #
# Building
# --------------------------------------------------------------------------- #

def build(plan_path, out_path):
    plan_path = Path(plan_path)
    meta, slides = parse_plan(plan_path.read_text(encoding="utf-8"))
    tmp = Path(tempfile.mkdtemp()) / "blank.pptx"
    bt.write_package(tmp, template=False)
    prs = Presentation(str(tmp))
    layouts = {l.name: l for l in prs.slide_layouts}
    problems = []
    info = []

    for sd in slides:
        if sd.layout not in layouts:
            raise SystemExit(f"slide {sd.number}: unknown layout {sd.layout!r}")
        slide = prs.slides.add_slide(layouts[sd.layout])
        phs = {p.placeholder_format.idx: p for p in slide.placeholders}
        phs[0].text_frame.text = sd.title
        used = {0}
        # code blocks on one slide share a size (the smallest any of them needs)
        sizes = {}
        for idx, kind, lines in sd.sections:
            if kind in ("code", "code_s") and idx in phs:
                ph = phs[idx]
                sizes[idx] = choose_size(code_lines(lines), ph.width / bt.EMU, ph.height / bt.EMU)
        shared = min((v[0] for v in sizes.values()), default=16)
        for idx, (sz, extra, fits) in sizes.items():
            ph = phs[idx]
            n, need, wraps = code_need(code_lines(next(l for i, k, l in sd.sections if i == idx)),
                                       shared, ph.width / bt.EMU)
            if need > ph.height / bt.EMU + 0.02:
                problems.append(f"slide {sd.number} placeholder {idx}: code needs {need:.1f} in at "
                                f"{shared} pt, placeholder is {ph.height / bt.EMU:.1f} in")
            if wraps:
                problems.append(f"slide {sd.number} placeholder {idx}: {wraps} line(s) wrap at {shared} pt")
        info.append((sd.number, shared if sizes else None))
        for idx, kind, lines in sd.sections:
            if idx not in phs:
                raise SystemExit(f"slide {sd.number}: layout {sd.layout!r} has no placeholder {idx}")
            ph = phs[idx]
            used.add(idx)
            report = []
            if kind == "code" or kind == "code_s":
                fill_code(ph, lines, shared)
            elif kind == "text":
                fill_text(ph, lines)
            elif kind in ("plain", "pill", "label", "caption", "circle"):
                fill_plain(ph, lines)
            elif kind in CARD_KINDS:
                fill_card(ph, lines)
            elif kind == "tbl":
                fill_table(ph, lines)
            elif kind == "pic":
                credit = fill_pic(slide, ph, lines, plan_path.parent)
                if credit and 14 in phs and 14 not in {i for i, _, _ in sd.sections}:
                    pass
            else:
                raise SystemExit(f"slide {sd.number}: unknown kind {kind!r}")
            for r in report:
                problems.append(f"slide {sd.number} placeholder {idx}: {r}")
        # remove placeholders the plan did not use
        for idx, ph in phs.items():
            if idx not in used:
                ph._element.getparent().remove(ph._element)

    prs.core_properties.title = meta.get("title", "")
    prs.save(str(out_path))
    return len(slides), problems, info


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    n, problems, info = build(sys.argv[1], sys.argv[2])
    print(f"built {sys.argv[2]}: {n} slides")
    sizes = ", ".join(f"{num}:{sz}pt" for num, sz in info if sz)
    print(f"code sizes: {sizes}")
    for p in problems:
        print("WARNING:", p)


if __name__ == "__main__":
    main()
