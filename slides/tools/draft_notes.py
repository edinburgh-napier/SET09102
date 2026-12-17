#!/usr/bin/env python3
"""Draft a speaker-notes Markdown file in the Module template format from an old notes .docx.

Usage:
    python3 draft_notes.py OLD_NOTES.docx PLAN.md OUT.md [--removed REPORT.txt]

The old notes use free-form fields under a "Slide N: Title" heading. The template wants,
for each slide, five bold fields in this order:

    Narrative Link / Key Concepts / Speaker Notes / Fun Fact / Narrative Transition

(the last slide uses "Summary & Transition"). This tool maps the old fields across,
folds "Illustrative Example" and "Reference" lines into Speaker Notes, strips the
NotebookLM-style citation numbers ("... understand 3, 4."), and takes slide numbers
and titles from the new slide plan so the notes match the rebuilt deck. Slides that
have no old notes get a placeholder to be written by hand.

It is a drafting aid: the output Markdown is then edited by hand (Java replacements,
British spelling, anything the mapping cannot know) and built with pandoc:

    pandoc OUT.md -o "U1 Speaker Notes - Code Quality.docx"

Run with the user's site-packages visible (plain python3, not -I).
"""
import argparse
import re
import sys
from pathlib import Path

CITATION = re.compile(r"(?<=[A-Za-z0-9\)\"'’”])\s+\d{1,3}(?:\s*,\s*\d{1,3})*(?=\s*[.;:,)]|\s*$)")
STRAY = re.compile(r"^(Top of Form|Bottom of Form)$", re.I)


def classify(name):
    n = name.lower()
    if n.startswith("connection") or re.match(r"links? (with|to) (the )?previous", n):
        return "link"
    if n.startswith("key concept"):
        return "concepts"
    if n.startswith("speaker note"):
        return "notes"
    if n.startswith("illustrative") or n.startswith("example"):
        return "example"
    if n.startswith("reference"):
        return "reference"
    if n.startswith("transition") or re.match(r"links? to (the )?next", n):
        return "transition"
    return None


def strip_citations(text, removed, where):
    def repl(m):
        removed.append(f"{where}: ...{text[max(0, m.start() - 25):m.start()]}[{m.group(0).strip()}]"
                       f"{text[m.end():m.end() + 10]}...")
        return ""
    return CITATION.sub(repl, text)


def parse_docx(path):
    from docx import Document
    slides, cur, last = {}, None, None
    for p in Document(str(path)).paragraphs:
        text = p.text.strip()
        if not text or STRAY.match(text):
            continue
        m = re.match(r"^Slide\s+(\d+)\s*[:.-]\s*(.*)$", text)
        if m:
            cur = {"title": m.group(2), "fields": {}}
            slides[int(m.group(1))] = cur
            last = None
            continue
        if cur is None:
            continue
        m = re.match(r"^([A-Z][A-Za-z ()/&-]{2,45}):\s*(.*)$", text)
        key = classify(m.group(1)) if m else None
        if m and key:
            cur["fields"].setdefault(key, []).append(m.group(2).strip())
            last = key
        elif last:
            cur["fields"][last].append(text)
        else:
            cur["fields"].setdefault("notes", []).append(text)
            last = "notes"
    return slides


def plan_slides(path):
    out = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        m = re.match(r"^## Slide (\d+):\s*(.+?)\s*$", line)
        if m:
            out.append((int(m.group(1)), m.group(2)))
    return out


def draft(old, plan, removed):
    lines = []
    last = plan[-1][0]
    for num, title in plan:
        src = old.get(num)
        f = src["fields"] if src else {}

        def get(key):
            vals = f.get(key, [])
            return strip_citations(" ".join(vals), removed, f"slide {num} {key}").strip()

        notes = get("notes")
        for extra, label in (("example", "External example"), ("reference", "Reference")):
            e = get(extra)
            if e:
                notes = (notes + "\n\n" if notes else "") + f"{label}: {e}"
        lines.append(f"## Slide {num}: {title}\n")
        if src is None:
            lines.append("<!-- No old notes for this slide: write by hand. -->\n")
        lines.append(f"**Narrative Link:** {get('link') or 'TO WRITE'}\n")
        lines.append(f"**Key Concepts:** {get('concepts') or 'TO WRITE'}\n")
        lines.append(f"**Speaker Notes:** {notes or 'TO WRITE'}\n")
        lines.append("**Fun Fact:** None for this slide.\n")
        label = "Summary & Transition" if num == last else "Narrative Transition"
        lines.append(f"**{label}:** {get('transition') or 'TO WRITE'}\n")
        lines.append("---\n")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("docx")
    ap.add_argument("plan")
    ap.add_argument("out")
    ap.add_argument("--removed")
    a = ap.parse_args()
    old = parse_docx(a.docx)
    plan = plan_slides(a.plan)
    removed = []
    body = draft(old, plan, removed)
    Path(a.out).write_text(body, encoding="utf-8")
    if a.removed:
        Path(a.removed).write_text("\n".join(removed) + "\n", encoding="utf-8")
    missing = [n for n, _ in plan if n not in old]
    extra = sorted(set(old) - {n for n, _ in plan})
    print(f"wrote {a.out}: {len(plan)} slides, {len(removed)} citation markers removed")
    if missing:
        print("slides with no old notes:", missing)
    if extra:
        print("old note slides not in the plan:", extra)


if __name__ == "__main__":
    main()
