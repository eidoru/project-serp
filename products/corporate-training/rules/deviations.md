# Deviations from the Lunch Talks and Customized rules

Read this first. Anything **not** listed here follows `shared/rules/` (and, where noted, `products/customized-corporate/rules/`) unchanged. Recorded 2026-11-20 from the user's CTC checklist and the user's answers at scaffolding.

| Topic | Lunch Talks | Customized | **Corporate Training Courses** |
|---|---|---|---|
| Pages per domain | one staging post | one page | **one per course; many per domain** (course jobs, one session each) |
| Content source | the staging post | checklist + template copy | **checklist** (`course-checklist.md`) for what each section holds · **existing course page** for the course's facts · **template copy** for wording the checklist leaves open (`content-rules.md`) |
| Where text lives | `build-page.py` | `build-page.py` | **three tiers**: `fixed-content.json` (fixed) · `DOMAIN.md` (per country) · the *Course facts* block in `section-map.md` (per course); one `build-page.py` per domain |
| Page | existing staging post | new page created by the agent | **the course staging page: the domain's live 21st Century Skills course page**, slug `21st-century-skills-in-the-workplace-training-course-in-<country>` on every domain (user, 2026-11-20; Pakistan page 83811). Its post ID → `DOMAIN.md` in Step 0. **Every other course: its own live course page** (user, 2026-11-20), found in its Step 1 |
| Saving | Preview Changes; the user clicks Update | Save Draft; the user publishes | **Preview Changes only; the user clicks Update** (user, 2026-11-20). The checklist's "Publish every update right away" does **not** apply to the agent |
| Backup | the staging post before overwriting | nothing on the first build | **the old course page content before the first paste** (`live-page.html` + commit) and before every overwrite; delete old content only when asked |
| First paste | page is one Code Block | new page, one Code Block | the old builder content is replaced by **one Code Block** (WORKFLOW Stage 3, item 3) |
| Local copy | `page-copy.html` | `page-copy.html` | `page-copy.html` |
| CSS prefix / wrapper | `.lt-page`, `lt-` | `.ct-page`, `ct-` | **`.ctc-page`, `ctc-`** (section ids `ctc-hero`, `ctc-faq`…) so all three page types can share a site |
| Checklist | 13 sections (SOP) | 12 sections (user) | **28 sections** (user's *Course Page Template*, 2026-11-20) |
| Section order | checklist, FAQ → CTA → form | template order | **checklist order** *(default, first-page decision 3; the Pakistan templates differ)* |
| Hero H1 | "[Topic] Lunch Talk in [Country]" | "Customized Corporate Training in [Country]" | **"[Course] Training Course in [Country]"** (a template's bigger marketing headline becomes the subtitle or label, never a second H1) |
| Hero buttons | request talk · browse talks | enquiry · course hub | **enquire about this course (→ `#ctc-enquire`) · explore corporate training courses (→ hub)** |
| Hero facts | 5 | 5 | **4** (2 days in-person or virtual · 1–25 participants · practical results · delivered across [Country]) |
| Duration | 30–120 min cards | none | **two days**, 10 modules, a timetable 09:00–17:00 with fixed break times |
| Prices | none | none | **4 prices in the country's currency** from `DOMAIN.md`; never invented, never from a template |
| Link to the Customized page | §8 band | (is that page) | **§15 banner** (and optionally §17) |
| Related cards | 6 talks | 7 topic tiles | **Top 6 course categories** (real category pages) + "Browse all courses" |
| FAQ | 10 | 10 | **10** (3 per course + 7 fixed); a template's 20 → 10 |
| Testimonials | — | 3 real reviews | **3 real reviews** with company logo and name, no course title or date (user, 2026-11-25), different from the domain's other course pages where possible |
| Footer | global footer | global footer | **global footer** *(default, first-page decision 5)* |
| Form | Lunch Talk form | Nigeria form | **the Nigeria form** (user, 2026-11-20; overrides the checklist's SG layout and "Training topic or course title" field) with its own subject (`forminator-form.md`) |
| Contact details | — | — | **§28 shows the domain's Contact Us details** (office, phone, hours + time zone) beside the form; email stays `contact@knowlesti.sg` |
| Photos | ~4 per page | ~3 per page | **one image library per domain** (IMG-01…IMG-11, +2 optional), reused on every course page |
| Image file names | `<topic>-lunch-talk-<country>-<section>.webp` | `customized-corporate-training-<country>-<section>.webp` | **`course-<country>-<slot>.webp`** (e.g. `course-pakistan-img-01-hero.webp`) |
| Spelling | domain | US on Pakistan | **the domain's** *(first-page decision 4; the Pakistan CTC templates are UK)* |
