# Seychelles · Lunch mother page · review notes

Signed off: 2026-12-04 (user: "proceed with the other stages") · draft 15053 sha 4468af0d1508c9ee, stand-in photos
Stage 4 skipped: 2026-12-04 (user: "No need to write the photo session"): the stand-ins stay (12317 hero, 12318 CTA,
12301 local); no image-prompts.md, no featured image.
Push 1: 2026-12-04 (user: "Push to live now") · draft 15053 sha 4468af0d1508c9ee → live 277 (rawSha 4468af0d; before
d0bfd623 = the backup) · draft moved to the trash after (user: "Put the draft page in the trash after you're done")
Settled at sign-off: Q8 reCAPTCHA → moot (no form on the page since Tweaks 2; form 15051 unused) · Q9 photos → the
stand-ins (Stage 4 skipped) · Q10 at the push → live keeps its title "Lunch Talks", slug `lunch-talks-seychelles` and
its empty Yoast title, takes the description and keyphrase · Q12 the "Top 33" download band → dropped.


## Tweaks 4 (2026-12-04) · live 277, sha 4468af0d1508c9ee → ecb35335c6536c7c

1. *"Make sure the top padding in the hero section should match with the other mother pages so it is consistent."*
   Measured (eyebrow top from the hero top, 15 widths): leadership 10624 and corporate 28 are identical: **24** on phones
   (≤ ~460), **58–72** on tablets (their copy is centred against a 420px photo row), **50** from 1280px; this page was
   **40 at every width** (section 24 + the starter's copy `padding-top:16px`). Now: copy padding-top 26 (→ 50) ·
   42 up to a 1023px container (→ 66) · 0 below 480px (→ 24). One `kti.edit` on live 277 (the starter rule replaced),
   Elementor flushed. Live after: 320/375 **24** · 600/768/1024 **66** · 1280/1440/1920 **50** (leadership: 24 · 72/70/58
   · 50). `kti.layoutAt` 5 widths (signed in): no problems. Logged out the site answers 522 to this machine (rate-limited,
   as ideas 58), so the logged-out check could not run.
   Builder: `LOOK` → Tweaks 4 (a higher-specificity override of the starter's rule).

Written: `DESIGN.md` → Hero (this site's look). Unsure whether it is a rule for every lunch mother page (match the
leadership hero's top spacing): one-off for now; say "rule" to make it one.

## Push 1 (2026-12-04) · draft 15053 → live 277, sha 4468af0d1508c9ee

- Before: draft sha 4468af0d (= the last audit row); live 277 rawSha d0bfd623, modified 2026-11-10 (= the backup).
- `kti.push(15053, 277, {expectSha, expectLive})`: Elementor widgets, content, template `elementor_header_footer` and
  Astra meta onto 277, flushed; read back rawSha 4468af0d, `layoutMissing` none. Title "Lunch Talks", slug
  `lunch-talks-seychelles`, status and the empty Yoast title kept (Q10); `kti.seoMeta(277)` set the description (138)
  and keyphrase *lunch talks in Seychelles*. No featured image (Stage 4 skipped).
- `kti.report('/lunch-talks-seychelles/')` logged out, 320 / 375 / 768 / 1440 / 1920 at a 1920 viewport, directory
  filters: **no layout problems**; HTTP 200, one H1, 10 FAQs closed, no form / reCAPTCHA / WPForms (as Tweaks 2), only
  contact@knowlesti.sg, og image = the hero, robots index. 3 stand-ins (Stage 4 skipped). Links: the sweep flagged 116 (Cloudflare 522s from the burst, plus 301s to the slash URL); re-checked from the shell (curl, 1–3 at a time): **253 of 255 answer 200**; the other two are not page links to fix: Cloudflare's
  email-protection link (`/cdn-cgi/l/email-protection`, 404 without its script) and WordPress's `/xmlrpc.php?rsd` head link (403, blocked by
  the site's security, as on every page). No broken talk link.
- Draft 15053 → **trash** (REST DELETE without force; restorable). Later tweaks: `kti.edit` on 277.

## Tweaks 3 (2026-12-04) · draft 15053, sha df3c4732e499e786 → 357961deadf0e9e9

The user's list (session *MP Lunch Talks · Tweaks 3*), plus one item sent during the round:
1. *"Instead of redirecting to the Contact Us webpage, just open a new tab."* → all 8 `/contact/` links (hero "Help Me
   Choose a Talk", the 5 bands, the CTA's "Request a proposal", the FAQ's "Contact page") open in a new tab
   (`target="_blank" rel="noopener"`: `NEWTAB`, and `gband()` now always uses `kb.ext`).
2. *"The check list in the Outcomes card in 'From One Talk to a Learning Habit' section should fill in the whitespace"* →
   the card was 450px tall beside the steps, its list ending ~45px above the bottom. Now the card is a flex column and its
   list (`flex:1`, `align-content:space-between`) fills it: 17px from the last item to the card's edge (= its padding), the
   card and the steps both 504px at 1920.
3. *"The typography size should be similar to leadership and corporate mother pages."* → measured on leadership 10624
   and corporate draft 15057 (the same scale) at 375 / 768 / 1440 and matched (DESIGN.md → Type): Inter text (was Plus
   Jakarta Sans everywhere), H1 54px at 1440 / 34px on phones (was 66 / 38), H2 42 / 28 (was 40 / 26, intro 46), leads
   18px (was 16.5), hero sub 19px Inter, eyebrows 12px 600, titles 700 (was 800), FAQ 15px / 14.5px. Read back: every
   role equal to the leadership page's at the three widths.
4. *"Add a description to the facts strip in the hero"* → each fact is now a title + a line, as the leadership hero's:
   60-Minute Talks · *Fits a working lunch hour* / Longer Sessions · *2, 3 or 4 hours on request* (the hub's own fact) /
   232 Talks · *Across 10 topic areas* / Onsite or Online · *Anywhere in Seychelles*.

Saved by re-putting the builder's output (`kti.elPut`, expectSha df3c4732; flushed). **Checks:** `check-page.py --no-form`
OK; `kti.report` on the draft preview (signed in, 320 / 375 / 768 / 1440 / 1920 at a 1920 viewport, directory filters):
**no layout problems**; one H1, 10 FAQs closed, no form, no WPForms, description 138; `/contact/` 200 on its own (the sweep's
522s are the usual Cloudflare burst). By eye at 1920: the hero strip and the journey row.

**Follow-up (same session):** *"Can you add the 'Available courses: ...'"* → the leadership page's `.sl-avail` line under
its "What is" strip, for talks: **"Available talks: 232 talks across 10 topic areas"** (book icon, Plus Jakarta Sans 700
italic 17px, plum with a hibiscus underline, centred), linking to the topic directory `#mlt-topics`. Saved
**4468af0d1508c9ee** (`kti.elPut`, expectSha 357961de); `check-page.py --no-form` OK; `kti.layoutAt` 320 / 375 / 768 /
1440 / 1920 at a 1920 viewport: no problems.

**Written down:** `DESIGN.md` → *Look* (new-tab Contact links, the type scale, the facts strip, the Outcomes card, the
Available talks line);
`DOMAIN.md` → *Enquiry on the page* and Status. Unsure, kept to this site: *"a mother page's type scale = the leadership
mother page's of the same domain (Inter text)"* and *"Contact links open in a new tab"*: say "rule" to make either a
product rule and a starter default (the lunch starter still sets Plus Jakarta Sans on all text).

**Still open** (default · where recorded): photos (stand-ins 12317 hero, 12318 CTA, 12301 local until Stage 4 ·
`section-map.md` Q9) · at the push: live title "Lunch Talks", slug `lunch-talks-seychelles` and its empty Yoast title
kept, description and keyphrase taken (Q10) · the "Top 33" download band (dropped until the user supplies the PDF · Q12) ·
form 15051, unused, stays in Forminator (deleting it needs the user's OK) · the corporate hub's Contact buttons still open
in the same tab (default: left as they are unless you want them to match).

## Tweaks 2 (2026-12-04) · draft 15053, sha 13e3e9979f2c5f32 → b6efecc15e9e4592

The user's list (session *MP Lunch Talks · Tweaks 2*):
1. *"Change the content width of the webpage to align with the leadership and corporate mother pages."* → measured at a
   1920 viewport: the leadership page 10624 and the corporate draft 15057 both put every section in a `.w` box of
   **max-width 1180px, 24px sides** (16px under 600px), content 1132px. This page used the starter's `.klw-wrap` 1240px:
   now 1180px (`LOOK`), so every section, the hero and the CTA line up with the other two.
2. *"The button labeled 'Help Me Choose a Talk' in the hero now redirects to Seychelles's Contact Us webpage … remove the
   enquiry section entirely."* → `ENQ = CONTACT` (`/contact/`, same tab, as the corporate hub): the hero button, the five
   bands (Get a recommendation ×2, Plan a series, Discuss your use cases, Find the right facilitator) and the CTA's
   "Request a proposal"; the enquiry section, form 15051 and the phone-dial script are gone; the FAQ "How do we book"
   now says *"through our Contact page"* (linked). The page is one Elementor HTML widget (the shortcode widget dropped).
3. *"Reduce the number of mlt-chips … such that the entire chips span the content width … the chips width combined fills
   in the content width."* → 11 chips (All + 10 areas) took two rows. Now **All + the 6 largest areas** (Communication 40,
   Leadership 29, Productivity 19, Well-being 19, Mindset 27, Career Skills 28; the ties at 19 by catalogue order): one row
   whose chips stretch to fill it exactly (1132 of 1132px at 1440 and 1920). Thinking, Teamwork, Customers & Sales and
   Diversity & Safety lost their chip: their talks keep their area label and are found through All and the search.
   From 768px the chips grow to fill each row; phones keep the scrolling row.

Saved by re-putting the builder's output (`kti.elPut`, expectSha 13e3e997: the builder holds every tweak). **Checks**:
`check-page.py --no-form` OK; `kti.report` on the draft preview (signed in, 320 / 375 / 768 / 1440 / 1920 at a 1920
viewport, directory filters): **no layout problems**; one H1, 10 FAQs closed, no form, no WPForms, description 138; every
section's wrap 1180px; `/contact/` answers 200; no 4xx; the talk links met Cloudflare 522s in a burst, as in earlier rounds
(unchanged this round). By eye at 1440: the directory's one chip row.

**Follow-up (same session): item 1 undone** (user: *"Undo the content width change."*): the 1180px rule removed from
`LOOK`, so `.klw-wrap` is the starter's 1240px again; items 2 and 3 kept. The chips still fill their one row (1192 of
1192px at 1920). Saved **df3c4732e499e786** (`kti.elPut`, expectSha b6efecc1); `check-page.py --no-form` OK;
`kti.layoutAt` 320 / 375 / 768 / 1440 / 1920 at a 1920 viewport: no problems.

**Written down:** `DESIGN.md` → *Look* (width kept at 1240 after the undo, no enquiry, the chips); `DOMAIN.md` → *Enquiry on the page* and Status.
Unsure, kept to this site: *"a mother page's area chips: one row that fills the content width"*: say "rule" to make it a
product rule and a starter default.

**Still open** (default · where recorded): photos (stand-ins 12317 hero, 12318 CTA, 12301 local until Stage 4 ·
`section-map.md` Q9) · at the push: live title "Lunch Talks", slug `lunch-talks-seychelles` and its empty Yoast title
kept, description and keyphrase taken (Q10) · the "Top 33" download band (dropped until the user supplies the PDF · Q12) ·
form 15051, now unused, stays in Forminator (deleting it needs the user's OK). The reCAPTCHA question (Q8) is moot while
the page has no form.

## Tweaks 1 (2026-12-04) · draft 15053, sha 0f5b6784d0880ba3 → 8db54a2b8a741ac0

The user's list (session *MP Lunch Talks · Tweaks 1*):
1. *"The hero button labels should match Seychelles's leadership labels."* → the leadership page's pair, **"Browse All Courses
   →"** / **"Help Me Choose a Course"**, said for talks: **"Browse All Talks →"** (arrow icon, to the directory) and
   **"Help Me Choose a Talk"** (to the enquiry form on this page; the leadership page sends it to /contact/ because it has
   no form). Were "Browse all 232 topics" / "Request a proposal".
2. *"The icon sets used for the draft should be similar in design to the ones used in Seychelles's leadership icons."* →
   the leadership page uses line icons (stroke 2, round caps) in **rounded-square tiles with a pale tint of the icon's
   colour**, and in the featured banners a **large white line icon with a small spark** over flat hills. So: every gradient
   icon circle (`klw-gic`, `klw-tile3d`, the tailored round icons) is now a 14px-radius tinted tile with the icon in the
   area colour; the featured strips drop the filled card art (`kti_cardart`) for the area's line icon in white (54px,
   stroke 1.8) + a mango spark + hills (area colour · hibiscus · deep hibiscus), and the pill carries the area icon in a
   tinted dot, as the leadership banner.
3. *"Match Seychelles's design but with a different color palette … the overall vibe. But keep our current structure …
   we have elements where we use gradients whereas leadership doesn't."* → palette A and every section kept; the look
   moved to the leadership page's: **no colour gradients** (the builder's `flat()` turns each gradient background into one
   colour; only the photo fades stay, and the build asserts it), a **light hero** (warm-sand fade over the photo, plum H1
   with "in Seychelles" in hibiscus, a floating white facts bar with large coloured icons and dividers: was a dark plum
   hero), white cards with a thin line and a soft shadow that lift 3px with a shadow in the card's colour, no glass/blur,
   **7px-radius buttons** (solid hibiscus, plum outline on light), pale table heads, plain plum panels (CTA band, "Not
   sure"/"Planning a series" bands, compare heads, the enquiry side). Two green leftovers of the leadership layer (the
   hero and CTA photo fades began in `rgb(4,66,47)` / `rgb(7,98,71)`) are gone: hero now sand, CTA plum.

Saved by re-putting the builder's output (`kti.elPut`: the draft had no tweaks since Stage 2, its sha was the build's), in
three saves while checking the look: 70aee9df (items 1–3) → c6683544 (light hero, CTA fade) → **8db54a2b** (the hills
were caught by the old 72px card-art rule). **Checks** (`kti.report`, draft preview signed in, 320 / 375 / 768 / 1440 /
1920, the pane caps the last two at 1425; directory filters): no layout problems at any width; one H1, 10 FAQs closed,
form 15051 with reCAPTCHA, no WPForms, no `<p>` added, description 138. Links unchanged this round (the sweep hit
Cloudflare 522s in a burst, as at Stage 2). By eye at 1440 beside the leadership page 10624: hero, problems, featured,
pathways, compare, CTA; at 375: hero, facts bar, featured.

**Follow-up (same session): the hero photo's fade nearer the copy** (user: *"move the hero image blur bit further to the
left, closer to the contents"*). The photo box already began just after the text (x 770 of 1425), but its mask and the
sand overlay took ~60 % of it to fade in, so the photo only turned clear near x 1170. Now it fades in over its first
quarter (mask 0 → full at 24 %, overlay gone by 14 %): clear from about x 930. Moving the box under the text was tried
first (sha 92f73824): `kti.layoutAt` flagged `headingOverPhoto` at 1440 and 1920, so the box stays put. Saved
**13e3e9979f2c5f32**; `kti.layoutAt` at 320 / 375 / 768 / 1440 / 1920 (a 1920 viewport, so the wide frames are full
width): no problems. Also, `kti_mother.retheme()` now recolours plain `rgb()` (the green fades this round's `LOOK`
covered): the rebuild has no leadership green left. Seen at 1024 only (not one of the five widths, not changed this
round): dead space in the enquiry panel's fact list `.mlt-reqf`, and text starts in `.mlt-ways` / `.mlt-bens`.

**Written down:** `DESIGN.md` → *Look* (this page's look on this site; the hero fade). Unsure, kept to this site: *"a lunch mother page
takes the leadership page's look (no colour gradients, tinted icon tiles, light hero) in its own palette"*: say "rule" to
make it a product rule and a starter default.

**Still open** (default · where recorded): photos (stand-ins 12317 hero, 12318 CTA, 12301 local until Stage 4 · `section-map.md`
Q9) · reCAPTCHA keys on this site (the user checks Forminator → Settings → CAPTCHA · Q8) · at the push: live title
"Lunch Talks", slug `lunch-talks-seychelles` and its empty Yoast title kept, description and keyphrase taken (Q10) · the
"Top 33" download band (dropped until the user supplies the PDF · Q12).
Settled 2026-12-04 (user: *"Keep 'Talks'"*): item 1's wording stays "Browse All Talks" / "Help Me Choose a Talk".

## Stage 2 (2026-12-04) · draft 15053 created, sha 0f5b6784d0880ba3

Built by `build-page.py` (the starter copied, only the domain's own changed: DEMONYM *Seychellois*, the leadership URL set
in the builder, palette A hue rules in `theme()`, stand-ins 12317 / 12318 / 12301, the three review logos 12267–12269, the
order of the Seychelles leadership page: **19 sections** without *practice* and *insights*, the enquiry block with form
15051 after the CTA). `check-page.py` OK. Element caching on this site: **1 day** (Elementor → Settings → Performance), so
every save ends with `kti.elFlush` (`kti.elCreate` does it). Yoast by `kti.seoMeta` (the section map's four fields).

- **`#mlt-local` without a map** (open question 6, approved default): 2×2 delivery cards beside the photo IMG-03 (stand-in
  12301) and, under both, the places line *Also available in* + the 25 places, after the Seychelles leadership page's
  "in the Seychelles context" (template-4). The photo is hidden on phones (a 1×1 GIF there, as every `pic()` slot). Its
  stats strip ("1,000+ organisations · 30+ industries") is not used: no published source.
- **Checks** (`kti.report` on the preview, signed in, 320 / 375 / 768 / 1440 / 1920, directory filters
  `.mlt-chip` / `.mlt-tiles > li`): **no problems at any width** (no spill, out-of-box, dead space, uneven rows, text
  starts, filter size changes). One H1, 10 FAQs closed, form 15051 with reCAPTCHA, no WPForms, no `<p>`/`<br>` added,
  description 138 characters, og image = the hero stand-in. By hand: an area chip (Well-being: 19 of 232, all in the
  area), a search finding a talk of another area (*telephone* → Telephone Etiquette, chip back to All), the empty search
  and its reset, the pager's last page (20 of 20, 4 tiles), a featured card (opens its talk in a new tab).
- **Links:** 236. The sweep met 32 × HTTP 520/522 (Cloudflare, many at once): fetched one at a time all 32 answer 200.
  202 talk links answer through a 301 to the same URL with a trailing slash (the catalogue's URLs have none, as the
  hub's own links): harmless, left as the catalogue has them.
- **Compared with the leadership page 10624 at 1440:** the same section family and order; no shared colour (it: aqua
  hero, navy, teal, coral; this page: plum hero, hibiscus, mango on warm sand). The hero differs on purpose: a photo hero
  in plum (the lunch family's, `section-map.md` §1), not the leadership page's light hero.
- **Live hub 277 untouched:** content sha d0bfd623014775a2, modified 2026-11-10 (= the backup).

**Still open** (default · where recorded): photos (stand-ins 12317 hero, 12318 CTA, 12301 local until Stage 4, on the
user's word · `section-map.md` Q9) · reCAPTCHA keys on this site (the user checks Forminator → Settings → CAPTCHA ·
Q8) · at the push: live title "Lunch Talks", slug `lunch-talks-seychelles` and its empty Yoast title kept, description
and keyphrase taken (Q10) · the "Top 33" download band (dropped until the user supplies the PDF · Q12).

## All mother pages · Tweaks 1 (2026-12-04, session *All mother pages · Tweaks 1*), live 277
List (user): *"Move the contents of the Knowles navigation bar to the content width."*
- The site header (Astra: logo left, menu right) ran edge to edge (20px sides; at 1920 the logo sat at 20px, the content at 357px). Page CSS now puts its row on the content width: desktop header (`#ast-desktop-header`, ≥922px) row max 1192px centred = the 1240px wrap less its 24px sides; mobile header (`#ast-mobile-header`) sides 24px, 16px on phones, as the content. Only these three pages change: the theme header of the rest of the site is untouched (`DOMAIN.md` → Notes).
- This page's `.klw-wrap` is centred in the page (not 100vw), so plain 24px sides, 16px at ≤640 (as `.klw-wrap`). The first save used the leadership page's scrollbar calc (sha d9364199ffae9d62): 7px off at 320–768 with a scrollbar; second save plain px. Also in `build-page.py` → `LOOK`.
- Checked (signed in, iframes at 320 / 375 / 768 / 1440 / 1920): header edges = content text edges at every width. New sha **8b72518cd6a3a518**.
**Still open:** nothing.
**Follow-up (same session):** *"If the site-wide navbar already fits the contents to the content width, then there's no reason to do the change. Can you check?"* → it does not: the theme header is full width on every page (only the home page 9130 narrows it, by its own page CSS, `DOMAIN.md` → Notes). Then *"Then let's use the site-wide navbar"* → the header CSS removed again; the saved content is the pre-round one (sha **ecb35335c6536c7c**), and the header measures as /about/'s (1920: logo 20px, menu to 1870px; 375: logo 20px). Builder and `DESIGN.md` changes of this round undone too. Nothing kept from the round but the finding.
**Still open:** nothing.

## Tweaks 5 (2026-12-16) · new draft 15384, sha 0c3ab149a50a49b3 · live 277 unchanged (ecb35335c6536c7c)
User (`/motherpages-lunch Seychelles`): *"Restructure the sections to our latest spec for Lunch Talk Mother Pages since the current live page uses the oudated version."*
| # | Section | The user | Done |
|---|---|---|---|
| 1 | whole page | the latest lunch mother page spec, not the outdated one | The page leaves the leadership-based structure (`rules/lunch-mother-checklist-v1.md`) for the lunch checklist's parts (`rules/lunch-mother-checklist.md`) in the signed-off **layout A** (Mauritius → Czech Republic → Greece; Nigeria moved the same day): **hero** (pill, H1, tagline, intro, search with suggestions, two buttons, three fact chips, photo) with the **8 area cards** under it · **the library** (search card, area filters, four-column talk cards, numbered pages) · **help cards** (3) · **facts band** ("At a Glance": 6 facts + the 8 areas) · the site footer. Seychelles has no lunch mock-ups, so the layout is Czech Republic live 86 as saved (b9fb3f31, the same 232 talks), converted by `from-czech.py` into **this page's theme A** (plum, hibiscus, mango, warm sand; Plus Jakarta Sans + Inter) |

- **Kept from Seychelles' own decisions:** no enquiry section (user, 2026-12-04, Tweaks 2): *Get in Touch* and its form are left out; the hero's second button, the help cards and the search's "Ask us about this topic" open `/contact/` **in a new tab** (Tweaks 3); hero buttons **Browse All Talks** · **Help Me Choose a Talk**. **No colour gradients** (Tweaks 1): every gradient of the Czech CSS made flat (`flat()`), only the photo fades kept (hero photo masks, the facts band's overlay); the hero in flat plum `#2D1B3D` with "in Seychelles" and the tagline in mango. One HTML widget, no form (`check-page.py --no-form` OK).
- **Talks:** all 232 of the Seychelles hub, linked by name (4 UK spellings: Centre ×2, Behaviour, Organisational); the page's links = the checked catalogue exactly (232) + `/contact/` + the Customized page. **Areas:** the layout's 8 (Czech Republic's grouping of the same talks: Leadership 16 · Communication 46 · Productivity 18 · Business & Tech 28 · Learning & Thinking 33 · Mindset & Well-being 38 · Workplace & HR 33 · Sales & Service 20); Seychelles' 10 stay in `talk-catalogue.md`. Area colours: hibiscus, indigo, amber `#965400`, ocean, orchid, palm `#2A7348`, granite, cinnamon (white text ≥ 5.4:1, ≥ 4.5:1 on the library tint; amber and palm one step darker than DESIGN.md's, which fail on the tint).
- **Figures:** only Seychelles' published ones: 232 talks · 60 minutes, longer on request · onsite or live online · 25 places across Seychelles (the hub's list) · "Tailoring: examples from your workplace" in place of Czech's "500+ organisations".
- **Photos:** hero = stand-in 12317 (crop 62% 40%) · facts band = stand-in 12318 (the wide bay terrace). 12301 (Victoria clock tower) is no longer used: the new layout has no local section.
- **Saved** on a **new draft 15384** (`kti.elCreate` like live 277; slug `lunch-talks-in-seychelles-draft`, title "Lunch & Learn Talks in Seychelles (Draft)"): a whole new structure goes on a draft first; live 277 changes only on "push to live". Yoast on the draft by `kti.seoMeta` (meta description now "… in 8 areas …", 137 characters).
- **Checked:** `kti.layoutAt` signed in at 320 / 375 / 768 / 1440 / 1920: no problems; by hand: an area chip (Productivity: 18), a search ("negotiation": 2 talks in Sales), the 3 Contact links (`_blank`). The link check of `kti.report` hit Cloudflare 522 (rate limit, as Tweaks 4); the links were checked at Intake and match the catalogue.

**Follow-up (user, same session):** *"Remove the search bar on the hero, since the adjacent section has a search bar. Include the enquiry section. Steal from Qatar"* → `tweaks5-enquire.py` on the saved draft (0c3ab149 → **7e9c196234a3ef7c**; a first save bebdc0ea broke the library: the hero search's script also held `esc()`, which the library's cards call, so the second save keeps that one function):
- **Hero:** the search field and its suggestions removed (markup + script); the library's search stays.
- **Get in Touch** (`#mlt-enquire`, after the facts band): Qatar live 79516's section (read from its public page): eyebrow "Plan your lunch talk", H2, three badges (Fast Response · No Obligation · Tailored Solutions), **form 15051** "Lunch Talk Enquiry (Seychelles)" (reCAPTCHA shows; Contact Number `sc` +248; "Submit enquiry"), the privacy note; Qatar's side card Option B in theme A, flat: a plum head (chat tile, "We're Here to Help", the reply pill), tiles **Email us · Visit our website** (no phone tile: the site publishes no number), "What happens next" in three hibiscus steps, a trust line **232 lunch talks · 8 topic areas** (Qatar's "1,000+ satisfied clients" is not published here), the motto on a tint strip. Classes `mlt-gt…` (Qatar's `.mlt-help` is this page's help-cards section). Elementor: HTML · shortcode · HTML widgets, as Czech Republic live 86.
- **Enquiry links** (hero "Help Me Choose a Talk", help cards 1 and 3) go to `#mlt-enquire` in the page again, no longer `/contact/` in a new tab: the 2026-12-04 decision "no enquiry section" is reversed by the user.
- **Checked:** `kti.layoutAt` signed in at 320 / 375 / 768 / 1440 / 1920: no problems; library 9 chips, 12 cards; form and reCAPTCHA render; seen at 1440 and 375.

**Follow-up 2 (user):** *"The side card beside the form looks empty no? Lots of whitespace."* → at 1440 the card is stretched to the form's 780 px with only 2 tiles (Qatar's had 3: no phone here), so the free height sat above the steps and the trust line. Filled with published facts only, by `kti.edit` (7e9c1962 → **d262317f40f610d9**): a third tile **Where we run talks · Onsite across Seychelles or live online** (map pin) and a line under each step (*Your team, the date and the time you have* · *A short list of talks that fit* · *Onsite or live online, 60 minutes or longer*). The card stays at the form's height, now with no empty band. `kti.layoutAt` 5 widths: no problems; seen at 1440.

**Still open** (defaults hold until the user says otherwise): the reCAPTCHA keys belong to the site's Forminator settings (they render; the user's form test is outside the runs) · push draft 15384 to live 277 (only on "push to live"; the push keeps the title "Lunch Talks", slug `lunch-talks-seychelles` and the empty Yoast title, takes the description and keyphrase) · the old draft 15053 stays in the trash (deleting it needs the user's OK) · stand-in photos stay (Stage 4 only on the user's word).

## Tweaks 6 (2026-12-16) · draft 15384 d262317f40f610d9 → **37ef7686197c5c56** · live 277 unchanged (ecb35335c6536c7c)
User (`/motherpages-lunch Seychelles tweaks`): *"Follow Qatar's categories and adjust accordingly. And in the At a Glance, follow how Columbia implements it"*
| # | Section | The user | Done |
|---|---|---|---|
| 1 | areas (whole page) | Qatar's categories | Qatar's **17** areas in its labels and icons, in place of Czech Republic's 8: the talks assigned by name from the 17-area catalogue (Columbia's copy of Qatar's grouping, the same 232 talks; counts = Qatar's). **Hero:** 17 compact tiles in centred rows of 9 · 6 · 4 · 3, no count (as Qatar's strip), in this page's tile look (dark glass, solid area-colour icon tile, white Style D glyph, colour foot line). **Library:** the pills in one sideways-scrolling row with arrow discs and fades (Qatar / Columbia); the card labels the short label; the talk list grouped in the 17 areas, A–Z inside. Tones: the page's 8 in turn. Get in Touch trust line → **17** topic areas; Yoast description "… in 17 areas …" (`kti.seoMeta`). |
| 2 | At a Glance | as Columbia | Columbia draft 12875's section: H2 **"230+ Topics. Countless Learning Possibilities."** + "Short sessions. Practical ideas. Flexible delivery." · the six facts as Columbia (Topics · Session length · Delivery · Presented by · Locations · **Reply time: within 1 business day**, the page's own Get in Touch wording), Columbia's icons in this page's tones · **"How a lunch talk works"**: 4 numbered glass steps (mango discs) in place of the topic-area list. The photo band stays. The library's **promo card** ("230+ Topics. Countless Learning Possibilities.") is removed: its line is now the At a Glance heading, as on Columbia, which has none. |

- **Saved:** `tweaks6.py` (a record of the save) → `kti.elPut` 98b9b81866eab536; `kti.layoutAt` (signed in, 320 / 375 / 768 / 1440 / 1905): at 320 one tile label was cut ("Communication" in 3 columns) → `kti.edit` of the 480px rule (12px, hyphens, 2px side padding) → **37ef7686197c5c56**; 320 and 375 then clean, the others clean in the first run. By hand: hero tiles set the library (Leadership 16, Finance 3, Project Management 18, Productivity 18) and bring the chosen pill into view; a pill (Compliance 9); the arrows disable at the ends; seen at 1440 and 375. Live 277 untouched.
- **Written down:** `DESIGN.md` → *Since Tweaks 5* (parts, the 17 areas, filters). Both items one-off (this page). Say "rule" to make it one: *a pre-2026-12-16 lunch hub moved to layout A takes Qatar's 17 areas and Columbia's At a Glance*.

**Follow-up (user, same session):** *"The category cards are not to be integrated into the hero section. Put it in its own that has page width background."* → `tweaks6b.py` (37ef7686197c5c56 → **0976a5f0224746f8**): the 17 tiles leave the plum hero for their own section `#mlt-areas` under it (as Columbia's Tweaks 1): a page-width white band, a 3px hibiscus-and-mango rule on top, a line under it, a hidden H2 "Browse by area"; the tiles light (white card, line, soft shadow, colour foot line, plum label; the solid area-colour icon tile with the white glyph stays). The hero ends under its buttons and fact chips (56px, 32px on phones). Check: `kti.layoutAt` signed in at 320 / 375 / 768 / 1440 / 1905: no problems; a tile sets the library (Well-being 19); seen at 1440. Live 277 untouched. One-off; `DESIGN.md` updated.

**Follow-up 2 (user):** *"Follow Qatar's pager as well."* and on the third step of the Get in Touch side card ("Book your lunch session", marked): *"1 line only"* → `tweaks6c.py` (0976a5f0224746f8 → **44ffb46ae4c7f69f**): the library's pager is Qatar's **Pager B** (white arrow discs ringed in hibiscus either side of borderless plum numbers, the current page a hibiscus disc, "…" for gaps, no "Page n of N"; always 7 number slots of 40px, 26px under 480px of page, so the arrows never move: checked on pages 1, 2, 3 and 20, arrows at 509 / 873px every time at 1440); the old pills, "‹ Prev / Next ›" and the "Page n of N" line removed with their CSS. The step titles never wrap (`white-space:nowrap`); the third reads **"Book your talk"** (the old words need 167px, the column is 130px at 1440; the other two measure 119 and 127). `kti.layoutAt` 5 widths: no problems; seen at 1440. Live 277 untouched. One-off; `DESIGN.md` updated.

**Still open** (defaults hold until the user says otherwise): push draft 15384 to live 277 (only on "push to live"; the push keeps the title "Lunch Talks", slug `lunch-talks-seychelles` and the empty Yoast title, takes the description and keyphrase) · the old draft 15053 stays in the trash (deleting it needs the user's OK) · stand-in photos stay (Stage 4 only on the user's word) · the reCAPTCHA keys are the site's Forminator settings.
