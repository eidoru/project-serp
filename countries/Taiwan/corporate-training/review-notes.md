# Review notes: Taiwan · Corporate Training Course page (special run, test draft 82720)

Special run (user, 2026-12-01): the live page 82163 keeps its words, facts, photos and map; the mock-ups give the look;
every save goes to the **draft test page 82720** (`DOMAIN.md` → Test draft page), never to 82163.

## Round 1 · Tweaks 1 · 2026-12-01 · draft saved (sha 9f578e90ba9b980f → f4b9662d78325019 → c15bc467b8d19f2f)
**The list (user, `/course-page Taiwan tweaks`), numbered here:** 1 remove all handwritten taglines · 2 remove the icon cards
round the hero image · 3 hero image spans its height with a seamless blur · 4 a better typography that fits the template ·
5 redesign the course snapshot · 6 redesign "Why it matters in Taiwan" · 7 redesign "From challenges to business outcomes" ·
8 fix the framework cards · 9 scenarios: cards span the photo's height · 10 redesign "Why organisations choose this course" ·
11 assessment: cards span the photo · 12 adapting for Taiwan: cards span the photo · 13 facilitator matching card: too much
white space, redesign · 14 agenda: day 1 white space, redesign · 15 pricing cards and discount card: redesign ·
16 evidence: cards span the photo · 17 remove the "Training course" pill on the course cards · 18 locations cards too
cramped, redesign · 19 CTA bottom strip: too much white space · 20 fix the aside card in Get in touch · 21 the page looks
and feels the same as the existing live page.

| # | What changed |
|---|---|
| 1, 2 | every `ctc-hand` line and the 5 hero chips removed (the Caveat font dropped) |
| 3 | IMG-01 now fills the hero's right half from top to bottom; a blurred copy of it (CSS background, wide columns only) fades in first, then the sharp photo (smootherstep masks, U27), so the photo melts into the white |
| 4 | headings Merriweather 700, measured (U31): ink ratios 10.86 / 14.62 vs the mock-ups' 10.84 / 14.46 (Source Serif 4: 10.21 / 13.97); body Inter (the live page) |
| 5 | text left; one "Course at a glance" sheet right (deep-green header, three rows with icon tiles, fact chips) |
| 6 | heading left, 4 numbered cards 2×2 right |
| 7 | one table: challenge → capability pill → result, with the live column names ("Common challenge · Builds this capability · Typical result") |
| 8 | clip-path chevrons replaced by step cards with "Step 01" pills and › in the gap (U26: 5 across only from a 1090px column) |
| 9, 11, 12, 16 | the cause: the shared base CSS gives `.ctc-grid` a 24px top margin, so every grid sat 24px below its photo; reset, and the rows set to equal height (`grid-auto-rows:1fr`): grid and photo now share top and bottom |
| 10 | photo left, the 6 reasons 2×3 right filling its height; both intro paragraphs under the H2 |
| 13 | photo left; the 3 formats and facilitator matching as 4 row cards right, filling its height; facilitator matching tinted |
| 14 | the session rows stretch, so day 1 (9 rows) fills the same height as day 2 (11 rows); solid day headers |
| 15 | cards with a solid colour header (icon, title), the USD price and unit, the line; the per-card buttons gone; one deep-green "Group discounts up to 40%" band with the live discount text and "Request a quotation" |
| 17 | pill removed |
| 18 | the 5 cramped region cards → one roomy list (pin tile, region, places on one line) beside the map; the "several teams or sites" ticks in a panel under both |
| 19 | the strip is one compact row of three (14px padding), equal columns with dividers |
| 20 | the aside is a white "Contact us" card like the form card: deep-green header, the 4 contact rows, a mint "Delivered across Taiwan" foot; exactly the form's height (U28) |
| 21 | the live page's palette (deep green `#12403C`, teal `#1D7A6C`, rust `#B5482A`, its accents), white / pale-mint bands, bordered white cards with solid icon tiles (`DESIGN.md` rewritten) |

