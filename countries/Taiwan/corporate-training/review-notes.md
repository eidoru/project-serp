# Review notes: Taiwan · Corporate Training Course page (special run, test draft 82720)

Signed off: 2026-12-01 (user: "layout signed off. Please push this to the live web. Afterwards, delete the draft page.") — the final draft (sha d04101072cfe9e01) saved over the live page 82163 (first paste, `kti.put … {wrap: true, expectRaw: 8961758331bc55bb}`); live check logged out clean (HTTP 200, 1 H1, 0 bad links, 10 FAQs closed, form 82707 + reCAPTCHA, SEO title = H1, layout clean at 5 widths); draft 82720 moved to the trash.

## After the sign-off · 2026-12-01 · live (sha d04101072cfe9e01 → 9a080e9cfa7701a1 → bb7d47cced90e03a → 3d2c3d6a547d99c2 → 4733e9e0cb5aef34)
- **Form** (user: "You forgot to include the country specific contact prefix in the Contact Number form field", then "use the
  other forms from our different Corporate domains? I don't like that it brought back the Training Interest form field", then
  "use the enquiry form that I used in India? Just import the form details"): now **82780** = India's course form 82396
  exported, localised (Taiwan, `tw`, +886, subject, From) and imported; `check-form.py` OK. Stopgaps 82775 (82707 with a phone
  field) and 82778 (course copy of 82723) were live briefly; they and 82707 are off the page, left in Forminator.
- **Hero facts**: "Delivered across Taiwan" back in full; title 14.5px, tile 40px, padding 12px; 4 across from a 1080px column
  (2×2 below); measured: no overflow at 1440.
- **Why it matters**: point 1 line → "Build the transferable skills Taiwan's organisations need as technology changes."; point 4
  line → "Invest in your people and strengthen your organisation for the years ahead." (3 lines each); point 4 title →
  "Creating lasting impact for your team" (2 lines, like the others). Measured at 1440.
- Live report logged out after each save: HTTP 200, 1 H1, form + reCAPTCHA, no bad links, layout clean at 5 widths.

Special run (user, 2026-12-01): the live page 82163 keeps its words, facts, photos and map; the mock-ups give the look;
every save goes to the **draft test page 82720** (`DOMAIN.md` → Test draft page), never to 82163.

## Round 7d · hero facts wording · 2026-12-01 · draft saved (sha 3906be8c5d2b80c5 → d04101072cfe9e01)
User: the strip still looks odd from the wrapping; "Can we try reducing the font size?" Measured: at 1440 each fact is 254px,
and even at 12px two texts wrapped. User chose shorter wording: the strip uses `hero_facts_short` (course facts) at 15/13px with
a 44px tile, every text `nowrap` and under 160px: "2 days / In-person or virtual" · "1 to 25 participants / Small, focused
groups" · "Real-world results / Applied from day one" · "Across Taiwan / Onsite, virtual or a venue". The glance chips and
the contact card keep the live wording. Measured: no overflow, 4 × 254px; report clean at 5 widths.

## Round 7c · hero facts fix · 2026-12-01 · draft saved (sha 0a9a7cbc3dbd9ce7 → d07ad136e4461ce0 → 3906be8c5d2b80c5)
User: "The hero facts strip looks ugly … The icons don't even align in the icon holder." Cause: leftover rules from Tweaks 5–6
(`.ctc-fact>span{display:block}` and `{padding-left:36px}`) also hit the icon tile (a span), pushing the glyph off-centre.
Removed; the tile is centred (glyph offset 0, 0 measured on all four), sits centred beside its title and line, and each title
sits on its line (single-line titles no longer float above a gap); the lines stay level. Report clean at 5 widths.

## Round 7b · Tweaks 7 follow-up · 2026-12-01 · draft saved (sha 397fa4574c1b407f → 9c9ae5d9b3d30d79 → 0a9a7cbc3dbd9ce7)
- CTA lines 01 / 02 shortened to exactly 2 lines (measured at 1440 and 1920; the first wording ran to 3).
- **Hero facts strip back to the other domains' pattern** (user: "Please don't make a brand new design for the facts strip in
  the Hero section. Follow what the facts strip look like in other domains."): a full-width deep-green bar, 4 equal facts with
  a solid colour icon tile left, white title and line, thin dividers, 2×2 below a 900px column; titles and lines on shared
  rows (measured: 254px each, line tops equal). Report clean at 5 widths. Learned → `products/corporate-training/COURSE-PAGE.md`.

