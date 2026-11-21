# Pakistan design system (pakistan.knowlesti.com) · Corporate Training Courses

Written 2026-11-20 (Step 1, 21st Century Skills) from this course's own templates
(`21st-century-skills/templates/template-1…8.png`, colours sampled from the PNGs). It holds for **every course page on
this domain** (decision 1). Not the Customized Pakistan look (that page is navy/green with a serif): never mix them.
Draft until the user approves the section map; finalised in Step 3 review.

## Site setup that shapes the layout
- **Header:** left side header (`side-header-left`) → the content area is narrower than the viewport: use **container
  queries** on `.ctc-page`, not media queries.
- **Column:** content max ~1200px, centred; section backgrounds edge to edge (template 100% Width).
- **Fonts:** the theme loads only Raleway → the page loads its own Google Fonts: **Plus Jakarta Sans** 700/800 (headings,
  closest to the templates' tight geometric grotesque), **Inter** 400/500/600 (body), **Caveat** 500 (handwritten
  taglines; the templates' script is a thin pen hand).
- **Spelling:** UK (decision 4). **Photos:** hidden on phones ≤767px (decision 6, D11).

## Look
| Element | Pakistan choice |
|---|---|
| Palette | **Deep teal-green `#0e4340`** (dark bands, Day 1/2 headers, class-size card; buttons on light: `#135652`) · **gold `#ca8e2d`** (primary buttons, short accent rules under labels, the accent word) · text **`#07161b`** headings / `#3d4a4f` body · page **`#fafbf8`** alternating with **pale sage `#eef3ef`** bands |
| Supporting colours (icon rotation) | teal `#135652` · gold `#ca8e2d` · blue `#26659a` · plum `#603b6b` · terracotta `#d0552b` (the templates' orange-red icons); tints for cards: mint `#e8f2f0` · sand `#f7f4ef` · sky `#e6f1f9` · lilac `#edeaf4` |
| Pricing cards | one colour per format as the template: Lunch Talk teal (`#e8f2f0` card, `#135652` button) · Half Day gold (`#f7f4ef`, `#cc8c27`) · Full Day blue (`#e6f1f9`, `#26659a`) · 2 Days plum (`#edeaf4`, `#603b6b`) |
| Headings | H1 / H2 Plus Jakarta Sans 800, `#07161b`, tight (line-height 1.08, letter-spacing −0.02em); H1 `clamp(34px,4.4vw,52px)`, H2 `clamp(28px,3.4vw,42px)`; card titles 700 17–18px |
| Section header | eyebrow: UPPERCASE 11–12px, letter-spacing 0.24em, `#3d4a4f`, preceded by a 32px thin line (**no number**, D1) · H2 · 1–2 line intro in body grey · optional handwritten tagline top right (Caveat, `#07161b` at 70%, with a short gold underline stroke) |
| Signature motifs (keep, lightly) | 1) **handwritten taglines** ("People · Skills · Progress", "Invest in People, Invest in Pakistan") in ~1 of 3 sections · 2) **vertical letter-spaced side words** ("STRONGER / PEOPLE / BRIGHTER / TOMORROWS") with a short gold rule, beside photos or in header corners · 3) **fine line-art of Faisal Mosque / Minar-e-Pakistan and mountain ridges** as faint SVG decoration at section edges (optional, never an image prompt) |
| Cards | white on sage bands (sage-tinted on white), 1px `#e3e8e4` border, radius 12px, soft shadow, ~3px lift on hover; icon at top (no circle in the templates: plain coloured glyph, 34–40px), title 700, 1–2 lines grey |
| Buttons | primary: solid gold, white text, radius 8px, "Label →"; secondary: white with 1.5px teal-green outline; on dark bands: gold primary + white secondary |
| Dark bands | §7 framework (journey) and §26 CTA in `#0e4340` with white text; the CTA photo on the right half fading into the green |
| Section padding | 64px top/bottom desktop, 44px ≤767px; 28px card gaps |
| Map | flat land in pale sage, internal borders hairline, pins teal-green with white-halo labels, faint mountain line-art; region cards below (5) |
| Agenda | two timetables side by side (stacked ≤900px): header bar in teal-green (Day 1) / blue-teal (Day 2) with the day title on the right, rows Time · Session, **break rows on a sand tint** with a cup / cutlery icon |
| FAQ | two columns of 5 numbered rows, white with thin borders, "+" on the right turning to "−" (template) |
| Form section | heading + intro, white form card left (2/3), a sage side panel right with the contact details and 3 promises (Fast response · No obligation · Tailored recommendation) |

