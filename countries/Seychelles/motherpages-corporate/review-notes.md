# Seychelles · Corporate mother page · review notes

Signed off: 2026-12-04 (user: "/motherpages-corporate Seychelles proceed with the other stages") · draft 15057 sha 01c541b240226c55, stand-in photos; live 28 unchanged until "push to live"
Settled at sign-off: push → the live page keeps its title "Corporate Courses", slug and Yoast title, and takes the draft's meta description and keyphrase (section-map Q6); photos → stand-ins 12302 / 12277 / 12280 kept (Q3, Stage 4 skipped below); phone category chips cut off at the edge (320 / 375) → kept, the row scrolls sideways (DESIGN.md); hero and CTA headings over their photos at 1440 / 1920 → kept, by design (DESIGN.md); reCAPTCHA (Q8) → nothing to do, the page has no form since Tweaks 1
Stage 4 skipped: 2026-12-04 (user: "No need to write the photo session..."): the stand-in photos stay (hero 12302, CTA 12277, local 12280); no image-prompts.md, no slots measured; page done on the draft. Not pushed: the push waits for the user's "push to live"
Pushed to live: 2026-12-04 (user: "Push to live") · draft 15057 sha 01c541b240226c55 → live 28 (rawSha 01c541b240226c55; title "Corporate Courses", slug and Yoast title kept; description + keyphrase from the draft). Checked logged out at 320 / 375 / 768 / 1440 / 1920: one H1, no sideways scroll, nothing too wide; only the on-purpose items (phone chip row, H1 and CTA heading over their photos at 1440 / 1920); title, 140-char description, og:image = the hero; link sweep 164 × 520/522 (Cloudflare, 284 links at once); the re-fetch met 522 on every page, the home page too: logged-out requests from this machine timed out site-wide while signed-in ones loaded; the user then opened the live page in a private window: it loads fine (2026-12-04), so only this machine was held back. The links are the 280 checked at Stage 1, unchanged since. Draft 15057 then moved to the trash (user)

## Tweaks 5 (2026-12-04) · session *MP Corporate Training · Tweaks 5* · live 28, sha 63ab6af251db60bd

List (user): *"Shorten the descriptions in the facts strip of the hero section so that it does not wrap to two lines."*
- Two of the four hero facts wrapped (1280–1920: 209px for the line; 320 / 375 too): "Short workshops to multi-day
  programmes" → **"Short or multi-day courses"**; "Contextualised to your organisation" → **"Tailored to your
  organisation"**. The same words further down (*Duration*, *Customisation*) unchanged. Builder changed the same way.
- Saved on the live page (draft trashed): `kti.edit` + `kti.elFlush`, sha 01c541b240226c55 → **63ab6af251db60bd**.
- **Check:** the live page at 320 / 375 / 768 / 1024 / 1280 / 1440 / 1920: every fact's title and line on one line.

- **Follow-up** (user: *"I noticed the padding in the facts strip are not similar to leadership. Change it"*): the boxes
  and paddings were already the same; each fact's icon + text is centred in its cell, so the space beside it depended on
  the line lengths (icon 56 / 24 / 35 / 33px from its divider, leadership 43 / 33 / 33 / 33). Now every text block is
  175px wide (`.mc-page .sl-fact>div{min-width:175px}`, the leadership page's widest), and fact 2, wider than that
  (title 187px), reads **"New Hires to Leaders" / "Every level of your business"**. Result: 33px on both sides of every
  fact at 1440 / 1920; strip size and spacing equal to the leadership page's at 320 / 375 / 768 / 1024; no line wraps.
  Builder changed the same way. Sha **f8620245cde9eccd**.

- **Follow-up 2** (user: *"Change the hero image. It has the same image with leadership"*): hero stand-in 12302 (the
  leadership page's hero since its Push 2) → **12290** `21st-century-skills-seychelles-who-bg.webp` (1915 × 821, a team
  round a table, Mahé hills behind; `srcset` 1536 / 1915; `object-position` 70% kept). Chosen from the wide photos in the
  Media Library that no other hub uses (12300 and 12292 were the other team photos; all three are on the 279 course
  pages). `kti.layoutAt` signed in at 5 widths: only the on-purpose items (the hero shows above 768px only, as before).
  Logged out: Cloudflare 522 on this machine (ideas 58), not the page. Sha **c171b4f8b03c50ff**.
- **Follow-up 3** (user: *"Move the blur"*): the hero's white fade (`.hero-pic::after`, the leadership page's: .93 to
  34%, .6 at 48%, clear at 62%) covered the woman on the left of 12290. From 1280px it now runs .93 to 28%, .6 at 40%,
  clear at 51% (the text column ends at about 50%, her left edge at about 52%), in this page's own layer. Under 1280 the
  photo is cropped from the sides and sits under the text, so the leadership fade stays. Looked at 1280 / 1440 / 1920;
  `kti.layoutAt` signed in at 5 widths: the on-purpose items only. Sha **1ae649f534090fda**.
