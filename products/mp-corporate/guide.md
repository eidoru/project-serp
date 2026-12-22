# Corporate mother page: job guide

Run every stage as `shared/pipeline.md` says; this file holds only what is special to the corporate mother page. What it shares with
the other hubs: `shared/rules/mother-pages/rules.md`.

## About the corporate mother page
- **Live page:** the domain's corporate training courses hub, *Corporate Training Courses in [Country]*, usual slug
  `corporate-training-courses-in-<country>`: **every** course of the domain, in categories. Menus, footer and other pages link to it,
  some to its category tabs. Draft: that slug + `-draft`, title "Corporate Training Courses in [Country] (Draft)".
- **No mock-ups:** the look is the domain's **leadership page** (below). If the user supplies some, they win for the look.
- **The words:** the checklist · the live hub's courses and categories (`P/course-catalogue.md`) · the leadership page's wording
  re-written for corporate training as a whole · new copy only for gaps. The hub's own intro text is never reused.
- **H1** "Corporate Training Courses in [Country]" (two lines, "in [Country]" in the accent) · keyphrase "corporate training courses in
  [Country]"; the meta description names the real course count.
- Wrapper `.mc-page`, ids `mc-…`.

## The look: the domain's leadership page
**The leadership page first** (its look signed off), then this one. `job.py` names the files in `C/` to read.
- **Its builder uses the shared look:** `shared/tools/kti_mother.py` reads it at build time. Never copy its CSS here; this builder's own
  layer (`OWN`) holds only what the leadership page has no part for.
- **It has another builder, or none in this project:** that live page is the design. At Intake save it as served to the leadership
  folder as `reference-<post id>.html`; the build reads its stylesheets, icons and scripts, and every section uses that page's own markup
  and classes. Never recolour the starter for such a domain.
- **At Stage 2 compare** the leadership page's live sha with the one in the reference file's header, or the builder's output with the
  page. They differ → the served page wins, markup too; carry its later fixes into `OWN` and say so.
- **A new `mc-` class never repeats an existing `ml-` name:** the leadership CSS arrives renamed `ml-` → `mc-`.
- **No leadership page on the domain:** the shared look (`shared/mother/look.py`); the Intake report says so.
- A later leadership tweak reaches the site's corporate page only as a tweak round of its own.

## The catalogue
1. `#mc-catalogue`: All + every category on the left, every course **once**, A–Z, numbered per view, paged sideways; the list's height
   (`ROWS`) is about 0.75 × the buttons; search over every course; dots up to 9 pages, "Page n of N" beyond. Phones: the categories
   become one scrolling row of chips, 8 rows a page. Every domain gets this layout, even one whose leadership page has another.
2. **Old links keep working:** `#elementor-tab-title-<tab>` (and `-content-`) or `#tab-<hash>` / `#fusion-tab-<hash>` opens that
   category; the tab id is in the catalogue.
3. A course in two categories is listed once and shows in both filters; button counts are per category, the total is unique courses.

## Defaults (the job command may change any)
| # | Decision | Default |
|---|---|---|
| 1 | Courses | every course and category of the hub, in its order of categories; names tidied, clear typos fixed, each change listed in the catalogue |
| 2 | Category names | the hub's tab titles without "Training Courses in [Country]"; one new line each (an *Open question*) |
| 3 | Form | none: no enquiry section, every enquiry button opens the domain's Contact page. Only when the user asks for a form of its own: import it (N6), put its ID in *Enquiry form ID*, and the enquiry section comes after the closing CTA |
| 4 | Testimonials | the 3 reviews the leadership page shows |
| 5 | Stats | none unless published; course and category counts are real |
| 6 | Photos | 2 (hero, CTA band), other pictures than the leadership page's |
| 7 | Spelling | the domain's |

## Page rules
- **U23:** hero label "Corporate training for [demonym] organisations".
- No levels: sections that show them on the leadership page show categories.

## Stage 0
- `python3 -I products/mp-corporate/catalogue.py <Country> <hub.html> --write` from the hub as served. It reads Elementor toggles, Avada
  tabs and plain headings. **Check its counts tab by tab against the hub** (footer links swept in, courses with odd addresses
  missed). Fix names in the catalogue, never in the builder.
- Record the hub's tabs. No form import by default (Defaults 3).

## Stage 1
- Check the catalogue against the backup and every link for content; dead links are listed, not shown.
- `section-map.md` has no mock-up column: per section, the leadership section it copies and the words' source.
- Open questions: the category lines, the popular six, the stand-ins.

## Stage 2
- Set `PHOTOS`, `LOGO` and `CAT_ICON` in the copied starter. `DESIGN.md` → *Build values*: `VARS` = the leadership page's (optional `amber2`, the
  course rows' arrows); optional `ICONS`, `ZONE`.
- Every report checks the catalogue: `{filters: [{buttons: '.kaf-fb', items: '.kaf-list li'}]}`. By hand once: an old tab link, a search
  that finds a course in a closed category.
- The step lines (`.mc-d2`, `.mc-d3`) are the ones most often cut off (U40): check them at 1440 and 1024.
