# Nigeria · Corporate mother page · review notes

Signed off: 2026-12-03 (user: "/motherpages-corporate Nigeria — signed off") · draft 11871 sha ffc06ec952e831f7, stand-in photos until Stage 4; live 120 unchanged until "push to live"
Settled at sign-off: push → the live page keeps its own Yoast title and takes the draft's meta description and keyphrase (section-map Q6); photos → stand-ins 8490 / 8448 until Stage 4, on the user's word (section-map Q3); phone chip row cut off at the edge (320 / 375) → kept, it scrolls sideways (DESIGN.md)
Pushed to live: 2026-12-03 (user: "push the draft to the live page") · draft 11871 sha ffc06ec952e831f7 → live 120; checked logged out at 5 widths (clean but the phone chip row, as at Stage 2); link sweep 138 × 520/522 (server load), a sample re-read one by one: all serve the course page
Stage 4 skipped: 2026-12-03 (user: "No photo session."; reopened, then in the Photos session "Actually, nevermind. Stop the photo session."): the stand-in photos stay; page done; no image-prompts.md
Slots measured for a later round (`kti.slotsAt` on live 120 = draft 11871, sha ffc06ec952e831f7; w×h px, ratio): IMG-01 hero 820 377×782 0.48 · 1024 471×655 0.72 · 1280 589×601 0.98 · 1440 662×601 1.10 · 1920 883×601 1.47 · 2560 1178×601 1.96 (cover, `object-position` 60% 35%) · IMG-02 CTA 820 377×466 0.81 · 1024 471×386 1.22 · 1280 589×402 1.47 · 1440 662×402 1.65 · 1920 883×402 2.20 · 2560 1178×402 2.93 (cover, 50% 40%); both masked from the left, clear from the slot's 60%. Planned: hero 2400×1800 (4:3), CTA 2400×1350 (16:9)

## Stage 2 · build (2026-12-03) · draft 11871, sha ffc06ec952e831f7

No mock-ups (user, 2026-12-03): the look is the Nigeria leadership mother page, read at build time (`kti_mother.py`);
the sections and words are `section-map.md` (approved 2026-12-03, every default). So there is no slice-by-slice
comparison; the page was checked by the report and by hand.

**Checks** (draft preview, signed in): `kti.report` at 320 / 375 / 768 / 1440 / 1920 with the catalogue filters: one H1,
form 11870 with reCAPTCHA, no `<p>`/`<br>` added, Yoast title + description printed, no sideways scroll, nothing too wide,
no spill / dead space / formSide / textStarts / filterSizes after the fixes below. By hand: a category card opens its
category and scrolls to the catalogue; `#elementor-tab-title-20113` opens Strategy Tools (8) and scrolls there; search
for "emotional intelligence" with Sales chosen finds the 2 courses (the list goes back to All).

**Fixed during the build** (each saved, audit row 2):
- 1440 / 1920: two names (Dealing with Sexual Harassment in the Workplace · Intercultural Communication Fundamentals)
  ran to 3 lines and out of their 60px row → names clamp at 2 lines (full name in the link text and its title).
- 320: list rows changed height between categories (57 vs 77px) → on phones every view keeps the full list's row height.
- §17 In Nigeria, 1440 / 1920: "From an hour to several days" took 2 lines, so its line started 20px lower (U14) → title
  **Flexible duration**, line "From a one-hour session to a multi-day programme."
- Search stayed inside the chosen category → search covers every course (typing goes back to All), as the job guide says.

**Differs on purpose** (the user decides):
- 320 / 375: `outOfBox .kaf-side ← .kaf-fb (cut off)`: on phones the 15 category buttons are one row of chips that
  scrolls sideways (DESIGN.md), so the last chips sit past the edge until scrolled.

**Not a page fault:**
- The report's link sweep met 218 × HTTP 522 (Cloudflare timeouts from checking 285 links at once on this server) and the
  admin bar's `/wp-admin/admin.php` 404 (signed in only). Intake checked every course link (280/280 with content).
- The report reads `faq: 0`: `kti.check` counts `details.mc-faq`, the page uses the leadership `klw-faq` (10 there, all
  closed): `shared/ideas.md` 55.

**Still open** (default · where recorded):
1. Push to live: only on the user's word; the live page keeps its Yoast title and takes the draft's meta description and
   keyphrase (default · `section-map.md` Q6).