- **Follow-up 4** (user: *"No no, I want the blur to be moved to the right, not the left."*): follow-up 3 went the wrong
  way. The fade now runs **further right** than the leadership page's, by 8%, at every width it shows (861px up): .93
  to 42%, .6 at 56%, clear at 70% (was 34 / 48 / 62%). `kti.layoutAt` signed in at 320 / 375 / 768 / 1440 / 1920: the
  on-purpose items only (1024, also run: card items in lower sections, not the hero). Sha **9bc181bb72947a4b**.

Sorted: one-off (this page's words) → here and the builder; this page's look (fact text blocks 175px; hero 12290, never
the leadership hero) → `DESIGN.md`. Say "rule" to make *hero fact lines fit on one line* or *a mother page never shares
its hero photo with another mother page* a rule.

## Tweaks 4 (2026-12-04) · session *MP Corporate Training · Tweaks 4* · draft 15057, sha 01c541b240226c55

List (user): *"Remove the horizontal line and change the eyebrow label that fits the page content"*.
- **Hero eyebrow** (the only eyebrow above the H1): the teal line (`<span class="rule">`) removed; "Knowles Training
  Institute" → **"Workplace Training for Teams"** (the page is a course hub for teams; the brand is already in the site
  header). Builder changed the same way. The section heads further down keep their line and labels (the list named one).
