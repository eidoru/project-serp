# Kickoff Prompts

`AGENTS.md`, `COURSE-PAGE.md`, `WORKFLOW.md` and `rules/` carry the standing rules, so a kickoff only needs what
changes per job. Start a **new session per course page** (`../Lunch Talks/rules/token-saving.md`).

---

## 0. Shortest kickoff (any agent)
```
Course page job: <Country> <course-slug>
```
Claude Code: `/course-page <Country> <course-slug>`. The agent reads `COURSE-PAGE.md`, works out the step from the
files, asks the first-page decisions on a new domain, and stops at each checkpoint. Add a step (`step 2`, `tweaks`,
`status`, `audit`) to jump straight there.

## 1. First course page on a domain
```
New course page job.

Country:     <Pakistan>                       (folder: countries/<Country>/)
Course:      <21st Century Skills in the Workplace>   (slug: <21st-century-skills>)
Templates:   countries/<Country>/<course-slug>/templates/  (<8> images, template-1.png … in order)
Page:        the existing course page on the domain (find it, back it up). Preview Changes only; I click Update.
Run:         Step 0 → Step 3 in one pass with the defaults, then stop with the preview for my review.
             (or: "stop after section-map.md + course.json for my approval")

Decisions (leave a line out to use the default in brackets):
- Section order: checklist 1–28 / template order  [checklist]
- Spelling: UK / US  [the templates']
- Footer: global KTI footer / template footer bar  [global]
- Photos: full library, landmark slots share images / fewer photos  [full, shared landmarks]
- Agenda breaks: UAE times / the template's  [UAE]
- Prices: <currency + 4 figures, or "use the site's">  [ask]
- Form: course copy of the Customized form / the Customized form itself  [course copy]
- Checks: quick / full  [full before hand-off]

Notes for this job:
- <anything different>
```

## 2. Another course on a domain that already has one (the usual job)
```
New course page on <Country>: <Course name> (slug <course-slug>).
Templates: countries/<Country>/<course-slug>/templates/ (or: none, reuse DESIGN.md)
Reuse build-course.py, the per-country content and the image library; write course.json only.
Run Step 1 → Step 3, then stop with the preview.
```

## 3. Tweaks (always one numbered list, 3+ items)
```
Tweaks:
1. Agenda — make the break rows lighter.
2. Pricing — highlight the 2-day card.
3. FAQ — shorten answer 2 to two sentences.
```
Say whether a tweak is for **this course only** or **every course page** (fixed / per-country text, the domain's look).

## 4. Give a rule mid-job
```
New rule (all domains | <Country> only | this course only): <rule>.
```