2. Photos: stand-ins 8490 (hero) and 8448 (CTA) stay until Stage 4, on the user's word (default · `section-map.md` Q3).

## All mother pages · Tweaks 1 (2026-12-04) · live 120, sha 522f99f553dafbda

User (`/all-motherpages Nigeria tweaks`): *"Remove the breadcrumbs on all mother pages."*
| # | Section | The user | Done |
|---|---|---|---|
| 1 | hero | Remove the breadcrumbs on all mother pages | the in-hero breadcrumb (`nav.kaf-bc`, Home › … › the H1) and its CSS block removed; the copy's top padding 22 → 50px (22 + the 28px crumb), so the hero keeps its height and the H1 its place (tried in the page first: hero 628 = 628px, H1 110 → 111px at 1440). The theme prints no other breadcrumb; Yoast's BreadcrumbList schema (not shown) stays |

- **Saved** by one `kti.edit` on the live page (ffc06ec952e831f7 → 522f99f553dafbda), flushed (`kti.elFlush`); the three builders changed the same way
  (the markup in each builder, the 50px rule once in the leadership builder's `NG` layer, read by the other two).
- **Report** (logged out, 320 / 375 / 768 / 1440 / 1920): clean at 768 / 1440 / 1920; 320 / 375 = the known sideways chip row (on purpose, Stage 2). Form 11870, reCAPTCHA, no WPForms, one H1, links 0 bad.
- **Where the lesson went:** this site's three mother pages → the builders and `DESIGN.md`. Not a rule: the product
  checklists still list a hero breadcrumb for new domains (say "rule" to drop it there and in the starters).

### All mother pages · Tweaks 1 · follow-up (2026-12-04, same session) · sha 9fd17fda0e32573a
User: *"can you reduce the padding above the heading block in all Nigeria pages? I think it's too big of a padding."*
- The copy's top padding 50 → **16px**: the eyebrow sits 40px from the hero top (was 74), close to the 30px under the fact
  chips; the hero 34px shorter at 1440 (602 → 568px). Tried in the page first, then one `kti.edit`
  (522f99f553dafbda → 9fd17fda0e32573a), flushed. Leadership builder rule changed to match.
- User, same message: *"Don't include hero breadcrumbs for new countries. Leave Yoast's hidden breadcrumb listing … alone.
  Add them as a rule."* → `shared/rules/design-rules.md` U36; the mother page checklists and both starters.
- **Layout check** (`kti.layoutAt`, logged out, 320 / 375 / 768 / 1440 / 1920): clean at 768 / 1440 / 1920; 320 / 375 = the known sideways chip row.

## All mother pages · Tweaks 2 (2026-12-04) · live 120, sha d5e1c5a45a4e4d5a

User (`/all-motherpages Nigeria tweaks`): *"Can you restructure the mother pages? It seems we did not follow the template's order of sections. If there are missing sections we did not include in the templates, please include them for all the web pages. If you have any questions about major changes, let me know."*
Asked up front (the user invited questions on major changes), answered: **mock-up order 01–21** on all three pages · the enquiry form **after the CTA band** (FAQ → CTA → enquiry → footer) · **add all 11 missing sections** (corporate 4, lunch 7) · **remove** the sections the mock-ups do not have (the logo strip "Organisations we have trained" on all three, the corporate category cards, the lunch benefit cards).

| # | Section | The user | Done |
|---|---|---|---|
| 1 | order | follow the mock-up's order | the leadership mock-up numbers: popular courses take 04 (featured), the catalogue 05; the rest as the leadership page |
| 2 | missing sections | add them | **07 Compare popular courses** (Business Writing · Delivering Service Excellence · Time Management · Creative Problem Solving Skills; rows Category · When to choose · Main purpose · Best for: the hub has no levels) · **08 Capability development journey** (Assess · Build · Collaborate · Apply · Sustain + 6 outcomes) · **09 Skills & capabilities** (6 cards tagged Core skills / Team skills / Leadership, as the pathways, + the knowledge-to-capability band → the catalogue) · **18 Insights** (5 idea cards, no links). All in the leadership parts (`kti_mother`), backgrounds alternating as the leadership page |
| 3 | category cards, logo strip | (answer: remove) | the 14 category cards + "Not sure where to start?" card and their CSS removed (the catalogue's category list and the old `#elementor-tab-title-<tab>` links still open each category); the logo strip removed |

- **Before the change:** each builder's output diffed against the live page (`kti.html`, pulled through the bridge): the same page but for the Tweaks 1 breadcrumb CSS (the live page has the block cut, the builder an override: same rendering) and, on the lunch page, the final photos (11912, 11913), which its builder did not have yet: added to `PHOTOS` with their alt text. So a whole rebuild lost no tweak.
- **Saved** by `kti.elPut` of the rebuilt page on live 120 (9fd17fda0e32573a → 0169249521b19f79), flushed; then a second `kti.elPut` (0169249521b19f79 → d5e1c5a45a4e4d5a) after the visual check: the compare card Critical Thinking Skills → Creative Problem Solving Skills (it sat in Personal Development, the same category as Time Management). Template, Astra meta and the html · shortcode · html widgets checked (`layoutMissing` none).
- **Report** (`kti.layoutAt`, logged out, 5 widths): clean at 768 / 1440 / 1920; 320 / 375 = the known sideways chip row. New sections checked at 1440: compare cards 519px each, insight titles all 2 lines.
- **Check** (`kti.check`, logged out): one H1, FAQs closed, form 11870 with reCAPTCHA, no WPForms, no duplicate ids, 283 links, 0 bad.
- **Where the lesson went:** this site's three mother pages → the builders (`ORDER`, sections) and `DESIGN.md`. Not a rule yet: the product checklists and the starters keep the Afghanistan order and their own section sets (say "rule" to make the mock-up order and the 21 sections the default of every mother page, checklists and starters).
- **Made a rule** (user, same day: *"The mock-up order and 21 sections are based on the templates. So for new countries, always follow their respective mock-up's section order."*): `shared/rules/fidelity.md` → Section order (every product); `shared/PIPELINE.md` Stage 1 (section map in the mock-ups' order); the three mother page checklists (rows in mock-up order, the new sections, no logo strip / category / benefit cards); `LEADERSHIP-PAGE.md`, `CORPORATE-PAGE.md`, `LUNCH-MOTHER-PAGE.md`; the leadership and corporate starters (both build Nigeria's pages; the lunch product has no starter yet: a new domain copies Nigeria's builder).

## All mother pages · Tweaks 3 (2026-12-04) · live 120, sha d6434d652f280d90

User (`/all-motherpages Nigeria tweaks`): *"Can you see the "Available course: ..." at the bottom of the section? I want you to add that back to our Nigeria mother pages."* (with a screenshot of the line under the what-is fact strip: book icon, bold italic, underlined, centred)
| # | Section | The user | Done |
|---|---|---|---|
| 1 | what | add the "Available courses: …" line back | **"Available courses: 280 courses across 14 categories"** under the six-fact strip, centred, linking to the catalogue (`#mc-catalogue`): the leadership book icon, Plus Jakarta Sans 700 italic, navy text, a 2px green underline (the lunch page: midnight + teal, by its theme); 17px, 15.5px and left-aligned on phones. The count is computed by the builder. |

- **Saved** by one `kti.edit` on live 120 (d5e1c5a45a4e4d5a → d6434d652f280d90; the line + its CSS after the hero copy rule), flushed (`kti.elFlush`: content, template, `site-post-title` put back). The saved page = this builder's output byte for byte (same sha).
- **Report** (`kti.layoutAt`, logged out, 320 / 375 / 768 / 1440 / 1920): clean at 768 / 1440 / 1920; 320 / 375 = the known sideways chip row. Looked at 1280 (leadership, as the screenshot) and 375 (corporate: two lines, no sideways scroll).
- **Check** (`kti.check`, logged out): one H1, FAQs closed, form 11870 with reCAPTCHA, no WPForms, no duplicate ids, 283 links, 0 bad.
- **Where the lesson went:** the line's CSS once in the leadership builder's `NG` layer (`.ml-page .klw-avail`, read by the other two), the markup in each builder; `DESIGN.md`. Not a rule: the starters and checklists don't have the line (say "rule" to add it there for new domains).


## All mother pages · Tweaks 4 (2026-12-04) · live 120, sha 924022a5c2cc332a

User (`/all-motherpages Nigeria tweaks`): *"Remove all enquiry sections. Change the button labels in the hero sections: Browse All Courses, Help Me Choose a Course/Talk"*
| # | Section | The user | Done |
|---|---|---|---|
| 1 | enquiry | remove all enquiry sections | the enquiry section (form 11870 with its panel: facts, “What happens next”, contacts) is gone: the page ends FAQ → CTA band → site footer. The page is now **one HTML widget** (no shortcode widget, no markers); the form's CSS and the “+234” dial-code script went with it. Every link that pointed at it now opens the site's **Contact page** (`/contact/`, new tab): the CTA band “Request a proposal”, the 5 recommendation / use-case / facilitator bands. FAQ “How do I choose the right course?”: “in the enquiry form” → “through our Contact page”. Form 11870 stays in Forminator (not deleted) |
| 2 | hero | buttons “Browse All Courses”, “Help Me Choose a Course/Talk” | **“Browse All Courses”** (was “Browse all 280 courses”, same target) · **“Help Me Choose a Course”** (was “Request a proposal”) → the Contact page |

- **Before the change:** this builder's output = the live page byte for byte (sha d6434d652f280d90).
- **Saved** by `kti.elPut` of the rebuilt page on live 120 (d6434d652f280d90 → 924022a5c2cc332a), flushed; template `elementor_header_footer`, Astra meta in step (`layoutMissing` none).
- **Report** (`kti.layoutAt`, logged out, 320 / 375 / 768 / 1440 / 1920): clean at 768 / 1440 / 1920; 320 / 375 = the known sideways category chip row.
- **Check** (`kti.check`, logged out): one H1, 10 FAQs closed, no form, no reCAPTCHA, no WPForms, no duplicate ids, 284 links, 0 bad.
- **Where the lesson went:** this site's three mother pages → the builders (the enquiry CSS left the leadership `NG` layer once) and `DESIGN.md`; `DOMAIN.md` → *Enquiry form ID* = none; `shared/tools/job.py` reads a “none” form row as no form. Not a rule: new domains still get the enquiry section (say "rule" to drop it from the checklists and starters).

## Tweaks 1 (2026-12-16) · live 120, sha 31c1793b2b326a2c

User (`/motherpages-corporate Nigeria tweaks`), in the "All 280 … Courses" catalogue (the user wrote "Leadership Courses"; this page's heading is "All 280 Corporate Training Courses"):
| # | Section | The user | Done |
|---|---|---|---|
| 1 | catalogue | the course list stretches to the full height of the category card; both columns end at one bottom edge | `#mc-catalogue .kaf-all{align-items:stretch}`, `.kaf-listwrap` a flex column: the list column always takes the category card's height |
| 2 | catalogue | "Showing N of N courses" + pager at the bottom of that column, the spare space between the last card row and that row | the list keeps its own height (`flex:none`) and the pager takes `margin-top:auto` (`order:2`, so the "no match" line stays above it) |

- **Cause:** the leadership layer gives the list `flex:1` with `1fr` rows, so when the category card was taller the spare height went into every course card. The two columns only lined up by chance (both 822 px at 1440). Tested by making the category card 200 px taller: before, the cards grew 60 → 77 px; now they stay 57 px (their own height; the 1fr rows had stretched them to 60) and the gap above the pager grows.
- **Saved** by one `kti.edit` (a CSS insertion after the `.kaf-fb[data-cat]` rule) + `kti.elFlush` on live 120 (924022a5c2cc332a → 31c1793b2b326a2c); `layoutMissing` none. No rebuild: the Nigeria leadership builder, which this page reads at build time, was being changed by another session. The same rules are in this builder's own layer (`OWN`), so the next build keeps them.
- **Report** (`kti.report`, logged out, 320 / 375 / 768 / 1440 / 1920): layout clean at 768 / 1440 / 1920; 320 / 375 = the known sideways category chip row. 1440 measured after the save: the side card and the list column both end at the same px, pager on that edge, a 44 px gap above it, cards 57 px. Link sweep: 137 × 520/522 (Cloudflare, the burst of requests, as at the push); 4 re-read one by one: all 200. `check.faq` read 0, but the page has its 10 FAQs (`details.klw-faq`, all closed).
- **Where the lesson went:** this page's look → `DESIGN.md` (catalogue line) and the builder's `OWN` layer. Not a rule yet: Greece, Portugal and Seychelles have the same catalogue (say "rule" to add the same CSS to their builders and to the corporate checklist).

### Tweaks 1 · follow-up (2026-12-16, same session) · live 120, sha d8afbf8a4463826d
User: *"I want you to follow how leadership page implemented it and put it in corporate."* (The list above had been written for the leadership page, which had meanwhile got the layout in its Tweaks 8 + follow-up.)
| # | Section | The user | Done |
|---|---|---|---|
| 1 | catalogue | the leadership page's catalogue layout | as Nigeria leadership Tweaks 8 + follow-up: the count + pager row (`.mc-pager`) left the list box and is now the `.kaf-all` grid's second row, under the course column (`grid-column:2`, `margin-top:-10px` → 12px under the list; `grid-column:auto` when stacked ≤900px); `.kaf-listwrap` a flex column with `contain:size` (adds no height, the category card sets the row), the list `flex:1` with the script's `1fr` rows. The course cards now span the category card's height: 11 rows 57/60 → 65px at 1024 / 1440 / 1920, the last card 4px above the card's foot, the pager 12px below it (the section is 54px taller). Stacked (800 / 375): unchanged, pager 12px under the list. The first save's rules above were replaced |

- **Saved** by one `kti.edit` on live 120 (31c1793b2b326a2c → d8afbf8a4463826d: the CSS block swapped, the pager markup moved after the "no match" line and the list box), + `kti.elFlush`; `layoutMissing` none. The same in the builder (markup + `OWN`).
- **Report** (`kti.layoutAt`, logged out, 5 widths): clean at 768 / 1440 / 1920; 320 / 375 = the known chip row. By hand at 1440: a 6-course and the 54-course category (2 dots) fine; paging to page 2 moves the dots and enables "previous" (the arrows' smooth scroll does not run in the hidden pane).
- **Where the lesson went:** `DESIGN.md` (catalogue line) and the builder. Not a rule: Greece, Portugal and Seychelles keep the pager inside the list (say "rule" to change them and the leadership starter too).

## Tweaks 2 (2026-12-16) · live 120, sha 30a4673010d12e80

Started from the Qatar corporate mother page's Tweaks 1 (2026-12-16), which found the bug while redrawing Qatar's directory in Nigeria's design.
| # | Section | The task | Done |
|---|---|---|---|
| 1 | catalogue | course directory pager: fix the page count | `pages()` counts pages by `Math.ceil((scrollWidth-6)/(w+10))` instead of `Math.round((scrollWidth+6)/(w+10))`, and the scroll end is always the last page (`cur=tot` when `scrollLeft ≥ max-2`): as the Qatar draft 93301 |

- **Cause:** `Math.round` dropped a last page under half a page wide, so the category showed one page fewer and "next" was disabled before its last courses. Measured on live 120 before the save: **1440 / 1920** Organisational Skills (39 = 33 + 6) showed 1 page of 2; **1024** Career Skills (29), Communication Skills (33) and Leadership (33) 1 of 2, Personal Development (54) 2 of 3. The other categories and All (9 dots at 1440, "Page n of 13" at 1024) were right.
- **Saved** by one `kti.edit` on live 120 (d8afbf8a4463826d → 30a4673010d12e80, 1 match) + `kti.elFlush`; the served page (logged out, no cache) has the new script. The same in the builder.
- **Checked** on the reloaded page: 1440 Organisational Skills 2 dots, "next" → page 2 (dot 2 on, "next" off, "previous" on); Personal Development 2 dots, same; a 6-course category 1 page, both arrows off. 1024 Personal Development 3 dots, page 2 then the scroll end = dot 3, "next" off; Communication Skills 2 of 2; All "Page 1 of 13" → "Page 13 of 13" at the end. 375: all 15 views' page counts equal the pages the courses fill. No layout change, so no `kti.report`.
- **Where the lesson went:** one-off fix in this page and its builder. The same `Math.round` is still in `products/motherpages-corporate/tools/starter-build.py`, `products/motherpages-leadership/tools/starter-build.py`, `countries/Nigeria/motherpages-leadership/build-page.py` and the Seychelles and Mauritius corporate builders (say "rule" to fix the starters and those pages).
