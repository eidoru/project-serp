# Mauritius · Leadership mother page · review notes

Signed off: 2026-12-08 (user: "I signed off the layout and tweaks. Proceed") · draft 31314 sha a2159650a00617f6 · live
7648 untouched, not pushed (the push waits for the user's "push to live").
Stage 4 skipped: 2026-12-08 (user: "No photo session", session *MP Leadership Training · 3 Photos*): the stand-ins stay
(22282 hero IMG-01 (22277 since Tweaks 5), 22293 local IMG-02, 22281 CTA backdrop BG-01); no image-prompts.md, no featured image. Nothing saved.
Settled at sign-off: nothing open (every round ended "Still open: nothing") · stand-ins → kept (Stage 4 skipped) · the
unused form 31313 stays in Forminator (deleting it needs the user's OK).
Pushed to live: 2026-12-08 (user: "Push to live") · draft 31314 sha a2159650a00617f6 → live 7648 (before: rawSha
c41f68241d8f92a4 = the backup); live keeps its title, slug and empty Yoast title; Yoast description + keyphrase set.
**Check** (`kti.report`, logged out, 320 / 375 / 768 / 1440 / 1920): HTTP 200, one H1, 10 FAQs closed, 50 links none bad,
meta description 132, ogIsHero, 3 stand-ins (kept), no form (by design); layout clean but the footer's 2 × 2 at 768 (on
purpose). The first fetch answered 522 (Cloudflare) and passed on a re-run.

## Tweaks 5 (2026-12-08) · session *MP Leadership Training · Tweaks 5* · draft 31314, sha 9fff32295cef536a

After Push 1: saved on the draft (live 7648 still a2159650a00617f6 until the next "push to live").
List (user, 1 item) and what changed:
1. *§1 hero: "Change the hero image with one that spans the section height and is high quality. The focus of the image
   should be seen as well."* → stand-in **22282** (`mauritius_corporate_hero`, 1672×941) → **22277**
   (`mauritius_collaborating_people_1920x1080`: three colleagues at a laptop, Le Morne behind; the sharpest people photo
   with a Mauritius backdrop in the library; 22279 is the corporate hub's hero). Alt text set. The photo now runs the
   section's full height, top edge to bottom edge, behind the right of the four fact tiles (they sit above it, z-index 2):
   `.mu-hero__ph` is placed on `.klw-wrap` (not `.mu-hero__top`), `bottom:-24px`. Focus: `object-position:72% 35%`
   (the man and the woman on the right clear of the left fade); at ≤1199px (2×2 tiles, a narrow tall strip) `50% 35%`, so
   the man's face stays in view. The inline focus style moved into the CSS. Two saves: a2159650a00617f6 →
   403ea0fcc2812496 → **9fff32295cef536a**, Elementor flushed after each.
**Check** (`kti.report`, signed in, 320 / 375 / 768 / 1440 / 1920): one H1, 10 FAQs closed, no sideways scroll, nothing
too wide, no spill, no heading over a photo; hero slot 691×582 at 1440, 914×582 at 1920, 369×757 at 768 (hidden ≤767px,
as before); og:image = the new hero; 50 links, one 522 (Cloudflare) re-checked 200; 768's footer 2×2 flags are on purpose.
Learned: one-off (this page's photo). The full-height hero is this page's look → `DESIGN.md`.
Still open: nothing.
**Push 2** (2026-12-08, user: "Push to live"): draft 9fff32295cef536a → live 7648 (rawSha a2159650a00617f6 → 9fff32295cef536a),
flushed, Yoast kept; logged-out `kti.report` clean at 5 widths, 50 links none bad, og:image = the new hero. Draft 31314
then moved to the trash (user: *"Move the draft to trash after pushing to live"*; restorable): later rounds edit live 7648.

## Tweaks 4 (2026-12-08) · session *MP Leadership Training · Tweaks 4* · draft 31314, sha b7c79e5cc9dd38b5

List (user, 7 items) and what changed:
1. *General: "don't put card bands in adjacent sections … make sure it is 2-3 sections apart"* → card bands stay in §3
   problems, §9 skills, §13 formats and §20 FAQ (the mock-ups' own bands, plus the FAQ's); §10 applications, §14
   standard vs customised and §15 facilitators lost theirs: the band's words and button now sit in a plain centred row
   (bold lead-in, the line, a navy outline button; full-width button on phones). Gaps: 5, 3 and 6 sections between bands.
2. *General: "add the sitewide kti footer"* → as the lunch mother page on this site: the global KTI footer in the page
   (`kti_starter.site_footer`, blue accent `#1554C9`, the course categories to the corporate hub's tabs), the site's
   one-line footer (`#colophon`) hidden on this page only; the site-wide footer is untouched. `data-site-footer` gone.
3. *§1 hero: "Don't add fade at the bottom of the hero image"* → the bottom fade is gone; the left fade stays.
4. *§12 delivery: "Reduce the check list from 7 to 6"* → "Clear recommendations" removed (the steps' "Recommend suitable
   options" says it); two rows of three.
5. *§13 formats: "Redesign the header row in the table"* → **3 options** on the draft, one under the other: *Option A ·
   navy header bar* (white labels, tinted icons, a coral rule under it) · *Option B · colour-coded column heads* (each
   column's colour as a top bar and a light tint, small capitals) · *Option C · tinted label pills* (a pill per column
   on white, a navy rule under the row). Labels left-aligned with their column in all three. Phones show no header row
   (cards with labels), as before. **Pick one** next round.
6. *§17 practice: "Remove the rounded border and span the page width"* → done, and for every tinted section: shared rule
   U38 (Portugal, 2026-12-08) says floating rounded panels are fixed at the page's next tweak round, so all the
   `klw-sec--tint` sections now run edge to edge with square corners (the bands' corners: see the follow-up).
7. *§17: "Replace the image in klw card with SVG icon"* → each card's photo is now a tinted head with the sector's icon
   tile (factory, layers, sprout) and the sector name; IMG-03…05 leave the page (3 stand-ins left: hero, local, CTA).

Saved: builder → `kti.elPut` 1d2c8e8a0c488f24 → 0b203c55d9ecfff1 (items 1–7, §17 only for item 6) → **b7c79e5cc9dd38b5**
(U38 on every tinted section).
**Check:** `kti.report` (preview, signed in) at 320 / 375 / 768 / 1440 / 1920: no findings but the footer's 2 × 2 at 768
(`deadSpace` / `textStarts .ml-fgrid`: columns of different lengths, on purpose, as the lunch mother page); 50 links,
none bad; 10 FAQs closed; one H1. Looked at: hero, the three header options, §17, the footer, a plain action row.

Written down: `DESIGN.md` (bands, footer, hero, §12, §17, panels); `section-map.md` (§17 photos gone);
`products/motherpages-leadership/rules/leadership-checklist.md` (card bands never in adjacent sections);
`shared/rules/design-rules.md` U39 (card bands 2–3 sections apart; the plain row instead). One-off: items 3, 4, 7.

Follow-up (user, 2026-12-08: *"Option B for Programme formats. Also, all card bands should have rounded corners."*):
formats keep **option B** (colour-coded column heads); A, C and the labels removed. Card bands rounded, 16px (12px
inside), as U38 now says (changed the same day in the Portugal session); the tinted sections stay square, edge to edge.
`kti.elPut` b7c79e5cc9dd38b5 → ee26b6ed66c1a5a6 → **a2159650a00617f6**; `kti.report` clean at 5 widths (the footer's 2 × 2 at 768 on purpose); 31 links timed out (522) in the burst and all answered 200 on a re-check.

Still open: nothing.

## Tweaks 3 (2026-12-04) · session *MP Leadership Training · Tweaks 2* (the same session) · draft 31314, sha 6cf6ec9a20954b2c

List (user, 3 items) and what changed:
1. *Pathways (photo): "each row must have fixed row heights so it looks consistent"* → every course row is 60px (one-
   and two-line names alike); at ≤1150px, where three columns get narrow, the level chip sits under the name and every
   row is 84px. Measured at 10 widths (320–1920): one height each, nothing overflows.
2. *"Redesign 'Compare popular courses'"* → the table is gone; **3 options** on the draft, one under the other:
   *Option A · course cards side by side* (a coloured top edge, tinted head with level + name, the three answers as
   labelled blocks, rows shared) · *Option B · on the level track* (a Foundation · Intermediate · Advanced bar spanning
   its courses; each card leads with "Choose it when…", then purpose and best for) · *Option C · one strip per course*
   (the table turned: a course per row, the three answers across under column labels). Each stacks on tablets and
   phones. **Pick one** next round.
3. *"Just remove ul.mu-serv"* → the CTA's four service points removed (the checklist lists them; the user's word wins
   on this page).

Saved: builder → `kti.elPut` 6c047825c6406655 → **6cf6ec9a20954b2c** (the first try met the "not signed in" hiccup right
after the bridge hand-off again; a second call went through).
**Check:** `kti.report` (preview, signed in) at 320 / 375 / 768 / 1440 / 1920: no findings, 47 links 200, 10 FAQs closed.

Written down: `DESIGN.md` (§6, §7, §21). One-off: all three items.

Follow-up (user, 2026-12-08: *"Keep option A"*): compare keeps **option A** (four course cards side by side); B, C and
the option labels removed. The first save met a few minutes' outage of the site (no answer from mauritius. and nigeria.
knowlesti.com), after which the sign-in was gone; the user signed in again. `kti.elPut` 6cf6ec9a20954b2c →
**1d2c8e8a0c488f24**; `kti.report` clean at 5 widths, 47 links 200.

Still open: nothing.

## Tweaks 2 (2026-12-04) · session *MP Leadership Training · Tweaks 2* · draft 31314, sha 6ea984573de66e85

List (user, 4 items) and what changed:
1. *"The row headers should not have an icon, and make them have a fixed size so each cell are aligned"* → the four
   course heads of the compare table lose their icons and share one fixed height (84px; 96px at ≤1000px), so every head
   pill lines up; the phone cards lose their icons too.
2. *"Fix the image placement in Built for the Mauritius business context"* → the stand-in photo framed on the three
   people (`object-position` 40% 35% → 96% 45%), not the mountain.
3. *"CTA buttons in one line … redesign ul.mu-serv"* → the buttons on one line (the button row may run wider than the copy
   column; wraps only under 768px). The service points: **3 options** on the draft, headed *Option A · glass tiles*,
   *Option B · strip across the band* (the mock-up's), *Option C · two columns*. **Pick one** next round.
4. *"You might be overfitting the design … Nigeria, Seychelles, and Mauritius now seem to have very similar sections"* →
   four of the starter's own components redrawn from the Mauritius mock-ups: the tinted sections become the mock-ups'
   **rounded floating panels**; §4 featured → the mock-up's **light cards** (no navy banner); §8 journey → **five numbered
   step cards across** with the outcomes under them; §12 delivery → an **open timeline on the five-colour line**. The
   section set and order stay (the checklist), and so does the FAQ (Tweaks 1).

Also: the local cards' first line lengthened ("…scenarios and examples drawn from Mauritian workplaces", U14) and the
cards' rows sized by their content at ≤1000px (the narrower panel left an empty foot at 768).
Saved: the builder changed and re-pasted with `kti.elPut` (the saved page was the builder's own output):
b2e33914b09f5ce2 → 347a2a79498cd563 → e81c6c2d293dfa78 → **6ea984573de66e85** (two follow-ups for the narrow widths).
**Check:** `kti.report` (preview, signed in) at 320 / 375 / 768 / 1440 / 1920: no findings; 10 FAQs closed; the one
link the sweep met with Cloudflare 522 was 200 on a second check.

Written down (say "no, one-off" to undo any):
- `products/motherpages-leadership/LEADERSHIP-PAGE.md` → Reference page: **each domain its own sections**: the starter
  gives the finish, the mock-ups give each section's shapes; redraw the starter's own components (navy-banner featured
  cards, journey rows, delivery panel) where the mock-up draws something else.
- `DESIGN.md`: the Tweaks 2 looks (panels, §4, §7, §8, §11, §12, §21).
- One-off: the compare head height, the photo framing, the CTA button row.

Follow-up (user: *"C"*): the service points keep **option C** (two columns of ringed icons under a thin rule); options
A and B and the option labels removed. `kti.elPut` 6ea984573de66e85 → **6c047825c6406655**; layout clean at 5 widths.

Still open: nothing.

## Tweaks 1 (2026-12-04) · session *MP Leadership Training · 2 Build + review* · draft 31314, sha b2e33914b09f5ce2

List (user, 7 items) and what changed:
1. *"Change the layout of section#ml-what"* → copy left, **2×2 capability cards** right (number, icon, title, a line,
   coloured top edge), the 6 facts as **one strip of six** below (3 + 3 at ≤1000px, 2 columns on phones), the
   course-count link under it.
2. *"…Increase the header for 'We need better accountability' to two lines"* → "We need better accountability across
   our teams." The same gap was in §18 insights: "Lead resilient, adaptable teams" and "Develop your future leaders"
   now take two lines like the rest of their row. Checked at 1440: no title-to-line gap over 16px left on the page.
3. *Card bands' upper-left corner design* → removed from every band and from the CTA (no replacement: the navy band,
   outlined icon and coral button stay).
4. *Compare: remove the row-head icons, a fixed height* → plain tinted row heads that fill their cell; every body row
   118px (the tallest, "Best for", needs 116px at 1440).
5. *Outcomes checklist fills the card* → the six ticks are boxed rows sharing the card's height (17px foot = its padding).
6. *Fix the "Built for the Mauritius business context" layout; too many locations* → the heading across the top, then
   photo | 4 cards + the 44 / 33 tiles (photo 415px = the column, U13); the 33 places → **10 main towns as chips + "+ 23
   more places"** (the 33-place tile and the FAQ answer keep the full count).
7. *FAQ: the previous mother pages' design, 2 columns of 5* → the starter's two columns of five, numbered, closed, one
   open at a time; the group list dropped (the mock-up's groups only set the order); "Still have a question?" band kept.

Saved: the builder changed and re-pasted with `kti.elPut` (the saved page was the builder's own output, no hand edits):
3e82a8623cfacf0c → a4d1df06db6e03c1 → **b2e33914b09f5ce2** (the second save for the insight titles and the row height).
**Check:** `kti.report` (preview, signed in) at 320 / 375 / 768 / 1440 / 1920: no findings; 10 FAQs closed; the links
the sweep met with Cloudflare 522 (8, all fetched at once) each 200 when fetched one by one.

Written down (say "no, one-off" to undo any):
- `shared/rules/design-rules.md` U14: a title that keeps one line among two-line titles gets lengthened to two lines.
- `products/motherpages-leadership/LEADERSHIP-PAGE.md` → FAQ: always the starter's two columns of five, whatever the
  mock-up's FAQ layout.
- `DESIGN.md`: no corner swooshes; the new looks of §2, §7, §8, §11, §20. `section-map.md` §11 and §20: the changes.
- One-off: the compare row heights, the outcomes fill.

Still open: nothing.

## Stage 2 build (2026-12-04) · session *MP Leadership Training · 2 Build* · draft 31314, sha 3e82a8623cfacf0c

Built from the starter (`products/motherpages-leadership/tools/starter-build.py`) as the approved section map says: the
mock-ups give each section's layout, the starter gives the finish (fonts, cards, bands, tables, FAQ) in the Mauritius
palette (`DESIGN.md`). No form and no enquiry section: the 7 enquiry buttons (§1, §3, §10, §13, §15, §20, §21) open
`/contact/` in a new tab. Stand-in photos in all 6 slots. Every section has an eyebrow (section map: "eyebrow + H2"),
which the mock-ups do not show.

**Check:** `kti.report` on the preview link (signed in) at 320 / 375 / 768 / 1440 / 1920: one H1, 10 FAQs closed, no
sideways scroll, nothing too wide, no spill, nothing out of its box, no dead space, text starts level, no heading over a
photo, 24px section padding everywhere, 47 links 200, Yoast title + 132-character description. The first report found
3 card rows with uneven text starts and a tight compare table at 768: fixed (audit row 5). The job guide's catalogue
filter check (`.kaf-fb` / `.kaf-list`) does not apply: this page's catalogue is the mock-up's accordion, with no filter.

### Each section against its mock-up slice
| § | Slice | Verdict | Note |
|---|---|---|---|
| 1 Hero | 1-s01 | matches · differs on purpose | light hero, copy left, photo right fading in (U27), 4 tiles below; tiles show the real facts (44 courses, not 20); the "Trusted by 500+ organisations" line dropped (Q2); no arrows in the buttons (U32) |
| 2 What is | 1-s01/02 | matches | the 3 paragraphs left; 4 capability tiles and 6 facts right; the course link says 44 courses across 9 areas (mock-up 6); duration half a day to 5 days (the real range) |
| 3 Problems | 1-s02 | matches | 6 cards, each linking a real course (the course name is the link text); band with Get a recommendation |
| 4 Featured | 2-s01 | differs on purpose | the starter's compact card: a navy banner with the course's icon on the left (the mock-up: a tinted icon tile); tags and audiences as the mock-up; lines from the catalogue; Le Morne backdrop dropped (U22/U24) |
| 5 Catalogue | 2-s01/02 | matches · differs on purpose | the mock-up's accordion (first area open, one at a time, cards 4 across); the real 9 areas and 44 courses (the mock-up's 6 areas and 47 are invented) |
| 6 Pathways | 2-s02 | matches · differs on purpose | 3 paths, 3 numbered real courses with level chips, the level guide bar; "New and transitioning managers" → **"New managers"** (U14: the one title that wrapped) |
| 7 Compare | 3-s01/02 | matches | the mock-up's table; phones: 4 stacked cards; levels from the catalogue (Building Your Leadership Identity: Foundation, mock-up Intermediate) |
| 8 Journey | 3-s03 | differs on purpose | the 5 steps as rows beside the outcomes (U26: five cards across beside the outcomes would be under ~170px); outcomes 6 (mock-up 5 + "Make better, faster decisions"), introduced as what the training aims for |
| 9 Skills | 3-s04 | matches · differs on purpose | 6 cards in a row; "Stage 1–6" → level chips; the band gets a button (Explore leadership courses, D8/U34) |
| 10 Applications | 4-s01/02 | matches · differs on purpose | 6 cards with ticks; the lone "Discuss your use cases" button sits in a card band (D8); the header backdrop dropped |
| 11 Local | 4-s03 | matches · differs on purpose | photo left (as tall as the column), 4 cards + 2 fact tiles right; tiles 44 courses / 33 places (not 1,000+ / 30+, Q2); "Industry-relevant examples" → **"Real-world examples"** (U14); "Local facilitators" → Experienced facilitators (Q3); the full list of the 33 places under it (Q12) |
| 12 Delivery | 4-s03 | differs on purpose | the 5 steps as the starter's full-width panel with "What you can expect" (7 items) below, not beside (U26: too narrow beside it); "Measurable impact" → "Focus on application" |
| 13 Formats | 5-s01/02 | matches | the mock-up's table, coloured delivery chips, a tick per benefit, no prices; band with Get a format recommendation |
| 14 Standard vs customised | 5-s03 | matches · differs on purpose | the 2 lists and the 5 chips (each with a line, the starter's); the button sits in a card band (D8), not beside the chips |
| 15 Facilitators | 5-s04 | matches · differs on purpose | 6 cards; the closing line becomes a card band with Find the right facilitator (D8) |
| 16 Testimonials | 6-s01/02 | differs on purpose | the 3 real knowlesti.sg reviews word for word, logo + organisation (Q4); stats 500+ / 50,000+ / 98% dropped (Q2); backdrop dropped |
| 17 Practice | 6-s02/03 | matches · differs on purpose | 3 cards with photo and sector tag; written as example programmes: no head counts, no results claimed (Q6) |
| 18 Insights | 6-s03 | matches | 5 cards, no links |
| 19 Related | 7-s01/02 | matches · differs on purpose | 6 cards, each opening the corporate hub's nearest tab (named in the link); the brochure band dropped (Q7) |
| 20 FAQ | 7-s02/03 | matches · differs on purpose | the 4 groups left (jump links), all 10 questions right under their group labels, closed, one open at a time; "Still have a question?" as a card band |
| 21 CTA | 7-s04 | differs on purpose | the starter's range band: copy left, the landscape right fading in (a heading over a photo is checked against, U16 no overlay), the mock-up's 3 points and 4 service points; buttons without arrows (U32) |
| 22 Footer | 7-s04 | differs on purpose | the site's own footer (Q8) |

### Still open
- Nothing from the section map: every question was settled at its approval (2026-12-04).
- Photos: 6 stand-ins (hero 22282, local 22293, practice 22279 / 22289 / 22290, CTA 22281) until Stage 4.

## Stage 4 reopened (2026-12-14) · session *MP Leadership Training · 3 Photos*
User: *"Start photo session"* (the 2026-12-08 skip is withdrawn; Status back to `built 2026-12-08 (live, pushed)` until
the photos are in). The draft 31314 is in the trash, so the photos go on **live 7648** (sha 9fff32295cef536a, checked).
Slots (`kti.slotsAt`, 820–2560 px, w×h ratio): IMG-01 hero 0.52 (820) · 1.19 (1440) · 2.11 (2560), fade clear from 55%
of the slot, focus 72% 35% (50% 35% ≤1199px) → 3:2, 2400×1600 · IMG-02 local 1.50 (820) · 0.87 (1024) · 1.34 (≥1280),
rounded card → 4:3, 1600×1200 · BG-01 CTA 0.92 (820) · 1.53 (1440) · 2.71 (2560), clear from 60%, navy tint to 76% →
16:9, 2400×1350. `image-prompts.md` written (3 blocks, every person new: the mock-ups repeat one woman; no flip chart).
**At the swap:** IMG-02's inline `object-position:96% 45%` (set for stand-in 22293) → `50% 45%` in the same round
(the prompt places the people for a centred crop); BG-01 gets a real alt (a decorative `(empty)` label would be saved
as the alt text). Nothing saved on the site this session.
Still open: nothing (the next step is the user's: generate, upload, then "images uploaded").

## Stage 4 photos in (2026-12-14) · same session
User: *"I've uploaded the images."* `check-photos.py`: the 3 files right (names with image code `14qzhy`, `.webp`, exact
sizes, under 400 KB); its only error is an old untracked `countries/Taiwan/map/taiwan-map-preview.png` (not this job's,
left alone). One upload each: hero 31542, local 31541, CTA 31543. `kti.finalPhotos(7648, 'kti:mauritius-motherpages-leadership-images')`
on live 7648: 9fff32295cef536a → 223058ef122536fe (3 swapped, Media Library alt text set, featured image = 31542,
no stand-ins left, flushed), then IMG-02 `object-position:96% 45%` → `50% 45%` (`kti.edit`) → **cf0fba4d39876450**.
**Final check** (`kti.report`, logged out, 320 / 375 / 768 / 1440 / 1920): one H1, 10 FAQs closed, no stand-ins or
placeholders, contact@knowlesti.sg only, meta description 132, `ogIsHero` (the new hero), 50 links: one 522 (the 5-day
mastery course) re-checked 200; 768: the footer's 2×2 grid (on purpose since the push). Stage 4 done; Status `done 2026-12-14`.
Still open: nothing.
