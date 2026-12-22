# Course page: job guide

Run every stage as `shared/pipeline.md` says; this file holds only what is special to course pages.

## About course pages
- **Live page:** the domain's *21st Century Skills in the Workplace Training Course in [Country]* page (the *course staging page*;
  ID and slug in `DOMAIN.md`). One template page per country; another course gets its own job on its own live page.
- **The words:** the checklist decides what each section holds · the **old page** gives the course's facts (modules, outcomes,
  audience, duration, FAQ) · the **mock-ups** give the look and the wording the checklist leaves open (a mock-up of another course:
  design only). Old page and mock-up disagree on a fact: the checklist's count, the old page's facts, and an *Open question*.
- **H1** "[Course] Training Course in [Country]" · keyphrase: the course facts' `seo.keyphrase`.
- Wrapper `.ctc-page`, ids `ctc-…`.

## Where the words live
| Tag in the checklist | Lives in | Example |
|---|---|---|
| **fixed** | `products/serp-corporate/fixed-content.json`, for every domain | the 6 reasons, the 4 formats, the break times, 7 FAQ answers |
| **country** | `DOMAIN.md`, `P/DESIGN.md`, `C/map/`, the image library | prices, national goal, sectors, contact details, cities, reviews |
| **course** | the *Course facts* JSON block at the end of `P/section-map.md` | subtitle, outcomes, framework, 10 modules, scenarios, 3 FAQ answers, `seo` |

Never write fixed or country words into the course facts. A later change to one goes into its own file too; other live course
pages change only when the user asks.

## Defaults (the job command may change any)
| # | Decision | Default |
|---|---|---|
| 1 | Look | this domain's own course mock-ups → `P/DESIGN.md` |
| 2 | Section order | the checklist's, 1–28 |
| 3 | Spelling | the domain's |
| 4 | Photos | the full library (11 + 2 optional); landmark slots may share 2–3 images; hidden on phones |
| 5 | Agenda breaks | 10:30–10:45 · 12:15–13:15 · 14:45–15:00 |
| 6 | Prices | the currency and 4 figures the site's own course pages show. None shows them → ask: the one question of this product |

## Page rules
- **U23:** the hero label is exactly "Corporate Training Course".
- **The hero facts strip keeps the family pattern:** a full-width bar under the hero, 4 facts in one row, each a solid icon tile with
  title and line beside it, thin dividers, 2×2 below. Only the colours change per site.
- **Agenda session names never wrap** on wide columns: `white-space:nowrap` from a 640px column, the two day cards side by side only
  where the longest name fits; a long session shows its module name with a small "Module 10" tag, a scenario a "Scenario practice"
  tag.
- **Top 6 cards look like course cards:** a colour or photo header, a "Course category" tag, icon, area name, tagline and a "View
  courses →" footer, no chips; the whole card one link.
- §28 shows the domain's Contact Us details beside the form.
- **Markup contract** (`kti.check` counts these): sections `id="ctc-<name>"` as `kti.courseSections`; modules
  `.ctc-module[data-module="<title>"]`; agenda `[data-session="<name>"]`, `[data-break]`; `.ctc-price`; `.ctc-review`; map pins
  `.km-pin`; `details.ctc-faq`; `data-standin`, `data-placeholder`, `data-img="IMG-xx"`.

## Stage 0
Record in the product part: the currency and 4 prices (Lunch Talk 1h · Half Day · Full Day · 2 Days) and the top 6 course
category pages (real pages with content, or hub `#tab-` hashes).

## Stage 1
- Read the old page's course facts from the backup.
- `section-map.md`: every mock-up section mapped onto the 28. A checklist section the mock-ups lack borrows a similar one's layout
  (**Add**); a mock-up section the checklist lacks is dropped or merged. Then the **Course facts** block: the 10 modules are also the
  agenda's session names, in order.
- First course page of all: settle every *TBD* line in `fixed-content.json`.

## Stage 2
- The builder reads the course facts, `fixed-content.json`, `DOMAIN.md` and the map. Another course on the same site: change only the
  words.
- Before the first save, and after a redesign: `shared/tools/prune-css.py` drops unused CSS, `shared/tools/list-margins.py` makes list
  margins beat the theme's reset.

## Stage 4
- **One image library per domain,** written once and reused by every course page: IDs in `DOMAIN.md` → *Image library*. The photos
  show training and work in general, never one course's subject.
- Before the final check: no `data-placeholder`, every price from `DOMAIN.md`.
