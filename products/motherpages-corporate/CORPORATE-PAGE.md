# Corporate mother page job (any country, any agent)

**Start:** `Corporate page job: <Country> [stage 0–4 | tweaks | push | status | audit] [answers]` (Claude Code:
`/motherpages-corporate <Country> …`). Kickoff prompts with every answer up front: `products/motherpages-corporate/PROMPT.md`.
Run every stage as `shared/PIPELINE.md` says; `python3 -I shared/tools/job.py corporate <Country>` finds the stage and
lists what to read. This file holds only what is special to the corporate mother page. `C` = `countries/<Country>/`,
`P` = `C/motherpages-corporate/`. First written 2026-12-03 from the user's request (Nigeria):

> *"Just like /leadership-page this one is called motherpages-corporate … You will work on
> https://nigeria.knowlesti.com/corporate-training-courses-in-nigeria/ and you will base those contents for the new
> design. Just follow the look and feel of https://nigeria.knowlesti.com/leadership-training-courses-in-nigeria/ as I was
> told to just replicate the design … although there are several links grouped into categories, I hope you can find a good
> way of displaying it while keeping the style look similar … motherpages-corporate does not have a template images,
> unless specified by the user."*

## About the corporate mother page
- **What it is:** the domain's **corporate training courses hub**, *Corporate Training Courses in <Country>* (usual slug
  `corporate-training-courses-in-<country>`): the mother page of **every** course of the domain, grouped in categories
  (Nigeria: 281 courses in 14 categories, post 120). The site footer, the menus and other pages link to it, some to its
  category tabs (`#elementor-tab-title-<n>`). One per domain.
- **Two pages**, as the leadership mother page (`products/motherpages-leadership/LEADERSHIP-PAGE.md` → About): a **draft
  page** the agent creates (`corporate-training-courses-in-<country>-draft`, title "Corporate Training Courses in
  <Country> (Draft)"), where every change is saved; the **live page**, backed up at Stage 1 and untouched until the user
  says **"push to live"**.
- **No mock-ups** (user, 2026-12-03). The design is the **domain's leadership mother page**, replicated: same sections
  where they fit, same parts, same colours, same fonts. Mock-ups come only if the user supplies them (then they win for
  the look, as in the other products). `P/templates/` stays empty otherwise.
- **The words:** the checklist (`rules/corporate-checklist.md`) decides what each section holds · the **live hub** gives
  the real courses and categories → `P/course-catalogue.md` (made by `tools/hub-catalogue.py`, then checked) · the
  leadership page's wording where a section is the same, re-written for corporate training as a whole · new copy only to
  fill a gap. The live hub's intro text is **never reused** (Nigeria's still describes Austria: Vienna, the Alps).
- **Never invent proof** (`shared/rules/content-rules.md` → Honesty): no client counts, ratings or results; the course and
  category counts are the real counts; the reviews are the real ones the leadership page uses.

