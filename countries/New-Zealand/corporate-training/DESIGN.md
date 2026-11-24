# New Zealand design system (newzealand.knowlesti.com) · Corporate Training Courses

Written 2026-11-24 (Stage 1) from this course's mock-ups (`templates/template-1…8.png`) and the earlier draft page 86989
(user, 2026-11-24: work from the draft's look, code and words). Colours read from the draft's CSS and checked against
`pick-colours.py`. Section map approved 2026-11-24; built 2026-11-24, layout signed off 2026-11-24 (user). The current look only.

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

| Section backgrounds | rotate white · pale `#f3f6f3` · sky `#eaf2f5` · dark; no two neighbours alike; cards are white on pale/sky and tinted (6% of their colour) on white |
| Section padding | 64px top and bottom (48px when the page is ≤767px wide) in **every** section, the hero text panel and the CTA panel included; no section has its own value (user, 2026-11-24). The footer keeps the shared footer's spacing |
| Backdrop strength | backgrounds stay behind the content: pale bands 60%, §3 mountains 42%, §8 lake 70%, §10 Aoraki 42% (user, 2026-11-24) |
| Mountain bands | from 1024px up only, behind the cards, never cropped (aspect 2048:302): 86995 in §12 and §22 reviews (both mirrored; moved from §19, user 2026-11-24; **not in §2**, next to §3: user 2026-11-24), 86997 in §5 (mirrored) and §17 (not §25, next to the CTA photo: user 2026-11-24); 86996 in §3; 87002 in §8; 87019 in §10 and §28; pale bands multiply and fade in at the top. Not used: 87003, 87009, 87015 (cut off in the file) |
| Fern | drawn in the builder (`fern()`), in the hero callout and the §8 foot |
| Steps | §13 vertical stepper (icon circles on a line, number badges); §17 and §27 a ribbon of interlocking colour arrows from 900px, the stepper below. No small loose arrows (user, 2026-11-24) |
| Enquiry | white form card + solid deep-teal panel of the same height: When you enquire, Helpful to include, white contact tiles, lake band |
| Outcomes (§5) | the cards lead: 60px icons, 17px titles, normal section padding, the faint band only behind and just under the cards; no handwritten line (user, 2026-11-24) |
| Choose (§10) | the cards lead: 60px icons, 17px titles, stronger card shadow; the Aoraki photo (87062) at 42% strength and 11.5cqw high, behind the foot of the cards; tagline right under the cards (user, 2026-11-24) |
| Pricing (§20) | no button on the price cards; "Request a quote" only in the team-discounts band (user, 2026-11-24) |
| Regions (§25) | one white list, places as chips in the region's colour; pins take the same colour |
| Hero and CTA | same two buttons, one row from 768 up; hero panel shows 87041's mountains; CTA strip full width |
| Course cards (§24) | icon cards: a 60px coloured icon circle, name and line, no photo (user, 2026-11-24) |
| Reviews (§22) | quote, logo and company name only; no course title or date (user, 2026-11-24) |
| Photos | the domain library (`DOMAIN.md` → Image library); object-position set per photo in `build-page.py` so no face is cut from 768 to 1920; §9's photo (87070) is framed wide, so it is shown at 1.4× (`transform:scale`); the CTA photo fills its half with no zoom |

## Sections (checklist order) → mock-up source
See `section-map.md`; each row there names the mock-up section and the draft container it starts from.
