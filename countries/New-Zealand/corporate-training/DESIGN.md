# New Zealand design system (newzealand.knowlesti.com) · Corporate Training Courses

Written 2026-11-24 (Stage 1) from this course's mock-ups (`templates/template-1…8.png`) and the earlier draft page 86989
(user, 2026-11-24: work from the draft's look, code and words). Colours read from the draft's CSS and checked against
`pick-colours.py`. Draft until the user approves the section map. The current look only.

## Build values (read by `build-page.py`)
| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"n": "#0a3c49", "ink": "#2c3f48", "mut": "#55666f", "or": "#ce8638", "orh": "#b87429", "g": "#2f7d61", "bl": "#1f6fb5", "go": "#c8912f", "pu": "#6e4ca0", "rd": "#d9593a", "tl": "#1f8a7a", "rs": "#d13c50", "bg": "#f5f8f7", "line": "#e6ecec", "mint": "#e3efeb", "sky": "#e5f2f9"}` | the page wrapper's colour variables (from draft 86989) |
| `ROT` | `["g", "bl", "go", "pu", "rd", "tl", "rs"]` | icon / card colour rotation |

## Site setup that shapes the layout
- **Left side header** → container queries on `.ctc-page` (the draft already does this with `@container ktc`).
- **Fonts** (as the draft): Plus Jakarta Sans 700/800 headings · Inter 300–700 body · Caveat 600 handwritten lines.
- **Spelling** UK. **Photos** hidden on phones ≤767px.

## Look
| Element | New Zealand choice |
|---|---|
| Mood | clean, airy, mountain light: white and pale grey-green bands, two deep teal bands with a lake-and-mountain photo, seven bright icon colours |
| Headings | Plus Jakarta Sans 800, `#0a3c49`, H2 `clamp(28px,3.4cqw,40px)`, line-height 1.14, letter-spacing −.025em |
| Section header | letter-spaced UPPERCASE label with a thin vertical teal line on its left (**no number**, D1) · H2 · intro · on the right a short green rule + one-line note |
| Icons | white glyph in a solid coloured circle, rotating through `ROT` |
| Cards | white, 1px `#e6ecec`, radius 4px, very soft shadow, hover lift |
| Buttons | primary solid orange `#ce8638` (hover `#b87429`), white 600 15px, radius 4px, arrow; secondary outlined |
| Motifs (lightly) | pale mountain-range band at the foot of some sections · handwritten line ("A more capable New Zealand") in about 1 of 4 sections · one simple fern leaf drawn for this page (section map, Q4) |
| Dark bands | §8 curriculum and §10 choose: deep teal over a lake/mountain photo; hero and §26 CTA: teal panel with photo right |
| Agenda | two timetables, teal header bars, zebra rows, module icon circles, grey break rows with cup / cutlery |
| Pricing | four white cards, one colour each (green · blue · orange · purple), price large, button in the card colour |
| Map | flat pale blue land, coloured pins at true positions, region cards beside it |

## Sections (checklist order) → mock-up source
See `section-map.md`; each row there names the mock-up section and the draft container it starts from.