## Sections (checklist order, decision 3) → template source
| # | Section | Built from template | Layout |
|---|---|---|---|
| 1 | hero | T1 §01 | text left (label, H1, subtitle as big lead line, text, 2 buttons), photo right fading left, floating "Practical skills" card, 4 facts strip below |
| 2 | glance | T1 §02 | landmark photo panel left with side words → **simplified**: 3 fact cards + "View curriculum / View agenda / Enquire" row |
| 3 | why | T1 §03 (layout) | heading left, 4 point cards right (borrowed from "About the course" side cards) |
| 4 | challenges | T2 §05 | three columns challenge → skill → outcome, before/after card styling with arrows |
| 5 | outcomes | T2 §06 | 3×2 icon cards |
| 6 | apply | T4 §10 | 4×2 cards with landmark/photo panel top right (IMG-02) |
| 7 | framework | T3 §07 | dark green band, 5 step cards joined by arrows |
| 8 | curriculum | T3 §08 | 5×2 numbered module cards + card band "View detailed agenda" |
| 9 | scenarios | T3 §09 (photo + cards) | photo left (IMG-03), 2×2 scenario cards right |
| 10 | choose | T6 §18 | landmark photo (IMG-04) + 3×2 reason cards |
| 11 | audience | T4 §11 + T2 §04 | photo (IMG-05) + class-size green card + "Ideal for" / "Consider if" lists + card band |
| 12 | prereq | T4 §12 | one white strip with 3 divided points |
| 13 | assess | T3 §09 steps (borrowed) | photo (IMG-06) + 4 steps with arrows |
| 14 | local | T5 §14 "Adapt the experience" (borrowed) | photo (IMG-07) + 4 point cards |
| 15 | custom | T5 §14 | 3×2 option list + banner "Let's design the right solution for you" → Customized page |
| 16 | formats | T5 §14 "Choose your format" + "Facilitator matching" | photo (IMG-08) + 4 format cards |
| 17 | learn | T3 §09 | 5 steps with arrows (Engage → Sustain) |
| 18 | agenda | T5 §13 | two timetables |
| 19 | resources | T5 §15 | photo (IMG-09) + 5 resource cards (+ "No PowerPoint" card dropped: the old page lists PPT slides) |
| 20 | pricing | T6 §16 | 4 coloured price cards + discount bar |
| 21 | evidence | T6 §17 trust strip + §18 | city photo (IMG-10) + 4 proof points |
| 22 | reviews | T6 §17 | 3 review cards (logo, quote, company · course · date), no stars / "Verified" badges |
| 23 | faq | T7 §19 | 2 columns × 5 |
| 24 | courses | T7 §20 | 3×2 illustrated category cards + "Browse all courses" band |
| 25 | locations | T7 §21 | map right, text + 3 delivery modes left, 5 region cards below |
| 26 | cta | T8 §23 | dark green band, photo right (IMG-11), heading, 1 button, 3 points |
| 27 | process | T8 §22 | 5 numbered step cards with connectors |
| 28 | enquire | T8 §24 | form card + side panel |
| — | footer | (global KTI footer, decision 5) | in-page, teal-green `#0e4340`; theme footer hidden |

