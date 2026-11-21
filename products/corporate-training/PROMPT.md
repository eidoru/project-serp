# Kickoff prompts — Corporate Training Courses

`AGENTS.md`, `products/corporate-training/COURSE-PAGE.md`, `WORKFLOW.md` and the rules carry the standing rules, so a
kickoff only needs what changes per job. Start a **new session per page** (`shared/rules/token-saving.md`). Sessions
start at the project root. One template page per country: the *21st Century Skills in the Workplace* course page.

## 0. Shortest kickoff (any agent)
```
Course page job: <Country>
```
Claude Code: `/course-page <Country>`. The agent works out the stage from the files, asks the first-page decisions on a
new domain, and stops at each checkpoint. Add a stage (`stage 2`, `tweaks`, `status`, `audit`) to jump there.

## 1. Full kickoff (new domain)
```
New course page job.

Country:     <Pakistan>                       (folder: countries/<Country>/corporate-training/)
Mock-ups:    countries/<Country>/corporate-training/templates/  (<8> images, template-1.png … in order)
Page:        the domain's 21st Century Skills course page (find it, save it as live-page.html). Preview Changes only; I click Update.
Run:         Stage 0 → Stage 4 in one pass with the defaults, then stop with the preview for my review.
             (or: "stop after section-map.md and its course facts for my approval")

Decisions (leave a line out to use the default in brackets):
- Section order: checklist 1–28 / mock-up order  [checklist]
- Spelling: UK / US  [the mock-ups']
- Footer: global KTI footer / mock-up footer bar  [global]
- Photos: full library, landmark slots share images / fewer photos  [full, shared landmarks]
- Agenda breaks: UAE times / the mock-up's  [UAE]
- Prices: <currency + 4 figures, or "use the site's">  [ask]
- Form: course copy of the Customized form / the Customized form itself  [course copy]
- Checks: quick / full  [full before hand-off]

Notes for this job:
- <anything different>
```

## 2. Tweaks (always one numbered list, 3+ items)
```
Tweaks:
1. Agenda — make the break rows lighter.
2. Pricing — highlight the 2-day card.
3. FAQ — shorten answer 2 to two sentences.
```
Say whether a tweak is for **this page only** or **every site's course page** (fixed text, `fixed-content.json`).

## 3. Give a rule mid-job
```
New rule (all products | course pages | <Country> only): <rule>.
```
The agent records it where `AGENTS.md` rule 11 says, with the date.
