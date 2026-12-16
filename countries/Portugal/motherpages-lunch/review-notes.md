# Portugal · Lunch mother page · review notes

Signed off: 2026-12-08 (user: "signed off", session *MP Lunch Talks · Sign-off*) · draft 9255 sha 82e098abbd7081f0
(checked; live 53 untouched, rawSha 09a5ed33cb3e5833 = the backup's). Stage 4 (photos) and the push wait for the user.
Settled at sign-off: heading font → Plus Jakarta Sans 800 + Inter (kept, as Mauritius) · facts backdrop BG-02 → stand-in
6644 Porto riverside until the photos (hero IMG-01 6639) · the site footer's broken logo (`#colophon`, hidden on this page)
→ left as it is (a site change needs the user's OK) · Contact links → `/contact-us/` (`/contact/` redirects to a talk
page) · the 768 footer's 2 × 2 → left as it is (the shared footer module) · the older items of Tweaks 1 and the Stage 2
builds (options A–C, badges, promo tile, panel colours, card cues) → moot: Tweaks 2 replaced that page with the
Mauritius look. Still open outside this page: `tools/starter-mockups.py` (the job guide makes the signed-off builder
the starter for the next domains; Portugal's page came from Mauritius by `from-mauritius.py`, a one-off record, so the
starter would be Mauritius's `build-page.py` with its tweaks: default, made when the user asks).


## Tweaks 3 + push (2026-12-08) · session *MP Lunch Talks · Tweaks 3 + live* · draft 9255 82e098ab → **f27b7f3c018963b2** → live 53
1. *"When I click on a Topic Area in At a Glance, the sidebar in the directory changes position. Fix it."* → the
   directory's area sidebar was `position:sticky; top:96px` and 60px shorter than the talk list (536 vs 596px), so the
   long scroll up from At a Glance carried it 60px low and it slid back as the list arrived (also whenever the page
   scrolled past the list top). `kti.edit`: `.mlt-page .mlt-dir__side` → `position:static` (no `top`). Measured after:
   the sidebar's top = the list's top during the whole jump (a2, a5) and at every scroll position. Mauritius made the
   same change on live 49 (its Tweaks 4), so the two pages match again.
2. *"After that's done, push to live."* → **Push 1:** `kti.push(9255, 53, {expectSha f27b7f3c, expectLive 09a5ed33 =
   the backup's rawSha, form 9336})`: live 53 rawSha **f27b7f3c018963b2** (= the draft), template
   `elementor_header_footer`, flushed; title "Lunch Talks", slug and the empty Yoast title kept. `kti.seoMeta(53)`:
   description (*"… 232 practical lunch & learn topics in 8 areas …"*: the section map said 16, the page has shown 8
   since Tweaks 1) and keyphrase "lunch talks in Portugal" (read back; the description is in the public page's head).
   The draft 9255 stays the working copy (later rounds: draft, then push again with `expectLive` f27b7f3c).

Checks: `kti.layoutAt` draft (signed in) and live `/lunch-talks-in-portugal/` (logged out) at 320 / 375 / 768 / 1440 /
1920: no sideways scroll, spill or out-of-box, one H1, no broken image; the 768 footer's 2 × 2 as before (on purpose).
The live page logged out (curl) carries the new rule, form 9336 and the H1. Talk links unchanged since their last check.

## Tweaks 4 (2026-12-08) · session *MP Lunch Talks · Tweaks 4* · draft 9255, sha f27b7f3c018963b2 → **5658818160ce5b98**
Live 53 untouched (still f27b7f3c018963b2): these changes reach it with the next "push to live".
1. *"Remove the rounded corners of the hero image"* → `.mlt-hero__img` `border-radius:0` (it had the shared `.mlt-img`
   14px corners): square corners.
2. *"Move the hero image a bit to the right, increasing the solid background space"* → the photo stays fixed to the
   page's right edge but is narrower, so its left edge sits further right: width 50% → **44%** (≤ 1100px: 42% → **38%**;
   hidden on phones as before). Tried in the page first (DOM), then saved.

Checks: `kti.edit` + `kti.elFlush` (template, content, Astra meta put back) · `kti.layoutAt` (signed in, draft) at
320 / 375 / 768 / 1440 / 1920: no sideways scroll, spill or out-of-box; IMG-01 634px wide at 1440, 838px at 1920; left on
purpose: the shared footer's 2 × 2 at 768.

Written down: `DESIGN.md` → Differs from Mauritius (square hero photo corners, 44% / 38% width). One-off otherwise.

### Push 2 (2026-12-08) · user: *"Push to live. Move the draft to trash."*
`kti.push(9255, 53, {expectSha 5658818160ce5b98, expectLive f27b7f3c018963b2, form 9336})`: live 53 rawSha
**5658818160ce5b98** (= the draft), template `elementor_header_footer`, flushed; title, slug and Yoast kept (the
description is in the public page's head). Checked logged out: curl shows the new hero rules, form 9336 and one H1;
`kti.layoutAt('/lunch-talks-in-portugal/')` at 5 widths clean (768 footer on purpose). Then draft 9255 → **trash**
(REST delete without force: restorable, slug `lunch-talks-in-portugal-draft__trashed`). Later rounds edit live 53.

### Still open (each with its default)
1. **Photos (Stage 4):** stand-ins 6639 (hero) and 6644 (At a Glance) stay until you say "write the image prompts"
   or "skip the photo session".
2. **The site footer's broken logo** (`#colophon`, hidden on this page): left as it is (a site change needs your OK).
## Stage 2 · second build, 2026-12-08 · draft 9255 (sha 01558c0f3c350929)
Rebuilt from the ground up on the craft rules C1–C15 and rule U37 (`shared/rules/design-rules.md`; user: "rebuild with
the new commits in mind"), as the Mauritius lunch mother page was. The sections, words, talks and photos are as below;
what changed:
- **U37 (sections never all share one background):** hero (white → page colour) · area strip (plain: white tiles on the
  page colour, no band) · **library on a pale azulejo-blue floating panel** · help cards (plain, the azulejo corner
  faint at the top right; the old tinted box is gone) · **facts on a deep navy panel** (white discs with the mock-up's
  coloured icons, white figures) · **Get in Touch on a warm sand panel** (red roofs, limestone; the pale-blue "We're Here
  to Help" panel sits on it). Panels inset 24px (8px on phones), 32px corners (22px), 48px inside (32px). The check is in
  the builder (no two neighbours of the same kind).
- **C4 / C5:** gaps from 4·8·12·16·24·32·48·64 only; boxes 16px, controls 8px, panels 32px; one resting shadow and one
  tinted hover shadow on every lifted card.
- **C6:** boxes two deep at most: the "tell us" rows in the enquiry card are ruled lines, no longer boxes in a box in a
  panel.
- **C7:** buttons 52px, labels never wrap (checked at 320, 768, 1440, 1920). The help button keeps the mock-up's
  "Explore Customised Corporate Training" and drops "Corporate" (and the arrow, ≤420px) on phones. **The main enquiry
  button reads "Request a Proposal" everywhere** (`content-rules.md`): the hero's and the enquiry card's (was "Send an
  Enquiry").
- **C8 / C9:** `:focus-visible` ring (2px blue, 2px offset) on every link, button, select and linked card (Tab tested);
  active 1px down; transitions name their properties, one easing, 200ms; reduced motion: no smooth scroll.
- **C2 / C3:** `text-wrap:balance` on headings, `pretty` on paragraphs; intros 46–65ch; numbers kept with their units
  (`232 practical`, `90 minutes`, `1 working day`, the phone number); the facts' "mins" set smaller than "60–90" so the
  figure fits its column.
- **C11:** meaning icons are all SVG Style D (badges: paper plane, shield, set square; "tell us" rows: clipboard,
  people, map pin; contact discs: smartphone, envelope, globe as white glyphs on solid discs); UI glyphs (search, arrow,
  chevron, funnel, star) one 2px line family.
- **U14:** the count pill moved under the card title (it sat beside it), so every title keeps 2 lines and the 16 lists
  start level (two titles ran to 3 lines beside the pill).
- **Help cards:** every card links (section map: "the first card links to Get in Touch"): 1 and 3 → Get in Touch,
  2 → the Customized page (new tab), each with a short cue line.
- **Words** (`content-rules.md`): no machine-made words in our copy (the builder checks; the KTI tagline is the
  checklist's fixed line).

Saved: `kti.elPut` fc27994930501c37 → 07f29bd292a16ae9 → ae73732d0752982d (count pill under the title) →
12208a6966af3fb4 ("mins" smaller) → **01558c0f3c350929** (the help button's label in one piece). `kti.layoutAt` at
320 / 375 / 768 / 1440 / 1920 clean (no findings). Tested: the area tile (Productivity: 18 talks), a search
("conflict": 1 talk), the reset, the Tab ring; no button wraps at 320.

**Differs from the mock-ups on purpose (new):** the facts strip is a navy panel and Get in Touch a sand panel (the
mock-ups: pale bands, white) because of U37; the area strip has no band of its own; the count pill sits under the card
title.

### Still open (each with its default; the list below still holds)
5. **Section backgrounds** (U37): library pale blue · facts navy · Get in Touch sand (default) · or other colours you name.
6. **Enquiry button label** "Request a Proposal" everywhere (default) · or "Send an Enquiry" everywhere.
7. **Help card cues** ("Ask us for a recommendation", "See customised training", "Plan a session with us") (default) ·
   or the cards without links, as the mock-up.

## Stage 2 · first build, 2026-12-08 · draft 9255 (sha fc27994930501c37)
Built by `build-page.py` from the mock-ups' slices (no kti_mother); one Elementor HTML widget, no form, the site's own
footer. Checks: `check-page.py --no-form` OK · `kti.layoutAt` 320 / 375 / 768 / 1440 / 1920 clean (no sideways scroll,
spill, out-of-box, dead space, uneven rows or text starts) · one H1 · Yoast title, description (128 chars), keyphrase and
breadcrumb printed · all 235 page links answer 200 directly (one at a time; the report's parallel link check got 522s
from the site under load). By hand: an area tile (Productivity → its card with all 18 talks, scrolled to the library) ·
a search that finds a talk in another area ("storytelling" after a Productivity filter → Business Storytelling,
filter back to all) · the area filter (Finance) · "View all 25 topics" / "Show fewer" · the hero search ("feedback" →
the library) · the no-match message and its reset · talk links open in a new tab.

| Section | Mock-up | Verdict |
|---|---|---|
| Hero | T1 s01 | **matches**: pill, slab H1 on two lines, gold tagline, search with the orange button, two buttons, curved photo, azulejo tiles. *Differs on purpose:* no arrow in the hero buttons (design rule U32); "Request a Proposal" (no topic-list file) opens the Contact page; the intro says 60 to 90 minutes (the hub's), not 30–120 |
| Area strip | T1 s02 | **matches**: white icon tiles on a pale band, each area's colour. *Differs on purpose:* 16 tiles in 2 rows of 8 (no AI & Digital: no talk) |
| Library | T1 s03–s04 | **matches**: eyebrow, slab H2 with the count, search + filter, 3 columns of area cards with orange numbered circles, cream count pills, "View all n topics", the navy promo tile with the star and the Lisbon skyline. *Differs on purpose:* the promo tile is last and two columns wide (section map Q6); the talks are the hub's real ones, A–Z (the mock-up's are invented); cards with 6 or fewer talks (Customer Service, Finance) end with "Suggest another topic" (Contact page) instead of "View all"; the Filter is a drop-down of the 16 areas |
| Help cards | T2 s01 | **matches**: 3 white cards, big flat icons (gold people, teal gears, orange calendar), slab H3s, the centred navy button to the Customized page, the azulejo corner |
| Facts strip | T2 s02 | **matches**: 7 columns with rules, white icon circles, slab figures. *Differs on purpose:* published figures only (230+ topics, 60–90 mins, Onsite / Online / Blended, 500+ organisations, 10+ locations across Portugal: section map Q5) |
| Get in Touch | T2 s03 | **matches**: big slab heading, the 3 badges, the "We're Here to Help" panel (phone, email, the domain), the bar chart, the KTI mark and tagline, the skyline photo at its foot, the azulejo corner. *Differs on purpose:* **no form** (user, Build command): a card with three things to tell us and a **Send an Enquiry** button to `/contact-us/` (new tab) in the form's place; the panel's web line shows portugal.knowlesti.com (not www.knowlesti.sg) |

Not ours (seen on the page): the site footer's logo image is broken ("knowles logo"), and the Joinchat / Tawk.to chat
buttons sit over the page's lower right corner, as on every page of the site.

### Still open (each with its default)
1. **Contact link:** the buttons go to `/contact-us/`, because `/contact/` redirects to a lunch talk page on this site
   (default: `/contact-us/`; recorded in `DOMAIN.md` → Notes and the Lunch part).
2. **Promo tile photo:** its own slot IMG-03 with the same stand-in as IMG-02 (default: one Lisbon skyline image serves both at Stage 4).
3. **Cards with ≤ 6 talks** end with "Suggest another topic" → Contact page (default) · or no footer line.
4. **The site footer's broken logo** is the theme's, outside this page (default: left as it is; a site change needs your OK).

## Tweaks 1 (2026-12-08) · session *MP Lunch Talks · Tweaks 1* · draft 9255, sha 01558c0f3c350929 → 450bcaefc2aee5aa → **b89ce037b8e24ab4**
1. *"Remove the decorative background in the hero, resize the hero image to span the height … the width of the right
   section of the hero"* → no azulejo tiles, no gradient (plain white); the photo is the right half of the hero band, top
   to bottom and to the page's right edge, square (38% at tablets, hidden on phones as before).
2. *"Reduce the amount of categories"* → **8 areas** (the catalogue's 16 merged, as Mauritius: Leadership & Management ·
   Communication & Relationships · Productivity & Time · Business, Projects & Technology · Learning, Thinking &
   Creativity · Mindset & Well-being · Workplace, HR & Compliance · Sales & Customer Service). The strip is one row of 8
   tiles with their counts. `talk-catalogue.md` keeps its 16.
3. *"All sections must span the page width, and it must not have rounded corners"* → the floating rounded panels are
   gone: every section is a full-width band with square edges (white · pale grey-blue · white · pale blue · deep navy ·
   sand), still no two neighbours alike (U37, checked in the builder).
4. *"Redo the Library design … intuitive to use and does not look visually dense"* → **3 options**, one engine (area
   filter, search, a page at a time, arrows + at most 9 dots): *A · area list and numbered cards* (the areas down the
   left, 24 talks a page in columns of 8: the Nigeria leadership list, picked for Mauritius) · *B · tabs and rows* (the
   areas as pill tabs, 12 talks a page as plain rows in two columns, each with its area) · *C · search first* (one big
   search field, area chips, 9 talk cards a page). The 16 cards with 6 talks each, the Filter drop-down and the promo
   tile are gone. The hero search and the area tiles set all three. **Pick one.**
5. *"Redo the Customized topic section"* → **3 options**: *A · split band* (a deep navy half with "A talk made for your
   team" and Explore Customised Training | the three needs as rows on the pale half) · *B · the middle card raised*
   (three cards, the customised one dark and larger with the button) · *C · photo and the three needs* (a photo fills
   the left half, the mirror of the hero; the offer, the button and two needs on the right; new stand-in slot IMG-04 =
   6640 Lisbon office presentation). Cards 1 and 3 lead to Get in Touch, the customised one to the Customized page.
   **Pick one.**
6. *"The 7 icon bands should be redone"* → the four figures and the three phrases are apart now, **3 options** on the
   navy band: *A · bento tiles* (230+ as one big tile; Mauritius's pick) · *B · big figures in a row* (a colour rule over
   each, the phrases as one line of ticks) · *C · heading and figure cards* ("Learning that fits the working day", the
   phrases, four white cards). Same published figures (230+, 60–90 minutes, 500+, 10+). **Pick one.**
7. *"In the enquiry section, use an actual form"* → Forminator **9336** "Lunch Talk Enquiry (Portugal)" (the leadership
   form 9254 renamed; Name · Email · Contact Number · Message · Consent · reCAPTCHA; `DOMAIN.md`), the shortcode widget
   (the page is now HTML · shortcode · HTML). Hero "Request a Proposal" and the help cards go to the form (`#mlt-enquire`),
   not the Contact page. The mock-up's three badges (Fast Response · No Obligation · Tailored Solutions) are left out:
   you called them unnecessary on Mauritius (say if you want them back).
8. *"Redo the side card beside the enquiry form"* → **3 options**: *A · navy card with next steps* (beside the form:
   call / email / website rows, "What happens next" in 3 steps) · *B · photo card* (the Lisbon panorama, words and
   contacts over its darkened foot) · *C · light card with steps and buttons* (3 numbered steps, Call / Email / Website
   buttons, the bar chart and the KTI mark). B and C sit under the form row at the same width. **Pick one.**
9. *"Use the global kti site-wide footer … If the domain does not have it, import it"* → the site's footer is one ©
   line, so the page carries the global footer itself (`kti_starter.site_footer`, `shared/rules/footer.md`), blue
   accent, course links to the corporate hub's tabs (Leadership 1916, Communication 1912, Customer Service 1914,
   Mentoring 1917, Problem Solving 19111, Teamwork 19114, Personal Development 19110, Conflict Resolution 1913); the
   site's line (`#colophon`) is hidden on this page only. The site-wide footer is untouched (changing it changes every
   page of the domain: say so if you want that).

Checks: `check-page.py` OK (form 9336, © 2026–2027) · `kti.layoutAt` at 320 / 375 / 768 / 1440 / 1920: no sideways
scroll, spill or out-of-box; left on purpose: the shared footer's 2 × 2 at 768 (`deadSpace`, `textStarts .mlt-fgrid`, as
Mauritius), its 11px logo subtitle, and side card B's heading over its photo. Fixed on the way (sha 450bcaef →
b89ce037): option C's active chip was white on pale, a help C link spilled at 320, side card A's steps now sit at its
foot. Tested: an area tile (Productivity: 18 in each option), the hero search ("conflict": 1 talk in each), next page
in each (25–48 · 13–24 · 10–18 of 232, 9 dots), a no-match search and its reset, the form renders (phone `pt`).

Written down: `DOMAIN.md` (form 9336, the page's enquiry, three widgets) · `DESIGN.md` (full-width square bands, the
hero, 8 areas, the options in review). One-off: items 1, 3–6, 8 until the picks (say "rule" to make *full-width square
sections* a rule for every lunch mother page). Items 2, 7, 9 follow existing rules (LUNCH-MOTHER-PAGE.md 3a, AGENTS.md
rule 8, footer.md).

### Still open (each with its default)
1. **Library:** A, B or C (default: A, the list you picked for Mauritius).
2. **Customised-topic section:** A, B or C (default: B).
3. **Facts:** A, B or C (default: A, your Mauritius pick).
4. **Side card:** A, B or C (default: A, beside the form).
5. **Badges** above the form: left out (default) · or back.
6. **Promo tile photo** (IMG-03): gone with the old library; IMG-04 is new if help C is picked (default: as the picks fall).
7. **The site footer's broken logo** (`#colophon`, now hidden here) is the theme's (default: left as it is; a site change needs your OK).

## Tweaks 2 (2026-12-08) · session *MP Lunch Talks · Tweaks 2* · draft 9255, sha b89ce037b8e24ab4 → **f9c3f4813287689b**
1. *"Just copy the entire look and style of Mauritius Lunch Talks Mother Page Draft. Just adapt it to your own colors."*
   → the signed-off Mauritius draft (31356, sha 4a8edb29348a7256, as saved, with all its tweaks) is now Portugal's page,
   re-pointed and recoloured by `from-mauritius.py` and put whole on 9255 (`kti.elPut`, form 9336): hero and area cards
   as one section (photo fading under the cards, hero search with suggestions), the directory (areas down the left,
   numbered talk chips, 8 rows a page, arrows + dots), help cards B2 (middle card wide), the facts "At a Glance" band on
   the photo (profile grid, area glass rows), Get in Touch with the navy card A (contact tiles, next steps, topic
   chips), the global footer. Every option A–C of Tweaks 1 is gone with the old page.
   - **Colours:** Mauritius's page variables → Portugal's (`DESIGN.md` → Build values); the 8 areas → Portugal's 8
     group tones (same groups, same order); the dark text-safe tones (profile grid, help icons) → Portugal-hue tones
     ≥ 4.5:1 with white; icon tints recomputed (same mix with white); the shadows and glows in Portugal's deep navy.
   - **Portugal's own:** talk links by name from `talk-catalogue.md` (232, Portugal slugs), the corporate hub,
     Customized, lunch hub, `/contact-us/`, `/about-us/`, Portugal's footer (logo, course tabs), form 9336, the figures
     (60 to 90 minutes; "Onsite, online or blended"; 10+ locations across Portugal; 500+), photos IMG-01 = 6639 (hero)
     and BG-02 = 6641 (Lisbon panorama behind the facts).
   - **Fonts:** Mauritius's (Plus Jakarta Sans headings + Inter), as part of its look; Roboto Slab is gone.

Checks: `check-page.py` OK (form 9336, © 2026–2027, 2 stand-ins) · `kti.layoutAt` at 320 / 375 / 768 / 1440 / 1920: no
sideways scroll, spill or out-of-box; left on purpose: the shared footer's 2 × 2 at 768 (as Mauritius). Tested: area
tile Productivity (18), hero search "conflict" (1, Portugal link), the form renders (phone `pt`).

Written down: `DESIGN.md` (the look is Mauritius's in Portugal's colours; the mapping) · `DOMAIN.md` (Look, stand-ins) ·
`shared/ideas.md` 66 (a shared "copy a page's look to another country" tool). One-off: item 1 (say "rule" to make
*new lunch mother pages copy the Mauritius look* a rule).

### Tweaks 2 follow-up (2026-12-08) · sha f9c3f4813287689b → **82e098abbd7081f0**
1. *"Change the hero image's border. Don't make it slanted. Just do a straight line"* → `.mlt-hero__img` loses its
   `clip-path` slant: the photo's left edge is a straight vertical line (still fading out under the area cards).
2. *"Find a better quality image for At a Glance since it is low quality"* → BG-02 = **6644** Porto riverside panorama
   with the Dom Luís I bridge (1672 × 941, 624 KB: the sharpest landscape in the Media Library; 6641's roofs and buildings
   are smeared). No people; the river and sky sit on the left under the text, the houses on the right. Compared at 1:1
   with 6641, 6804, 6755. The leadership draft also uses 6644 (§17); the final photo comes at Stage 4.

Checks: `kti.layoutAt` at 5 widths as before (768 footer on purpose); all 5 image sizes answer 200.

### Still open (each with its default)
1. **Heading font:** Plus Jakarta Sans as Mauritius (default) · or Portugal's slab serif (Roboto Slab) back.
2. **Facts backdrop BG-02:** stand-in 6644 Porto riverside (default) until the photos.
3. **The site footer's broken logo** (`#colophon`, hidden here) is the theme's (default: left as it is; a site change needs your OK).

## Tweaks 5 (2026-12-16) · session *MP Lunch Talks · Tweaks 5* · live 53, sha 5658818160ce5b98 → **a2f884f76b1a0b70**
User: *"Follow how Columbia implemented its Lunch Talk Topics. Also, remove the search bar in the hero since the adjacent
section has a search bar. Also, replace the library to use Columbia's. This includes the category icons should be in its
separate section. Beautify them as well."* No draft (trashed 2026-12-08), so the round is saved on **live 53**.
1. **Hero search removed:** the search field, its suggestion list and the "Try:" chips are gone; the two buttons sit
   under the intro (Columbia Tweaks 1).
2. **Category icons in their own band:** the 8 area cards over the photo's foot → Columbia's page-width white band
   under the hero (3px navy-and-orange rule on top, a line under it), **17 tiles** in rows of 9 · 6 · 4 · 3, the photo
   no longer runs under them.
3. **Beautified:** Columbia's polished tiles: 64px gradient squircle in the area colour, thin ring, light top edge,
   coloured glow, hover lift; the chosen area turns solid with the icon in white (phones 54px). Tones: Portugal's 8
   group tones plus the flag's red `#D52B1E` and green `#046A38` (`DESIGN.md` → AREAS).
4. **Library = Columbia's** (Qatar's family catalogue): search band with the count, the 17 area pills plus All in one
   scrolling row with arrows, fixed 216px talk cards (4 / 3 / 2 / 1 columns, 12 a page, 6 on phones), banners blue /
   navy / orange on pale blue or sand, Pager B (7 fixed slots), H2 "All Lunch & Learn Topics (232)" with a short
   orange rule. The old directory (areas down the left, numbered chips, dots) and the promo tile are gone.
5. **Areas 8 → 17** (to match Columbia's library): `talk-catalogue.md` takes Columbia's 17 areas row by row (the same
   232 talks); one area for the whole page, so the facts band's 8 group rows became the 17 areas as glass rows.

How: `columbia-library.py` (a record of the round) changed only those parts of the saved page text (fetched through
the bridge), took the strip and library CSS and script from Columbia's builder output with its green / amber / mint →
Portugal's blue / orange / pale blue, dropped 93 old rules; `kti.elPut` (expectSha 5658818160ce5b98, form 9336) +
`kti.elFlush`. Everything else (hero photo, help cards, facts grid, Get in Touch, the dial code) is as saved.

Checks: `check-page.py` OK (form 9336, 2 stand-ins) · links: all 238 answer 200 (curl one at a time with browser headers, after the follow-up) · `kti.report` signed in: HTTP 200, one H1, form 9336 + reCAPTCHA,
no WPForms, contact@knowlesti.sg only; layout clean at 320 / 375 / 768 / 1440 / 1920 (the shared footer's 2 × 2 at 768
as before). The report's parallel link pass drew Cloudflare 520/522s; every link re-checked one at a time with curl
(below). Tested: tile AI & Digital → 6 talks and the pill on; search "conflict" → 1 (Portugal link); no match → reset to
232; facts row Well-being → its pill; screenshots at 1440 and 375.

Written down: `DESIGN.md` (category band, library, 17 areas, tones) · `DOMAIN.md` (17 areas) · `talk-catalogue.md` ·
`products/motherpages-lunch/LUNCH-MOTHER-PAGE.md` §3c (the hero has no search beside the library's; the category tiles
are their own band: twice now, Columbia and Portugal; say "one-off" to take it back). Dropped with the old library: the
promo tile "230+ Topics. Countless Learning Possibilities." (Columbia's library has none; its words became the facts head in the follow-up).

### Tweaks 5 follow-up (2026-12-16) · sha a2f884f76b1a0b70 → **3edce677c5a7214d**
1. *"Use Columbia's implementation"* (At a Glance marked on the page) → `columbia-glance.py`: Columbia's facts inner
   (its build § 5 after its Tweaks 1): the head is the promo line ("230+ Topics. Countless Learning Possibilities." +
   "Short sessions. Practical ideas. Flexible delivery.": the promo tile's words return here), the profile grid with
   full-colour icons on tint squares (book blue, clock orange, monitor purple, map pin flag green, cap pink, bank gold),
   and **"How a lunch talk works"**: four numbered glass steps (light orange `#F5914B` circles, deep navy figures 7.3:1)
   in place of the 17 area rows. Portugal's own figures stay (60 to 90 minutes, onsite / online / blended, 10+
   locations, 500+ organisations); the 17 areas remain on the category band and the library pills.

Checks: `check-page.py` OK · `kti.layoutAt` clean at 320 / 375 / 768 / 1440 / 1920 (768 footer known) · screenshot at
1440. Written down: `DESIGN.md` (facts).

### Tweaks 5 follow-up 2 (2026-12-16) · sha 3edce677c5a7214d → **61cf920cec1de23c**
1. *"Remove "Tailored to your team" in Need a customised topic?"* → the tag (`.mlt-hx__tag`) over the middle help
   card's heading is gone (`kti.edit`, 1 match), as Columbia Tweaks 1. Checks: logged-out page has no tag;
   `kti.layoutAt` clean at 375 and 1440. One-off (this page's words).

### Still open (each with its default)
1. **Heading font:** Plus Jakarta Sans as Mauritius (default) · or Portugal's slab serif (Roboto Slab) back.
2. **Facts backdrop BG-02:** stand-in 6644 Porto riverside (default) until the photos.
3. **The site footer's broken logo** (`#colophon`, hidden here) is the theme's (default: left as it is; a site change needs your OK).