- **Check:** `kti.layoutAt` at 320 / 375 / 768 / 1440 / 1905 (the pane's widest): only the known on-purpose items
  (phone category chips scroll sideways; hero and CTA headings over their photos). Eyebrow starts at the H1's left edge.

- **Follow-up** (user: *"Yes, remove the line from all sections"*): the line removed from the other 18 section labels
  too (`kti.edit` 'all', 18 hits; builder's `head()` and the CTA head). No `.rule` left; every label starts at its
  heading's left edge. `kti.layoutAt` at 5 widths: the same on-purpose items only. Sha **01c541b240226c55**.

Sorted: one-off (this page's words) → here; this page's look (labels without a line) → `DESIGN.md`.

## Tweaks 3 (2026-12-04) · draft 15057, sha 988534e0b93f451d

Two sessions ran this one-item list at once (*MP Corporate Training · Tweaks 3* and *Tweaks 3 (2)*; there is no
Tweaks 2 round). The first saved the width; the second was refused by `expectSha`, then added the tile fix, the check
and these notes (user: "Finish it here").

| # | User | Done |
|---|---|---|
| 1 | "Change the content width to motherpages-lunch" | The lunch mother page 15053 is `.klw-wrap` max 1240px, border-box, 24px sides (16px on phones). This page used the leadership page's `.sc2 .w` 1180px with the same sides, so only the maximum changes: `.mc-page.sc2 .w{max-width:1240px}` in `mc-css` (sha 373692194c772854). Every `.w` is 1240px at 1920. |
| – | (follow-on) | The wider content let *Core Skills* in *What it covers* fit in 2 lines instead of 3; the tiles centre their text, so its heading sat 11px under the next tile's (`textStarts .sl-tiles 11px` at 1440 / 1920). Now the tile text starts at the top: `.mc-page .sl-tile>div{align-self:flex-start}` (icons stay centred). |

**Check** (`kti.layoutAt`, signed in, 320 / 375 / 768 / 1440 / 1920): no sideways scroll, one H1, nothing too wide, no
spill, dead space, text starts or uneven rows. Differs on purpose, as before: the category chips scroll sideways on
phones (`outOfBox .mc-side`), the H1 and CTA heading over their photos at 1440 / 1920.

**Learned:** one-off (this page's look on this site) → `DESIGN.md` (content width).

**Still open** (default · where recorded): as in Tweaks 1: push to live on the user's word (`section-map.md` Q6) ·
stand-in photos 12302 / 12277 / 12280 until Stage 4 (Q3).

## Tweaks 1 (2026-12-04) · session *MP Corporate Training · Tweaks 1* · draft 15057, sha fa0b326078aae93a (two lists)

| # | User | Done |
|---|---|---|
| 1 | "Find a better hero image and fix the blur." | The stand-in 12293 is a 1254px square stretched over a 1440–1920px hero (the blur). Now **12302** (2560 × 918, a facilitator leading a workshop with a team; the subjects sit right of the faded text side), with WordPress's 1536 / 2048 / 2560 sizes as `srcset`, `object-position: 70% 50%`. Not the home page's hero (14450) or the leadership page's (15045). |
| 2 | "Replace the course directory with the one in Nigeria's motherpages-corporate. The current pill implementation for the categories look cramped." | Nigeria's directory, drawn in this page's parts and colours: heading left, search right; *All courses* + 14 categories as a list card on the left with tone icons and counts; all 280 courses once, A–Z, numbered per view, 3 columns × 11 rows a page at 1440, paged sideways (9 dots), "Page n of N" past 9 pages; ≤1150 two columns, ≤900 list card on top, ≤767 categories in one scrolling row, ≤640 one column. Old tab links, search (back to All), empty note and reset as before. The pill chips, the card track and `KEYICON` are gone. |
| 3 | "Find a better image in Local Relevance." | **12280** (two professionals at a table, the Mahé hills and Eden Island marina behind, 1536 × 1024, only on the Customized page so far) instead of the La Digue beach 12283, `object-position: 50% 30%`. |
| 4 | "Fix the preview in the Contact Number field to match the baseline position of the country specific number prefix. Do this for all resolutions." | "+248" was 16px plain text beside a 14.5px input. Now drawn as a read-only, unnamed, `aria-hidden` input copy over Forminator's (as the Nigeria leadership and Seychelles lunch mother pages), and the script copies the number field's font, line box, padding and height onto it. Measured at 320 / 375 / 768 / 1440 / 1920: same top, height, font size and line height as the number field (0px apart) → the same baseline. First save showed no "+248": the phone plugin pads every text input in the field by 92px → the copy's side padding is now set to 0 inline. |
| 5 | "Find a better way of displaying the side card in the enquiry section." | A redesign item → **three options on the draft**, headed *Option A / B / C*: **A** one panel (email, the four steps on a connecting line, the three facts) beside the form · **B** email card, a compact steps card, then a photo (12282) with a caption filling the rest (the block's own `ct-pic` ending) · **C** a dark navy panel (email, three facts spread over the height, the reply promise; the steps left to the FAQ). B and C sit beside a dashed placeholder as tall as the form. Each is exactly the form's height at 1440 / 1920 (692px, U28); stacked under the form below 860px. |

**Follow-up (same session), user: "Keep Option A"** → Options B and C, their placeholders, the option labels and IMG-04
(12282) removed; the side is Option A's one panel. Saved sha **1b4733609d865999**; `kti.layoutAt` at the five widths as
below (same two on-purpose items); the panel is the form's height at 1440 / 1920 (692px), stacked below 860px; "+248"
still level with the number.

**List 2 (same session, user):**

| # | User | Done |
|---|---|---|
| 1 | "Swap the CTA banner photo for a wide one too." | **12277** (1914 × 822, a facilitator with a team round a table; `srcset` 1536 / 1914, `object-position: 60% 35%`). 209 (the old hub's classroom, 2560px) was tried too but its PNG sizes weigh 2.5–4.4 MB. |
| 2 | "Change the button label "Request a Proposal" to "Help Me Choose a Course" in the hero which redirects to the Contact Us webpage in Seychelles. Because of this, we will have to remove the enquiry section entirely." | Hero button → **Help Me Choose a Course**, `/contact/`, same tab. The enquiry section, its form, side panel, dial-code script and CSS removed; the four other buttons that pointed at it (*Get a Recommendation*, *Discuss Your Use Cases*, *Help Me Choose*, the CTA's *Request a Proposal*) now open `/contact/`; FAQ "How do I choose…" says "through our Contact page". The page is now one Elementor HTML widget: `kti.elEncode` takes a page without markers (kti **2026-12-04a**, installed on this site), `check-page.py --no-form`. Form 15052 stays in Forminator, unused. |
| 3 | "The handshake SVG icon in Popular Courses makes it hard to see the handshake with the all-white color." | Sales card: the sprite's thin `sl-hand` lines → this page's own `mc-handshake` (a clearer handshake shape, Lucide's, ISC licence) with the cuffs in amber `#f7c46c`, so the two hands read apart on the dark banner (tried in the tab first, at 2.2×). |

Follow-up, user: *"Instead of redirecting, open a new tab instead for 'Help Me Choose a Course' in the hero"* → that
button only gets `target="_blank" rel="noopener"` (the other four contact buttons stay in the same tab); sha
**fa0b326078aae93a**, the served draft checked.

Saved sha **6994576ca57ffb96**. Checks: `check-page.py --no-form` OK; `kti.layoutAt` at 320 / 375 / 768 / 1440 / 1920 with the
filters: clean but for the same two on-purpose items; the served draft has 1 widget (html), no form, no `#mc-enquire`,
5 links to `/contact/`, no added `<p>` (the one `<br>` is the testimonials kicker's own); template and Astra layout kept.

**Checks** (draft preview, signed in, viewport 1920 first): `check-page.py` OK; `kti.layoutAt` at 320 / 375 / 768 / 1440 / 1920
with the filters (`.mc-fb` / `.mc-list li`): no side scroll, nothing too wide, no spill, dead space, formSide,
textStarts or filterSizes. By hand at 1440: `#elementor-tab-title-23314` opens Teamwork & Collaboration (8);
Leadership 33 on one page (arrows hidden); search "emotional intelligence" goes back to All and finds 2; no match shows
the empty note; reset 280 with 9 dots; next moves one page. The category list and the course list end level (609px).

**Differs on purpose** (as before): 320 / 375 `outOfBox .mc-side ← .mc-fb` (the categories scroll sideways on
phones, as Nigeria); `headingOverPhoto #mc-h1, #mc-h-cta` at 1440 / 1920 (the leadership hero and CTA).

**Lessons written:** `shared/rules/layout-rules.md` → Image slots (a stand-in at least as wide as its slot at 1920);
`shared/rules/forms.md` → Phone dial code (the copy's padding set to 0 inline; font copied from the field);
`products/motherpages-corporate/CORPORATE-PAGE.md` → categories (Nigeria's directory on every domain); `DESIGN.md`;
`section-map.md` → Photos.

**Still open** (default · where recorded):
1. ~~Enquiry side~~: Option A kept, then the whole section removed (list 2). ~~CTA photo~~: 12277 (list 2).
   ~~reCAPTCHA keys~~: no form on this page any more.
2. Form 15052 is no longer used by any page: keep it in Forminator (default) or delete it (your OK) · `DOMAIN.md`.
3. Push to live: only on the user's word (default · `section-map.md` Q6).
4. Photos: stand-ins 12302 / 12277 / 12280 until Stage 4 (default · `section-map.md` Q3).

## Stage 2 redo · the Seychelles leadership page's own look (2026-12-04) · draft 15057, sha 45cc6cd36e602385

User, on the first build below: *"This does not match the look and feel of the Seychelles's leadership page at all. You
overfitted Afghanistan's look and applied it to other country pages. Can you retry again, but this time, you actually
followed Seychelles's leadership page look and design?"* Rebuilt from scratch: the live leadership page 10624 saved as
served → `countries/Seychelles/motherpages-leadership/reference-10624.html`; `build-page.py` reads its two stylesheets,
icon sprite and FAQ script at build time and writes all 19 sections in that page's own markup (`sl-hero` + `sl-facts`,
`sl-tiles`, wave-topped `sl-xc` challenge cards, hill-topped `sl-fc` featured cards, `sl-chips` + `sl-track` directory,
`sl-who`, `sl-cmp`, `sl-steps`, `sl-skill`, `sl-app`, `sl-ctx`, `sl-flow`, `sl-fmt`, `sl-std`, `sl-fac`, reviews,
related `sl-xc`, `fqd` FAQ, `sl-cta`), tones as on that page; the enquiry is the family's `.ct-g` block from the same
sheet. No `kti_mother`, no starter. Same words, SEO, form 15052, stand-ins (12293 / 12281 / 12283) as the first build.
Lesson recorded: `DESIGN.md`, `section-map.md` (Q5 settled), `CORPORATE-PAGE.md` → About the look, `job.py`.

**Checks** (draft preview, signed in): `check-page.py` OK (one H1, form 15052, 3 stand-ins, ids unique); `kti.layoutAt`
at 320 / 375 / 768 / 1440 / 1920 with the filters (`.sl-chip` / `.sl-track li`). By hand at 1440:
`#elementor-tab-title-23314` opens Teamwork & Collaboration (8) and `-2336` Leadership (33), scrolling to the catalogue;
search "emotional intelligence" with a category chosen goes back to All and finds the 2 courses; a search with no match
shows the empty note; reset shows 280; the pager reads "Page 1 of 31" → "Page 2 of 31"; 10 FAQs, all closed, one open at
a time; the form renders; no empty `<p>`.

**Fixed during the redo** (before the save):
- the 15 chips wrapped to 3 rows and pushed the search under them → chips wrap, status + search in their own bar row;
- tile and card lines of uneven length started at different heights (`textStarts` in `.sl-tiles`, the problems at 768,
  related) → the lines evened out, related titles on one line;
- the directory's first card 2px off (`filterSizes`) → `scroll-padding-inline`;
- the enquiry side column 205px shorter than the form (`formSide`) → *What happens next* grows to fill;
- 320: the fact strip ran out of its box → one column below 375px.

**Differs on purpose** (the leadership page's own design; the user decides):
- `headingOverPhoto #mc-h1` and `#mc-h-cta` at 1440 / 1920: the leadership hero puts the H1 over the photo's faded left
  side and the CTA its heading over a dark overlay, as page 10624 does.
- The directory cards show the course name and category, no description (the hub's one-liners are not reliable for all
  280 courses).

**Not a page fault:** the report's link sweep meets Cloudflare 520/522 (many links at once; re-fetched slowly: 200); the
404 is the admin bar's `/wp-admin/admin.php`; `faq: 0` (`shared/ideas.md` 55).

**Still open** (default · where recorded):
1. Push to live: only on the user's word; the live page keeps its title "Corporate Courses", slug and Yoast title, and
   takes the draft's meta description and keyphrase (default · `section-map.md` Q6).
2. Photos: stand-ins 12293 (hero), 12281 (CTA), 12283 (local) until Stage 4, on the user's word (default ·
   `section-map.md` Q3).
3. reCAPTCHA keys on this site: the user checks (Forminator → Settings → CAPTCHA) (`section-map.md` Q8).

## Stage 2 · Build (2026-12-04) · draft 15057, sha 9c0abd0acd8ca524 · *look superseded by the redo above*

Section map approved 2026-12-04 with every default (user). No mock-ups: the look is the leadership starter's parts
(`kti_mother.py`) recoloured by `build-page.py` → `theme()` (DESIGN.md → `RECOLOUR`, other greens → teal hue 182), in
the Seychelles leadership page's section order (no practice, no insights). Draft **15057** "Corporate Training Courses in
Seychelles (Draft)", slug `corporate-training-courses-in-seychelles-draft`, template `elementor_header_footer`, Astra
layout from hub 28; Yoast title, description (140), keyphrase and breadcrumb set and printed.

**Checks** (draft preview, signed in): `kti.report` / `kti.layoutAt` at 320 / 375 / 768 / 1440 / 1920 with the catalogue
filters: one H1, form 15052 with reCAPTCHA, no `<p>`/`<br>` added, contact@knowlesti.sg only, no sideways scroll, nothing
too wide, no spill / dead space / formSide / textStarts / filterSizes / heading over a photo (after the fix below). By
hand: `#elementor-tab-title-23314` opens Teamwork & Collaboration (8) and `-2336` Leadership (33), each scrolling to the
catalogue; Strategy Tools shows 8; search "emotional intelligence" with a category chosen finds the 2 courses (back to
All); reset shows 280; 10 FAQs, all closed; *More ways to train* links the leadership page, the Customized page and
`/lunch-talks-seychelles/`.

**Fixed during the build** (saved, audit row 3):
- 768–800: the H1's second line "Courses in Seychelles" (longer than Nigeria's) ran 2px over the hero photo's faded left
  edge (`headingOverPhoto #mc-h1`) → on tablets (768–1023) the H1 is 5cqw instead of 5.2cqw.

**Differs on purpose** (the user decides):
- 320 / 375: `outOfBox .kaf-side ← .kaf-fb (cut off)`: on phones the 15 category buttons are one row of chips that
  scrolls sideways (as Nigeria), so the last chips sit past the edge until scrolled.
- §11 local: a photo (12283, La Digue coast) beside the 2×2 delivery cards and a places line with the 25 places, no map
  (user: "map: none"), as the Seychelles lunch mother page.

**Not a page fault:**
- The report's link sweep met 218 × HTTP 522 (Cloudflare, 284 links at once); re-fetched three at a time: all 200 with
  content. The one 404 is the admin bar's `/wp-admin/admin.php` (signed in only).
- `faq: 0` in the report: `kti.check` counts `details.mc-faq`; the page uses the leadership `klw-faq` (10, all closed):
  `shared/ideas.md` 55.
- At 1024 (not one of the five widths) the middle *Who it's for* card's line starts 22px lower ("Teams & front-line
  staff" wraps), as on Nigeria's page.

**Still open** (default · where recorded):
1. Push to live: only on the user's word; the live page keeps its title "Corporate Courses", slug and Yoast title, and
   takes the draft's meta description and keyphrase (default · `section-map.md` Q6).
2. Photos: stand-ins 12293 (hero), 12281 (CTA), 12283 (local) until Stage 4, on the user's word (default ·
   `section-map.md` Q3).
3. Parts the Seychelles leadership page draws its own way (its hero, the handwritten tagline): the starter's parts in the
   Seychelles colours; any part to match more closely → a tweak (default · `section-map.md` Q5).
4. reCAPTCHA keys on this site: the user checks (Forminator → Settings → CAPTCHA) (`section-map.md` Q8).

## All mother pages · Tweaks 1 (2026-12-04, session *All mother pages · Tweaks 1*), live 28
List (user): *"Move the contents of the Knowles navigation bar to the content width."*
- The site header (Astra: logo left, menu right) ran edge to edge (20px sides; at 1920 the logo sat at 20px, the content at 357px). Page CSS now puts its row on the content width: desktop header (`#ast-desktop-header`, ≥922px) row max 1192px centred = the 1240px wrap less its 24px sides; mobile header (`#ast-mobile-header`) sides 24px, 16px on phones, as the content. Only these three pages change: the theme header of the rest of the site is untouched (`DOMAIN.md` → Notes).
- As the leadership page (`.sc2` centred on 100vw): sides `calc(24px - (100vw - 100%)/2)`, 16px ≤600. Also in `build-page.py` → `OWN` (end of `mc-css`).
- Checked (signed in, iframes at 320 / 375 / 768 / 1440 / 1920): header edges = content text edges at every width. New sha **4ba29f055aacb8b6**.
**Still open:** nothing.
**Follow-up (same session):** *"If the site-wide navbar already fits the contents to the content width, then there's no reason to do the change. Can you check?"* → it does not: the theme header is full width on every page (only the home page 9130 narrows it, by its own page CSS, `DOMAIN.md` → Notes). Then *"Then let's use the site-wide navbar"* → the header CSS removed again; the saved content is the pre-round one (sha **9bc181bb72947a4b**), and the header measures as /about/'s (1920: logo 20px, menu to 1870px; 375: logo 20px). Builder and `DESIGN.md` changes of this round undone too. Nothing kept from the round but the finding.
**Still open:** nothing.

## Tweaks 6 (2026-12-16, session *MP Corporate Training · Tweaks 6*), live 28
List (user): *"1. Catalogue (category card on the left, numbered course cards on the right): make the course cards fill the category card's full height and move the "Showing N of N courses" + pager row out of the list box, below the course column."* The list named Nigeria's classes (`.kaf-all` / `.kaf-listwrap` / `.kaf-list`); here they are `.mc-dir` / `.mc-listwrap` / `.mc-list`, the pager `.mc-pager`, and the stacked break is `@media (max-width:900px)` (this page has no container query).

| # | Item | Change |
|---|---|---|
| 1 | catalogue | `.mc-pager` moved out of `.mc-listwrap`: the third child of `.mc-dir` (side card · list box with the "no match" line · pager). CSS after `.mc-pager.is-one`: `.mc-dir` stretch · `.mc-listwrap` flex column, `height:auto;min-height:0;contain:size` (was `height:0;min-height:100%`) · `.mc-list` `flex:1 1 0%`, `align-content:stretch` · `.mc-dir>.mc-pager` `grid-column:2;margin-top:-10px`; ≤900px `grid-column:auto`, `contain:none`. Grid, cards, search, filters and paging unchanged. |

- Checked (signed in, iframes): **1440 / 1920** list box = category card (3514–4262, 748px), rows 53 → 58px, last card 4px above the card's foot, pager 12px under the list at the list's left edge; section 56px taller. **768 / 375 / 320** (stacked): pager full width, 12px under the list; rows 57px as before. **Small category** (Mentoring & Coaching, 6): rows keep the full height, one page, arrows hidden, pager in the same place. Paging (smooth scroll turned off in the tab, the pane being hidden): next → 034, last dot → page 9 (254–280), arrows and dots follow. Search "zzzz": the "no match" line inside the list box, pager 12px below. `kti.layoutAt` (5 widths, logged out): `headingOverPhoto` hero/CTA at 1440/1920 (by design) and `.mc-side ← .mc-fb (cut off)` at 320/375 (the sideways-scrolling chip row, untouched by this round). New sha **980a77aa31c19ac7**.
- Builder: the same markup and CSS in `build-page.py` (5 COURSE DIRECTORY, `OWN`).
**Still open:** nothing.

## Tweaks 7 (2026-12-16, session *MP Corporate Training · Tweaks 7*), live 28
List (from the Qatar corporate hub session, 2026-12-16): *"1. Course directory pager: fix the page count."* The directory script (Nigeria's, copied here in Tweaks 1) counted pages with `Math.round((scrollWidth+6)/(w+GAP))`, which drops a last page narrower than half a page.

| # | Item | Change |
|---|---|---|
| 1 | directory pager | `pages()`: `tot` by `Math.ceil((list.scrollWidth-6)/(w+GAP))`, and `cur = tot` at the scroll end (`max=list.scrollWidth-w`, within 2px), else as before: Qatar draft 93301's fix ("pages by ceiling"). Nothing else changed. |

- Before (live, signed in, iframes): **1440 / 1920** Organisational Skills (39) showed 1 page of 2 (list 890px, content 1189px: the last 289px unreachable by "next"); every other view right. **768**: All 17 of 18, Communication / Leadership / Organisational 2 of 3, Personal Development 3 of 4. **375**: all right.
- After (served page, iframes at 1440 / 1920 / 768 / 375 / 320, every category: start "1 of N" with N = the pages the content needs, stepping a page at a time until "next" is disabled, ending at the scroll end on "N of N"): no failures. 1440/1920: All 9, Organisational 2, Personal Development 2. Logged-out page serves the new script. New sha **a1dd88654994180e**.
- Builder: the same line in `build-page.py` (5 COURSE DIRECTORY, `JS`), with a comment.
**Still open:** nothing.

## Tweaks 8 (2026-12-16, session *MP Corporate Training · Tweaks 8*), live 28: options shown, nothing saved
List (user, on the selected `#mc-journey` element): *"1. Redesign the layout for this section."* The complaint, read from the screenshot: the five steps sit small and cramped, vertically centred beside a taller outcomes card, with empty space above and below them. No draft, so three options went into the browser pane's page tab only (DOM, nothing saved; `PIPELINE.md` → A redesign item), each a copy of the section under the current one:
- **A · Cards in a row:** five white step cards (tone top border, number dot on the top edge, a gradient line linking them), the outcomes underneath as one full-width band (heading left, the six points in 3 columns). ≤1100px: cards wrap, band 2 columns; ≤640px: 1 column.
- **B · Vertical timeline:** the steps down the left (dot on a vertical line, a card with the name and its line beside it), the outcomes as a navy panel on the right at the same height. ≤900px: stacked.
- **C · Rising steps:** five cards rising left to right like a staircase (big faded 01–05, name, line), ending in the navy outcomes panel as the top step. ≤1100px: equal cards in a grid, panel full width.
Checked at the pane's desktop width (~1836px) and at 390px (nothing wider than the screen). Waiting for the user to pick; the next round builds the pick in `build-page.py` (8 JOURNEY, scoped to `#mc-journey`: `.sl-jour` / `.sl-steps` are shared with the flow section) and saves it on live 28 (sha a1dd88654994180e).
**Pick (user, same session):** *"Option A but constrain the description to only 3 lines."*

| # | Item | Change |
|---|---|---|
| 1 | journey | Option A on live 28: `.sl-jour` / `.sl-steps` / `.sl-out` replaced by own-layer `.mc-jcards` (5 step cards, dot on the top edge, tone line) + `.card.mc-jout` (outcomes band, 3 columns); descriptions clamped to 3 lines with a 3-line min-height (equal cards). ≤1279.98px 3 + 2 (second row centred), band 2 columns; ≤820px 2 + 2 + 1; ≤560px 1 column. The *Build* line reworded to fit 3 lines at 1280+ (224px cards): "Strengthen core skills: communication, productivity and professional effectiveness." → "Strengthen core skills such as communication and productivity." |

- Saved in two edits: section + CSS (sha 4e77c0b13ec5b9a8: *Build* ran 4 lines, cut, at 1280/1440/1920), then the *Build* wording. Checked (served page, iframes 320/375/768/1024/1280/1440/1920): every description ≤ 3 lines, none cut, nothing wider than the screen. `kti.layoutAt` (5 widths): only the known `headingOverPhoto` hero/CTA (by design) and `.mc-side ← .mc-fb` at 320/375 (the chip row). New sha **a3ccece5a1bf30e3**.
- Builder: `build-page.py` 8 JOURNEY markup + `OWN` CSS + the *Build* words. `DESIGN.md` → Journey.
**Still open:** nothing.
