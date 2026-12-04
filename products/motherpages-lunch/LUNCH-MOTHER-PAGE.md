# Lunch mother page job (any country, any agent)

**Start:** `Lunch mother page job: <Country> [stage 0–4 | tweaks | push | status | audit] [answers]` (Claude Code:
`/motherpages-lunch <Country> …`). Kickoff prompts with every answer up front: `products/motherpages-lunch/PROMPT.md`.
Run every stage as `shared/PIPELINE.md` says; `python3 -I shared/tools/job.py lunch-mother <Country>` finds the stage and
lists what to read. This file holds only what is special to the lunch mother page. `C` = `countries/<Country>/`,
`P` = `C/motherpages-lunch/`. First written 2026-12-03 from the user's request (Nigeria):

> *"It is called motherpages-lunch (short for lunch talks). Like motherpages-corporate, you base your page structure on
> the leadership page. But there is a huge caveat. Unlike motherpages-corporate where the look and feel is copied 1:1,
> for lunch talks, the overall "theme" of the web page is wholly different from both pages. That means, it has a
> different color palette, different card layouts, but the overall structure of the page is similar. But of course, the
> contents of the web page is based on https://nigeria.knowlesti.com/lunch-talks-in-nigeria/ … Find a way to better
> display the contents on the web page using the existing page structure of the other motherpages in Nigeria. Its form
> also uses the motherpages form … Since this is an Elementor task, you will edit using Elementor."*

## About the lunch mother page
- **What it is:** the domain's **lunch talks hub**, *Lunch Talks in <Country>* (usual slug `lunch-talks-in-<country>`):
  the mother page of **every** lunch talk page of the domain (Nigeria: post 60, 231 talks in one A–Z list). The site's
  menu ("Lunch Talks") and the corporate mother page's "More ways to train" link to it. One per domain.
  **Not the `lunch-talks` product:** `/lunch-talk` builds one talk page (the staging post); this product is the hub
  that lists them all.
- **Two pages**, as the leadership mother page (`products/motherpages-leadership/LEADERSHIP-PAGE.md` → About): a **draft
  page** the agent creates (`lunch-talks-in-<country>-draft`, title "Lunch & Learn Talks in <Country> (Draft)"), where every
  change is saved; the **live hub**, backed up at Stage 1 and untouched until the user says **"push to live"**.
- **No mock-ups** (user, 2026-12-03). **Structure:** the domain's leadership mother page (its sections, order, section
  heads, hero layout, FAQ, map block, enquiry block). **Theme:** wholly its own: another palette and other card layouts
  (About the look, below). Mock-ups come only if the user supplies them (then they win for the look). `P/templates/`
  stays empty otherwise.
- **The words:** the checklist (`rules/lunch-mother-checklist.md`) decides what each section holds · the **live hub**
  gives the real talks → `P/talk-catalogue.md` (made by `tools/hub-talks.py`, then checked) and its own facts (what a
  lunch & learn is, its benefits, "60 minutes long … 2 hours, 3 hours and even 4 hours", the cities), **re-written**,
  never pasted: the hub's long paragraphs and its closing keyword list are SEO filler · the leadership page's wording where
  a section is the same, re-written for lunch talks · new copy only to fill a gap.
- **Never invent proof** (`shared/rules/content-rules.md` → Honesty): no attendance, rating or result figures; the talk
  and area counts are the real counts; the reviews are the real ones the leadership page uses. The Afghanistan page's
  "30 to 120 minutes" and "1 to 25 participants" are that page's: a domain shows what its own hub publishes (Nigeria: 60
  minutes, longer on request).
- **Prices:** the hub shows one per talk (Nigeria: USD 679.97 or 1019.96 against a struck list price). The page shows
  **none** by default, as every mother page and the Afghanistan lunch page; `talk-catalogue.md` keeps them, so the user
  can ask for them (an open question at Stage 1).

## About the reference page (user, 2026-12-03): the same structure in another theme
> *"There's an existing motherpages-lunch page that we can use as a reference. Look over at
> https://knowlesti.com/corporate-lunch-and-learn-lunch-time-talks-in-afghanistan/. Compare it to the
> motherpages-leadership of Afghanistan https://knowlesti.com/corporate-leadership-training-courses-in-afghanistan/. See
> how they kind of look similar but the theme is different for motherpages-lunch. Do the same for this current task for
> Nigeria."*

