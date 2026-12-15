# Qatar · Lunch mother page · review notes

## Stage 2 · Build (2026-12-15) · draft 92558, sha 906c892388ab7a8b

Layout **B** (section map question 1): the user's Qatar lunch kit as drawn, with the library shown twice on the draft
(*Option A* the kit's area cards, *Option B* the family catalogue); the user picks one by looking and the next round
removes the other. Builder: `build-page.py` (written from `shared/tools/kti_starter.py`, no `kti_mother`; the form CSS
and the dial-code script read from the signed-off family reference). Avada: one Code Block, the in-page global footer,
form 92480. Inter is loaded by the page (question 9).

`kti.check` signed in: one H1 ("Lunch & Learn Talks in Qatar"), no FAQ (`data-faq="0"`), form 92480 with reCAPTCHA, no
WPForms, only contact@knowlesti.sg, no duplicate ids, no `<p>` added, meta description 128 characters, 1 stand-in.
The burst link check gave 121 Cloudflare 520/522 answers (ideas #71); re-checked 4 at a time from the page: all 232 talk links answer 200 with content.
`kti.layoutAt` signed in at 320 / 375 / 768 / 1180 / 1280 / 1440 / 1920 (side-header site): no sideways scroll, nothing
too wide, no spill, out-of-box, uneven rows or uneven description starts; the form ends level with its side panel (780 /
780 px at 1440); Option B keeps one card size and place across its area buttons.
Hand checks (1440): Option A shows 4 talks a card and "View all" opens the card across the row (46 for Communication);
an area tile in the strip filters both options (Workplace, HR & Compliance → its card open, Option B 1–12 of 33); a
search goes back to All and lists every match ("presentation" → 1); a search with no match shows the reset line; the
hero search fills both libraries and scrolls to them; Option B's last page shows 229–232; talk links open in a new tab.

Fixed in this session (second and third saves): the `hidden` attribute lost to the cards' and lists' `display` rules (the
filter chips showed on load) → `[hidden]{display:none!important}`; the side panel's bar chart showed one bar (an
unquoted `opacity=.75/>` swallowed the self-closing slash) → quoted; the help button's long label overflowed at 320 / 375
→ wraps on phones; the area strip's labels at 375 → 12px; Option A's search took the whole row on phones; a search now
resets the area to All.

| Section | Mock-up slice | Verdict | Note |
|---|---|---|---|
| Hero | T1 s01 | matches | pill, navy H1 with "in Qatar" in wine on its own line (question 2: the product's H1, not the mock-up's "100+ … for Your Team"), amber tagline, the intro with the real count and the hub's 60–90 minutes, the search bar with the wine button, **Explore All Topics** + **Request a Proposal** (question 5: no download), the photo card with the wine slab, the "Doha, Qatar" chip with a small flag, amber arcs and the wine dot grid; phones: the photo hidden (Qatar's rule, D11) |
| Area strip | T1 s02 | differs on purpose | 8 tiles, not 17 (house rule 3a); Style D icons in the area colours on pastel discs; each tile opens its area in both library options |
| Library · Option A | T1 s03–s18 | matches | eyebrow, H2 with "(232)" in wine, intro, search + Filter (All + 8 areas), white area cards with icon tile, count pill and 4 numbered talks (numbers in the area colour, even rows blue), "View all n topics →", the wine promo tile "230+ Topics. Countless Learning Possibilities." with the amber star and orbit; 8 cards + the tile = 3 × 3. The talks' own page names (question 3). A filtered area opens its card across the row: its height changes with the filter (differs on purpose: the kit's "View all", not the fixed-size rule) |
| Library · Option B | – | differs on purpose | the family catalogue (question 1): navy search band with the count, area buttons, fixed-size talk cards (4 / 3 / 2 / 1 columns), numbered pages, in the kit's colours |
| Help | T2 s01 | matches | the mock-up's three cards and words; cards 1 and 3 go to Get in Touch (section map), card 2 is static; the centred wine button to the Customized page (new tab) in a plain row, no card band (U39: the library section next to it) |
| Facts | T2 s02 | differs on purpose | the other lunch hubs' navy band "E" (question 4): eyebrow, H2 "Lunch & learn in Qatar, at a glance", amber rule, 7 facts as a label · value grid with Style D icons (230+ talks, 60 to 90 minutes, onsite / virtual / blended, industry experts, practical and relevant, 1,000+ satisfied clients, Qatar-wide delivery: all published), the 8 areas as glass rows (each opens its area); no photo backdrop |
| Get in Touch | T2 s03–s05 | matches | eyebrow, H2, the three badges, **our form 92480** (Name and Email in one row, Contact Number `qa`, Message, Consent, reCAPTCHA; question 6, not the mock-up's fields), the note under the button; the white side panel with the chat icon, the mock-up's words, +65 6714 6663, contact@knowlesti.sg, qatar.knowlesti.com, the bar chart in the 8 area colours beside the KTI Qatar logo, the wine motto |
| Footer | T3 | differs on purpose | the in-page global KTI footer (Avada, as the Qatar leadership page) for the mock-up's slim link bar. `kti.layoutAt` flags the shared footer's 2 × 2 grid at 768–1280 (a column's dead space, text starts 34px apart): `kti_starter.footer_css`, the same on every page, not changed here |

## Tweaks 1 (2026-12-15) · draft 92558, sha 906c892388ab7a8b → e28ff90d4ba9c144
The user's list (15 items, `/motherpages-lunch Qatar tweaks`):
0. Catalogue: **Option B** is final → Option A (the kit's area cards, the promo tile, Filter, its script) and the "Option" labels removed. The catalogue now reads its talks from a plain list of every talk (`ol.mlt-src`, hidden once the script runs: the 232 links stay in the page for search engines, and the list shows where script does not run).
1–5. Hero photo full height and flush with the section's top, right and bottom (absolute, `object-fit: cover`, 44 px left corners, square right corners); the amber concentric circles, the wine offset slab, the "Doha, Qatar" chip and the dot grid removed (the flag icon went with the chip).
6. Three thin quarter-circle strokes (wine · amber · wine, 3–3.5 px) at the photo's lower left, from its left edge to its bottom edge.
7. The text column unchanged and kept clear of the photo: its width is the page minus the photo (44 % of the page, 40 % up to 1150 px) minus the left margin and a 56 px gap. **Below 1000 px of page width** (laptops at 1024–1280 beside the side header: the page is ~820–920 px there) the photo drops under the text as a 300–420 px banner, still flush right and bottom. Phones: hidden as before (D11).
8. Talk card banners in the site palette: icon wine / navy / gold in turn on pale rose `#FBEFF3` or pale navy `#EDF1F8` in turn, the area label wine or navy; the titles stay navy (≥ 14:1 on both tints). The area dots on the pills, the area strip and the facts rows keep the area colours.
9. Search: one white input (56 px, 14 px corners, 1.5 px `#E4DADF` line, wine magnifier, wine focus ring, soft shadow); "Showing 1–12 of n talks" under it on the right, 13 px navy.
10. Area pills: white, 1 px `#E7DEE2` line, the area dot, the count in a pale rose badge (wine text); on = wine fill, white text and dot, the badge translucent white; hover = pale rose. "All talks" on by default.
11–14. Side panel: the bar chart and the KTI logo removed; **What happens next** (wine eyebrow) with three numbered wine circles joined by a dashed line: Tell us your goals · We suggest topics · Book your lunch session; the block takes the free height in the middle (equal space above and below), the motto centred at the foot over a thin rule. (Fixed on the way: the motto had taken the panel's 20 px paragraph margin.)

**How it was saved:** the builder's output was byte for byte the saved draft (sha 906c892388ab7a8b: no tweaks since the build), so the list went into `build-page.py` and the new build was saved over the draft with `kti.put(92558, 'kti:…', {expectSha})` (three saves: the list · the mid-width breakpoint · the motto margin and stroke width). From the next round on the page may differ from the builder: back to `kti.edit`.

**Checks:** `kti.report` signed in at 320 / 375 / 768 / 1180 / 1280 / 1440 / 1920: no sideways scroll, nothing too wide, no spill, out-of-box or uneven rows; one card size across the area buttons (filterSizes empty); only the shared footer's known flag at 768–1280 (`kti_starter.footer_css`). `kti.check`: one H1, form 92480 with reCAPTCHA, no WPForms, only contact@knowlesti.sg, no duplicate ids, no `<p>` added, meta description 128. The burst link check met Cloudflare 522s again (ideas #71); the link set is the build's exactly (247 hrefs, none gone, none added), all 232 talk links answered 200 at Stage 2. Hand checks (1920): an area tile → its button on, 1–12 of 33; the hero search "presentation" → All, 1 of 1; no match → the reset line → 232; a facts row → its area, 1–12 of 46. Screenshots at 1180 / 1440 / 768 / 375 looked right.

**Lessons sorted:** this site's look → `DESIGN.md` (hero, library, side panel). One-off: everything else (say "rule" to make the site-palette card banners or the white search and pills the default for every lunch hub's catalogue).

### Tweaks 1 follow-up (2026-12-15) · sha e28ff90d4ba9c144 → eac6a5dd2197c0a1
The user's three-part list:
1. **Hero photo:** the Qatar leadership page's arch: a very large top-left curve (`min(260px,21cqi) min(300px,40%)`), a 16 px wine band along it, a 2 px gold line just outside; the quarter-circle strokes of Tweaks 1 removed (an SVG overlay: deleted, the photo untouched). The bottom-left corner square. The top-right and bottom-right corners stay square because they sit flush with the section's edges, as on the leadership page (the user's "keep the existing rounded corners on the other three" assumed rounded corners there).
2. **Area strip:** one brand disc for all 8 (pale wine `#FBEAF0`), Style D icons in wine with gold accents at 40 px in the 56 px disc (36 / 50 on phones); on = wine disc, white icon, wine label; hover = lift, a faint wine ring, a deeper disc, pointer; the talk count under each label (12 px muted: 16 · 46 · 18 · 28 · 33 · 38 · 33 · 20); background warm off-white `#FDF9F7` with a 3 px wine-and-gold rule at its top edge.
3. **Side panel:** under the details, a pill "We reply within 1 business day" (clock icon, wine on a pale wine-to-gold tint; already published by the Qatar Lunch Talk page: "We reply within one business day"), then a trust line with a gold award icon: **"1,000+ satisfied clients · 230+ lunch talks"** (12 px muted, the figures navy). **Not the asked-for "★★★★★ Rated 4.9 by 200+ teams in Qatar":** no such rating or count is published anywhere (the reviews page has none, checked 2026-12-15), and `shared/rules/content-rules.md` → Honesty forbids invented ratings and stars. No client or partner logos on the site, so none shown. The space is now even: 34 px above and below "What happens next" at 1440.

Saved as before (the build = the saved draft): `kti.put` with `expectSha` e28ff90d4ba9c144. `kti.layoutAt` signed in at 320 / 375 / 768 / 1180 / 1280 / 1440 / 1920: clean but the shared footer's known flag at 768–1280; one card size across the library's buttons. Screenshots at 1440 (hero, strip with Learning on, side panel) and 1180 (the photo under the text, arch kept) looked right.

### Tweaks 1 follow-up 2 (2026-12-15) · sha eac6a5dd2197c0a1 → 837c5ae7a3919118
1. **Side panel rhythm:** the reply badge and the stat line are one block (`.mlt-proof`, 10 px apart); the stat line is plain muted text under the badge, its award icon now wine, 16 px, stroke 2 like the badge's clock, aligned with it (gold dropped). The card's free height is split in three equal gaps (auto margins, no padding above the proof block or the steps): details → proof 47 px · proof → What happens next 46 px · steps → the motto's rule 46 px at 1440 (before: 54 · 55 · 31). The card still ends level with the form (780 px). When the card stacks under the form (≤ 960 px page), fixed 28 px gaps.
2. **Footer** (user, mid-round): the home page's details as in `DOMAIN.md` → Footer details, the same as leadership draft 92358 Tweaks 6 and Lunch Talk 79666: Download Course Brochure in Quick Links; the 8 Course Categories each to its own page (Leadership, Management, Corporate Communication, Sales, Negotiation Skills, Customer Service, Soft Skills, HR Management); +65 6714 6663 first under Contact Us; the © bar "Copyright © 2026–2027 | Knowles Training Institute Qatar | All Rights Reserved | Privacy Policy | Terms and Conditions | Cookies" with its links.

Two saves (`kti.put`, the build = the saved draft): 05cf1509badda214 (both) · 837c5ae7a3919118 (the even gaps, tried in the page first). Footer links: the 15 qatar.knowlesti.com links answer 200; the three knowlesti.sg links can't be fetched from this site (cross-origin), the same URLs as on the leadership draft. `kti.layoutAt` signed in at 7 widths: clean but the shared footer's known flag at 768–1280.

### Side card redesign (2026-12-15) · sha 837c5ae7a3919118 → 9455d9736fc93d59
User: *"Redesign the side card in the enquiry section. Give me 3 options to choose from."* Three options saved on the draft in the card's column, one under the other, each headed and shown at the form's height (sha 064e674357d6d194, then 44c2b2f22c608c97 after fitting B to the form's height and keeping the labels on one line): **A** navy panel (gold details, the same order as before) · **B** maroon header (a wine head with the reply pill, the contact details as three tiles "Call us / Email us / Visit our website", the three steps as a timeline across, the trust line, the motto on a pale rose strip) · **C** rose card (call and email buttons, the two figures as tiles, big outlined step numbers). Same words and links in all three.
**Picked: "Option B."** A and C, the labels and the old card's CSS removed; B stretches to the form (780 / 780 px at 1440); phones: the steps stack. `kti.layoutAt` signed in at 7 widths: clean but the shared footer's known flag at 768–1280.

### Hero background (2026-12-15) · sha 9455d9736fc93d59 → 87873f34b1fefd9a
User: the hero band from pure white to a warm off-white. Now `linear-gradient(180deg, #fff, #FBF8F6)` (white at the top into the tint at the foot; it was a sideways white → pink wash). The photo and its arch sit on top, untinted: the wine band and the gold line read as before. Text, chip, buttons and the white search field unchanged. The strip below (`#FDF9F7`) keeps its 3 px wine-and-gold top rule, which still marks the hero's bottom edge. Background only (no layout change): checked by eye at 1440 and 1180.

## Still open
| # | Question | Default | Where |
|---|---|---|---|
| 1 | Hero photo | stand-in 90601 until Stage 4, then the user's photo (`images/lunch-talks-qatar-hero-5ew91v.webp`: the user's new 1200×1200 photo since 2026-12-15, after Push 1) | section-map.md → Photo slots |
| 2 | Help card 2 ("Need a customised topic?") is not a link | as the section map: static (the button under the cards goes to the Customized page) | section-map.md §4 |
| 3 | Trust line: "1,000+ satisfied clients · 230+ lunch talks" (published), no stars, for the asked-for "Rated 4.9 by 200+ teams" (not published) | as built; a published rating or client logos would replace it | Tweaks 1 follow-up |

Settled in Tweaks 1: library → Option B (the family catalogue), Option A removed.

### Tweaks 2 (2026-12-15) · sha 87873f34b1fefd9a → 71337e2c9a9ec426
User: *"Remove the search bar in the hero, and move the hero buttons to its position. However, doing this introduces a huge whitespace. I need your suggestions on what to do."*
1. **Search bar removed** (markup, its CSS on desktop and phone, and the script that sent its words to the library). The buttons sit where it was (30 px under the intro). The library's own search is unchanged. The field placeholder rule now names only the form's fields.
2. **The space it leaves: 3 options on the draft**, one under the other, each headed by a navy *Option* strip (copies have no id, their title is a `<p class="mlt-h1">` so the page keeps one H1, the photo lazy):
   - **A · facts under the buttons:** a thin rule, then 4 facts in 2 × 2 with wine line icons: **232** talks in 8 areas · **60–90** minute sessions · Onsite, virtual or blended · Qatar-wide delivery (all published on the page: intro and facts strip). Copy 497 px in the 640 px hero.
   - **B · popular talks:** a small wine eyebrow "Popular talks" and 5 pill links to real talk pages (Time Management, Emotional Intelligence, Stress Management, Presentation Skills, Customer Service; new tab, as the library), taking over the search bar's "find a topic fast" job. Copy 524 px, hero 644 px.
   - **C · a shorter hero:** nothing added; the hero's height 640 → 540 px (page ≥ 1000 px), the copy stays centred, the photo crops shorter.
   Same words, buttons and photo in all three. `kti.layoutAt` signed in at 375 / 768 / 1024 / 1180 / 1440 / 1920: clean but the shared footer's known flag at 768 / 1180; one H1. Looked at by eye at 1440.
**Picked: "Option A."** (2026-12-15) B and C, the three Option strips and their CSS (`.mlt-optlabel`, `.mlt-hpop*`, the 540 px hero) removed; sha 71337e2c9a9ec426 → 0f6a0f8049aaf7ba. The hero keeps its 640 px with the facts row (`ul.mlt-hfacts`, 2 × 2; one column on phones). `kti.layoutAt` signed in at 375 / 768 / 1024 / 1180 / 1440 / 1920: clean but the shared footer's known flag at 768 / 1180; one H1.

## Push 1 · 2026-12-15 (user: "push to live")
Draft 92558 sha `0f6a0f8049aaf7ba` → live 79516 (`/lunch-talks-in-qatar/`). Before: live rawSha `83031e97ed3fce9c` = the Stage 1 backup. `kti.push` copied content and template (100% Width); the live page keeps its title "Corporate Lunchtime (Lunch & Learn) Talks in Qatar", slug and (blank) Yoast title. Editor on 79516, two saves: options (title bar, first featured image `no`) + Yoast description and keyphrase from the section map; then footer widgets and copyright `no` (Avada 7.17 hidden inputs: `kti.options()` looks for `display_footer` / `display_copyright` and reports them NOT FOUND here, as on the leadership page). Page sha unchanged after both; rawSha now `f57fd5fb254f15fc` (next `expectLive`).
Check (logged out, 375 / 768 / 1180 / 1440 / 1920): HTTP 200, one H1 "Lunch & Learn Talks in Qatar", meta description 128, form 92480 with reCAPTCHA, no WPForms, contact@knowlesti.sg only, no bad words, 1 stand-in (hero 90601, expected until Stage 4), og:image none until Stage 4. One link answered 522 (Cloudflare, ideas #71) and 200 on a re-check. Layout: the shared footer's known flag at 768 / 1180 only. The plain URL may show the old page for a few minutes (host cache, `DOMAIN.md` → Caching).
Still open: the three items above (hero photo at Stage 4 · help card 2 static · trust line without a rating) keep their defaults.

## Stage 4 · Photos · 2026-12-15 (user: the hero photo uploaded; "push to live" given for this stage)
Hero IMG-01 = the user's photo `lunch-talks-qatar-hero-5ew91v.webp`, media **92860** (1200×1200, sizes 150 / 300 / 768 / 1024), in place of stand-in 90601. `kti.finalPhotos` on draft 92558 (0f6a0f8049aaf7ba → 8e9bef16df1b7ddb): src, srcset, alt *"A presenter speaks to colleagues over lunch at a meeting table, with the Doha skyline through the windows"* (also the Media Library alt), featured image 92860; no stand-ins, no old file name left.
Push 2 → live 79516 (rawSha f57fd5fb254f15fc → 096d45b652d27a1c). The live page's options (title bar, first featured image, footer widgets, copyright `no`) and Yoast (description 128, keyphrase, blank title) held from Push 1. The report then showed two things: og:image empty (the REST featured image does not reach Yoast's indexable without an editor save: `shared/PIPELINE.md` → Draft page and push, step 3, already said so) and the photo cut off at the presenter's head in the stacked banner (718×338 at 768; the stylesheet's `object-position: 50% 50%`).
Fix: `object-position: 50% 28%` on the draft (→ b2bfd31ceba5d54c), Push 3 (rawSha 096d45b652d27a1c → efc7f5431e8c0b82), editor save on 79516 → rawSha **32f305716f4e2f66** (the next `expectLive`), page sha unchanged.
Final check (logged out, 320 / 375 / 768 / 1440 / 1920): HTTP 200, one H1 "Lunch & Learn Talks in Qatar", meta description 128, og:image = the hero (`ogIsHero`), form 92480 with reCAPTCHA, no WPForms, contact@knowlesti.sg only, no stand-ins, placeholders or bad words, images load. Links: the first run (Push 2) 247 links, none bad; the second run hit Cloudflare's rate limit (133 × 522, ideas #71), the same links as the first run, 5 re-checked one by one: 200. Layout: the shared footer's known flag at 768 only. Seen at 820 (stacked banner: presenter and table whole) and 1440 (arch: presenter and centre whole, the left edge trimmed). Under ~760 px of page width (768 with a scrollbar) the photo is hidden, as designed.
Settled with the defaults (no answer given): help card 2 static · trust line without a rating.
