# Image triage for the nine remaining decks

Unit 1 (Code Quality) had no real figures: all 35 pictures were decorative and are removed.
For the other nine decks, 680 pictures were extracted and classified by size, position and a
visual check of every picture that could be a figure (147 inspected).

## Decorative: dropped (about 670 of 680)

- The "Made with Gamma" style badge (identical 833 x 252 px picture), on every slide.
- Side panels (about 6 x 9 in), banners (16 in wide) and 2048 px icons.
- Chevrons, arrows and numbered arrow shapes, and the "wedge" and "teardrop" pieces that Gamma
  exports as pictures to build ring and step graphics. Where the numbers matter they become native
  numbered circles in the template's layouts.
- AI-generated or stock-style photographs and illustrations: people at desks and meetings, monitors
  showing mock dashboards, AI renderings of diagrams (garbled text), the "Mockito" and
  "unittest.mock" images in Testing slide 20 (neither is the real logo), and the mock tool screens
  on DevOps slide 17.
- Three portrait photographs (AI slide 2, Agile slide 2, Ethics slide 3). Provenance is unknown and
  the Ethics one is flagged "AI-generated" in its own alt text.

## Real content that the pictures carry

| Deck / slide | Picture | Proposed treatment |
|---|---|---|
| Systems 17 | Spiral model, Boehm (1986), 720 x 664 px | Keep as a picture with alt text and a source credit |
| Agile 23 | Sprint cycle diagram (product backlog, sprint planning, 1 to 4 week sprint, daily stand-up, review, retrospective) | Redraw from native shapes |
| Processes 16 | Git branching diagram (main, next_release, feature_1, feature_2) | Redraw from native shapes |
| Metrics 11 | Maintainability Index formula (as an image) | Retype as text: MI = 171 - 5.2 x ln(HV) - 0.23 x CC - 16.2 x ln(LOC) |
| AI 18 | Pie chart of coding-assistant usage (the slide text gives 81% used, 49% daily) | Replace with a native table: daily 49%, occasional 32%, non-users 19% (the last two are derived from the text) |
| AI 26 | Concept map: AI, machine learning, deep learning, neural networks, NLP, computer vision, robotics | Drop (low value, garbled text); the speaker notes carry the list |

## Decisions by the module owner

The module owner chose to keep the pictures on these original slides: Agile 2, 15, 23; AI 2, 13, 18, 20, 25, 26;
Building Applications 3, 19; DevOps 3, 11; Ethics 3, 15, 21, 22; Metrics 21; Processes 9, 16, 19, 20, 24;
Systems 17; Testing 10. Everything else (including the small icons) is removed. The portraits are kept too.

How they were handled: pieces of one graphic (rings, petals, the pyramid) are flattened into one image
(`tools/compose_figure.py`) and placed in a picture placeholder with the labels as text beside it. Where a
picture was only an empty shape under separate text (Processes 9, 20 and 24; DevOps 11), the idea was rebuilt
with native cards or numbered columns instead. The Maintainability Index formula (Metrics 11) is text.
The Maintainability Index formula and the pie chart were therefore not redrawn as pictures.
