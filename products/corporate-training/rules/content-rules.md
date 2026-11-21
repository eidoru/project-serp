# Content rules — where every word comes from

Written 2026-11-20 at scaffolding, from the CTC checklist and the Customized `content-rules.md`.

## Sources, in order
1. **`course-checklist.md`** decides what each section contains and how many items.
2. **The tag decides the file** (`AGENTS.md` → Three content tiers): *fixed* → `fixed-content.json`, *country* →
   `DOMAIN.md` → *Per-country content*, *course* → `<course>/course.json`. Never write fixed or per-country text into
   one course's `course.json`, or it drifts from the other course pages.
3. **The existing course page** gives the course's **facts**: its modules, outcomes, audience, duration and any
   course-specific FAQ. Back it up and read it in Step 1 before writing `course.json`.
4. **The templates** give the look, and the **wording** wherever the checklist leaves it open (headings, intros,
   labels, card lines). The template's course should match the course being built; if it is another course's
   template, use it for design only (as Lunch Talks does).
5. **Write new copy only to fill a gap**, in the template's voice, about this course in this country.

Where the existing page and the template disagree on a fact (e.g. 8 modules vs 10), the checklist's count wins and
the facts come from the existing page; say what you did under *Open questions* in `section-map.md`.

## Transcribe, then correct
Transcribe each template section's copy into `section-map.md`, keep its wording where it is right, and record every fix
under *Corrections*:

| Problem in AI-made templates | Fix |
|---|---|
| Typos and garbled words ("FAQS · FAQES", "Proghtes") | the obvious intended word |
| Counts that break the checklist (8 modules, 20 FAQs, 3 hero buttons) | the checklist's count (10 modules, 10 FAQs, 2 buttons) |
| A marketing headline styled bigger than the course title | the course title is the only H1; the headline becomes the subtitle or label |
| Prices that are implausible or in another currency ($679.97 for a Lunch Talk, above a 2-day course) | the prices in `DOMAIN.md` |
| Invented proof ("Verified Review", star ratings, "trusted by" badges) | real reviews only (Honesty, below) |
| Wrong or duplicate map pins | real cities at their true positions |
| Wrong emails, phones, addresses, years | `contact@knowlesti.sg`; the Contact Us page's details; the current year |
| Links to things that don't exist | the closest real page (hub, category page, Customized page), or drop it |
| US/UK spelling mix | the domain's spelling throughout (first-page decision 4) |

## Honesty (never invent proof or prices)
- **Testimonials, client names, job titles, companies, star ratings, statistics, awards, certifications and "trusted
  by" claims must be real.** Reviews come from the domain's reviews page (or another KTI domain's), quoted **word for
  word** (an ellipsis for cuts is fine), with course, company, date and the company's own logo. No stars unless a rating
  was published.
- No real reviews yet → keep the layout, attribute generically (role + sector), mark each card
  `data-placeholder="testimonial"`, and say so in every hand-off. **Never hand a page over for Update with placeholders.**
- **Prices** come only from `DOMAIN.md` (the domain's existing course pages or the user). Never from a template, never
  estimated, never converted from another currency without the user's OK.
- **National goals** are named as the country publishes them (e.g. "Pakistan Vision 2025", "UAE Vision 2031"); check
  the name and year on an official source in Step 0 and note it in `DOMAIN.md`.
- **FAQ answers** come from KTI's published information (the existing course page, other KTI course pages, the
  Customized and Lunch Talk FAQs). Don't promise guarantees, accreditations or response times KTI hasn't published.
  KTI's standard reply promise: **"within 1 working day"**.
- **Scenario cards** (§9) are illustrations of work situations, not case studies: no real company names.