Saved in `reference/afghanistan-lunch-reference.html` (read 2026-12-03, post 18298; its two style blocks and the page
markup; Elementor: 4 HTML widgets + 1 shortcode widget, as our mother pages). Read the saved file (grep the block you
need, it is 186 KB), never the live page again. What the comparison shows (2026-12-03):
- **The same design system:** both pages are the `.klw` / `.kaf` stylesheet (Plus Jakarta Sans + Inter, the same section
  heads, hero, buttons, map block, FAQ, enquiry). The lunch page **recolours all of it** (leadership: deep green
  `#173d34`, rust `#be562d`, gold, cream `#fcfaf5` → lunch: navy `#252a48` / ink `#111327`, violet `#7a3fe4`, amber pill
  `#f5a524`, lavender `#f6f3fe`) and adds **its own parts** (`.kal`).
- **Its own card layouts:** picture cards with an illustrated strip **on top** (scene + white icon + area pill) and the
  text below, in rows of three (the leadership page's popular cards have the strip on the left) · a topic directory of
  **area chips + search + a sideways track of picture cards** with arrows (the leadership page: an area list on the left
  and a numbered list) · "Tailored to your team": 3 icon cards and a pill line · delivery: 2×2 icon cards beside the map ·
  the CTA band with a row of small feature chips.
- **Its sections:** hero (yellow pill eyebrow, H1 with the country in amber, 2 buttons, 4 fact chips, photo) · featured
  topics (6) · topic directory (20 talks, 6 areas) · tailored · delivery across the country · CTA band · FAQ (10) ·
  enquiry. It has no feedback or logo strip.
- **Use it for:** the method (one structure, another theme) and the lunch parts' layouts. **Never** its violet palette
  (unless the user picks it at Stage 1) and never its words or figures.

## About the look: the leadership structure, a theme of its own
- **Structure, read not copied:** `shared/tools/kti_mother.py` reads the domain's leadership builder at build time (else
  the leadership starter): the reference stylesheet, the leadership layer with `ml-` renamed `mlt-`, the icons and the
  markup helpers, exactly as the corporate mother page. The lunch builder passes **`recolour=<theme>`**
  (`km.Mother(country, "mlt", recolour=theme)`): one function that maps every colour of that stylesheet to the lunch
  palette, so **no leadership colour reaches the page** (`M.retheme(text)` does the same to the builder's own CSS and
  card art). A structural leadership tweak reaches this page at its next build; a leadership colour change does not.
- **Theme:** `P/DESIGN.md` → *Theme* holds the palette (deep, primary, highlight, backgrounds, 3–4 area accents) and the
  `THEME` table the builder's function reads. Rules: visibly different from the domain's leadership **and** corporate
  pages (another deep colour and another primary); every text colour ≥ 4.5:1 on its background
  (`shared/rules/design-rules.md`); the fonts stay the leadership page's unless the user asks (Afghanistan kept them).
  Proposed at Stage 1 (two or three palettes with swatches), picked by the user with the section map.
- **Card layouts:** the builder's own layer (`OWN`), modelled on the reference's `.kal` parts (above) and re-drawn in
  the theme: top-strip picture cards, talk tiles, area chips, tailored cards, the CTA chip row. Never copy leadership
  CSS into the lunch builder; never copy the reference's CSS whole (take the layout, write the rules).
- **Swapping markup inside a card: check the old rules that target every `svg` in it** (2026-12-04, Seychelles Tweaks 1).
  The starter's `.mlt-page .mlt-fc__top svg{position:relative;width:72px;height:72px}` (written for the card art) also
  caught the new hills graphic, which then sat in the grid as a 72px block and pushed the icon off centre. Give new
  graphics a class and a rule at least as specific (`.mlt-fc__top svg.mlt-hills`), or narrow the old rule.
- **Order on a new domain:** the leadership page first (its structure settled), then this page. A domain with no
  leadership page uses the leadership starter's structure, and the Intake report says so.

## About the talks: how ~230 talks are shown (user, 2026-12-03: "find a way to better display the contents")
1. **Areas:** the hub has none, so the page groups the talks into ~10 **areas of its own** (Nigeria's suggestion:
   Communication & Presentation · Leadership & People Management · Productivity & Time · Well-being & Resilience ·
   Thinking & Problem-Solving · Mindset & Personal Growth · Teamwork & Workplace Relationships · Customers, Sales &
   Marketing · Diversity, Respect & Safety · Career & Workplace Skills). `tools/hub-talks.py` suggests one per talk from
   words in its name; the agent checks every row at Stage 1 and the user approves the areas with the section map.