## Review round 1 (user, 2026-11-20) — holds for every course page on this domain
1. Hero: **no floating "Practical skills" card** and **no vertical side words on the hero photo**.
2. Hero facts strip spans the **full page width** (not the 1200px column).
3. Course at a glance: **no decorative landmark panel**; heading + answer beside the 3 facts.
4. Real impact: three distinct cards (Before / Skills / After) with coloured heads and numbered rows, joined by round gold arrow badges; the skills card is the dark one.
5. Framework: a **timeline path** (round icon nodes on a dashed gold line, Foundation → Result), not boxed cards.
6. Cards in a 2-column grid share their rows (subgrid): icon, title and text start on the same line in every card.
7. Audience: photo with an overlapping **class-size range card** (1 → 25), "Ideal for" as role tiles, the goals as a tinted checklist.
8. Agenda: two **day timelines** (time · dot · session; modules as cards with "Module 0n"; breaks as sand rows), with a summary chip row.
9. Related courses: equal cards (subgrid rows: illustration · title · tagline · footer).
10. CTA: the city photo as the **full-bleed background** (no colour overlay), a solid teal content card, and the 3 points in a white strip.
11. The seven photo + content sections each get **their own layout** (no two alike): scenarios = case-file rows + tall photo · why choose = arch photo + editorial numbered list · assessment = intro beside photo + horizontal stepper · adapting = photo bleeding to the section edge · formats = photo in the centre, two cards each side · resources = framed photo + "kit" panel · evidence = wide city banner with a proof bar overlapping it.

## Review round 2 (user, 2026-11-20)
1. Hero facts strip: **four equal parts** (same padding, content centred in each).
2. Real impact: the three cards **top-aligned and equal height** (shared header row, no raised middle card).
3. Framework timeline: icon nodes on a **white background** (teal icon, gold ring).
4. Pricing: the **price is the hero of each card** (big number in the format colour, in a white price box under the title).
5. Reviews: quotes of **similar length** (trim a long review with an ellipsis, word for word, so the three cards balance).
6. Locations: map in its own card (province tints, haloed pins, city/region count, legend); delivery modes and a region list with city chips beside it.
7. CTA (redesign 2): centred on the dark teal band (eyebrow, heading, intro, two buttons, three points with gold icons), and the city photo as a **panoramic "horizon" across the bottom edge** with an arched top. Rejected: the split photo with a faded edge, and the full-bleed photo behind a card.

## Review round 3 (user, 2026-11-20)
1. Framework timeline: **solid (filled) icons, one colour per node** (teal, gold, blue, plum, terracotta) on white nodes ringed in the same colour.
2. Agenda (redo): two clean day cards; each row = time (start over end) | session, even 16px/22px padding and a hairline between rows; modules carry a small gold "Module 0n" label; breaks are slim sand rows; a 4-stat summary bar above. No timeline dots, no boxes inside rows.
3. Locations: the **map sits directly on the section** (no card), larger, with the count chips above and the legend below; delivery modes and region rows use icon tiles with even padding.
4. CTA (redesign 3): back to the round-1 layout (city photo full-bleed behind, no overlay, solid teal card on the left) but polished: one sleek card holding the eyebrow, heading, intro, two buttons and the three points; no separate white strip.

