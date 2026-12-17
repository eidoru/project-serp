# Columbia · Lunch mother page · review notes

Signed off: 2026-12-16 (user: "/motherpages-lunch Columbia — signed off"; draft 12875, sha 71951f892b18ca14; not pushed)
Settled at sign-off: 1 layout A (as rebuilt in review: Qatar's library, 17-tile strip) · 2 no country layer (the mock-ups'
green hills only) · 3 H1 "Lunch & Learn Talks in Columbia", running text "Colombia" · 4 no download, "Request a
Proposal" · 5 all 17 areas (answered 2026-12-16) · 6 published facts only (60 minutes, onsite or online, 38 cities,
reply within 1 working day) · 7 navy-led with amber and green · 8 form 12858 · 9 no FAQ · 10 stand-ins 9865 (IMG-01),
9915 (BG-02), 9908 (IMG-03) until Stage 4 · 11 no prices · 12 no map.

## Stage 2 · Build (2026-12-16, session *MP Lunch Talks · 2 Build*)
Draft **12875** `lunch-talks-in-columbia-draft` (sha a2a6cfba584056e3), layout A (section map question 1): the signed-off
Mauritius layout in the Colombian mock-ups' colours, written on Greece's builder. Live hub 595 untouched (rawSha
3dbcec4d91596b6b = the backup).

**Checks:** `check-page.py` OK · `kti.layoutAt` clean at 320 / 375 / 768 / 1440 / 1905 (signed in, the area filter
included) · one H1, no FAQ (`data-faq="0"`), form 12858 with its reCAPTCHA, only contact@knowlesti.sg, Yoast title /
description (132) / keyphrase / breadcrumb printed, og:image = the hero stand-in · all 235 page links 200 (one at a time
in the browser; `kti.report`'s parallel pass drew Cloudflare 522s on 217, as at Stage 1) · by hand: an area button
(Mindset & Well-being 38), a hero area card (→ Productivity & Time 18), a search that finds talks in another area
("negotiat" → 2 Sales talks, the filter back to All), the no-match line and its reset, the pager's last page (217–232),
every page link opens in a new tab.

**Fixed at the check:** the navy contact card's hill swoosh first sat in 72px of padding (`formSide`: the card's
content ended 72px above its foot) → now in the flow at the card's foot, tucked 28px under the last chip row (below the
hill's crest), brighter greens (hill `#4E9C72` / `#83BA9C`).

**Against the mock-up slices** (once):
| Section | Slice | Verdict |
|---|---|---|
| Hero | T1 s01 | **matches:** green pill, heavy navy H1 with "in Columbia" on its own line, amber tagline, search with the square green button, Explore All Topics (navy) · **differs on purpose:** the H1 is the product's, not the mock-up's "100+ … Topics for Your Team in Columbia" (question 3); "Request a Proposal" for "Download Topic List" (question 4); the intro's "30–120 minute" → the hub's 60 minutes; the photo fades into the page on its left (U27) where the mock-up has an amber-lined curve, a faint green hill across its foot; the "Try:" chips are layout A's |
| Area cards | T1 s02 | **differs on purpose:** 8 merged areas as white cards over the hero's foot (question 5, user Mauritius 2026-12-08), not the 17-tile strip |
| Library | T1 s03 | **differs on purpose:** the signed-off directory list (areas left, numbered rows, 24 a page, pager) for the area cards with 5 talks and "View all"; H2 without "(100+)", with the amber rule; the promo tile's line moves to the facts head |
| Help cards | T2 s01 | **matches:** 3 cards, green magnifier, amber (gears for the sliders), purple people; the centred navy button to the Customized page · layout A's wider middle card (B2) |
| Facts | T2 s02 | **differs on purpose:** the navy band with the Cocora Valley stand-in (layout A "E") for the white strip of 7; published figures only (question 6): 232 talks, 60 minutes longer on request, onsite or online, industry experts, 38 cities, reply within 1 working day; "Practical & Relevant" joins the topics row so the grid keeps six even cells (as Greece) |
| Get in Touch | T2 s03 | **matches:** form card left with "Get in Touch", the amber rule, a full-width navy submit; the help card right with phone, email, website and a green hill at its foot · **differs on purpose:** our form 12858 (Name · Email · Contact Number · Message · Consent · reCAPTCHA) for the mock-up's fields; the navy card (layout A) for the white panel with the bar chart and KTI mark; the 3 badges dropped (as Mauritius); the website row says columbia.knowlesti.com, not www.knowlesti.sg |