2. **Featured** (`#mlt-featured`): 6 real talks from 6 areas, top-strip picture cards (illustration + area pill, name,
   one line, "View talk").
3. **Topic directory** (`#mlt-topics`): search over every talk · area chips (All + every area, with counts; one
   scrolling row on phones) · a grid of **talk tiles** (area colour mark and label, the name in at most 2 lines, "View
   talk", the whole tile one link opening in a new tab), A–Z, 3 columns × 4 rows a page at 1440 (2 columns on tablets,
   one column of 8 on phones), a pager (arrows + dots on **every** view, All included: at most 9 dots at a time, sliding with the page, smaller end dots when more lie beyond, 6px apart; never "Page n of N": user, 2026-12-04), "Showing n of N", an
   empty-search message with a reset. Typing a search goes back to All. Every view keeps one tile size and one start
   position (the leadership filter rule).
4. **Ways in:** the hero button and the problem cards (§ *What does your team need?*) lead into the directory or to one
   talk; every talk named on the page is a real talk page of the domain, linked.

## What differs from the leadership mother page
| Topic | Lunch mother page |
|---|---|
| Page | the domain's lunch talks hub; draft first, "push to live" onto it |
| H1 | **"Lunch & Learn Talks in [Country]"** (user, 2026-12-04: "Lunch & Learn Talks", every domain, as Nigeria since 2026-12-03; the pill then reads "Corporate lunchtime talks") (the hub's title; two lines, "in [Country]" in the highlight colour); eyebrow pill "Corporate lunchtime talks" (U23: product label, not repeating the H1) |
| Look | the leadership page's **structure**, **its own theme** (palette + card layouts: About the look) |
| Sections | 16 + enquiry + footer (`rules/lunch-mother-checklist.md`); the leadership-only sections (compare, journey, skills, insights, applications, facilitators, practice, custom) are left out; *tailored*, *benefits* and *how a talk runs* are this page's |
| Talks | every talk of the hub, in this page's areas, from `P/talk-catalogue.md` (the build's only source); no levels, no prices |
| Form | a **new lunch form** per domain: the domain's leadership enquiry form exported, renamed "Lunch Talk Enquiry (<Country>)", subject "Lunch Talk Enquiry (<Country>)", imported (`shared/rules/forms.md`); same fields, reCAPTCHA kept (the corporate form was made the same way) |
| Related | "More ways to train": the domain's leadership mother page, corporate courses hub and Customized page (real pages) |
| Wrapper · ids | `.mlt-page` · `mlt-…` (the leadership classes `klw-` / `kaf-` are shared, recoloured) |
| Photos | 2 (hero, CTA band) |

Everything else is the leadership mother page's: saving on an Elementor site (the three widget parts, `kti.elCreate`,
`kti.elPut`, `kti.elFlush`, `kti.seoMeta`), the push (`kti.push`), the enquiry block, the FAQ, the map block:
`products/motherpages-leadership/LEADERSHIP-PAGE.md` → *Saving on an Elementor site* and *Push to live*.

