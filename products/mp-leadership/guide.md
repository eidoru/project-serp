# Leadership mother page: job guide

Run every stage as `shared/pipeline.md` says; this file holds only what is special to the leadership mother page. What it shares
with the other hubs: `shared/rules/mother-pages/rules.md`.

## About the leadership mother page
- **Live page:** *Leadership Training Courses in [Country]*, usual slug `leadership-training-courses-in-<country>`: it lists and
  links every leadership course page of the domain and sells leadership training as a whole. Draft: that slug + `-draft`, title
  "Leadership Training Courses in [Country] (Draft)".
- **The live page gives the content, the mock-ups only the design.** The course list and count are what the live page **shows**
  (its text may give another number). The sections are the checklist's, in its order; each takes its **look** from a mock-up section.
  A mock-up section with content that neither the checklist nor the live page has is not built; it may lend its layout.
- The mock-ups' statistics, reviewers and case-study results are made up: never use them.
- **H1** "Leadership Training Courses in [Country]" · keyphrase "leadership training courses in [Country]".
- Wrapper `.ml-page`, ids `ml-…`.
- **No enquiry section and no form.** Every enquiry or "recommendation" button opens the site's **Contact page**. On Elementor: one HTML
  widget, no markers, `check-page.py --no-form`.

## The look
- The starter gives the finish and each section's structure in the domain's colours; `shared/mother/base.html` is the base design it
  reads. **With mock-ups, draw each section's shapes from them:** the navy-banner featured cards, the journey as rows and the delivery
  steps panel are the starter components most often left in by mistake.
- Settle the look at Intake, never after the build.
- Builders that use the shared look say `LOOK = "shared"` and set only their own icons (`P`) and CSS (`LAYER`). A builder drawn wholly
  from mock-ups leaves `LOOK` out and holds every name itself (`P`, `BIG`, `NG`, `FIXED`, `TV`, `FONTS`, the `recolour_*` functions).
- No skyline backdrops unless the mock-ups' design is built around one.

## Defaults (the job command may change any)
| # | Decision | Default |
|---|---|---|
| 1 | Content | the checklist, real courses from `P/course-catalogue.md`, copy from the live page and new copy for gaps |
| 2 | Areas | enough that "All" + the areas is as tall as 8 rows of courses (10 buttons at 1440) |
| 3 | Course levels | Foundation / Intermediate / Advanced, set in the catalogue (an *Open question* at Stage 1) |
| 4 | Testimonials | 3 real reviews |
| 5 | Stats | none unless published; the course count is real |
| 6 | Case studies (§17) | example programmes: sector, challenge, audience, approach; no results, no company names |
| 7 | Brochure band (§19) | left out until the user supplies a PDF |
| 8 | Spelling | the domain's |
| 9 | Photos | ~6, hidden on phones |
| 10 | Card icons | drawn per topic in SVG Style D |

## Page rules
- **U23:** the mock-up's hero label is allowed.
- "Who it's for" lists only courses of the card's own level, without level chips.
- A set of cards shows one number of lines across the row: titles 2, card lines 2, fact or step text 3–4, table cells 3; the clamps hold
  from 1180px up. A text column beside cards ends level with them.
- A centred button with a line under it, a closing line between laurels, and the "Still have a question?" row are card bands, even next
  to another section's band (over U39). A band's title starts near its left edge (40px).
- Related topics get a Style D icon banner.

## Stage 0
- Record the live page, the course list (`P/course-catalogue.md`, every link checked for content) and the related-topic category pages
  or hub tabs (§19).
- No map: this page shows none.

## Stage 1
`P/course-catalogue.md`: every course the live page shows (name, URL, one line), in areas, with a level each.

## Stage 2
- `DESIGN.md` → *Build values* → `VARS` needs every role of `kti_mother.BASE` (deep, green = the main colour, green2, navy, ink, mut, bg,
  tint, blue, line, amber, indigo, coral, teal: roles, not colours).
- Set the photos, review logos and hub tabs at the top of the copied starter; the build prints what is still to set.
- Every report checks the catalogue: `{filters: [{buttons: '.kaf-fb', items: '.kaf-list li'}]}`.
