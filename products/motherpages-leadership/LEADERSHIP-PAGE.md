# Leadership mother page job (any country, any agent)

**Start:** `Leadership page job: <Country> [stage 0–4 | tweaks | push | status | audit] [answers]` (Claude Code:
`/motherpages-leadership <Country> …`). Kickoff prompts with every answer up front: `products/motherpages-leadership/PROMPT.md`.
Run every stage as `shared/PIPELINE.md` says; `python3 -I shared/tools/job.py leadership <Country>` finds the stage and
lists what to read. This file holds only what is special to the leadership mother page. `C` = `countries/<Country>/`,
`P` = `C/motherpages-leadership/`. First written 2026-12-02 from the user's request (Nigeria):

> *"It's a new designation: motherpages-leadership. The page is located in
> https://nigeria.knowlesti.com/leadership-training-courses-in-nigeria/ … on other domains, the page is the same … I want
> you to create a draft page, that is, creating a new page solely for the purpose of serving as a draft, to push our
> changes. When I am satisfied with the result, we will push it to the actual live page."*

## About the leadership mother page
- **What it is:** the category "mother page" of every leadership course on a domain: *Leadership Training Courses in
  <Country>*, usual slug `leadership-training-courses-in-<country>`. It lists and links every leadership course page of
  the domain (Nigeria: 44) and sells leadership training as a whole. One per domain; other categories may get their own
  mother page product later (`motherpages-<category>`). The first: **`motherpages-corporate`** (2026-12-03), the
  domain's corporate training courses hub in this page's look (`products/motherpages-corporate/CORPORATE-PAGE.md`); then
  **`motherpages-lunch`** (2026-12-03), the lunch talks hub on this page's structure in a theme of its own
  (`products/motherpages-lunch/LUNCH-MOTHER-PAGE.md`). Both read
  their design from this product's builder (`shared/tools/kti_mother.py`): keep the names it reads (`P`, `BIG`, `NG`,
  `FIXED`, `TV`, `FONTS`, the `recolour_*` functions) when a builder changes, or that build stops with the name missing.
- **Two pages** (user, 2026-12-02):
  - the **draft page**: a new page the agent creates (`Draft` status, slug `leadership-training-courses-in-<country>-draft`).
    **Every change of the job is saved here**, never on the live page. It is not public; check it through its preview link.
  - the **live page**: the existing published page. It is **backed up at Stage 1** and **not touched** until the user says
    **"push to live"** in chat. Then the draft's page content replaces the live page's content (Push, below) and the draft
    stays as the job's working copy (later tweaks: draft first, then push again, unless the user says "tweak live").
- **The words:** the checklist (`rules/leadership-checklist.md`, built from the user's Nigeria mock-ups) decides what each
  section holds · the **live page** gives the real course list (names, links, one-line descriptions) → `P/course-catalogue.md`
  · the **mock-ups** give the look and the wording the checklist leaves open · new copy only to fill a gap. The mock-ups'
  course names are design examples: every course named on the page is a **real course page of the domain**, linked.
- **Never invent proof** (`shared/rules/content-rules.md` → Honesty): the mock-ups' statistics ("500+ organisations",
  "50,000+ professionals", "98% satisfaction", "1,000+", "30+ industries"), named reviewers with photos and the case
  studies' results are AI-made. Only figures KTI publishes (the user or a KTI page, recorded in `DOMAIN.md`) are shown; the
  course count is the real count.
- **The live page is the source of truth for the content; the mock-ups are for the design** (user, 2026-12-15, Qatar:
  *"Does the live web display 44 courses for the Leadership Training Courses? If so, we will use that as our source of
  truth, not the mock-ups. The mock-ups are there for the design. So do not follow the mock-ups as the definitive source
  of the content."*). So: the course list and count are what the live page **shows** (Qatar: 74 links, though its text
  says 44); the sections are the checklist's, in its order; each takes its **look** from a mock-up section. A mock-up
  section with content neither the checklist nor the live page has (Qatar: five Lunch & Learn sections) is not built;
  it may lend its layout to a checklist section. This overrides, for this product, the 2026-12-04 *mock-ups' order and
  set* below and in `shared/rules/fidelity.md` → Section order.
- **Reference builds:** none yet (Nigeria is the first). Techniques from the Customized builders
  (`countries/India/customized-corporate/build-page.py`); never another domain's look.

## Reference page (user, 2026-12-02): its look and structure, the domain's colours
> *"Use this https://knowlesti.com/corporate-leadership-training-courses-in-afghanistan/ as your reference. This web page
> is the strongest "What it should look like" look and feel of all time."* Then: *"I don't want you to copy the color
> palette or whatever. Maybe just the structure? As for the enquiry form, we really have to stick to Afghanistan's
> format."*