`kti.report` (preview, signed in, 320 / 375 / 768 / 1440 / 1920): clean; 1 H1, 10 FAQs closed, form 82707 + reCAPTCHA,
10 modules in the agenda, 4 prices, 3 reviews, 15 pins (the `/wp-admin/admin.php` 404 is still Forminator's signed-in
edit link). Also fixed on the way: icon tiles inside text spans lost their glyphs (`.ctc-fact span` etc. now target the
text only). Saved as the builder's own output (no hand edits on the page yet), sha checked each time.
**Learned:** item 9/11/12/16's cause → `shared/rules/design-rules.md` U13 (reset the base `.x-grid` margin beside a
photo). Taiwan's look (live feel, no handwritten lines, Merriweather) → `DESIGN.md`. The rest is one-off.
Open, with its default: **typography** — Merriweather serif headings (template, measured) over the live page's Inter; if
you meant the live page's Inter 800 headings too, say "Inter headings".

## Stage 2 · Build · 2026-12-01 · draft saved (sha c6cf16bef663c397 → 716742d0b8c9de61 → 06cf6f12b27e1c90 → 9f578e90ba9b980f)
Built with `build-page.py` (words: the Course facts + `live_words`; look: `DESIGN.md`), created as a draft with
`kti.create` (82720, slug `21st-century-skills-course-taiwan-test`, `100-width.php`), featured image 82695 (the hero),
page options + Yoast (title = H1, keyphrase, meta 138 chars, breadcrumb = H1) saved in the editor. Each later save is the
builder's own output (sha checked against the rebuilt file), so the builder still matches the page.
`kti.report` on the preview link (`{loggedOut: false}`, 320 / 375 / 768 / 1440 / 1920): **clean** at every width
(no sideways scroll, nothing too wide, even rows, 1 H1, 10 FAQs closed, no heading over a photo, no broken image);
10 modules all in the agenda, 14 sessions, 6 break rows, 4 prices, 3 reviews, 15 map pins, form 82707 with reCAPTCHA.

Fixed during the build: a second H1 (the theme's entry title, gone once the title bar option was off) · the CTA photo
showed under 900 px and touched the H2 (a later `.ctc-lowhide{display:block}` beat the hide; now `!important`) · phone
padding stayed 64 px (a container query cannot style its own container: the variables now sit on the sections) · the
form grid copied from another site's form scrambled 82707's own rows (Name | Email, Phone | Training interest): its
native rows are used now · hero, CTA and price buttons no longer wrap their text.

Known report notes (not page faults): `bad: /wp-admin/admin.php 404` is Forminator's signed-in "edit form" link (hidden
by the page CSS, absent for visitors) · `ogIsHero: false` only because Avada's lazy loading swaps the hero `src` for a
placeholder in the HTML; the og:image is the hero file (`21st-century-skills-course-taiwan-hero.webp`).

### Each section against its slice
*matches* = the slice's layout and look · *differs on purpose* = a rule, an answer or the live words decided it.