**Still open** (each with its default, from the section map; a sign-off accepts them): 1 layout A · 2 no country layer ·
3 H1 "… in Columbia" · 4 no download, Request a Proposal · 5 answered 2026-12-16: all 17 · 6 published facts · 7 navy-led with amber ·
8 form 12858 · 9 no FAQ · 10 stand-ins 9865 / 9915 · 11 no prices · 12 no map.

## Follow-up · 2026-12-16 (same session; draft 12875 a2a6cfba584056e3 → 926c83295797ad08)
User: *"Library must be based on Qatar Lunch Talks Topics"*; asked which areas and which pager (Qatar's pager pick was
open on its draft when asked; Qatar has since kept B): *"17 areas, whole page"* · *"B · minimal numbers"*.
- **Library** = Qatar's family catalogue (`countries/Qatar/motherpages-lunch/build-page.py` §3, as committed in d742050):
  eyebrow, H2 "All Lunch & Learn Topics **(232)**" (the count in green) with the amber rule; one white search field
  (green magnifier and focus ring) with "Showing n–m of N topics" under it; the area pills (All + 17, dot in the area
  colour, count in a mint badge, the chosen one navy) in **one row that scrolls sideways** with arrows and edge fades;
  fixed-size talk cards (216 px; 4 / 3 / 2 / 1 columns; 12 a page, 6 under 700 px) with banners in the site palette
  (green / navy / amber icons on mint or pale navy, labels green or navy), not the area colours; **Pager B** (arrows and
  7 fixed number slots, the current page a navy disc, no "Page n of N"); every talk also as a plain hidden list
  (`ol.mlt-src`) for search engines and no-script. The reference's directory list, its 8 area buttons and their CSS
  are gone (26 rules dropped).
- **17 areas on the whole page** (as Qatar's Tweaks 3): `talk-catalogue.md` now 17 areas (AI & Digital = Qatar's 6:
  Digital Citizenship, Social Media in the Workplace, Social Media Marketing from Technology; Internet Marketing
  Fundamentals, Managing Your Online Reputation, Prospecting and Lead Generation SEO Strategies from Sales). The hero's 8
  area cards → **the mock-up's own strip**: 17 tiles (icon on a tint square, the label, no count) on one white panel,
  centred rows of 9 (6 · 4 · 3 on smaller pages), the chosen tile tinted with a foot line; the facts band's topic list
  17 glass rows in 2 columns. One area for the whole page: a tile, a facts row or a pill sets the library (a pressed
  tile clicked again goes back to All); a search goes back to All. Icons: the mock-up strip's glyphs (`DESIGN.md` → AREAS).
- **Hero search** keeps its suggestions (areas, talks, "See all n results"); a pick or Enter now fills the library's
  search; Try chips the same.