Its HTML and CSS are saved in `reference/afghanistan-reference.html` (read 2026-12-02, sha 3d50f52e48340b7e; Elementor +
Astra, root `.klw` + the page's `.kaf-` blocks). Use it for **how each section is laid out** and the **enquiry form's format**, never for the page's order or its set of
sections (those are the mock-ups': user, 2026-12-04, below); never its palette or fonts: each domain keeps its own look
(`P/DESIGN.md`). Its sections: hero (breadcrumb: **not ours**, U36; 2 buttons, 4 facts) · popular courses (5 picture cards) · all N courses
(area list left, numbered course list right) · client feedback (3 quotes) · organisations (logo strip) · flexible
delivery (4 ways + map + cities) · range CTA (navy band, 2 buttons) · FAQ (two columns of five) · enquiry ("Let's plan
training for your leaders": form + contact panel). Read the saved file, never the live page again (it may change).
**Round 3 (user, 2026-12-02, Nigeria):** *"Can we try emulating Afghanistan's look and structure? But keep the color
palette in Nigeria. Also, remove the handwritten taglines in all sections."* So the page is built on the reference's own
design system (its markup classes and its stylesheet, read from the saved file and recoloured to the domain's palette:
`countries/Nigeria/motherpages-leadership/build-page.py` → `recolour_hex`), every checklist section kept, **no
handwritten taglines** (U21 does not apply to this product any more), no skyline backdrops. A new domain copies the
starter and changes only words, photos, links and the palette mapping.
**Earlier the same day:** *"Keep the 21 sections, but make the structure similar."* The page keeps every
section of the checklist; where the reference has the same section, that section takes the reference's layout, and the
page followed the reference's order where they overlap (CTA → FAQ → enquiry at the end) until 2026-12-04.
**2026-12-04 (user, All mother pages · Tweaks 2):** the sections follow the **mock-ups' order** (01–21: hero · what is · problems ·
featured · all courses · pathways · compare · journey · skills · applications · in [Country] · delivery · formats · standard
vs customised · facilitators · testimonials · practice · insights · related · FAQ · CTA), the enquiry after the CTA, and
only the mock-ups' sections (the reference's logo strip is gone). *"for new countries, always follow their respective
mock-up's section order"*: a domain with its own mock-ups takes their order (`shared/rules/fidelity.md` → Section order). Enquiry form: the reference's
format with **reCAPTCHA kept**; the contact panel shows the email and **no phone line** (user, 2026-12-02, Nigeria: *"It's
on the form already"*: the form's Contact Number field carries the country code).
Flexible delivery: the **country map** (the country's one map, `C/map/`).
**Each domain its own sections (user, 2026-12-04, Mauritius Tweaks 2):** *"You might be overfitting the design too much.
Nigeria, Seychelles, and Mauritius now seem to have very similar sections."* The starter gives the **finish** (fonts,
buttons, card radius and shadow, the table and FAQ mechanics); a domain with its own mock-ups draws each section's
**shapes** from them, not from the starter's components. Before saving a new domain's build, go through the sections and
redraw any that is still the starter's own component where the mock-up draws something else: Nigeria's navy-banner
featured cards, the journey as rows, the delivery steps panel are the usual ones (Mauritius: light featured cards, step
cards across, a timeline on its five-colour line, the mock-ups' rounded section panels). The checklist (what each section
holds) and the FAQ's two columns of five stay the same on every domain.

## What differs from the other products
| Topic | Leadership mother page |
|---|---|
| Page | a **new draft page**, then "push to live" onto the existing page (since 2026-12-02 every product's new country does the same: `shared/PIPELINE.md` → Draft page and push) |
| H1 | "Leadership Training Courses in [Country]" (the live page's title); hero eyebrow = the mock-up's label (U23 allows it: product label) |
| Sections | 20 + footer (`rules/leadership-checklist.md`). **No enquiry section** (user, 2026-12-14, Greece Tweaks 5: *"there is no enquiry section for Leadership pages. Remove it."*; Nigeria has had none since 2026-12-04) |
| Courses | every course on the page is a real course page from `P/course-catalogue.md`; the catalogue groups **all** of them into areas (Nigeria: 9 since 2026-12-02, user: *"increase the number of categories"*). On the reference layout the area list sets the course list's height: pick the number of areas so All + the areas is as tall as 8 rows of courses (Nigeria: 10 buttons = 8 rows at 1440), and the section keeps that height whatever is filtered (user, 2026-12-02). The catalogue pager counts pages by ceiling (`Math.ceil`, not `Math.round`, which drops a last page under half a page wide; 2026-12-16) |
| Levels | Foundation · Intermediate · Advanced tags are this page's guidance, set in the catalogue (an *Open question* at Stage 1) |
| Form | **none on the page** (user, 2026-12-14): every enquiry / "recommendation" button → the site's **Contact page** (`DOMAIN.md` → Contact); one HTML widget on Elementor sites (below: a page with no form); Stage 0 imports no leadership form. Was (to 2026-12-14): the Customized form in an enquiry section after the CTA, buttons → `#ml-enquire` |
| FAQ | exactly 10 (D7), in the starter's **two columns of five** whatever the mock-up's FAQ layout (user, Mauritius Tweaks 1, 2026-12-04: *"use the design from the previous mother pages in other domains. It should be 2 columns with 5 each FAQ rows"*); a mock-up's groups only set the order. **No group heads** (user, 2026-12-16, Columbia Tweaks 2: *"Remove the grouping and just show 2 columns with each column having 5 rows"*): the groups only set the order |
| Testimonials | 3 real reviews, word for word: logo + quote + name (no photo, course or date: content-rules) |
| Stats | only published figures; else the strip shows real facts (course count, formats, delivery across [Country]) |
| Footer | the **site's own footer** where it already is the global KTI footer (Nigeria, Elementor sites); Avada sites: the in-page global footer (`shared/rules/footer.md`) |
| Wrapper · ids | `.ml-page` · `ml-…` |

## Card rules from the user (Columbia Tweaks 2, 2026-12-16)
For every domain's build, from the user's 15-point review of Columbia: card descriptions **at most 2 lines** and fact
lines **one line** (shorten the words, clamp as a safety); the cards of one set **the same size, their parts lined up**
(CSS subgrid: title, line, footer on shared rows); a card's link to a course is a **slim footer** (label + the course name
on one line + an arrow), never a wide pill holding the title; **"Who it's for" lists only courses of the card's level**,
with no level chips; the **closing CTA is a full-width band, never a card**; a centred "Still have a question?" row is a
**card band**; a mock-up's photo-headed cards take **Style D icon headers** instead. Card bands carry **no photo**, their button on the right, and a section's text column is never taller than the cards beside it (user, 2026-12-16, Columbia Tweaks 3).
Austria kickoff (user, 2026-12-17): *"Any bottom headers that have a text and button in a section … should be a card
band"* (a bottom row with only a button or only a line stays a plain row) and *"Any card grids that have an image banner
should be replaced with an SVG icon banner"*.

## Saving on an Elementor site (Nigeria and the other new domains)
User, 2026-12-02: this product starts on Nigeria, an **Elementor + Astra** domain, so it is the first job that saves to an
Elementor site (the other products still stop at Stage 0 there, `shared/domains.md`). The house pattern on these sites is
the Nigeria Customized page (8417): **template `elementor_header_footer`, Elementor containers holding HTML widgets and a
shortcode widget for the Forminator form**, Astra meta `site-content-layout: page-builder`, `site-post-title: disabled`.
- **The draft:** one Elementor container (full width, no padding) holding the page. Elementor's HTML widget does not run
  shortcodes, so the page is **HTML widget (everything before the enquiry section) · shortcode widget (the enquiry section's
  HTML with `[forminator_form id]`, as 8417 does) · HTML widget (the rest)**; the `<style>` block sits in the first widget.
  Check at the first save that the form renders and no `<p>`/`<br>` was added. **A page with no form** (the user's
  call; Seychelles corporate hub, 2026-12-04): ONE HTML widget, the text without markers (`kti.elEncode` since kti
  2026-12-04a), checked with `check-page.py --no-form`. Saved by REST: `meta._elementor_data` (the widgets as JSON), `meta._elementor_edit_mode = builder`,
  `meta._elementor_template_type = wp-page`, `template = elementor_header_footer`, the same Astra meta as the live page,
  and `content` = the plain HTML (what Yoast reads). After a save, Elementor's CSS cache for the page is cleared
  (`meta._elementor_css` emptied) so it regenerates.
- **The helpers** (`kti-browser.js` 2026-12-02d, written and tested on the Nigeria draft 11702, 2026-12-02):
  - The builder writes the page as **one text, the three widgets joined by marker comments**
    (`<!--kti:el:shortcode-->`, `<!--kti:el:html-->`); each part has its own `.ml-page` wrapper (a widget cannot hold half
    an element), the first with `data-site-footer` (no in-page footer: `check-page.py` and `kti.lint` then need no ©
    line). The joined text is also saved as `content`, so `kti.page` / `kti.html` / `kti.grep` / `kti.edit` / `kti.undo`
    work on Elementor pages exactly as on Avada pages (the sha is the joined text's).
  - `kti.elCreate({title, slug, html, layoutFrom, formId})` makes the draft (Astra meta copied from `layoutFrom`, the
    live page) · `kti.elPut(id, 'kti:<key>', {expectSha, formId})` a whole new build · `kti.edit` the tweaks.
  - **The HTML widget needs `width:100%`** (2026-12-16, Columbia Tweaks 7): Elementor's flex container sizes the widget
    by its content, and `container-type:inline-size` on the page wrapper makes that measure come out wrong, so on phones
    the widget was twice the page's height (~38,000 px of blank space under the CTA). The rule
    `.elementor-widget-html:has(.ml-page){width:100%}` fixes it; `shared/tools/kti_starter.py` adds it for every
    product. Check a new Elementor page's height on a phone (`document.documentElement.scrollHeight` against the foot of
    the last section).
  - **Element caching:** Elementor keeps a rendered copy of the page (Elementor → Settings → Performance; Nigeria 24 h)
    that a REST save does not clear. Every Elementor save therefore ends with `kti.elFlush(id)`: the same widgets through
    Elementor's own save (`admin-ajax` `elementor_ajax` → `save_builder`, no editor opened), which clears the copy and
    the CSS, then `content`, the template and the Astra meta that Elementor's save resets are put back (it set the
    template to default and showed the theme's title as a second H1 until this was added). About 20 s on Nigeria: in the
    browser tool, start a save as a promise into `window._x` and read it in the next call (45 s tool limit).
    Since kti 2026-12-02f (idea 47): a blank template or house Astra key (a save that failed half-way) is put back from the
    house values (`elementor_header_footer`, `site-post-title: disabled`, page-builder, full width, no sidebar, featured
    image off), the put-back retries on a 5xx, and `kti.page` lists anything missing as `layoutMissing`.
  - **Yoast** (block editor, fields not in REST): `kti.seoMeta(id, {title, description, keyphrase, breadcrumbs})` posts
    the edit page's meta-box forms (the block editor's own meta-box save) with the Yoast fields, never the content, and
    puts back anything else that changed; it returns what the page now prints.
- **Never** open the live page in Elementor's editor during the job, and never save the live page except by the push.
- **SEO** on the draft: `kti.seoMeta` (above; Nigeria's Yoast fields are not exposed by REST). The push copies **no** Yoast field (kti 2026-12-03e: before that, its Elementor flush filled the live page's blank Yoast
  title and breadcrumb from the draft, Nigeria lunch hub 60): after the push, `kti.seoMeta(live, {…})` sets what the live page
  takes (the mother pages: the description and keyphrase; the live page keeps its own Yoast title unless the user says otherwise).

## Push to live (only when the user says "push to live")
1. `kti.page` on the draft (sha = the last audit row) and on the live page (its `_elementor_data` sha = the backup's, or a
   later push's: else someone changed the live page: stop and say so).
2. `kti.push(draftId, liveId, {expectSha, expectLive, formId})` (idea 48, 2026-12-02: the steps Nigeria's first push did
   by hand): the draft's `_elementor_data`, `content`, template and Astra meta onto the live ID, `kti.elFlush`, read back
   (live sha = the draft's). The live page's slug, status, parent, title and Yoast stay unless the user asked.
   `expectLive` = the live page's `rawSha` (the backup's content sha before the first push).
3. `kti.report` on the live URL (logged out, 5 widths); audit row `Push <n>: draft <sha> → live`; Status row
   `built <date> (live, pushed)` before Stage 4 (2026-12-02: `live …` reads as *done* in `job.py`, which then skips the
   sign-off and the photos), `done <date>` after it; `DOMAIN.md` → *Pushed to live*. The pre-job backup (`P/live-page.json`) stays as it is.
4. After the push the user may drop the draft (Nigeria, 2026-12-02: trashed, then deleted permanently on the user's word). Then later tweaks go on the live page
   (`kti.edit` on the live ID, the same Elementor helpers), and `DOMAIN.md` says so.
   **Before the trash, read both pages again: the draft's sha must equal the live page's** (2026-12-14, Greece lunch hub:
   a tweak session still open on the same page saved a follow-up on the draft 90 s after Push 1; the check caught it, and
   since that session was idle and had committed, Push 2 carried it to live before the draft was trashed). A mismatch
   with a session still working on the draft: stop and tell the user rather than push half a round.

## Defaults (no questions; the job command may change any of them)
| # | Decision | Default |
|---|---|---|
| 1 | Content | the checklist + mock-up copy, real courses from `P/course-catalogue.md` |
| 2 | Draft | a new draft page, slug `leadership-training-courses-in-<country>-draft`, title "Leadership Training Courses in <Country> (Draft)" |
| 3 | Live page | backed up at Stage 1, untouched until "push to live" |
| 4 | Form | **the Afghanistan reference form's fields** (user, 2026-12-02: "follow Afghanistan's enquiry form field format"; knowlesti.com form 434922): Name · Email (one row) · Contact Number (flag + country search) · Message ("Your training objectives, topics, team size or challenges") · Consent "I agree to be contacted about this enquiry." · "Submit enquiry". A **new leadership form** per domain (export the domain's Customized form, convert, import: `shared/rules/forms.md`; the Customized form stays as it is, its page uses it); our reCAPTCHA kept unless the user drops it. Before the closing CTA. (Until 2026-12-02: the Customized form reused, Nigeria 8531.) |
| 5 | Testimonials | 3 real reviews: the domain's reviews page, else the source the domain's Customized page uses, else knowlesti.sg |
| 6 | Stats | none shown unless published (the user or a KTI page); the course count is real |
| 7 | Case studies (§17) | kept as **example programmes** (sector, challenge, audience, approach): no results claimed, no company names |
| 8 | Brochure band (§19) | dropped (no brochure exists); returns when the user supplies a PDF |
| 9 | Spelling | the domain's (Nigeria: UK, as the mock-ups and the live page: organisation, programme, customised) |
| 10 | Photos | ~6 (hero, who-it's-for, workplace, standard-vs-customised, training-in-practice, CTA backdrop), hidden on phones ≤767px |
| 11 | Footer | the site's own footer (Elementor sites); Avada: the in-page global footer |
| 12 | Course levels | Foundation / Intermediate / Advanced as `P/course-catalogue.md` sets them |
| 13 | Icons and card art (user, 2026-12-04: shared by every product) | SVG Style D (`shared/rules/svg-style-guide.md`): the icon library in **`shared/icons/`** (icon files, gallery, index; drawn by `shared/tools/kti_cardart.py`) is the reference for every icon; each card's icon is drawn for its own topic in that style. Style D banners on a card set only when the user asks or this product's checklist uses them |

## Stage notes
### Stage 0
- Product part of `DOMAIN.md`: the live page (post ID, builder, template), the draft slug free, the course list
  (`P/course-catalogue.md`, every link checked for content with `kti.siteCheck`), the Customized form ID to reuse, the
  related-topic category pages or hub tabs (§19).
- No map (the page has none): `new-country.py check` treats the map as optional when only this product is on the country.

### Stage 1
- **Back up the live page** before anything else: Elementor sites → `P/live-page.json` (`content`, `meta` with
  `_elementor_data`, template, slug, status), through the bridge; Avada sites → `P/live-page.html` (`kti.backup`).
- `P/course-catalogue.md`: every course of the live page (name, URL, one line) in 6 areas with a level each.
- `section-map.md` as `PIPELINE.md` says; SEO keyphrase "leadership training courses in <Country>", SEO title and
  breadcrumb = the H1.

### Stage 2
- New site: copy `products/motherpages-leadership/tools/starter-build.py` (Nigeria's **signed-off** builder, refreshed
  2026-12-02: it built the live Nigeria page byte for byte, every tweak round included) to `P/build-page.py`; it reads
  site facts, the catalogue and the palette from the files, so a domain changes only words, photos, its map and its
  colours. **The look is the Nigeria page's** (in the domain's colours) unless the job command names another reference
  page: settle the look at Intake, never after the build (Nigeria needed two rebuilds for that: `countries/Nigeria/motherpages-leadership/retro.md`).
  After a later country's sign-off, refresh the starter from its builder if its tweaks should reach every country. Avada sites: one wrapper, no markers, the in-page global footer (`kti.put`).
- Create the draft (Saving on an Elementor site, above); record its ID, edit URL and preview link in `C/DOMAIN.md`.
- A draft is not public: `kti.report(<preview link>, widths, {loggedOut: false})`.
- Every report on this page checks the catalogue's areas too: `{filters: [{buttons: '.kaf-fb', items: '.kaf-list li'}]}`
  (every area keeps one item size and one start position: Nigeria, user, 2026-12-02).

### Stage 4
- File names `kti-<slot>-<section>-<code>.webp` (generic, 2026-12-16). Photo rules as Customized
  (`products/customized-corporate/rules/customized-checklist.md` → Photos: medium shots, no writing on boards).
