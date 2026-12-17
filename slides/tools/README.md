# Slide tools

Scripts that rebuild the lecture decks on the Module PowerPoint template. They are small, run
locally, and are not part of the published site (`slides/` is excluded in `_config.yml`).

## Dependencies

- Plain `python3` with python-pptx, python-docx and lxml installed in the user site-packages
  (not `python3 -I`, which hides them).
- The Module template repository at `/Users/briandavison/WebstormProjects/Module`. It supplies the
  layouts (`reference/slides/build_template.py`), the checker (`check_deck.py`) and the renderer
  (`render.sh`). The path is set in `build_deck.py` (`TEMPLATE_DIR`).
- PowerPoint for Mac (rendering), `pdftoppm` from poppler (PNG pages) and `pandoc` (notes to Word).
- A JDK (`javac`) to compile-check the Java on the slides.

## Workflow, per unit

1. `extract_deck.py original/Deck.pptx --media-dir DIR` dumps a Gamma deck in reading order, with a
   keep/drop hint for each picture. Add `--notes Old.docx` to dump the old notes.
2. Write or edit the slide plan `source/U{N}_{Topic}.md` (format described at the top of `build_deck.py`).
3. `build_deck.py source/U{N}_{Topic}.md U{N}_{Topic}.pptx` builds the deck. It picks one code size per
   slide (largest of 16/14/12 pt with no wrapped lines) and reports anything that does not fit.
4. `check_deck.py U{N}_{Topic}.pptx` (template repo) audits the deck. Aim for no errors.
5. `render.sh U{N}_{Topic}.pptx OUTDIR` renders PDF and PNGs through PowerPoint for a visual check.
6. `draft_notes.py original/Old.docx source/U{N}_{Topic}.md source/U{N}_{Topic}.notes.md` drafts the
   speaker notes in the template format; edit by hand, then
   `pandoc source/U{N}_{Topic}.notes.md -o "U{N} Speaker Notes - {Topic}.docx"`.
7. `javacheck.py source/U{N}_{Topic}.md` compiles the slide Java with `javac --release 17`. Snippets that
   refer to code defined elsewhere report CTX rather than FAIL.

The original Gamma decks and notes are kept locally in `original/`, which is not committed.
