# Course page job (any country, any agent)

**Start:** `Course page job: <Country> [stage 0–4 | tweaks | status | audit] [answers]` (Claude Code:
`/course-page <Country> …`). Kickoff prompts with every answer up front: `products/corporate-training/PROMPT.md`.
Run every stage as `shared/PIPELINE.md` says; `python3 -I shared/tools/job.py courses <Country>` finds the stage and
lists what to read. This file holds only what is special to course pages. `C` = `countries/<Country>/`,
`P` = `C/corporate-training/`. Rewritten 2026-11-26 (it absorbed `WORKFLOW.md`, `rules/deviations.md` and
`rules/content-notes.md`); first written 2026-11-20.

## About course pages
- **The page:** each domain's live *21st Century Skills in the Workplace Training Course in <Country>* page (the
  *course staging page*, the **live page**). A **new country** rebuilds it on a **draft page** (slug `<its slug>-draft`,
  `kti.create({…, like: <ID>})`) and pushes it onto the live page on the user's word (user, 2026-12-02:
  `shared/PIPELINE.md` → Draft page and push); pages built before 2026-12-02 are edited in place. Usual slug
  `21st-century-skills-in-the-workplace-training-course-in-<country>` (India differs: `C/DOMAIN.md`); never change it.
  Post ID in `C/DOMAIN.md`. One template page per country; another
  course gets its own job on its own live page.
- **The words:** the user's checklist (`rules/course-checklist.md`, *Course Page Template*, 28 sections, based on the UAE
  page ae.knowlesti.com 89481) decides what each section holds · the **old page** gives the course's facts (modules,
  outcomes, audience, duration, course FAQ) · the **mock-ups** give the look and the wording the checklist leaves open (a
  mock-up of another course: design only) · new copy only to fill a gap, about this course in this country. Where the
  old page and a mock-up disagree on a fact (8 modules vs 10), the checklist's count wins and the facts come from the old
  page: say so under *Open questions*.
- Customized's *Styling rules from the Pakistan review* and *Photos* (`products/customized-corporate/rules/
  customized-checklist.md`) apply here too.
- **Reference builds:** `countries/India/corporate-training/build-page.py`, New Zealand's and Pakistan's. Reuse the
  technique, never another domain's look.
- The site header and footer are shared by every page: report problems, change them only with the user's OK.

## Where the words live (three tiers)
| Kind (checklist tag) | Lives in | Written | Example |
|---|---|---|---|
| **fixed** | `products/corporate-training/fixed-content.json` (all domains) | once | the 6 reasons, the 4 formats, the break times, 7 of the 10 FAQ answers |
| **country** | `C/DOMAIN.md` (country part + the courses part), `P/DESIGN.md`, `C/map/`, the image library | once per domain | prices + currency, national vision, key sectors, contact details, cities, reviews, photos |
| **course** | the *Course facts* JSON block at the end of `P/section-map.md` | Stage 1 | subtitle, outcomes, framework, 10 modules = agenda sessions, scenarios, 3 FAQ answers, `seo` |

Never write fixed or country words into the course facts, or they drift from the other sites. A later change to a fixed
or country text: write it into `fixed-content.json` / `DOMAIN.md` too, so later pages get it; other live course pages
change only when the user asks.

## What differs from the other products
4 hero facts (2 days in-person or virtual · 1–25 participants · practical results · delivered across [Country]) · two
days, 10 modules, a 09:00–17:00 timetable with fixed break times · **4 prices** in the country's currency from
`DOMAIN.md`, never invented, never from a mock-up · §15 banner (optionally §17) → the Customized page · top 6 course
categories (real category pages, checked for content) + "Browse all courses" · 10 FAQs (3 per course + 7 fixed) · 3 real
reviews with company logo and name, no course title or date (user, 2026-11-25), different from the domain's other course
pages where possible · §28 shows the domain's Contact Us details beside the form · **one image library per domain**.

## Defaults (no questions; the job command may change any of them)
| # | Decision | Default |
|---|---|---|
| 1 | Look | this domain's own course mock-ups → a new `P/DESIGN.md` |
| 2 | Form | the course form (Taiwan 82783: no Company field, `shared/rules/forms.md`), localised, own subject; our form wins over the mock-up (user, 2026-11-26) |
| 3 | Section order | checklist order 1–28 |
| 4 | Spelling | the domain's (UK so far: customised, programme, organisation) |
| 5 | Footer | the global KTI footer in-page, theme footer hidden |
| 6 | Photos | the full library (11 + 2 optional), landmark slots may share 2–3 images, hidden on phones ≤767px |
| 7 | Agenda breaks | 10:30–10:45 · 12:15–13:15 · 14:45–15:00 (UAE) |
| 8 | Prices | the currency and 4 figures the site's own course pages publish (read at Stage 0). Only when no page shows them: ask (the one question of this product) |
| 9 | Icons and card art (user, 2026-12-04: shared by every product) | SVG Style D (`shared/rules/svg-style-guide.md`): the icon library in **`shared/icons/`** (icon files, gallery, index; drawn by `shared/tools/kti_cardart.py`) is the reference for every icon; each card's icon is drawn for its own topic in that style. Style D banners on a card set only when the user asks or this product's checklist uses them |

## Stage notes
### Stage 0
- Per-country content in the courses part of `C/DOMAIN.md`: currency and the 4 prices (Lunch Talk 1h · Half Day ·
  Full Day · 2 Days), the top 6 course category pages (§24, real pages with content, or hub `#tab-` hashes). The national
  vision, sectors and contact details go in the country part.