## Defaults (no questions; the job command may change any of them)
| # | Decision | Default |
|---|---|---|
| 1 | Structure | the domain's leadership mother page (no mock-ups) |
| 2 | Theme | palette A of `P/DESIGN.md` → *Theme* (proposed at Stage 1; Nigeria: midnight navy, tangerine and sunflower on warm cream) and the lunch card layouts |
| 3 | Draft | a new draft page, slug `lunch-talks-in-<country>-draft`, title "Lunch & Learn Talks in <Country> (Draft)" |
| 4 | Live page | backed up at Stage 1, untouched until "push to live"; the push keeps its title, slug and Yoast title |
| 5 | Talks | every talk of the live hub, A–Z; names without "Lunch Talk / Corporate Talk / Lunch & Learn Talk in <Country>", tidied (`hub-talks.py`), the hub's name kept in the catalogue where it differs |
| 6 | Areas | the ~10 areas `hub-talks.py` suggests, every row checked at Stage 1; one new line each (an open question) |
| 7 | Featured six | 6 real talks from 6 areas, picked at Stage 1 (an open question) |
| 8 | Form | the new lunch form (above), before the closing CTA |
| 9 | Prices | none on the page (kept in the catalogue) |
| 10 | Durations | the hub's own: 60-minute talks, longer on request (2, 3 or 4 hours) |
| 11 | Testimonials | the 3 real reviews the domain's leadership page shows |
| 12 | Stats | none unless published; the talk and area counts are real |
| 13 | The hub's "Top 33" download | dropped (no file known; it used WPForms): returns as a band when the user supplies the PDF |
| 14 | Photos | stand-ins from `DOMAIN.md` → Stand-in images, different from the leadership and corporate pages'; Stage 4 on the user's word |
| 15 | Spelling | the domain's (Nigeria: UK) |
| 16 | Footer | the site's own footer (Elementor sites); Avada: the in-page global footer |
| 17 | Icons and card art (user, 2026-12-04: shared by every product) | SVG Style D (`shared/rules/svg-style-guide.md`): the icon library in **`shared/icons/`** (icon files, gallery, index; drawn by `shared/tools/kti_cardart.py`) is the reference for every icon; each card's icon is drawn for its own topic in that style. Style D banners on a card set only when the user asks or this product's checklist uses them |

## Stage notes
### Stage 0
- Product part of `DOMAIN.md`: the live hub (post ID, builder, what it holds), the draft slug free, the lunch form (N6).
- `python3 -I products/motherpages-lunch/tools/hub-talks.py <Country> <hub.html> --write`: the catalogue from the hub
  as served (`curl` of the public page is enough). Look over the names and the "Other" rows it prints; fix names in the
  catalogue, never in the builder.

### Stage 1
- **Back up the live page** first (Elementor: `P/live-page.json`, as the leadership page did; Avada: `P/live-page.html`).
- Check `P/talk-catalogue.md` against the backup (the same talks) and every link for content (`kti.siteCheck`, the
  leadership page's way); dead links are listed, not shown. Check every area row (no "Other" left), write the area
  lines, pick the featured six; set the count line at the top.
- **The theme:** write `P/DESIGN.md` → *Theme* with two or three palettes (A = the default), each with its hex values,
  contrast checked, and a swatch line the user can see in the report; the `THEME` table for palette A.
- `section-map.md`: no mock-up column; per section the leadership section whose place it takes, the reference part its
  layout follows (if any) and the words' source. SEO keyphrase "lunch talks in <Country>", SEO title and breadcrumb = the
  H1.
- Open questions to list (with their defaults): the theme (A), the H1 wording, the areas and their lines, the featured
  six, prices (none), the stand-in photos, the form's subject, the download band (dropped).

### Stage 2
- **The starter:** `products/motherpages-lunch/tools/starter-build.py` (made 2026-12-04 from Nigeria's builder, user:
  "Make the lunch mother page starter"). Copy it to `P/build-page.py` and change only the domain's own, as its docstring
  lists: `DEMONYM`, `H1_LEAD` ("Lunch &amp; Learn Talks", the checklist's, user 2026-12-04), the stand-in
  photos, the reviews' logos, `AREA_META` if the catalogue has other areas, and any talk named in the sections that the
  domain's hub lacks. The theme comes from `P/DESIGN.md`; the structure from the domain's leadership builder (else the
  leadership starter). Test it: `python3 -I products/motherpages-lunch/tools/starter-build.py <Country> <out.html>`.
  (Nigeria, the first domain, was written on the corporate starter's skeleton.)
- Test build and `python3 -I shared/tools/check-page.py <out.html>` before the first save. Create the draft with
  `kti.elCreate` (Elementor) / `kti.create` (Avada), then `kti.seoMeta`.
- Every report checks the directory: `kti.report(<preview>, widths, {loggedOut: false, filters: [{buttons: <the area
  chips>, items: <the tiles>}]})` (the selectors the builder uses, recorded in `DESIGN.md`). Check by hand once: an area
  chip, a search that finds a talk in another area, the pager's last page, a featured card's link.
- Compare the draft with the domain's leadership page at 1440 in one screenshot each: the same structure, no shared
  colour (deep, primary or accent) between them.

### Stage 4
- File names `lunch-talks-<country>-<section>.webp`. Photo rules as Customized
  (`products/customized-corporate/rules/customized-checklist.md` → Photos: medium shots, no writing on boards); the hero
  is a team at a lunchtime talk in an office (food on the table, no brand names).