| # | Section | Slice | Verdict |
|---|---|---|---|
| 1 | Hero | T1a | **matches**: serif H1 left, photo right with 5 floating skill chips, red + teal-outline buttons, hand line, teal-tint 4-fact strip. *Differs on purpose:* live words and live buttons ("Enquire About This Course", "Explore Corporate Courses"), eyebrow "Corporate Training Course" (U23), no logo bar (U1), no stacked label (the hand line holds §1), photo framed with rounded corners instead of full-bleed. Chips sit in a row under the photo below 900 px |
| 2 | Glance | T1c header + T1b tiles | **matches**: H2 left, paragraphs right, big-icon tiles with serif titles. *Differs:* 3 tiles (Focus · Designed for · Outcomes), stacked label under the H2 (fills the space the short H2 leaves), each tile a tinted top strip (U29) |
| 3 | Why | Add (T6d cards) | **matches** the pastel cards; 4 live points, no named national goal (A4) |
| 4 | Challenges | T2b | **matches**: From → To pairs in white trays, tinted cards, arrow between. *Differs:* the live 6 pairs; the capability as a chip in the "To" card; pairs stack (arrow down) under 480 px |
| 5 | Outcomes | T2c | **matches**: 6 centred icon cards in a row (3×2 under 1100 px) and the teal banner. *Differs:* banner holds only its line (the mock-up's second sentence is not on the live page) |
| 6 | Apply | T4a | **matches**: 3-column table with the coloured situation icons and the tinted header row. *Differs:* the live 8 rows; IMG-02 in the header row (section map); each row becomes a card with small column labels under 640 px |
| 7 | Framework | T3a lower row | **matches**: 5 chevron cards in pastel tints. Under 1000 px they stack as downward chevrons |
| 8 | Curriculum | T3c (+ T3b header) | **matches**: white module cards with round solid icons and numbers on a pale tray, stacked label. *Differs:* 10 modules 5×2 (live, lines re-aligned), card band "View detailed agenda" (D8) |
| 9 | Scenarios | Add (T3d layout) | **matches** T3d: cards left, photo right (IMG-03), live 4 scenarios 2×2 with skill chips |
| 10 | Why choose | T6d | **matches**: 6 pastel reason cards, hand line. *Differs:* photo + the live intro paragraphs in a row above (section map); 3×2 under 1100 px |
| 11 | Audience | T2a | **matches**: photo top right, two tinted panels (green "Ideal for", coral "consider"), stacked label. *Differs:* "not the right fit" panel → the live "You may also consider…" goals; "Not sure…" card band |
| 12 | Prerequisites | T4c | **matches**: pastel cards with icon and title. *Differs:* 3 cards (Language card left out, A7) |
| 13 | Assessment | Add (T8a numbers) | **matches** the number bubbles; photo left (IMG-06), 4 cards 2×2 |
| 14 | Adapting for Taiwan | Add (T1c cards) | **matches** the pastel cards; photo left (IMG-07), 4 live points 2×2 |
| 15 | Customisation | T5b middle column | **matches**: one column card with a round-icon header and icon rows (6 options in 2 columns). *Differs:* card band → the Customized page, new tab (U18) |
| 16 | Formats | T5b left + right | **matches**: column cards with round-icon headers (3 delivery formats · facilitator matching) and the photo (IMG-08) as the third column |
| 17 | How participants learn | T3d cards | **matches**: 5 pastel cards in a row (3 + 2 under 1000 px). T3d's photo dropped (no slot) |
| 18 | Agenda | T5a + T4b bar | **matches**: two day cards with tinted headers, TIME / SESSION tables, sea break rows, peach lunch row, class-size bar. *Differs:* live sessions (day 2 split), "Module 01…10" labels, fixed break times; the day headers' small stacked words dropped |
| 19 | Resources | T5d + T5e | **matches**: pastel resource cards and the red notice bar. *Differs:* 5 live items, IMG-09 in the header row with the hand line under the intro |
| 20 | Pricing | T6a + T6b | **matches**: 4 white cards with round tinted icons, serif titles and prices, coloured buttons (teal, blue, amber, purple), discount bar, stacked label. *Differs:* USD 679.97 · 289.97 · 439.97 · 589.97 (DOMAIN.md), button "Request a quotation" (live); the live "Ready for a quotation?" band dropped (its button is on every card) |
| 21 | Evidence | Add (T6d cards) | **matches** the cards; photo left (IMG-10), 4 live points 2×2 |
| 22 | Reviews | T6c | *Differs on purpose:* 3 real reviews word for word (KJ FEM · SUSS full logo · Pulau Sambu, A6), no stars, no "Google / Verified Review" (Honesty); every logo in one equal 128×60 box; cards on a pale tray (U29); live heading and reviews-page line |
| 23 | FAQ | T7a | **matches**: two numbered columns with chevrons, all closed, stacked label. *Differs:* 10 FAQs (3 course + 7 live) |
| 24 | Top 6 courses | T7b | **matches**: 6 cards 3×2, icon tile overlapping the header, title, line, round arrow. *Differs:* tinted colour headers with a big faded icon instead of photos (A3), "Training course" tag, the 6 popular course pages (A5), live band "Looking for something else?" |
| 25 | Locations | T7c | **matches**: region cards with coloured pins left, the map right, hand line. *Differs:* the country's redrawn floating map with region pastels (A9) and its 5 regions / 17 places; the live "several teams or sites" ticks under the cards |
| 26 | CTA | T8b | **matches**: deep teal, IMG-11 fading in from the right (U27 smootherstep), serif white H2, red + white-outline buttons. *Differs:* no arrows (U32), no hand line (U21 sequence), the live 3 points as a numbered strip 01–03 along the bottom edge (U33) |
| 27 | Process | T8a | **matches**: 5 numbered cards with › in the gap (U26), stacked label; vertical under 1000 px |
| 28 | Get in touch | T8c | *Differs on purpose:* our Forminator form 82707 (rule 8) in a white card; the panel holds the live office, phone, email and hours (the mock-up's +886 phone, enquiry@ email and website dropped); panel exactly as tall as the form (U28) |
| — | Footer | T8c foot | the global KTI footer in-page, © 2026–2027; category links = hub tabs (DOMAIN.md) |

Needs fix: none found by the report or this comparison. Open for the user's review (Stage 3): the look as a whole.
