# Conventions for rebuilding a unit deck

Worked example: `source/U1_Code-Quality.md` (plan) and `source/U1_Code-Quality.notes.md` (notes).
Tools and their usage: `tools/README.md`. Template rules:
`/Users/briandavison/WebstormProjects/Module/reference/SLIDE_FORMAT.md`. Java style: `source/JAVA-STYLE.md`.

## Files per unit

| File | What |
|---|---|
| `source/U{N}_{Topic}.md` | slide plan (format in the header of `tools/build_deck.py`) |
| `source/U{N}_{Topic}.notes.md` | speaker notes in the template format |
| `source/images/U{N}_s{NN}.png` or `.jpg` | figures kept from the original deck (see "Pictures") |
| `U{N}_{Topic}.pptx` | built deck |
| `U{N} Speaker Notes - {Topic}.docx` | built notes (pandoc) |

Units: 1 Code Quality, 2 Processes and Workflow, 3 Systems Lifecycles and Evolution, 4 Agile Software
Development, 5 Testing, 6 Building Applications, 7 DevOps, 8 Metrics, 9 AI in Software Engineering,
10 Ethics and Professionalism. Title slide pills: `UNIT N` and `60 MINUTES`.

## Slide plan

- Keep the original slide order and one slide per original slide. Add slides only when content cannot
  fit one slide at 16 pt; never drop content silently (put it in the speaker notes and say so in the report).
- Title slide (layout `Title`) first; the last slide is `References` (layout `References`, a Topic and URL
  table); the one before is a summary (layout `Summary` or similar). Use only URLs that appear in the original
  deck, the original notes or the repository's `notes/` pages. Do not invent references.
- "Block" becomes "unit". British English in everything you write (colour, behaviour, organisation, ...).
- Real placeholders only. Every text item is one placeholder. No icons, no decorative pictures.

### Layout capacities (inches; the template is 13.33 x 7.5)

| Layout | Text areas |
|---|---|
| `Cards 2` | 2 cards 5.8 x 3.9, callout 11.8 x 0.9 |
| `Cards 3` / `Cards 4` | cards 3.8 or 2.8 wide x 3.6, callout below |
| `Cards 2x2`, `Cards 3x2` | 4 or 6 cards, no callout |
| `Text`, `Text + Callout` | text 11.8 x 3.9 (4.5 without callout), callout 11.8 x 1.05 |
| `Code` | code 11.8 x 4.1 (about 16 lines at 14 pt, 88 columns at 16 pt), callout 0.9 (2 lines) |
| `Code + Text` | code 6.8 x 4.2, text 4.6 x 4.2, callout 0.85 |
| `Code 2-up` | two code areas 5.8 x 3.95 (about 45 columns at 14 pt), callout 0.7 (ONE line) |
| `Cards + Code` | two cards 5.2 x 2.4, code 6.4 x 5.0 (about 51 columns, 20 lines at 14 pt) |
| `Image + Text` | picture 7.3 x 4.1, caption 7.3 x 0.35, text 4.1 x 4.5 |
| `Image + 2 Cards` | picture 5.0 x 5.3, two cards 6.4 x 2.5 |
| `Table`, `Table + Code`, `References` | table 11.8 wide |

- A callout holds at most 2 lines of 16 pt (about 100 characters a line); in `Code 2-up` and `Code 3-up` only 1.
- Code: no wrapped lines, one size per slide (the builder picks 16, 14 or 12 pt; aim for 14 or more). `Code 3-up`
  columns are only 28 columns wide, so avoid it for Java. Abridge examples from the ported notes
  (`notes/unit*/`), keeping names identical to the notes. Shorten println strings where a line would wrap.
- Run `tools/build_deck.py`: it warns about code that does not fit. Run the template checker and fix every
  ERROR and WARN except those listed under "Accepted findings".

## C# to Java

Apply `source/JAVA-STYLE.md` (the same rules as the ported `notes/`): Java 17, 4-space indent, K&R braces, no
`I` prefix on interfaces, getters/setters (no properties), JUnit 5, Mockito, Javadoc (not XML docs or
Doxygen), Gradle (not MSBuild, NuGet or `.csproj`), JaCoCo (not Coverlet), `System.getenv`, `java.nio.file.Path`.
Compile-check every slide's code: `python3 tools/javacheck.py source/U{N}_{Topic}.md` (CTX means "refers to
code defined elsewhere"). For slides whose code is split over several placeholders, compile that slide's blocks
together (concatenate them, and prepend `class Order {}` or similar stubs where the examples leave a type undeclared).

## Pictures

Everything is dropped except the pictures on the slides the module owner chose to keep (listed in the unit
brief). For those, `tools/compose_figure.py DECK SLIDE OUT [--exclude N ...]` flattens the slide's picture
pieces into one image (the Gamma badge is always left out; use `--list` first). Use `.jpg` for photographs and
`.png` otherwise. Put the file in `source/images/`, then use it in a `pic` placeholder (layout `Image + Text`,
or `Image + 2 Cards`):

- Always write descriptive alt text (what the figure shows and why, never "image" or a file name).
- Put the label text from the original slide in the text placeholder as real text (bold label, then
  description). Ring and petal graphics: an intro sentence, then one bullet per segment in the original's order.
- Third-party figures get a caption (`### 14 caption`): `Source: ...`. Unknown provenance: write
  `Source to be confirmed`. Portraits: `Photograph: source to be confirmed`.
- If the pieces are only empty shapes that the original's text sat on (boxes, arrows, or a row of icons whose
  labels are separate text), a flattened picture says nothing on its own. Rebuild the idea with native layouts
  (cards, numbered columns) and say so in your report.

## Speaker notes

`tools/draft_notes.py OLD.docx source/U{N}_{Topic}.md source/U{N}_{Topic}.notes.md --removed LOG` drafts the
notes (maps the old fields, strips citation numbers, numbers slides to match the plan). Then edit by hand:
Java names, anything that no longer matches the rebuilt slides, British English, every `TO WRITE`. Keep all
five fields in order; Fun Fact stays "None for this slide." unless the old notes had one. Do not invent facts
or URLs. Where the old notes have more or fewer slides than the deck, list the mismatch in your report. Build
with `pandoc source/U{N}_{Topic}.notes.md -o "U{N} Speaker Notes - {Topic}.docx"`. Read the removal log: if the
citation stripper removed a real number, restore it.

## Accepted findings

- `slide-count`: reported, not fixed.
- `card-shell-pic` ERROR on slides where the module owner chose to keep a ring, petal or pyramid graphic.
- Anything else must be fixed.

## Rendering

`tools/render_locked.sh DECK.pptx OUTDIR` (PowerPoint can render only one deck at a time; the wrapper queues).
Tile the pages with `python3 tools/contact_sheet.py OUTDIR PREFIX 6 2` and look at them: text outside its box,
wrapped code and callouts that spill are the usual problems. Do not commit, and do not edit other units' files.
