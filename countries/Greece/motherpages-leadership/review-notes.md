# Greece · Leadership mother page · review notes

## Tweaks 1 · layout redesign (2026-12-14, session *MP Leadership Training · Tweaks 1*)
The user's list, one item: *"Redesign the LAYOUT of this page — not its visual design."* KEEP the palette and each
colour's role, the type (families, weights, scale, line-heights), the spacing scale, radii, shadows, borders, dividers,
the icon style, the button / input / card styling, the copy's tone and words. CHANGE the section structure and order, the
grid and alignment ("break the centered-everything pattern"), how content is grouped, the image placement and scale, the
vertical pacing. **Every section a different layout pattern**; no new colours, fonts or components; responsive and
accessible; the plan listed before coding (it was, in chat).

Done in the builder (the page had no tweaks since its build, so the builder was re-pasted: `kti.elPut`): every section's
HTML re-composed from the same parts, and a new last CSS layer `LY` (composition only) after the Greece layer `GR`.
**Order:** the journey moved up after "What it builds", the example programmes beside the reviews, the FAQ after the CTA
(CTA → FAQ → enquiry, D9's order). **Backgrounds** re-dealt for the new order (U37: never two of a kind in a row);
**card bands** still in problems · skills · formats (U39). **Pacing:** 48px sections, 32px for the dense catalogue and
compare, 64px for facilitators, testimonials and the CTA (phones 32 / 24 / 48).

| § | Section | Layout pattern |
|---|---|---|
| 1 | Hero | split-screen bleed: the copy + a ruled 2 × 2 fact grid left, the photo the full height off the right edge |
| 2 | What it builds | editorial long-form (serif lede) 7/12 + a spec card 5/12 (4 numbered capabilities); the 6 facts a ruled label / value sheet |
| 3 | Journey (was §8) | ascending staircase: the 5 stages climb left to right; the outcomes a ruled 3 × 2 tick list (sideways steps on tablets) |
| 4 | Problems | problem / remedy ledger: one tray, 6 ruled rows, the problem left, the remedy and its course right |
| 5 | Featured | staggered bento: 4 columns, wide · narrow · narrow, then narrow · narrow · wide (icon beside the text in the wide ones) |
| 6 | Catalogue | master–detail: the areas a side rail, the open area's courses in a panel (one always open; an accordion ≤900px) |
| 7 | Pathways | swimlanes: a tinted profile cell + the 3-step track across; the level legend a key beside the heading |
| 8 | Compare | comparison matrix: the table, tinted row heads, zebra rows (stacked cards ≤900px, as before) |
| 9 | Skills | staggered numbered index: 2 ruled columns, the right half a row lower, big serif numerals, no cards; the band |
| 10 | Applications | alternating-width tiles: rows 7/5 · 5/7 · 7/5, bullets in two columns |
| 11 | Greek workplace | triptych: a tall photo · the 4 points as a ruled list · a map card with the two big figures |
| 12 | Practice (was §17) | zig-zag media rows: the photo on alternate sides (3:2), the 4 labelled rows 2 × 2 |
| 13 | Testimonials (was §16) | lead quote + sidebar: the first review a large serif pull quote, the other two stacked |
| 14 | Delivery | connected process ribbon: 5 numbered stops on a dashed rail, open text (no boxes); the navy "What you can expect" band |
| 15 | Formats | alternating axis timeline: the 6 formats above / below one axis, shortest to longest (vertical ≤1000px); the band |
| 16 | Standard vs customised | centre-spine comparison in one tray; the 5 ways a split strip (label + outline button left, the ways right) |
| 17 | Facilitators | statement + icon list: the promise a large serif statement (coral rule) left, the 6 criteria in 2 columns right |
| 18 | Insights | editorial columns: 3 newspaper columns with rules |
| 19 | Related | directory index: a ruled link list in 3 columns |
| 20 | CTA (was §21) | mirrored split: a framed photo LEFT inside the navy band (the hero bleeds right, U33), the copy right |
| 21 | FAQ (was §20) | sticky side heading + one column of the 10 questions |
| — | Enquiry | panel-left split: the navy panel 5/12 left, the form card 7/12 right (one height, U28); the form first on phones |

Words unchanged. Three labels kept from the parts they came from: the formats table's column names now read
**"Best for:"** before each line; the 5 ways keep their heading "How we tailor every course"; the stage numbers
show as "Stage 1–5" (the old numbered circles).

Saves: `kti.elPut` 22cea00718d1709c → 69779763d5d292e8 (first pass) → 0894aad5ead14dfa (formats stems as pseudo-elements,
applications bullets two columns) → 3bf62c1a62637730 (CTA service points one column on phones, applications row gap) →
**269d72aca2bc1f81** (CTA service points one column ≤900px). Draft only; live page 5705 untouched.
Checks: `kti.report` (preview, signed in): one H1, 10 FAQs closed, form 9422 + reCAPTCHA, only contact@knowlesti.sg, no
`<p>` added, no duplicate ids, 46 / 46 page links 200 (the first run's 522s were the server, gone on the re-run).
`kti.layoutAt` **clean** at 320 / 375 / 768 / 1440 / 1920 (no sideways scroll, spill, text out of its box, dead space,
uneven rows or text starts); the catalogue rail tested (one area always open, `aria-expanded` follows).

**Photo slots changed shape** (Stage 4 prompts): IMG-01 ~6:5–3:2, IMG-02 ~4:5, IMG-03–05 3:2, BG-02 ~5:6 →
`section-map.md` → Photos updated.

**Written down:** `DESIGN.md` → Section layouts (this product's look on this site: the new table replaces the mock-up
layout table); this file. **One-off**, not a rule: the redesign is this page's (say "rule" to make any pattern a default
for other leadership pages). The corporate mother page (`/motherpages-corporate`) reads `NG`, `FIXED` and the names from this
builder, not the `LY` layer, so this layout does **not** reach it (Greece has no corporate mother page job yet).

**Still open** (defaults in use):
1. **Greece map borders**: default as drawn (4 pins: Athens, Thessaloniki, Patras, Heraklion) → `DOMAIN.md`.
2. **CTA layout**: since Tweaks 1 a framed photo left, the copy right (was: copy left, photo right) → `DESIGN.md`.

## Stage 2 · first build (2026-12-14, session *MP Leadership Training · 2 Build*)
Draft **9423** (`leadership-training-courses-in-greece-draft`), sha `22cea00718d1709c`; live 5705 untouched. Elementor:
3 widget parts (HTML · shortcode with Forminator 9422 · HTML), template `elementor_header_footer`, Astra meta from 5705,
flushed. Yoast on the draft: title, description (127), keyphrase, breadcrumb title. `kti.layoutAt` (preview, signed in)
**clean** at 320 / 375 / 768 / 1440 / 1920 (third save; the first two found: the §5 count line and the trust line too wide on
phones, the small map spilling its strip at 320, §11's descriptions starting at different heights, a §7 table head too
narrow for "Communication" at ~770px → the four stacked cards up to 900px). `kti.check`: one H1, 10 FAQs closed, form 9422
with reCAPTCHA, only contact@knowlesti.sg, og image = the hero, 7 stand-ins (expected). The form renders with +30.

Compared with each mock-up slice (`templates/sections/`) at 1440:

| § | Section | Verdict |
|---|---|---|
| 1 | Hero | **matches** (light cream, serif H1 in two lines, bold subtitle, intro, navy solid + navy outline buttons, photo right fading into the cream, 4 tiles in a white strip) · *differs on purpose*: "44 courses" (not "20 Featured Courses"), no arrows in the buttons (U32), "in Greece" in coral |
| 2 | What it builds | **matches** (the trust-line slot between olive sprigs, copy left, 4 capability cards, 6 facts, the course-count link) · *differs on purpose*: the trust line says a real fact ("available both online and face to face, in 40 places across Greece") instead of "Trusted by 500+ organisations" (Q2); duration "Half a day to 5 days" (the real range); the 4 cards are 2 × 2 with a line each (the mock-up: 4 icon tiles in a row) |
| 3 | Problems | **matches** (6 cards, tag, problem, line, link; the navy card band) · *differs*: each link names one real course; the band has no Acropolis photo (DESIGN.md: dropped) |
| 4 | Featured | **matches** (the mock-up's 6, all real; catalogue levels) · *differs*: "Performance Management for Leaders" → Performance Management (the real course) |
| 5 | Catalogue | **matches** the accordion (first area open, one at a time, course cards 4-up, "<n> courses" pills, the count note between olive sprigs) |
| 6 | Who it's for | **matches** (3 tinted columns, level pills, "Your 3-step course pathway", numbered real courses with chips, "View recommended pathway", the legend) · *differs*: real courses replace "Stepping into Leadership", "Leading a Small Team", "Strategic Thinking for Leaders", "Leading Change and Transformation" (course-catalogue.md) |
| 7 | Compare | **matches** (real table, navy head row, level chips from the catalogue: Foundation · Intermediate · Intermediate · Advanced, not "All levels · Early–Mid · Mid–Advanced"); stacked cards up to 900px |
| 8 | Journey | *differs on purpose*: the 5 steps run down a coloured line through numbered circles beside the outcomes card (U26: five cards across beside it would be under 170px); the skyline strip dropped (U24), its place taken by the empty corner slot BG-01 (Stage 4, U22); Organisation has the column (bank) icon |
| 9 | Skills | **matches** (6 cards 3 × 2 with the stage tags; the navy band) · *differs*: cards centred, icon on top (the mock-up: icon left); the band has no photo |
| 10 | Applications | **matches** (6 function cards, 4 bullets each in the accent) · *differs on purpose*: the button sits in a centred row with a lead-in line (U39: no band next to §9's) |
| 11 | Greek workplace | **matches** (Athens photo left, 4 cards 2 × 2 right, the strip with 2 tiles and the small map with 4 cities) · *differs on purpose*: the tiles say **44 leadership courses · 40 places across Greece** (not "500+ organisations · 30+ industries": Q2); the map's own labels hidden (the city list beside it, as drawn) |
| 12 | Delivery | **matches** (5 steps with arrows in the gaps, the navy "What you can expect" block, ticks in 2 columns) · *differs*: 8 promises (the mock-up's 6 + onsite across Greece or live online + every level) |
| 13 | Formats | **matches** (the table, navy head row, delivery chips; the navy band) · *differs*: no prices; "Help me choose a format" (C7: shorter label) |
| 14 | Standard vs customised | **matches** (2 panels with ticks and the sub-lines, the 5 ways, the centred button) · *differs*: 5 + 5 items ("Audience level" folded into "Emphasis"); the 5 ways are a numbered stepper in a card with the button inside; the button is coral (the stepper's own) |
| 15 | Facilitators | **matches** (6 small cards in one row, the italic line between olive sprigs) · *differs*: a line under each title |
| 16 | Testimonials | *differs on purpose* (Q4): the 3 real knowlesti.sg reviews this site quotes (Alexandra Hospital, Singapore Police Force, Gammon Construction), word for word, logo + organisation; no stars, no 500+ / 50,000+ / 98% tiles (Q2); "Read all reviews" → knowlesti.sg between olive sprigs |
| 17 | Practice | **matches** (3 cards with a photo head, pill and title over it, 4 labelled rows) · *differs on purpose* (Q6): pill "Example programme"; no head counts; "Application" says what the programme is designed to do (no "20%", "15%") |
| 18 | Insights | **matches** (5 cards in a row) · *differs*: no links (no real articles) |
| 19 | Related | **matches** (6 cards → the corporate hub's real tabs) · *differs*: the real category names; no brochure band (Q7) |
| 20 | FAQ | *differs on purpose*: the two columns of five (job guide), the mock-up's 4 groups set the order (12 → 10); the centred "Still have a question?" row with olive sprigs |
| 21 | CTA | **matches** (navy band, the 3 points, white solid + white outline buttons, the 4 service points) · *differs on purpose*: copy left with the photo on the right (the report's "no heading over a photo" and U16: no overlay on a photo behind text); a Greek key along the top edge; "44 leadership courses" replaces "500+ organisations" (Q2) |
| — | Enquiry | Add (Q11): navy panel + white form card, Forminator 9422 (+30), reCAPTCHA; email only (no phone line); privacy line without a link (no published privacy page) |
| 22 | Footer | the site's own footer (Q8): it already is the global KTI footer (4 columns, © 2026–2027) |

**Greek layer** (Q1): Greek key (meander) lines along the top of every tinted panel, the foot of the navy card bands and
the top of the CTA; olive sprigs beside the §2 trust line, the §5 count, the §15 line, the §16 link and the §20 row, and
large faint branches at three section corners (§2, §10, §14; shown from a 1500px column); the column (bank) icon for
§8 Organisation; one Acropolis vignette slot (BG-01, §8 corner, empty until Stage 4). Serif headings (Source Serif 4).

**Stand-ins:** IMG-01 7001 · IMG-02 7026 · IMG-03 7005 · IMG-04 7028 · IMG-05 7027 · BG-02 **7039** (the section map's 7030
is a 1024px portrait, too narrow for the CTA band) · BG-01 empty.

**Still open** (defaults in use):
1. **Greece map borders** (`countries/Greece/map/`, first map of the country, the same on every product): default **as
   drawn** (geoBoundaries outline, no internal borders, 4 pins: Athens, Thessaloniki, Patras, Heraklion). → `DOMAIN.md` →
   *Map borders approved*.
2. **CTA layout:** default copy left with the photo on the right (the mock-up centres it over the photo). → this file.