- Meta description "… in **17** areas …" (Yoast, `kti.seoMeta`).
- **Check** (signed in, the draft): `check-page.py` OK; `kti.layoutAt` clean at 320 / 375 / 768 / 1440 / 1905 with the
  pill filter (`{buttons: '.mlt-lvM__chips button', items: '.mlt-lvM__grid > li'}`); `tinyText` counts the cards' 11 px
  area labels (Qatar's own size; not a flagged problem). By hand: AI & Digital pill → its 6 talks; hero tile HR &
  Workplace → 24 and pressed, clicked again → All; facts row Finance → 3; hero search "negotiat" → 2 in the library;
  no-match line and reset; last page 229–232; every card one height (216 px), new tab; no console errors. Live 595
  untouched (rawSha 3dbcec4d91596b6b).
- **Unsure, kept one-off** (say "rule" to make it one): that the next layout A domain starts its library from Qatar's
  catalogue with all 17 areas.

## Tweaks 1 · 2026-12-16 (same session; draft 12875 926c83295797ad08 → 7788bd3140ff08ac)
User (three marked elements): *"1. Turn this into page width, not card. 2. Remove the search bar since the adjacent
section has it 3. Can you replace Topic Areas with something else? It's too much."*
1. **Area strip** → a page-width white band under the hero (a 3px green-and-amber rule on top, a line under it), the 17
   tiles in centred rows of 9 inside the page column; no longer a card over the photo's foot (the hero's 132px foot for
   the overlap → 48px; the hill swoosh now at the photo's foot).
2. **Hero search removed**, with its suggestions and the "Try:" chips (they fed the same search); the two buttons sit
   28px under the intro. The library's own search is the only one; the script lost the suggestion code.
3. **Topic Areas** (17 glass rows in the facts band) → **three options**, one under the other, each labelled; pick one
   by looking: **A · How it works** (4 numbered glass steps: pick a topic · tell us about your team · we tailor the talk ·
   your team meets, 60 minutes, onsite or online) · **B · Topics to start with** (6 real talks as linked glass rows:
   Change Management, Conflict Resolution, Emotional Intelligence, Stress Management, Teamwork and Team Building,
   Customer Service; new tab) · **C · Next step** (a glass card "Not sure which topic fits?", reply within 1 working
   day, Explore All Topics + Request a Proposal). The next round keeps the pick and removes the others and their labels.
Check (signed in): `check-page.py` OK; `kti.layoutAt` clean at 320 / 375 / 768 / 1440 / 1905 with the pill filter; a hero
tile still sets the library (AI & Digital → 6); option B's links open in a new tab; no console errors; live 595
untouched (rawSha 3dbcec4d91596b6b). Builder = the saved page.
Written down: `DESIGN.md` → Changed in review · `build-page.py`. All three one-off (this page's look).
**Still open:** ~~the facts option, A, B or C~~ → A (below).
**Follow-up (user, 2026-12-16; 7788bd3140ff08ac → d08f0edf4934e70a):** *"In At a Glance, choose Option A"* → the four
steps kept under the profile grid ("How a lunch talk works"), options B and C, the three labels and their CSS removed ·
*"Remove this"* (the "Tailored to your team" pill on the middle help card) → removed. Check (signed in): 5 widths clean
with the pill filter; live 595 untouched. One-off.

## Tweaks 2 · 2026-12-16 (same session; draft 12875 d08f0edf4934e70a → f0d8d21982d860df)
User (the navy side card beside the form marked): *"1. Redesign the layout. Make sure that there is no whitespace."*
The card's parts are now groups (head · contacts · what happens next · topic chips · hills) that **share the card's
height evenly**, so no empty patch is left above the chips (before: the chips pushed to the foot, ~80px of blank navy
above them). Three options on **one card**, switched by the buttons **"Side card: Option A · Even / B · Two-tone /
C · Grid"** above the form (so each is seen beside the real form; the switch goes with the pick):
- **A · Even:** the card as it was, its groups spread evenly; steps 16px.
- **B · Two-tone:** navy head and contact tiles; a white lower panel takes the rest: the steps as green numbered circles
  on a dashed line, mint topic chips, the green hills at its foot.
- **C · Grid:** compact contact tiles (phone and **office hours** side by side: "Mon–Fri, 8:30am–5:30pm (Singapore)",
  the Contact page's; email and website full width), the steps as boxed rows.
At 1440 every option keeps the form card at its own 864px (none stretches it); the hills tuck 54px under the chips.
Check (signed in): `check-page.py` OK; `kti.layoutAt` (option A, the default) clean at 320 / 375 / 768 / 1440 / 1905
but one `brokenImages` on BG-02: the tab was a background tab, where lazy images never load (forced eager it loads, 200;
earlier runs in the front tab were clean). B and C checked by hand at 1440 and 375: no overflow, no side scroll. Live 595
untouched. Builder = the saved page (options and switch included until the pick).
**Still open:** ~~the side card, A, B or C~~ → all three turned down (below).

**Tweaks 2, from scratch (user, 2026-12-16; f0d8d21982d860df → 8bfa773db8afc79d → a18f13c6a454d7a8 → 7142e9062addbc4f →
547707711c21be38):** *"I cant see"* → the switch was there (signed-in preview, above "Get in Touch") but small: it is now
a dashed amber bar, "Pick a side card:". *"I don't like the options. Start from scratch."* → three new layouts with the
same contents (D white panel · E stacked cards · F navy over a green hill), saved, then *"When I said start from
scratch, I meant the contents included."* → **new contents**, three options (the earlier six and their contents — talk
to us, contact tiles, what happens next, topic chips — are gone from the builder):
- **A · Quick answers** (white like the form card): five answers from published facts only — how long (60 minutes;
  2, 3 or 4 hours on request) · onsite or online (anywhere in Colombia) · can you tailor a topic (yes) · how many topics
  (232 in 17 areas) · how soon a reply (1 working day); icon discs, lines between, green hills at the foot.
- **B · What to include in your message** (navy): a checklist for the form beside it — your team · dates · format and
  place · topics · goals; the amber "We reply within 1 working day" badge at the foot.
- **C · Photo**: stand-in **9908** (five colleagues at a round-table discussion, the About page's photo; slot IMG-03, a
  new photo slot if picked) takes the rest of the height, then a navy foot: "Talks that fit into your team's day", "A
  60-minute session over lunch, onsite or online.", the phone and email.
Every option is as tall as the form (864 px at 1440) and fills it: rows spread over the height, or the photo takes it.
Check (signed in): `check-page.py` OK; `kti.layoutAt` (option A) clean at 320 / 375 / 768 / 1440 / 1905; B and C at
1440 level with the form and at 375 with no overflow or side scroll; live 595 untouched. Builder = the saved page.
**Still open:** ~~the side card~~ → C (below).
**Pick (user, 2026-12-16: "Option C"; 547707711c21be38 → 71951f892b18ca14):** the photo card kept; options A and B,
the switch bar, its script and their CSS removed. The photo (stand-in 9908, slot **IMG-03**) takes the rest of the
form's height; the navy foot below it holds "Lunch & Learn in Colombia", "Talks that fit into your team's day", the line
and the phone and email. Check (signed in): 5 widths clean; IMG-03 measures 512 × 625 at 1440 / 1920, 704 × 240 at 768,
339 × 240 at 375, 284 × 240 at 320 (Stage 4: a subject that survives a tall crop and a wide strip). Live 595 untouched.

## After the sign-off · 2026-12-16 (draft 12875 71951f892b18ca14 → 4791173690b001ae)
User: *"Can you beautify the category icons real quick?"* → the 17 strip tiles: a 64px squircle (20px corners) with a
soft gradient of the area colour, a thin ring, a light top edge and a coloured glow; the icon 40px; hover lifts the tile
and tints the label; the chosen area turns the tile solid with the icon in white (a second drawing, swapped by opacity).
Phones: 54px tiles, 34px icons. Check (signed in): 5 widths clean with the pill filter; live 595 untouched. One-off
(this page's look).

## Push 1 · 2026-12-16 (user: "Push to live")
Draft 12875 sha 4791173690b001ae → live **595** (rawSha before 3dbcec4d91596b6b = the backup; after **4791173690b001ae**,
the next `expectLive`). The live page keeps its title "Lunch Talks", slug `lunch-talks-in-columbia` and its own Yoast title
(the site default "Lunch Talks - Knowles Training Institute Columbia", as the section map says); Yoast description (133)
and keyphrase "lunch talks in Columbia" set by `kti.seoMeta`. Template `elementor_header_footer`, Astra layout intact, no
featured image yet (Stage 4). Logged out at 320 / 375 / 768 / 1440 / 1905: HTTP 200, one H1 "Lunch & Learn Talks in
Columbia", form 12858 with reCAPTCHA, no WPForms, contact@knowlesti.sg only, og:image = the hero stand-in, 233 links all
fine, layout clean with the pill filter; 3 stand-ins until Stage 4. The draft stays the working copy (photos go on it,
then push again).

**Draft removed (user, 2026-12-16: *"We'll take care of the photos later. After pushing, please remove the draft."*):**
draft 12875 (sha 4791173690b001ae = live 595) moved to the **trash** by REST (not deleted permanently: Pages → Trash
restores it; slug now `lunch-talks-in-columbia-draft__trashed`). Live 595 still published, unchanged. Later tweaks and
the photos go on live 595.

## Tweaks 3 · 2026-12-16 (live 595 4791173690b001ae → 4375c3321b421618)
1. **Hero photo's rounded top-right corner removed** (the same fix Costa Rica got on 2026-12-16, its draft 11262
   54e0a09ada11dcc0). The starter's `.mlt-page .mlt-img{border-radius:14px;overflow:hidden}` rounded every corner of the
   hero photo; the left and foot fades hid three, the top-right showed (14px at 1440, confirmed). Columbia's hero has no
   mid-width banner (side photo 42% at 768–1100, hidden on phones), so a plain `.mlt-page .mlt-hero__img{border-radius:0}`
   after the hero mask rule (builder COL and the saved page, one `kti.edit`). Saved on **live 595** (no draft since
   Push 1; user: *"Yes, save to live"*). Check: radius 0 at 1440 after reload; `kti.layoutAt` 320 / 375 / 768 / 1440 /
   1905 clean. One-off (say "rule" to make the hero photo square in the starter for every lunch mother page).

## Tweaks 4 · 2026-12-16 (live 595 4375c3321b421618 → a000f424067e5b82)
1. **Blank gaps on phones removed.** At 375px the page widget was 9,443px around 5,539px of content and the form widget
   2,957px around 1,597px (~3,900px blank after "How it works", ~1,360px after the form). Cause: Elementor 4.4.3's
   `.e-con.e-flex{--flex-wrap:var(--flex-wrap-mobile)}` below 768px makes the container a wrapping flex column, and the
   widgets (no width) around the inline-size `.mlt-page` were measured at the wrong width. Fix (the user's, tested in the
   DOM): `.elementor .e-con:has(.mlt-page)>.elementor-widget{width:100%}` in builder COL and the saved page, one
   `kti.edit` on **live 595** (user: save to live) + `kti.elFlush`. Check, fresh load: each widget's height = its
   `.elementor-widget-container` (320: 5,927 / 1,650; 375: 5,626 / 1,582, page 8,932px; 430: 5,431 / 1,544);
   `kti.layoutAt` 320 / 375 / 768 / 1440 / 1905 logged out clean. **Rule** (user): `shared/rules/wordpress-rules.md` →
   *Elementor widget width* (the fix and the widget-height check, since `deadSpace` misses it) and the lunch starter's
   `OWN` (`products/motherpages-lunch/tools/starter-build.py`).

## All mother pages · Tweaks 1 · 2026-12-17 (live 595 a000f424067e5b82 → 987d8032439a81ab)
User: Columbia → Colombia on every mother page, the slugs too, redirects from the old URLs, the footer's
columbia.knowlesti.com link kept (the leadership page's review-notes quote it in full).
- Text: every "Columbia" → "Colombia" (2: the H1's "in Colombia", a CSS comment); the 3 links to the other two hubs →
  their new slugs. Host (246: the contact card's website tile and the photo URLs) and talk slugs (231 links) unchanged.
- Slug `lunch-talks-in-colombia`; title "Lunch Talks" kept; Yoast title "Lunch Talks - Knowles Training Institute
  Colombia" (was the site default with "Columbia"), description and keyphrase with Colombia.
- Redirect: 301 `/lunch-talks-in-columbia/` → `/…-in-colombia/` (Redirection id 6, query passed on).
- Checked logged out as the leadership page (301 → 200, title, canonical, footer link).
