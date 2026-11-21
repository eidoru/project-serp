# Corporate Training Courses — where the words come from

Written 2026-11-20 at scaffolding; trimmed 2026-11-21 (the general rules moved to `shared/rules/content-rules.md`).

1. **`course-checklist.md`** decides what each section contains and how many items.
2. **The checklist tag decides where the words live** (`COURSE-PAGE.md` → Where the words live):
   - *fixed* → `products/corporate-training/fixed-content.json` (every course page, every domain)
   - *per country* → `countries/<Country>/DOMAIN.md` (country part and the Corporate Training Courses part)
   - *per course* → the *Course facts* JSON block at the end of `P/section-map.md`

   Never write fixed or per-country words into the course facts, or they drift from the other sites.
3. **The old course page** gives the course's **facts**: its modules, outcomes, audience, duration and any
   course-specific FAQ. Save it (`P/live-page.html`) and read it at Stage 1, before writing the course facts.
4. **The mock-ups** give the look, and the **wording** wherever the checklist leaves it open. If a mock-up shows another
   course, use it for design only (as Lunch Talks does).
5. **Write new copy only to fill a gap**, in the mock-up's voice, about this course in this country.

Where the old page and the mock-up disagree on a fact (e.g. 8 modules vs 10), the checklist's count wins and the facts
come from the old page; say what you did under *Open questions* in `section-map.md`.