- Page target: the course staging page; record its post ID, edit URL, status and template, and check that the draft
  slug `<its slug>-draft` is free. Not found → ask.
- Form: the course form (Taiwan 82783: no Company field, `shared/rules/forms.md`), localised (user's reference image, 2026-12-01).

### Stage 1
- Back up the old page and read its course facts (`PIPELINE.md` → Saving → Backup once).
- `section-map.md`: every mock-up section mapped onto the 28 checklist sections, in checklist order. Checklist sections
  the mock-ups lack get a layout borrowed from a similar mock-up section (**Add**); mock-up sections the checklist lacks
  are dropped or merged (say which). Then the **Course facts** JSON block at the end (the builder reads it): the 10
  modules are also the agenda's session names, in order; `seo` holds `keyphrase` and `meta`.
- First course page of the domain: `P/DESIGN.md`; set the wording of every *TBD* line in `fixed-content.json` (it then
  holds for every domain).

### Stage 2
- New site: copy `products/corporate-training/tools/starter-build.py` to `P/build-page.py`; it reads the course facts,
  `fixed-content.json`, the site facts in `C/DOMAIN.md` and the country map. Same site: change only the words.
- **Markup contract** (`kti.check` counts these): wrapper `.ctc-page`; sections `id="ctc-<name>"` as `kti.courseSections`;
  modules `.ctc-module[data-module="<title>"]`; agenda rows `[data-session="<name>"]` and `[data-break]`; prices
  `.ctc-price`; reviews `.ctc-review`; map pins `.km-pin` in the shared `.kti-map` (older pages: `.ctc-pin`); FAQ `details.ctc-faq`; stand-ins `data-standin`; testimonial
  placeholders `data-placeholder`; every photo `data-img="IMG-xx"`.
- **The hero facts strip keeps the family pattern** (user, Taiwan Tweaks 7, 2026-12-01: "Please don't make a brand new design for the facts strip in the Hero section. Follow what the facts strip look like in other domains"): a full-width bar under the hero (the site's deep colour or white), 4 facts in one row, each a solid icon tile or circle with the title and line beside it, thin dividers, 2×2 below; only the colours change per site. Wrapped titles keep their lines level (U14, subgrid).
- **Agenda session names never wrap** on wide columns (user, Taiwan Tweaks 4, 2026-12-01: "Make sure all agendas in day 1 and day 2 don't wrap"): `white-space:nowrap` from a 640px column, the two day cards side by side only where the longest name fits (measure it), a long session shown by its module name with a small "Module 10" tag, a scenario by its scenario with a "Scenario practice" tag.
- **Top 6 cards look like course cards** (user, Belize 2026-11-26: "does not feel like they're course cards"): a
  colour or photo header, a "Course category" tag, the icon, the area name + tagline and a "View courses →" footer
  (no chips: the user had them removed, Belize 2026-11-26), the whole card one link. Not a plain icon card.
- Before the first save, after a redesign: `prune-css.py` drops CSS no longer used and `list-margins.py` makes
  list-class margins beat the theme's list reset (rebuild after each).
- The first save creates the draft page (one Code Block, `kti.create`); the live page's old builder content is replaced
  only by the push (`kti.push`), and stays in `live-page.html` and the revisions. (Pages built before 2026-12-02: the
  first paste `kti.put(…, {wrap: true, expectRaw})` on the live page.) If the old page had a sidebar under Site Width, the base CSS
  hides `#sidebar` and widens `#content`.

### Stage 4
- Every image is a *country* image: one library per domain (`course-checklist.md` → Images), written once and reused by
  every course page of the domain; the IDs go in `C/DOMAIN.md` → *Image library*. The images show training and work in
  general, never one course's subject. File names `course-<country>-<slot>-<code>.webp` (e.g. `course-pakistan-img-01-hero-k7m2q9.webp`; the code: `shared/rules/image-prompt-rules.md` → File names).
- Before the final check: every review real (no `data-placeholder`), every price from `C/DOMAIN.md`.
