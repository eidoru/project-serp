# Qatar · Leadership mother page · review notes

Signed off: 2026-12-15 (user: "Qatar tweaks have been signed off. Hold off the photo session for now.") · draft 92358
sha 449b67084b3baeff (Tweaks 5 follow-up 2) · live 81405 untouched, not pushed (the push waits for the user's "push to live").
Stage 4 on hold: 2026-12-15 (user: "Hold off the photo session for now"): the stand-ins stay (IMG-01 87760 · IMG-08 87800 ·
IMG-09 87828 · IMG-10 + BG-01 90156); the user's 10 photos stay in `images/`, not uploaded. Nothing saved.
Settled at sign-off: Yoast SEO title → the H1 (set on the draft; the push sets it on the live page) · stand-ins → kept
until the photo session · the map → drawn in this page's builder, left as is · the theme side-header icons → left as the
theme draws them. The 404 footer link found in Tweaks 5 follow-up 2: fixed in Tweaks 6 (below).

Signed off again after Tweaks 6: 2026-12-15 (user: "Qatar tweaks has been signed off. Proceed with the next stage. Do not
do the photo session for now."; asked in chat, the user chose "Push to live now").
Push 1: 2026-12-15, draft 92358 sha 3ac48992186f98e1 → live 81405 (rawSha before 7a3e7a51d5205f6b = the backup, after
0192d13f158e83c8); template 100% Width; editor on 81405: title bar No, first featured image No, footer widgets and
copyright `no` (Avada 7.17 hidden inputs), Yoast title / description / keyphrase / breadcrumb from the section map.
The draft stays the working copy (photos later: draft first, then Push 2). Stage 4 still on hold (stand-ins live).
Check after Push 1 (logged out, 7 widths): HTTP 200, title / H1 / meta (126) right, 10 FAQs, contact@knowlesti.sg only, no
bad links or words, no WPForms; 5 stand-ins (expected); og:image none until Stage 4 sets the featured image. Layout: the
known flags only (footer columns 768/1280, §14 cards 90px at 768) + `.ml-g3` text starts 4px at 1440. The plain URL showed
the old page for ~3 min (host cache, `DOMAIN.md` → Caching).

## Tweaks 6 · 2026-12-15 · footer details from the home page (sha 449b67084b3baeff → 3ac48992186f98e1)
User (after the sign-off): *"In regards to the footer, use the footer details instead in the home page"*. The in-page
footer keeps its look; its details now follow the home page's footer (`footer.kqh-foot`, details in `DOMAIN.md` → Footer
details): Quick Links + Download Course Brochure · the home page's 8 Course Categories, each linked to its own page
(Leadership Training → `/leadership-training-courses-in-qatar/`, fixing the 404) · the phone +65 6714 6663 first under
Contact Us (library icon `smartphone`) · the © bar as the home page's: Copyright © 2026–2027 | Knowles Training Institute
Qatar (→ home) | All Rights Reserved | Privacy Policy | Terms and Conditions | Cookies. "Copyright ©" rather than the
home page's "© Copyright": the © check needs the years right after ©. The bar's CSS is scoped to `.ml-footer`
(`.ml-fbar` is also §13's format bar class, a grid). One `kti.edit` (footer swapped whole through the bridge + 5 CSS lines);
builder too. Checks: `kti.report` signed in at 320–1920: only the known flags (footer columns at 768/1280, §14 at 768,
`.ml-g3 4px`); the 9 new site links 200 with content; the bar one line at 1920.
Learned: Qatar's footer details → `DOMAIN.md` (a site fact). One-off for this page so far: the other Qatar pages (Lunch
Talk, lunch mother draft 92558, …) keep the starter footer until asked; say "rule" to make the home page footer the
source on every domain.

## Tweaks 5 follow-up 2 · 2026-12-15 · §11 navy card level with the 2×2 cards (sha b150673a37d96c55 → 449b67084b3baeff)
User: the navy card still ended below the second row of cards. Cause: each `.ml-kway` card had `margin-bottom:20px` (the
row spacing of the subgrid cards), so the grid's box, and the stretched navy card, ended 20px below the visible cards (the
round's own check measured the grid's box, not the cards: my mistake). Fix: the gap moves to the grid
(`.ml-kways{row-gap:20px}`, `.ml-kway{margin-bottom:0}`; card sizes unchanged: 133px at 1440+). The navy card is laid out
top to bottom: stats at the top (`justify-content:flex-start`), the map + city chips centred in the space left
(`.ml-place__geo{flex:1 1 auto;align-content:center}`), "Live online" on the bottom padding (`margin:auto 0 0;
padding-top:14px`); map max-height 220 → 200px, so the card's own content (≈441px) stays below the cards' column
(465–485px) and never sets the row height. `.ml-local` was already one grid, `align-items:stretch`. Measured (saved page):
navy bottom − last card bottom = **0px** at 1440/1600/1920/2560; stacked below 1440 (container ≤1060px) at natural
heights (no overflow). `kti.report` at 7 widths: the known flags only. Found in passing, not changed: the in-page footer's
"Leadership Training" link (`/leadership-skills-training-courses-workshops-in-Qatar/`) is 404 (lower case too).

