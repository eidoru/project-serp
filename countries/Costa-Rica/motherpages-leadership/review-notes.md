# Costa Rica · Leadership mother page · review notes

Signed off: 2026-12-16 (user: "Costa Rica — signed off") · draft 11209 sha **2013e6e3774ac2ee** (Tweaks 7) · live 7330 untouched
(rawSha 3485c05c2354718c = the backup), not pushed: the push waits for the user's "push to live".
Settled at sign-off: stand-in photos (8222, 8227, 8228, also on the 21st Century Skills course page) → kept until Stage 4 ·
Yoast title at the push → the live page keeps its own (empty) title, the description and keyphrase are set (`section-map.md` →
SEO) · §17 example-programme heads → SVG icon panels, no photos (`section-map.md` → Photos) · §11 point cards one height with the
line under the title → kept, the `textStarts .cr-lpts 21px` (and `deadSpace 44px` at 1100) findings differ on purpose ·
card bands in neighbouring sections (§9/§10, §13–§15) → kept, an exception to U39 on this page (`DESIGN.md`) · §19 related
banners → their Tweaks 5 pastel design (the simple Tweaks 7 banner is on the course cards only).

Signed off again after Tweaks 8: 2026-12-16 (user: "Signed off. Proceed to the new session.", answering "Start a new session for
the push?") · draft 11209 sha **f686ac88ade42357**; the push runs in the next session.

## Tweaks 9 · §16 logos whole (2026-12-16, session *MP Leadership Training · Tweaks 9*)
User: *"§16: the review logos are clipped (img 100×100 in a 92×64 box): show each logo whole, at every width"*. Saved on
**live 7330** (the draft is in the trash): f686ac88ade42357 → **da26224fec70f9b6**, `kti.elFlush`. The three logo files are
200 × 200 with the artwork across the full width (SIM, Global PSA: columns 0–199) and white above and below (rows 49–142 at
most), so the 100px image lost its sides in the 92px box. Now the image is 86 × 60 inside the 92 × 64 box, `object-fit:
cover`: the whole artwork shows (only white margin is cut), as large as the box allows. The box is fixed size, so the same at
every width; measured inside the box on the live page. `kti.report` at 320 / 375 / 768 / 1440 / 1905 (signed in): clean but
the known §11 `textStarts .cr-lpts 21px`. Builder line changed too. Sorted as one-off (a fix of the build's own sizing).

## Tweaks 8 · after the sign-off (2026-12-16, session *MP Leadership Training · 2 Build + review*)
User: *"Add a 1 line description"* (the CTA's service points). Draft 11209 2013e6e3774ac2ee → **f686ac88ade42357**; live 7330
untouched, still not pushed. Each point now has its title and a one-line description under it: Fast Response "A reply within 1
working day" (the Contact page's published reply time) · Tailored Recommendations "Courses matched to your goals" · Flexible
Delivery "Onsite, online or blended" · End-to-End Support "From planning to follow-up"; one line each at 1920 (measured).
`kti.layoutAt` at 320 / 375 / 768 / 1100 / 1440 / 1920: clean but the known §11 findings. (The first save attempt failed on a
stale sign-in nonce in the bridge tab; it went through from a wp-admin tab.)

## Tweaks 7 · the course cards (2026-12-16, session *MP Leadership Training · 2 Build + review*)
User: *"Each card's description must only wrap to 2 lines only. And increase the height of the SVG banner. Please use a simple
banner. Apply this to all instances."* Draft 11209 106dac62c4a1928a → 8f7c5d27b1bd21fb → **2013e6e3774ac2ee** (the builder
re-pasted); live 7330 untouched. `kti.layoutAt` (preview, signed in) at 320 / 375 / 768 / 1100 / 1440 / 1920: clean but for the
known §11 findings (Tweaks 4).
- **Lines:** all 42 course lines shortened in `course-catalogue.md` (the build's source), about 50 characters each: 2 lines on
  every card at 1920, 1440, 1120 and 768 (measured).
- **Banner:** 92 → 120px, simple: a plain tint of the area's colour with the course's own icon (no scene, no pattern).
- **Columns:** 4 across only above 1300px, 3 below, 2 below 1000px, 1 below 700px, so a card is never narrower than about
  280px and the lines stay 2 lines; on phones the card height follows its text. Cards 268px.
- The related-topic banners (§19) keep their Tweaks 5 design (not named in the request).

## Tweaks 6 · five points on marked elements (2026-12-16, session *MP Leadership Training · 2 Build + review*)
Draft 11209 d75238f53bafa194 → cd307d1c9f6c08ec → **106dac62c4a1928a** (the builder re-pasted); live 7330 untouched.
`kti.layoutAt` (preview, signed in) at 5 widths: clean but for Tweaks 4's intended `textStarts .cr-lpts 21px`.
1. **Hero subtitle** "Both should be one line": "Build better leaders. Drive real business results." on one line (22px at most).
2. **Hero** "Shorten the height such that it's close to the fact strip": the section ends 28px under the fact tiles (the hills
   may lie under them, as the user allowed): 573 → 517px at 1440.
3. **§5 course cards** "Add an SVG banner": each of the 42 cards has the related cards' light pastel Style D banner (waves, its
   area's colour, 92px high) with an icon drawn for its own course (`CC_ICON` in the builder: the library's suggestion gave
   every "leadership" title a crown); the cards one fixed size, 304px (318px below 1300px), nothing cut; unique ids per banner.
   The page grew to 473 KB.
4. **§7 compare** "Center": the "Aspect" head centred.
5. **CTA service bar** "shorten the height and move closer to the hero buttons": 75 → 59px high, 32px under the buttons (was 56px).

## Tweaks 5 · six points on marked elements (2026-12-16, session *MP Leadership Training · 2 Build + review*)
Draft 11209 96b86b7e64a395d1 → 9edbd35642d25132 → **d75238f53bafa194** (the builder re-pasted); live 7330 untouched.
`kti.layoutAt` (preview, signed in) at 320 / 375 / 768 / 1100 / 1440 / 1920: clean but for Tweaks 4's intended §11 finding
(`textStarts .cr-lpts 21px`), and at 1100 `deadSpace .cr-lpts 44px` (the same one-height cards, two across there).
1. **Hero** "Shorten the height": 669 → 573px at 1440 (less padding, H1 50px at most, tighter gaps, smaller tiles).
2. **§5 course cards** "Let description sit below the title": each line right under the course name (no shared rows).
3. **§5 course cards** "Each card must have fixed size": all 42 cards 212px (226px below 1300px), sized to the tallest
   (206px at 1440); "View Course" at the foot, on the left.
4. **§19 banners** "Different design for the SVG banner. Apply to others": a light pastel banner in each card's colour, the
   waves scene, the icon in the card's colour (was: dark banner, hills, white icon), on all six.
5. **§20 FAQ** "Both columns must have the same width": the grid locked to two equal columns (587px each at 1440, also with
   an answer open); one column below 900px.
6. **CTA** "bottom edge with the parent span the entire page width …": the 4 service points in a bar along the band's bottom
   edge, the full page width, the 4 equal on the content width (298px each at 1440) with hairlines between; the CTA hills
   removed (the bar sits there).

## Tweaks 4 · nine points on marked elements (2026-12-16, session *MP Leadership Training · 2 Build + review*)
Draft 11209 8fb59a2bf589c83b → a589968ab6709c33 → f3d49f44c226a2b0 → **96b86b7e64a395d1** (the builder re-pasted); live 7330
untouched. `kti.layoutAt` (preview, signed in) at 5 widths: clean but for one finding, on purpose (item 5); text lines measured
at 1440 and 1920.
1. **§5 accordion** "Increase the top and bottom padding": the bars 20px top and bottom (74px tall; 16px on phones).
2. **§6 pathways** "No need to display this … Apply this to others": the "(Foundation)" / "(Intermediate)" / "(Advanced)"
   label under each course removed from all three cards (the card's level says it).
3. **§9 skills** "only wrap to 3 lines, not 4. Apply this to others": six lines rewritten, 3 lines each, one box height.
4. **§11 facts** "I don't like the look. Redo this": the green band → two white stat cards (icon chip, the figure in deep
   green, the label, a coloured top edge), side by side under the point cards.
5. **§11 point cards** "All cards must have the same fixed height. Also, allow the description to sit below the header": all
   four one height (196px), each line right under its title. **Differs on purpose** (user's word): `kti.layoutAt` reports
   `textStarts .cr-lpts 21px` (U14: "Facilitators who know the region" has a two-line title).
6. **§18 insights** "Wrap to 3 lines only, not 4": five lines rewritten, 3 lines each.
7. **§19 related** "Fix the SVG banner. There's empty whitespace. Apply to others": the banners now fill the card's width (the
   card's `align-items:start` had shrunk them), on all six.
8. **§20 FAQ** "Beautify them": each question in its group's colour (the mock-up's 4 groups: courses and formats green ·
   planning blue · participants purple · pricing and logistics orange): a coloured left edge, the number in a tinted disc, a
   tinted chevron, a soft shadow; open = tinted with the number and chevron filled. Q1 shortened to one line ("Which leadership
   courses do you offer in Costa Rica?").
9. **CTA service points** "Put them in the bottom edge in one row each equal in size and span it to content width": one row
   of 4 equal glass tiles (286px each, 1192px together) at the foot of the band, labels on one line; 2 × 2 below 1150px.

## Tweaks 3 · seven more points on marked elements (2026-12-16, session *MP Leadership Training · 2 Build + review*)
Draft 11209 bd2938f4b21108a0 → 3e8c5666f33ac06c → 2deb44ba668b9244 → **8fb59a2bf589c83b** (the builder re-pasted); live 7330
untouched. `kti.layoutAt` (preview, signed in) at 320 / 375 / 768 / 1440 / 1920: clean; text lines measured at 1440 and 1920.
1. **§9 skills** "All cards must have their header to 2 lines": two-word titles, one per line (Setting Direction · Clear
   Communication · Effective Delegation · Coaching for Growth · Influence and Buy-in · Strategic Judgement).
2. **§11** "Redesign the layout": two equal columns: the San José photo left, as tall as the right column; right: the 4 points
   as cards 2 × 2 (icon chip, title, 2-line line; rows shared, U14), then a deep-green band with the 2 facts (42 leadership
   courses in 6 areas · onsite or online). Was: photo + 2 fact cards left, 4 bare points right.
3. **§12** "8 check items": + "Content matched to your team’s level" (4 × 2).
4. **§15 facilitators** "header must wrap 2 lines and description wrap to 3 lines": two-line titles; six shorter lines, 3 each.
5. **§17** "a header of 2 line only": the titles use the full header width (2 lines each); "Leading Through Change" →
   "Leading Teams Through Change" so it is 2 lines too.
6. **§19 related** "Each card must have a SVG banner": a Style D banner on top of each card (`kti_cardart.banner`, hills, the
   card's own colour and icon), the title, 2-line line and centred arrow under it; two lines lengthened back to 2 lines.
7. **CTA** "The 2 columns must be equal in width": the service points in two equal columns.

## Tweaks 2 · seven points on marked elements (2026-12-16, session *MP Leadership Training · 2 Build + review*)
Draft 11209 6739e9529fc8923a → 31ddacb824c47811 → **bd2938f4b21108a0** (the builder re-pasted: every change so far is in it);
live 7330 untouched. `kti.layoutAt` (preview, signed in) at 320 / 375 / 768 / 1440 / 1920: clean; line counts measured at 1440
and 1920.
1. **Hero tiles** "Align to content width": the 4 tiles span the content width (1192px at 1440 and 1920), 2 × 2 below 900px.
2. **§2 capability cards** "Description should be 2 lines only": Lead a Team "Delegate well and keep performance on track.",
   Lead Change "Guide people through uncertainty and change."; every line box 2 lines high.
3. **Centred rows** "All instances of this should be card bands": §6, §10, §14 (button to the Customized page) and §15 (new
   button "Find the Right Facilitator" → Contact; with the hills) are card bands now. **Differs from U39** on purpose (user's
   word, this page): bands in §3 · 6 · 9 · 10 · 13 · 14 · 15 · 20, so §9/§10 and §13/§14/§15 are neighbours.
4. **§11 points** "2 line description only": the regional-facilitators line lengthened, the text column 50ch: all four 2 lines.
5. **§17 pill** "anchor it to the top left corner for all cards": absolute, 18px from the top, 20px from the left.
6. **§19 related** "2 line descriptions. Move the arrow to vertical align": six shorter lines (2 lines each), the arrow centred.
7. **CTA** "Too big. Let's try to left align the CTA, and a fade and show the image on the right": the eyebrow 12.5px (an
   18px paragraph rule had reached it); the copy left; BG-01 on the right half fading into the deep green (U27), no overlay;
   the service points 2 × 2 under a hairline (one column below 1150px: at 768 two columns overflowed).

## Tweaks 1 · §2 after Qatar's (2026-12-16, session *MP Leadership Training · 2 Build + review*)
User: *"I don't like the look and layout of Why Leadership Training. Just refer to how Qatar does it"*. Draft 11209
37df081ac4b699e4 → **6739e9529fc8923a** (the builder re-pasted: no tweaks on the page before this one); live 7330 untouched.
- **§2 `ml-what`:** Qatar's layout (`countries/Qatar/motherpages-leadership/build-page.py` §2) in the Costa Rica look: copy
  left (eyebrow pill, H2, 3 paragraphs) · 2 × 2 capability cards right (pastel icon chip, title, one line: Qatar's lines) ·
  under both the facts panel (mint-tinted, a green-to-orange top line, 6 one-line mini-cards 3 × 2 with icon chips, as Qatar
  after its Tweaks 2) · the centred "Available courses: 42 courses across 6 capability areas" link. Was: 4 capability tiles +
  6 fact cards on the right, a pale-blue strip.
- `kti.layoutAt` (preview, signed in) at 320 / 375 / 768 / 1440 / 1920: clean.
- The corporate mother page (none built here yet) reads this builder's look: the new §2 reaches it at its build.

## Stage 2 · first build (2026-12-16, session *MP Leadership Training · 2 Build*)
Draft **11209** sha **37df081ac4b699e4** (preview https://costarica.knowlesti.com/?page_id=11209&preview=true); live 7330
untouched (rawSha 3485c05c2354718c = the backup). Builder `build-page.py`: Portugal's Stage 2 builder (git 35e3015, the same
mock-up family) recoloured, its classes renamed `cr-`, the rules a Costa Rica layer redraws dropped (137 lines), then the
Costa Rica layer. `kti.report` (preview, signed in) at 320 / 375 / 768 / 1440 / 1920: clean (no side scroll, spill,
outOfBox, deadSpace, textStarts, uneven rows, heading over a photo); 51 links, none bad; 10 FAQs closed; one H1; meta 131.

Each section against its mock-up slice:

| § | Slice | Verdict |
|---|---|---|
| 1 hero | 1-s01–s02 | matches: pill, two-line H1, orange two-line subtitle, 2 buttons, 4 white tiles, photo fading in on the right, green hills along the foot. Differs on purpose: no trust line (no published figure), "42 Courses" (the mock-up's 20) |
| 2 what is | 1-s03 | matches: copy left, 4 capability tiles + 6 fact cards right, the pale-blue course-count strip; eyebrow pill added (checklist) |
| 3 problems | 1-s04 | matches (one real course per card, "View relevant course"); the card band |
| 4 featured | 2-s01 | matches: the mock-up's 6 courses (all real here) |
| 5 catalogue | 2-s02 | matches: the accordion, the open bar deep green, course cards 4 across; the real 42 in 6 areas |
| 6 pathways | 2-s03 | matches (real courses, catalogue levels); the band → a centred row (U39), as the section map says |
| 7 compare | 3-s01 | matches: the deep-green Aspect column, each course column in its accent; phones: 4 cards |
| 8 journey | 3-s02 | differs on purpose: the 5 steps run down a numbered line (U26: five cards beside the outcomes would be under 170px); the checklist's step names (Q8); outcomes written as aims |
| 9 skills | 3-s03 | matches: 6 cards in a row, the level as the solid tag; the band with the hills |
| 10 applications | 4-s01 | matches; the checklist's 6 functions (Q5); the centred row with the button |
| 11 Costa Rica | 4-s02 | matches: photo left with 2 fact cards (42 courses · onsite or online, not the invented 1,000+ / 30+), 4 icon points right |
| 12 delivery | 4-s03 | differs on purpose: "What you can expect" under the steps, not beside them (U26: room for 5 cards with arrows) |
| 13 formats | 5-s01–s02 | matches: the table (Lunch & Learn → 5-Day Intensive, Q2), outlined delivery pills; the band |
| 14 custom | 5-s03 | matches: mint and blush panels, 5 step cards with arrows, the button to the Customized page |
| 15 facilitators | 5-s04–s05 | matches the cards; the band → a centred line (U39) |
| 16 testimonials | 6-s01 | differs on purpose: 3 real knowlesti.sg reviews (logo, quote, name); no stat tiles, photos or stars |
| 17 practice | 6-s02 | differs on purpose: SVG icon heads (Q4) instead of landscape photos; "Example · sector" pill; no results claimed |
| 18 insights | 6-s03 | matches: 5 tinted cards; no "500+" in the heading |
| 19 related | 7-s01 | matches: 6 link cards to real course pages; no brochure band (no PDF) |
| 20 FAQ | 7-s02 | differs on purpose: the house two columns of five (checklist); the mock-up's 4 groups set the order |
| 21 CTA | 7-s03 | matches: deep green over BG-01, centred, white + outline buttons, 4 yellow service points; no legal line (the site footer has it) |

Changed from the section map: §19 Strategic Thinking → the real *Strategic Thinking Skills* course (the map had the hub:
the course exists). Stand-ins: 8222 · 8227 · 8228 (every Media Library photo is already on some page: none unused;
these are on the 21st Century Skills course page only).

**Still open** (defaults stand; a sign-off accepts them):
1. Stand-in photos are on the 21st Century Skills course page too → kept until Stage 4 (no unused photo exists). `DOMAIN.md` → Notes.
2. Yoast title on the live page at the push → the live page keeps its own (empty) title; description + keyphrase set. `section-map.md` → SEO.
3. §17 heads as SVG icon panels, no photos → kept (Q4). `section-map.md` → Photos.