## Round 7 · Tweaks 7 · 2026-12-01 · draft saved (sha a05b04b055ac8ac1 → 397fa4574c1b407f)
**The list (user):** 1 redesign the hero facts · 2 Why it matters: header left-aligned · 3 CTA strip: more text, 01 and 02 on
two lines.
| # | What changed |
|---|---|
| 1 | 4 equal white cards on the mint strip (the live page's fact cards): icon tile left across both rows, title and line on shared rows (subgrid), so the lines start level |
| 2 | the header is left-aligned again (the panel of 4 columns stays) |
| 3 | new words (recorded in the course facts), measured to 2 lines at 1440 and 1920: 01 "Build in-demand skills for today and tomorrow, ready to use at work." · 02 "Turn learning into measurable impact on everyday performance and results." (a first, longer wording ran to 3 lines; sha 397fa4574c1b407f → see audit row 14) |

## Round 6 · Tweaks 6 · 2026-12-01 · draft saved (sha adb23cd1445d081d → a05b04b055ac8ac1)
**The list (user):** 1 hero facts equally sized, wrapping allowed but aligned · 2 redesign the whole course snapshot ·
3 redesign Why it matters · 4 the CTA strip not in cards.
| # | What changed |
|---|---|
| 1 | 4 equal columns from a 900px column; each fact's title and line on shared rows (subgrid), so the lines start level when a title wraps (measured: 230px each, line tops equal at 1440) |
| 2 | label, H2 and the lead paragraph left; one white card right: the 3 fact chips on a pale top bar, then Focus · Designed for · Outcomes rows |
| 3 | a centred header; the 4 points in one white panel of 4 columns with dividers (round icon, title, line) |
| 4 | no boxes: amber numbers, title and line in three columns divided by thin lines on the dark strip |

`kti.report` (preview, signed in, 5 widths): clean. Learned: one-off.

## Round 5b · Tweaks 5 follow-up · 2026-12-01 · draft saved (sha 4878ecf33ff57830 → adb23cd1445d081d)
**The list (user):** the hero facts equally distant · redesign the snapshot's answer sentence ("Participants practise…").
| # | What changed |
|---|---|
| 1 | from a 1060px column the 4 facts sit with equal gaps between them (space-between, the dividers and their uneven padding removed) |
| 2 | the pills are gone: the answer joins the intro as one lead paragraph |

## Round 5 · Tweaks 5 · 2026-12-01 · draft saved (sha 9bce485e306a1b5c → 4878ecf33ff57830)
**The list (user):** 1 hero facts: "Onsite, live virtual or at an arranged venue" must not wrap · 2 redesign the takeaway line
(`ctc-lead__a`) in the course snapshot · 3 no borders on the CTA strip boxes.

| # | What changed |
|---|---|
| 1 | each fact is now a small 26px icon tile beside its title with the line under both, so a fact is only as wide as its longer text (measured: 980 of 1015px at 1440); titles and lines `nowrap` from a 1060px column, 2×2 below |
| 2 | no box: one sentence at 17px with the five skills as inline colour pills (the words unchanged) |
| 3 | the boxes keep their faint fill, no border |

`kti.report` (preview, signed in, 5 widths): clean (a first run in the hidden pane lost three frames to throttling; rerun
with a set viewport). Learned: one-off.

## Round 4 · Tweaks 4 · 2026-12-01 · draft saved (sha 480ccb6a882bc827 → 2ad8822f4770e726 → d8e4f6a6dcac7707 → 9bce485e306a1b5c)
**The list (user), numbered here:** 1 hero facts: "Practical skills for real results" wraps · 2 the two intro texts in the
snapshot · 3 redesign Why it matters (not the open columns) · 4 challenges: the arrows sit differently per row · 5 the
situation list layout · 6 redesign the framework (not the stairs) · 7 no agenda name wraps · 8 the reviews-page line under
"Real feedback. Real impact." · 9 course cards: descriptions placed differently by title wraps · 10 redesign the CTA strip ·
11 bring back the strip's short lines.

| # | What changed |
|---|---|
| 1 | from a 1060px column the 4 facts take auto widths (titles `nowrap`): all four titles on one line at 1440 and 1920; 2×2 below |
| 2 | the intro is a 19px lead; the answer is a takeaway line in a white box with a teal rule and tick |
| 3 | a plain header left; the 4 points right as a divided list with round colour icons |
| 4 | the middle column is a 3-part grid (arrow · pill · arrow): the arrows sit at the same place on every row, the pill centred between |
| 5 | IMG-02 back in the header row; the 8 situations as 4×2 cards (icon, situation, skills), titles on a shared row (subgrid), so every line starts level |
| 6 | a road: 5 round icon stops on one line, number, title (two-line box), line under each, no boxes; a vertical road on narrow columns |
| 7 | session names `nowrap`; day cards side by side from a 1090px column (stacked below); module rows show the module name with a "Module 10" tag (the day 2 action-plan suffix dropped from the row: module 10's own line says it), scenario rows "Managing a difficult conversation" / "Solving a business challenge" with a "Scenario practice" tag. Measured: no row overflows or wraps at 1440 |
| 8 | the line is the section's intro now |
| 9 | each card's header, title, line and footer sit on shared rows (subgrid): lines start level; footer "View course" + round arrow |
| 10, 11 | three translucent boxes, each with an amber outlined number, the title and its short line (94px at 1440) |

`kti.report` (preview, signed in, 5 widths): clean after each save. **Learned:** U14 now covers descriptions (titles share a
row height) → `shared/rules/design-rules.md`; agenda names never wrap → `products/corporate-training/COURSE-PAGE.md` →
Stage 2. Say "one-off" for either to keep it to Taiwan.

## Round 3 · Tweaks 3 · 2026-12-01 · draft saved (sha 0dee3828d5da1dcd → 59991351e1a27342 → 480ccb6a882bc827)
**The list (user), numbered here:** 1 hero facts held to the content width · 2 redesign the course snapshot (heading wraps too
much) · 3 redesign Why it matters (no header and description inside a card) · 4 redesign challenges → outcomes (not a card
grid) · 5 redesign Where these skills make a difference (too dense) · 6 redesign the framework (no solid green) ·
7 prerequisites: "Foundation to intermediate" wraps and the descriptions sit unevenly · 8 day 1 as many agenda items as
day 2 · 9 redesign the course cards, three per row · 10 lower CTA strip.

| # | What changed |
|---|---|
| 1 | the list already sat in the 1240px content column; it spread as a 2×2 across it below 1250px. Now one row of 4 inside the content width from a 900px column (text may wrap, top-aligned; U30's no-wrap rule set aside here), 2×2 below |
| 2 | the H2 runs full width (2 lines), the two paragraphs side by side under it, then the fact sheet |
| 3 | a plain header; the 4 points as open columns under a colour rule (icon tile, faint number, title, line), no boxes |
| 4 | one comparison: a red challenge column and a green result column, row by row, the capability pill between them with arrows; stacked red → pill → green on phones |
| 5 | photo left; one white list of the 8 situations (icon, situation, the skills it calls on); the example outcomes dropped |
| 6 | five tinted steps rising left to right (each 30px taller), a colour top rule, icon tile, faint number, title, line |
| 7 | the large answer keeps a two-line box from a 760px column, so the three descriptions start level |
| 8 | day 1 now has 8 items on day 2's time grid: module 2 10:45–11:30, "Scenario practice: managing a difficult conversation" 11:30–12:15, module 4 15:00–16:00, "Scenario practice: solving a business challenge" 16:00–16:45, wrap-up 16:45–17:00 (the two practices are the §9 scenarios). Course facts updated in `section-map.md` |
| 9 | 3 per row from a 760px column; the mock-up's card body: icon tile overlapping the tinted header, title + line, round arrow at the right |
| 10 | the cause of rounds 1–3: the CTA's `.ctc-wrap` padding (64 / 48px) also hit the strip's list (it is a `.ctc-wrap` too): now `.ctc-s-cta>.ctc-wrap`. Strip 139 → 45px; titles only (the short lines dropped) |

`kti.report` (preview, signed in, 5 widths): clean after both saves; 1 H1, 10 FAQs closed, form 82707, 10 modules in the
agenda (16 sessions), 4 prices, 3 reviews, 15 pins. **Learned:** one-off (this page's layout); the CTA strip bug was my own.
Open, with its default: the CTA strip shows the titles only; say "strip lines back" to restore the short lines (it would
stay under about 60px now that the padding bug is gone).

## Round 2 · Tweaks 2 · 2026-12-01 · draft saved (sha c15bc467b8d19f2f → 0dee3828d5da1dcd)
(Tweaks 1 and 2 both ran in the session "Course Page · Tweaks 2".) **The list (user), numbered here:** 0 keep Merriweather ·
1 hero: blank white bar at the top, lower hero, strip closer to the buttons · 2 remove the taglines in all sections ·
3 redesign the course snapshot (left side has too much space) · 4 "Delivered across Taiwan" must not wrap in the glance card ·
5 redesign Why it matters · 6 redesign challenges → outcomes · 7 a card band only with a button (outcomes) · 8 a better design
for Where these skills make a difference · 9 redesign the framework · 10 remove the second paragraph in Why organisations
choose · 11 better prerequisite cards · 12 customisation icons: black on green · 13 one icon glyph colour everywhere ·
14 redesign pricing · 15 lower CTA strip · 16 redesign the process cards · 17 the contact aside still has white space: add an
image, as the live page.

| # | What changed |
|---|---|
| 0 | Merriweather 700 kept |
| 1 | the "bar" was the hero's 76px of empty space above the label (left half white, the photo starting at the top): 44px now, 32px under the buttons, the facts strip 12px padding; the hero is about 200px lower |
| 2 | the stacked spaced-capital side labels (§2, 8, 11, 20, 23, 27) removed: no taglines of any kind are left |
| 3, 4 | label + H2 left, the paragraphs right; the "Course at a glance" sheet spans the width: the 3 fact chips sit on its header line (no wrap), Focus · Designed for · Outcomes in 3 columns |
| 5 | one panel: deep-green side (label, H2, intro), white side with the 4 points as icon rows |
| 6 | 6 cards 3×2: tinted challenge header → capability pill → green-tick result |
| 7 | the banner is now a centred serif statement between two teal hairlines (U34) |
| 8 | photo left; the 8 situations as cards 2×4 right, filling its height (situation, how the skills help, example outcome) |
| 9 | one deep-green panel with 5 numbered columns (amber number, icon tile, white text) |
| 10 | only "We help organisations across Taiwan build…" kept |
| 11 | tinted header (icon + uppercase label), the short answer in serif ("None required", "Foundation to intermediate", "Bring real examples", said from the live lines), the live line |
| 12, 13 | the customisation card's amber colour had set dark glyphs on its teal tiles: white now; amber darkened to `#C47D08` so every solid tile carries a white glyph (U35) |
| 14 | one price table of 4 columns with a colour bar, icon + serif title, line, USD price, unit; the discount band with "Request a quotation" |
| 15 | strip 10px padding, title and line on one line (about 45px high) |
| 16 | 5 numbered stops on a teal rail with a tinted card under each (U26); vertical on narrow columns |
| 17 | IMG-12 = the live page's §28 photo (Taichung, Media 82703) fills the top of the contact card; the rows sit compact under the "Contact us" bar; card = form height (767px at 1440, U28) |

`kti.report` (preview, signed in, 5 widths): clean; 1 H1, 10 FAQs closed, form 82707 + reCAPTCHA, 10 modules in the agenda,
4 prices, 3 reviews, 15 pins. Saved as the builder's output, sha checked.
**Learned:** U34 (a band only where there is a button) and U35 (one glyph colour per icon set: white, darken light accents)
→ `shared/rules/design-rules.md` (the user said them as general rules; say "one-off" to keep them to Taiwan). Taiwan's look
→ `DESIGN.md`; IMG-12 → `section-map.md` and `DOMAIN.md`.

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