## Tweaks 5 · 2026-12-15 · draft 92358 (sha bb46ba0bcd207f03 → 95f775d3019e189a → b150673a37d96c55)
Session named Tweaks 5 because the audit log already had a Tweaks 4 (the sessions list had only up to Tweaks 3).
1. §11 navy map card: the white "Doha, Qatar" pill is gone; the heading moves up to the card's top padding (its 14px top
   margin is now 0; the unused `.ml-chip` CSS has been removed).
2. Navy card height: removing the pill was enough: card 515 → 485px at 1920 (was 29px below the 2×2 grid), bottoms level
   at 1440 and 1920 (0px apart). Padding and map (220px) unchanged; stats, map, city chips, "Live online" kept. Below 1440
   the section stacks, so there's nothing to line up.
3. §6 Senior leaders: "Change Management and Leadership" (Intermediate) → **Change Management and Organizational
   Leadership** (Advanced in `course-catalogue.md`, the site's own level; page 200). The level was not relabelled. The
   same theme (change), so the card's line "strategy, change and influence" still holds. Other Advanced candidates if
   the user prefers: Transformational Leadership: Inspiring Change and Empowering Teams · Adaptive Leadership · Crisis
   Leadership · Strategic Vision and Planning. §3/§4/§17 keep the Intermediate course (not in the list).
4. §6 pathway cards: the three coloured level foot bars are gone (`grid-row: span 7` → 6, foot CSS removed incl. the
   ≤420 rule); per-course level chips kept.
   Follow-up: at 1920 the new name wraps, so the other two cards had 20px of empty space under their lists → the list rows
   now spread evenly (`align-content: space-between`), and every card ends 21px under its last course at every width.
Checks: cards equal height per row (1440/1920: 3 across; 1024–1280: 2 + 1; ≤768 stacked, no clipping);
`kti.report` signed in at 320/375/768/1024/1280/1440/1920: only the known flags (footer columns, §14 at 768, `.ml-g3 4px`
from the level pills); link check empty. Builder + section map + DESIGN.md too.

## Tweaks 4 follow-up · 2026-12-15 · hero photo hidden on phones (sha 8bc9e512413bedb2 → bb46ba0bcd207f03)
User asked whether hero images don't load on phones. Found: the shared rule (2026-11-19) hides photos on phones; the
leadership checklist keeps the hero ("except the hero"); the Nigeria starter hides it. User: **"Hide it on phones"**.
The hero `<picture>` gets the 1×1 GIF source at ≤767px (not downloaded, like the other photos) and `.ml-hero__ph` is
hidden at a ≤767 container; the facts card sits 28px under the buttons. Tweaks 4's arch fix now shows from 768 up only.
`kti.layoutAt` signed in at 7 widths: clean (known flags); 320–767: no hero photo, GIF loaded. Builder + section map too.
Unsure whether this is the product default (checklist + starter disagree): one-off for now.

## Tweaks 4 · 2026-12-15 · draft 92358 (sha 56264742dd3e2d9a → 8bc9e512413bedb2)
The user's list "mobile fixes" (4 items), in the same session as Tweaks 3:
1. **Hero arch (phones):** the gold line's left edge was at 14px, 4px outside the content edge (18px) that the facts card
   keeps. Now at 20px (arch `left:20px` at ≤767): the whole frame sits inside the column.
2. **Facts card (phones):** the tablet rule `li:nth-child(3){padding:0}` out-ranked `li+li{padding-top:14px}`, so the
   divider above "3 Formats" touched the row. Now every row 16px above and below, a 1px divider between each (none
   above the first), card padding 4px 20px, tiles 48px (40px at ≤420, as before), icons centred on the two lines.
3. **Course search:** the field was capped at 600px; now the full content width at every width (same left and right as
   the accordion, measured 320–1920). The "showing" line goes under it.
4. **Card bands (all 8):** on phones (≤767, where the band stacks) the button is `width:100%` of the padded box,
   centred label. Wider screens keep the one-row band with the button on the right (a full-width button there would
   break the row).
One `kti.edit`; the builder has the same CSS. `kti.layoutAt` signed in at 7 widths: clean (the known flags only).
Written down: `DESIGN.md` → Changed by the user (Tweaks 4).

## Tweaks 3 · 2026-12-15 · draft 92358 (sha b9b83af1169a66ce → 56264742dd3e2d9a)
The user's list (one item, §13 *Programme formats & duration*): the clock on the six format cards.
1. **Moved** from the card's top-right corner into the figure row, straight after the duration ("½ day ◷"), centred on
   the big figure (within 2px). **Enlarged** to 30px (it was 30px, but the library's filled stopwatch read ~20px).
   **Coloured** by `currentColor` = the card's `--c` (the same variable as the figure, bar and legend). **Outline**: the
   line clock (`P["clock"]`, 1.75 stroke) instead of the library's filled glyph, as the user asked (the one exception to
   the Tweaks 2 library set). **Gap** 10px. **Smaller** on narrow widths: 26px at ≤767, 22px at ≤420; the figure row
   is `nowrap`, so it never wraps (at 320 "Weeks to months" + clock fills the card exactly). `aria-hidden="true"`,
   `role="presentation"`, no title.
Not changed: the duration words, descriptions, bars, legends, notes, padding, grid; the head's "Half a day to five
days" fact keeps its library clock (not on the cards). One `kti.edit` (CSS rule + 6 cards by one regex); the builder
has the same change (`FMT_CLOCK`). `kti.layoutAt` signed in at 320/375/768/1180/1280/1440/1920: clean (only the known
flags: footer columns, §14 at 768, `.ml-g3 4px`).
Written down: `DESIGN.md` → Changed by the user (Tweaks 3). One-off otherwise.

## Tweaks 2 follow-up · 2026-12-15 · all icons from the library (sha 2a89bbe9317475d1 → b9b83af1169a66ce)
User: *"A lot of the icons in the web page still use flat icons. I want all icons changed."* Asked which way (the
remaining outline icons vs the library's flat set): **"All to the library set"**. Every remaining outline icon on the
page is now a shared-library icon (`LMAP` in the builder: tiles of every card set, hero and facts chips, journey
circles, application and practice heads, FAQ group heads, level chips, ticks (a drawn flat tick), the search clear (a
drawn flat ×), pins, CTA points and services, the delivery-step arrows). Cut-outs take the colour behind each icon (the
card's tint, the navy or the maroon). No two cards of one set share an icon. The in-page footer's mail, website,
location, clock and arrows too (this page only). Kept: the three testimonial quote marks (typographic), the LinkedIn /
Facebook brand marks, the Featured illustrations, the theme's sidebar icons (site-wide, not this page). Page 371 KB
(was 294 KB: the library icons are larger than line icons). `kti.layoutAt` signed in at 7 widths: clean (the known flags).

## Tweaks 2 · 2026-12-15 · draft 92358 (sha d921db9840c159ce → 2a89bbe9317475d1)
The user's second list (7 items), sent in the same session as Tweaks 1 (renamed *MP Leadership Training · Tweaks 2*).
Builder changed, its build saved with `kti.put` (67fbc5b3b207e8db · 37f1bcd1912cfb84 · 2a89bbe9317475d1).

| # | Item | What changed |
|---|---|---|
| 1 | Fact cards | one line each at desktop widths (3 columns, ≥1061px container): Common goals "Delegation, coaching, change" (the suggested "Delegation, coaching, performance" is 250px, wider than the 211–222px a card holds there), Customisation "Your industry and language"; the others already fitted; chip gap 12px; same height |
| 2 | Featured cards | flex column: each description right under its own title, the meta row (audience · level) and "View Course" pinned to the foot (`margin-top: auto`), so they line up per row; "Change Management and Leadership" shown as "Change Management &amp; Leadership" (one line at 1920; the link and title attribute keep the full name) |
| 3 | "74 courses across 6 areas" | on the H2's line, right, last-baseline aligned, right edge flush with the list (grid head); on phones under the intro, left |
| 4 | What you can expect | 6 items, 3 a column (left: discussion · exercises · reflection; right: scenarios · peer learning · action plan); "Course materials to keep" removed; label centred; one row grid |
| 5 | Leadership training in Qatar | panel padding 22px top/bottom (was 30), tighter gaps, map ≤220px tall; card titles one line ("Industry examples", "Multicultural teams", "Regional facilitators", "Regional reach") and texts of even length, so both rows are 133px at 1440 and 1920; columns end level (within ~10px at 1440 and 1920); no 1fr / 100 % stretch, no centring, still 2 columns |
| 6 | Format cards | descriptions `min-height: 2lh` (3em fallback), so every card's bar, legend and ✦ line sit at the same place in every row; the rows stay on subgrid (it also holds when a description wraps to 3 lines on a narrow width, where flex alone would not); notes one line: "One skill, practised in depth." · "Balanced depth and practice." · "Practise, get feedback, plan." · "Each day builds on the last." · "Reinforced between real work." · "Courses built around your goals." (the suggested "Courses sequenced around your goals." is 275px, wider than a card's 247px) |
| 7 | Icons | one flat two-tone set from the shared library (`shared/icons`, kti_cardart): people + column-chart (course meta), clock (format cards and the formats head), calendar / compass / chart / briefcase / toggle / medal / chat (all seven card bands, so they match), star (✦ notes), book (catalogue count), magnifier (search). The library has no arrow: one drawn in the same style (filled disc, arrow cut out), used for every arrow (View Course, Browse all ↓, Available courses ↓, Read All Reviews ↗, recommended course, related cards). Sizes as before (band icons 28px). The Featured illustrations unchanged |

Not changed: the sidebar's search, LinkedIn and Facebook icons belong to the theme's side header (every page of the site),
not to this page: left as they are (still open below).

Check: `kti.layoutAt` signed in at 320/375/768/1180/1280/1440/1920: no side scroll, spill, cut text or broken image;
flags only the known ones (footer columns, §14 at 768, `.ml-g3 4px` from the level pills).

Learned: this page's look → `DESIGN.md`. One-off (say "rule" to make it one): small UI icons from the shared Style D
library with a drawn flat arrow (here at the user's word; other pages use line icons).

Still open (defaults applied):
1. Yoast SEO title = the H1 (Q7, the user checks it later): set on the draft; the push sets it on the live page.
2. Stand-ins are replaced by the user's photos at Stage 4 (the user uploads `images/` first).
3. The map is drawn in this page's builder from the country's map data (no `page` block in `map-config.json` yet): leave it.
4. The sidebar (theme side header) icons: left as the theme draws them; changing them changes every page of the site.

## Tweaks 1 · 2026-12-15 · draft 92358 (sha 35f021f505e4a552 → d921db9840c159ce)
Session *MP Leadership Training · Tweaks 1*. The user's list of 10, all saved on the draft (the builder's output was
byte-identical to the saved page, so the builder was changed and its build saved with `kti.put`, four saves:
99e7fee93275b965 · ef6b937ee9024570 · c55ac22e2601fa71 · d921db9840c159ce).

| # | Item | What changed |
|---|---|---|
| 1 | Hero image | the arch photo now runs the full hero height (top to bottom, behind the fact strip) and is wider: 48 % of the width (was 42 %; 44 % under 1000px), right edge flush; the copy column narrowed to match; arch band + gold line unchanged, rescaled; `object-fit: cover` kept |
| 2 | `.ml-facts` | white-to-blush gradient panel, soft border + shadow, a maroon-to-gold top line; each fact a mini-card (no dividers) with its icon in a 46px pastel chip; hover lifts the card, tints it and fills the chip in the card colour; 2 columns ≤1060px, 1 on phones; words unchanged |
| 3 | Catalogue search | a rounded search field (search icon, maroon focus ring, × clear) under the intro; live filter on course name, line and area (every word must match); matching areas open, others hide, count pills say "n matches"; status line "n courses in n areas"; a "no results" card with a contact link; Esc or × restores the accordion as it was |
| 4 | Pathway lines | shortened to two lines at every width (320–1920): "For first-time supervisors, team leads and high-potential staff." · "For managers who delegate, coach and manage performance." · "For heads of department and executives who lead strategy." |
| 5 | §10 "Discuss your use cases" | the plain row → the page's card band (briefcase icon), copy and button as they were |
| 6 | Map of Qatar | in the navy panel under the two stats (now side by side): the real outline (`C/map/qatar-map.json`) as a gold line on navy, maroon pins ringed in gold at the true positions of Doha (largest, with a pulse), Al Rayyan, Al Wakrah, Al Khor; the city chips sit beside it as its legend; pin ↔ chip light up together on hover, focus or tap; "Live online: wherever your teams work in Qatar" as a note, no pin. Labels never overlap (one scale at every width). The panel is a little wider (columns 1.35 : 1, were 1.75 : 1) so it ends level with the left column (614px at 1440) |
| 7 | Format cards | the six cards share their rows (subgrid): descriptions, bars, legends and the ✦ notes line up per row at every width; equal heights; nothing truncated |
| 8 | §14 "Discuss Customised Training" | the plain row → the card band (sliders icon), copy and button as they were |
| 9 | Testimonials | the three knowlesti.sg reviews the Portugal and Mauritius leadership mother pages quote, word for word (Singapore Institute of Management · Global PSA · FrieslandCampina Development Centre AMEA Pte Ltd); each with its logo from this site's Media Library (78866, 78867, 78868; 168–200px shown at 44px) in a 60px white chip beside the name; course lines removed; "Read All Reviews" unchanged |
| 10 | Related topics | a 76px inline SVG banner on top of each card (`viewBox` + `xMidYMid slice`, width 100 %): waves · rings · meeting lines on a grid · overlapping circles · stripes and a diamond · rising steps, in the card's pastel with one gold line and one maroon dot; icon, name and arrow below; hover lifts the card, nudges the arrow and shifts the banner |

Check: `kti.layoutAt` signed in at 320/375/768/1180/1280/1440/1920: no side scroll, spill, cut text or broken image;
flags are the Stage 2 ones (the shared footer's columns, §14's two cards at 768) and `.ml-g3 4px` (the pathway / skill
cards' right-aligned level pills, unchanged). Search, clear and restore tried in the page.

Learned (where written):
- this page's look (hero, facts panel, search, map panel, reviews, related banners) → `DESIGN.md`;
- the reviews → `section-map.md` §16;
- one-off (say "rule" to make it one): **card bands instead of the plain rows (U39) on this page**: §9 · §10 and §13 · §14 ·
  §15 now each have a band, next to each other (the user's call here; U39 says 2–3 sections apart).

Still open (defaults applied):
1. Yoast SEO title = the H1 (Q7, the user checks it later): set on the draft; the push sets it on the live page.
2. Stand-ins are replaced by the user's photos at Stage 4 (the user uploads `images/` first).
3. The map is drawn in this page's builder from the country's map data (`C/map/map-config.json` has no `page` block
   for the shared `kti_build.country_map` yet; the Qatar Lunch Talk draws its own too): default, leave it as is.

## Stage 2 · 2026-12-15 · draft 92358 (sha 35f021f505e4a552)
Preview (signed in): https://qatar.knowlesti.com/?page_id=92358&preview=true. Built from `build-page.py` (no starter
components left: each section's shapes from its mock-up slice, `section-map.md` → look ←). Stand-ins (shown on no other
public page, 2026-12-15): IMG-01 87760 · IMG-08 87800 · IMG-09 87828 · IMG-10 + BG-01 90156.

| § | Section | Against its mock-up look |
|---|---|---|
| 1 | Hero | matches: flag mark eyebrow, two-line H1 with "Qatar" maroon, arch photo (maroon band + gold line), fact strip over its foot. Differs on purpose: no trust line (no published figure), no arrow in the buttons (U32), strip 2 × 2 below a ~1180px column (U30) |
| 2 | What is | matches: copy left, 2 × 2 cards, grey facts panel 3 × 2 with the hairline, centred link. Copy is leadership training, not Lunch & Learn (Q1) |
| 3 | Problems | matches 2-s11 icon cards, as 3 × 2 with tag, problem, line and a real course; + card band (D8) |
| 4 | Featured | matches 1-s07 card shape; differs on purpose: Style D icon header instead of the photo (Q5) |
| 5 | Catalogue | matches 2-s01 accordion (tinted icon, count pill, +/−, first open, 3-across cards); all 74 courses |
| 6 | Pathways | matches 3-s05 (photo, maroon card, 3 icon rows) + 3-s01 cards; the maroon card holds a question, not a quote (no invented quote) |
| 7 | Compare | the mock-ups' finish (navy head, level chips); 2 × 2 cards under a 900px column |
| 8 | Journey | matches 4-s01 (tinted circles, dashed line); outcomes as aims, no results claimed |
| 9 | Skills | matches 2-s09 navy band with the pattern; + dark card band |
| 10 | Applications | matches 3-s06 tinted-head cards (6, not 4); photo IMG-09 beside the head; plain centred row (U39: §9 has a band) |
| 11 | In Qatar | copy + cards left, a navy place panel right with the "Doha, Qatar" chip (no photo in the set for it, Q5) |
| 12 | Delivery | 5-s03 step row with hairlines, arrows on the hairlines (U26); 4-s07 ticks |
| 13 | Formats | 4-s03 cards: big figure + unit, timer icon, bar + legend (the ways each format runs); no prices; + card band |
| 14 | Standard vs customised | matches 5-s01–s04; plain centred row → Customized page (U39) |
| 15 | Facilitators | matches 5-s05 cards; + card band (section map) instead of the centred line |
| 16 | Testimonials | matches 5-s08 without the statistics; the 3 home-page reviews in full, word for word |
| 17 | Practice | matches 6-s01 tinted-head cards with the 4-row table; sectors only, "Designed so …" (no results) |
| 18 | Insights | matches 6-s04 (photo left, 5 stacked cards), numbered, no arrows (no articles) |
| 19 | Related | matches 6-s07 link cards → the hub's Avada tabs (`#tab-…`); no brochure band |
| 20 | FAQ | two columns of five with the mock-up's 4 group heads; + card band "Still have a question?" |
| 21 | CTA | 7-s05 maroon band, centred; BG-01 faint under it (luminosity, 20 %, behind the content: U16/U24 rather than a photo under an overlay). Hub button says "Explore Corporate Training" (C7: the mock-up's label wraps at 320) |
| 22 | Footer | the in-page KTI global footer (Q8); the theme footer hidden |

Differs on purpose / for the user to decide:
- The shared footer's columns end unevenly at 768–1280 (`deadSpace`/`textStarts` on `.ml-fgrid`): the same footer as the other Qatar pages.
- §14 at a 768px column: the two list cards differ by ~90px (their items wrap differently).
- Link check: the first report got Cloudflare **522** on many course links (the server's known instability under a burst of requests); every link was 200 at Stage 0.

Still open (defaults applied):
1. Yoast SEO title = the H1 (Q7, the user checks it later): set on the draft; the push sets it on the live page.
2. Stand-ins are replaced by the user's photos at Stage 4 (the user uploads `images/` first).

## Tweaks 7 · 2026-12-15 · draft 92358 (sha 3ac48992186f98e1 → 58594bdbe5ddc188)
List (user): *"can you change the placeholder images to something related to Qatar and to the webpage?"*
- Every unused Qatar photo in the Media Library was scenery (Khor Al Adaid dunes 90229; the Doha skyline 90156 is already
  IMG-10); every Qatari office photo is on another public page; the rest is generic stock or watermarked iStock comps.
  Asked once; user: **reuse other pages' photos** (over the 2026-12-14 no-repeat rule, this page only: one-off).
- IMG-01 hero: 87760 → **90239** `2026/11/qa-cct-hero-background.webp` (1600×1100, three colleagues, one in a ghutra, West
  Bay window; also the Customized page's hero), object-position 64% 50%.
- IMG-08 pathways: 87800 → **90237** `2026/11/qa-cct-context-photo.webp` (1200×1080, a facilitator at a flip chart, Doha
  skyline; also on the Customized page), 50% 50%.
- IMG-09 workplace applications: 87828 → **90157** `2026/10/qatar-office-banner.webp` (1881×836, a boardroom meeting; also
  on the home page), 35% 50%.
- IMG-10 + BG-01 kept: 90156 Doha skyline (already Qatar, on no other page).
- Builder too (`PHOTOS`, the stand-in's own object-position as a 5th value). Checked at 1500: all four slots load, no
  broken images; phones unchanged (photos hidden ≤767). Live 81405 still has the old stand-ins until a push.

### Tweaks 7 follow-up · 2026-12-15 · sha 58594bdbe5ddc188 → ab00cdca54fe01e3
User: *"Can you find other images?"* Went through all 247 wide photos of the Media Library (not only keyword hits) and
took Gulf / Middle-East looking office scenes that no home, mother or child page shows (each appears only in old blog
posts, which the no-repeat rule does not cover), so the rule holds again (no repeats with the home or Customized pages):
- IMG-01 hero: 90239 → **88721** `2025/08/pexels-mart-production-7255384-2048x1365.jpg` (a presenter in a suit at a
  whiteboard), 72% 50%.
- IMG-08 pathways: 90237 → **87889** `2025/08/man-7956041_1280.jpg` (a smiling executive on a high-rise balcony, city
  skyline), 40% 50%.
- IMG-09 workplace applications: 90157 → **89195** `2025/08/19-1536x1024.jpg` (a team at laptops, a colleague in a green
  hijab), 50% 22%.
- IMG-10 + BG-01: 90156 Doha skyline kept. Other candidates if wanted: 89664 (an executive at a laptop on a city street).
- Builder too. After the save: all four slots load, no broken images.

### Tweaks 7 follow-up 2 · 2026-12-15 · sha ab00cdca54fe01e3 → 75cb992838dcbdc1
User: the hero photo's bottom-left corner square, the other three corners as they are, nothing else in the hero touched.
The rounding was on the hero `<img>` (the arch curve top-left from `.ml-arch img`; 14px on the other three from the general
`.ml-img` rule): `border-bottom-left-radius:0` added to `.ml-arch img` only, so the other photos (20px / 16px) and the
maroon/gold arch are unchanged. Checked at 1440: hero img radii = arch | 14px | 14px | 0px. Phones unchanged (the hero
photo is hidden at ≤767). Builder too.

## Push 2 · 2026-12-15 (user: "push the draft to the live page")
Draft 92358 sha `75cb992838dcbdc1` → live 81405. Before: the live rawSha was `7b097b065358a300`, not Push 1's `0192d13f…`:
revision 92730 (same account, 28 s after the push) was Push 1's own editor save (options + Yoast), where Avada added its
default column attributes (`background_blend_mode`, `hover_type`, `border_position`); the page HTML was still Push 1's
(sha `3ac48992…`), so nobody else had changed it. `kti.push` with `expectLive: 7b097b065358a300` → live sha = draft sha,
rawSha `4deb31af6b3bf5db`; no editor step (second push: options and Yoast stay). `kti.report` logged out at
320/375/768/1440/1920: 200, title and H1 as before, 10 FAQs, 90 links with none bad, no title bar, no broken images; known
flags only (footer columns + §14 cards at 768, `.ml-g3 4px`). The plain (cached) URL serves the new hero too.

## Push 3 · 2026-12-15 (user: "Push to live") · the final photos
Draft 92358 sha `92ca574577d463eb` → live 81405 (`expectLive` `4deb31af6b3bf5db` = Push 2's rawSha) → rawSha `2f39e5c83ee37e62`,
featured 92844 carried over. `kti.report` logged out at 320/375/768/1440/1920: 200, title and H1, 10 FAQs closed, 90 links none
bad, 0 stand-ins, every image loads; known flags only (footer columns + §14 cards at 768, `.ml-g3 4px`). **But og:image was
empty:** the live page had no featured image before, and the REST push does not rebuild Yoast's indexable. A fresh editor
tab of 81405 → `kti.options()` + `kti.seo({…})` (the section map's values) + `kti.editorSave({expectId: 81405})` → Yoast
og:image = the hero, `ogIsHero` true logged out; rawSha `8fc7a65fca66524d` (Avada's attributes, page sha unchanged).