## About the look: how it stays the leadership page’s
- `shared/tools/kti_mother.py` reads the design **at build time** from `C/motherpages-leadership/build-page.py` (the
  domain's own leadership builder), else from `products/motherpages-leadership/tools/starter-build.py`: the reference
  stylesheet recoloured to the domain (`recolour_hex`), the leadership CSS layer with `ml-` renamed `mc-`, the icons and
  the markup helpers. **Never copy that CSS into the corporate builder.** A leadership tweak reaches this page at its next
  build; the corporate builder's own layer (`OWN`) holds only what the leadership page has no part for.
- **Own-layer class names never reuse a leadership class name** (Mauritius Tweaks 1, 2026-12-08: the directory's
  "next" button `mc-next` picked up the leadership enquiry panel's `.mc-next::before`, a 2px coral line down the whole
  page's left side). The leadership layer arrives renamed `ml-` → `mc-`, so before naming a new `mc-` class, grep the
  leadership builder for the same name with `ml-`; the directory pager is `mc-pgprev` / `mc-pgnext`.
- **A leadership page built outside this project** (no `C/motherpages-leadership/build-page.py`; user, 2026-12-04,
  Seychelles: the starter's look recoloured *"does not match the look and feel of the Seychelles's leadership page at
  all. You overfitted Afghanistan's look and applied it to other country pages"*): **that live page is the design**, not
  the starter. At Intake save its widget as served → `C/motherpages-leadership/reference-<post id>.html`; the corporate
  builder reads its stylesheets, icon sprite and scripts from that file at build time and writes every section in that
  page's own markup and classes (its hero, cards, tables, directory, CTA), with an own layer only for what it has no part
  for (the 280-course directory's extras, the enquiry block's insides). Never recolour the starter for such a domain.
  Worked example: `countries/Seychelles/motherpages-corporate/build-page.py` and its `DESIGN.md`. **An Avada domain whose
  leadership page has its own builder** (Qatar, 2026-12-16): the same reading of the served reference file (stylesheet,
  fonts link and page script, `ml-` → `mc-`), the leadership builder as the markup reference, one Code Block, the in-page
  footer: `countries/Qatar/motherpages-corporate/build-page.py`. `job.py` points to the
  reference file when one exists.
  **A reference file goes stale** when the leadership page is tweaked after it was saved (Columbia, 2026-12-16: its
  Tweaks 7 phone fix, `.elementor-widget-html:has(.ml-page){width:100%}`, came later, and the pushed corporate hub showed
  ~37,000px of blank space under the CTA on phones until the post-push check): at Stage 2 compare the leadership page's
  live sha with the one in the reference file's header; if they differ, carry the later leadership fixes into `OWN` (or
  refresh the file on the user's word) and say so in the report.
- So the order on a new domain is: **the leadership page first** (its look settled and signed off), then this page. If a
  domain has no leadership page, the leadership starter's look (Nigeria's, recoloured by its starter's palette mapping)
  is used and the Intake report says so.
- A later leadership look tweak does not change the corporate page on the site by itself: rebuilding and saving it is a
  corporate tweak round (Stage 3), on the user's word.

## About the categories: how ~280 courses are shown (user, 2026-12-03: "find a good way of displaying it")
1. **No category cards** (removed 2026-12-04, user: the mock-ups have none; `shared/rules/fidelity.md` → Section order):
   the catalogue's category list is the way into each category.
2. **The catalogue** (`#mc-catalogue`): the leadership area list + paged list, scaled up. All + every category on the
   left (the list's height: `ROWS` = about 0.75 × the buttons, Nigeria 11), every course **once**, A–Z, numbered per view,
   paged sideways, search over every course, a pager with dots up to 9 pages and "Page n of N" beyond. The pager counts pages by ceiling (`Math.ceil`, not `Math.round`, which drops a last page under half a page wide; Qatar and Nigeria, 2026-12-16). Phones: the
   categories become one scrolling row of chips, 8 rows a page.
3. **Old links keep working:** `#elementor-tab-title-<tab>` (and `-content-`) opens that category (the tab number is
   in the catalogue). Check it at Stage 2 with the site footer's "View All Categories" link.
   **Every domain gets this layout, even one whose leadership page has a directory of its own** (Seychelles, Tweaks 1,
   user 2026-12-04: *"Replace the course directory with the one in Nigeria's motherpages-corporate. The current pill
   implementation for the categories look cramped"*: 15 category pills over a card track): drawn in that domain's parts
   and colours (worked example: `countries/Seychelles/motherpages-corporate/build-page.py` → 5 COURSE DIRECTORY).
4. A course in two categories is listed once and shows in both filters; the counts on the buttons are per
   category, the total is unique courses.

## What differs from the leadership mother page
| Topic | Corporate mother page |
|---|---|
| Page | the domain's corporate training courses hub; draft first, "push to live" onto it |
| H1 | "Corporate Training Courses in [Country]" (two lines, "in [Country]" in the accent); hero eyebrow "Corporate training for [demonym] organisations" (U23: product label) |
| Sections | 19 + enquiry + footer (`rules/corporate-checklist.md`); the leadership-only sections (compare, journey, skills, insights, level legend) are left out |
| Courses | every course of the hub, in its own categories, from `P/course-catalogue.md` (the build's only source); no levels |
| Form | a **new corporate form** per domain: the domain's leadership enquiry form exported, renamed "Corporate Enquiry (<Country>)", subject "Corporate Training Enquiry (<Country>)", imported (`shared/rules/forms.md`); reCAPTCHA kept |
| Related | "More ways to train": the domain's leadership mother page, Customized page and Lunch Talks hub (real pages) |
| Wrapper · ids | `.mc-page` · `mc-…` (the leadership classes `klw-` / `kaf-` are shared) |
| Photos | 2 (hero, CTA band), as the leadership page today |

Everything else is the leadership mother page's: saving on an Elementor site (the three widget parts, `kti.elCreate`,
`kti.elPut`, `kti.elFlush`, `kti.seoMeta`), the push (`kti.push`), the enquiry block, the FAQ, the map block:
`products/motherpages-leadership/LEADERSHIP-PAGE.md` → *Saving on an Elementor site* and *Push to live*.

## Defaults (no questions; the job command may change any of them)
| # | Decision | Default |
|---|---|---|
| 1 | Look | the domain's leadership mother page (no mock-ups) |
| 2 | Draft | a new draft page, slug `corporate-training-courses-in-<country>-draft`, title "Corporate Training Courses in <Country> (Draft)" |
| 3 | Live page | backed up at Stage 1, untouched until "push to live"; the push keeps its title, slug and Yoast title |
| 4 | Courses | every course and category of the live hub, the hub's order of categories, courses A–Z; names tidied (`hub-catalogue.py`: small words, acronyms) and obvious typos fixed (Nigeria: "Meditation" → Mediation), each change listed in the catalogue |
| 5 | Category names and lines | the hub's tab titles without "Training Courses in <Country>"; one new line each (Stage 1 open question) |
| 6 | Form | the new corporate form (above), before the closing CTA |
| 7 | Testimonials | the 3 real reviews the domain's leadership page shows |
| 8 | Stats | none unless published; the course and category counts are real |
| 9 | Photos | stand-ins from `DOMAIN.md` → Stand-in images, different from the leadership page's where the site has others; Stage 4 on the user's word |
| 10 | Spelling | the domain's (Nigeria: UK) |
| 11 | Footer | the site's own footer (Elementor sites); Avada: the in-page global footer |
| 12 | Icons and card art (user, 2026-12-04: shared by every product) | SVG Style D (`shared/rules/svg-style-guide.md`): the icon library in **`shared/icons/`** (icon files, gallery, index; drawn by `shared/tools/kti_cardart.py`) is the reference for every icon; each card's icon is drawn for its own topic in that style. Style D banners on a card set only when the user asks or this product's checklist uses them |

## Stage notes
### Stage 0
- Product part of `DOMAIN.md`: the live hub (post ID, builder, its tabs), the draft slug free, the corporate form (N6).
- `python3 -I products/motherpages-corporate/tools/hub-catalogue.py <Country> <hub.html> --write`: the catalogue from the
  hub as served (`curl` of the public page is enough). Look over the names it prints, then fix what it could not (a
  name split by the hub's markup, an acronym): in the catalogue, never in the builder.
- **An Avada hub** (Qatar, 2026-12-16: vertical `fusion_tabs`, an accordion of course toggles per tab): the tool reads it
  too (its Avada branch). The tab ids are hashes, so the catalogue's `Tab` is `tab-<hash>` and the old links to keep are
  `#tab-<hash>` / `#fusion-tab-<hash>` (the leadership page's related cards use them), not `#elementor-tab-title-<n>`.
- **A hub with no tabs** (Costa Rica, 2026-12-16: classic content, one `<h4>… Training Courses in <Country></h4>` per
  category, the courses as bold names + descriptions between `<hr />`): the tool reads it too (`parse_headings`); `Tab` is
  the heading's order, or, when the saved `_elementor_data` still holds an unused old toggle, that toggle's ids
  (`elementor-tab-title-<first 3 digits of the widget id as a number><n>`, Costa Rica 1451…14514). Some sites answer
  **406** to curl's default user agent: check links with `curl -A '<a browser user agent>'`.

### Stage 1
- **Back up the live page** first (Elementor: `P/live-page.json`, as the leadership page did; Avada: `P/live-page.html`).
- Check `P/course-catalogue.md` against the backup (the same courses and tabs) and every link for content
  (`kti.siteCheck`, the leadership page's way); dead links are listed, not shown.
- `section-map.md`: no mock-up column; per section the leadership section it copies and the words' source. SEO keyphrase
  "corporate training courses in <Country>", SEO title and breadcrumb = the H1.
- Open questions to list (with their defaults): the category lines, the popular six, the stand-in photos, the
  corporate form's subject.

### Stage 2
- Copy `products/motherpages-corporate/tools/starter-build.py` to `P/build-page.py` (a test build needs no copy:
  `python3 -I products/motherpages-corporate/tools/starter-build.py <Country> <out.html>`). Change only the domain's
  words (`DEMONYM`, places), `PHOTOS` and `CAT_ICON` (a hub with other categories). `DESIGN.md` → *Build values*:
  `VARS` (this page's own layer), `ICONS`, `ZONE`, the leadership page's colours.
- Create the draft with `kti.elCreate` (Elementor) / `kti.create` (Avada), then `kti.seoMeta` / the editor once.
- Every report checks the catalogue: `kti.report(<preview>, widths, {loggedOut: false, filters: [{buttons: '.kaf-fb',
  items: '.kaf-list li'}]})`. Check by hand once: a category card opens its category; `#elementor-tab-title-<n>` opens
  it; search finds a course in a closed category.

### Stage 4
- File names `kti-<slot>-<section>-<code>.webp` (generic, 2026-12-16). Photo rules as Customized
  (`products/customized-corporate/rules/customized-checklist.md` → Photos).