## Review round 4 (user, 2026-11-20)
1. Agenda: space between the summary bar and the day cards; **both day cards the same height with rows aligned across them** (subgrid), so a wrapped session name never makes one card taller.
2. Margins on lists: the theme reset `.ctc-page ul/ol{margin:0;padding:0}` beats single-class rules, so every margin/padding on a `ul`/`ol` class is written as `.ctc-page .ctc-x` (the builder does this automatically).
3. "Bland while scrolling" → depth and motion: section content fades up as it scrolls into view (JS adds it, so nothing hides without JS; off for reduced motion), the country name in H2s is an accent word, and sage sections carry a faint 8-point star (Islamic geometric) ornament at their edge, as in the templates.
4. **CTA follows the Nigeria course page** (user, 2026-11-20, https://nigeria.knowlesti.com/21st-century-skills-in-the-workplace-training-course-in-nigeria/): the city photo full-bleed with a **teal gradient wash from left (solid) to right (light)**, and the text straight on it (no card): two-line kicker "Invest in People / Invest in Pakistan" with a rule, heading, lead, gold + outlined buttons, three compact icon rows. The user's instruction overrides design rule U16 (no colour overlays) for this section only.

## Review round 5 (user, 2026-11-20)
1. Map: the land and provinces must **stand out from the section** (deeper province greens, dark teal outline, on a white section).
2. Pricing: card titles fit on one line: "Lunch Talk" as the title, the hour in its unit line ("per 1-hour session").
3. **Section background rotation** (no two neighbours alike, and not just white/sage): white · sage `#eef3ef` · sand `#f8f3e9` · mint `#e7f2ee` · sky `#ecf2f7`, each tinted section with **one light decoration**: 8-point star ornament, mountain line-art ridge, dotted corner grid or soft colour glow. The map in `build-course.py` → `LOOK` sets it per section.

## Review rounds 6–7 (user, 2026-11-20)
1. Forms: **no character counter** (Forminator's "0 / 1000" under Training needs is hidden by page CSS; see
   `rules/forminator-form.md`).
2. The waving-flag experiment in *Why it matters* was built and then removed at the user's request (see below).

## Review round 8 (user, 2026-11-20)
1. Hero facts strip: **solid icons** (calendar, two people, check rosette, map pin) on 48 px tinted tiles in the colour
   rotation (`FILLED` → `f-cal`, `f-users`, `f-badge`, `f-pin`).
2. **Second decoration layer** (`D2` in `build-course.py`, drawn on the section's `::before`, in the corner the first
   decoration doesn't use): gold/teal concentric **ring**, **wave** lines, **plus** cluster, dashed **arc**, and a faded
   **jaali** lattice (8-point star screen motif). On why, outcomes, curriculum, choose, prereq, formats, pricing, faq,
   locations, process, agenda; scaled to 60 % on phones.
3. **Skills in practice**: photo in an offset gold→teal frame with a dot patch and a white chip ("8 everyday work
   settings"); the 8 areas are white tiles with a solid colour icon block, a faint big number, and a colour bar that
   grows on hover; 4 → 2 → 1 columns (icon beside label on phones), all rows equal height.

## Review round 9 (user, 2026-11-20)
1. CTA kicker: **one line only**, "Invest in Pakistan" (not two stacked lines).
2. *(Replaced in round 10.)* Get in touch aside (`ctc-aside2`): a **light white card** instead of the dark teal panel: a teal header band with a
   faint white jaali tile and a gold underline ("Why work with us" + heading); the three promises as a full-height
   **timeline** (solid colour badges teal / gold / blue joined by a dashed line); **email and phone as whole clickable
   tiles** (tinted, solid icon block, small label, value, arrow) pinned to the bottom.

## Review round 10 (user, 2026-11-20)
Get in touch: **no stretched side panel** (too much whitespace). Two columns (`ctc-enq2`): left = section heading and
intro, a natural-height white "Why work with us" card (gold→teal top bar, the three promises as a short timeline with
solid colour badges), email and phone as white clickable tiles, and the handwritten sign-off "Let's Build Stronger
Teams Together"; right = the form card. Both columns end at about the same height. Tablet/phone order: heading → form
→ promises → contact (sign-off hidden).

## Tried and rejected (don't re-propose)
- Stars, "Verified Review" badges, avatar placeholders on reviews (invented proof).
- The template's own form fields (Course of interest, Preferred format, Location…): the page uses form 84425.
- Template prices in $ (implausible): prices come from `DOMAIN.md` (SGD).
- Hero floating card and hero side words; the glance landmark panel; one shared "photo beside a grid" layout for many sections (user, 2026-11-20). CTA: split photo with faded edge; full-bleed photo behind a teal card with a separate white points strip; centred band with a panoramic "horizon" photo (too different) (user, 2026-11-20). Agenda timeline with dots and boxed module rows; CTA as a teal card over the photo (round 3); locations map inside a card (user, 2026-11-20).
- A waving Pakistan flag (inline SVG in 30 animated strips, fading in from the left) on the right of *Why it matters*:
  built, then removed (user, 2026-11-20: "I regret it"). Backup with it: `21st-century-skills/backups/backup-2026-11-20i.html`.
- Two stacked CTA kicker lines ("Invest in people" / "Invest in Pakistan"); the dark teal Get in touch aside with
  centred content (user, 2026-11-20).
- A Get in touch side panel stretched to the form's height (dark or light): too much whitespace (user, 2026-11-20).
