# Kickoff prompts — Customized Corporate Training

`AGENTS.md`, `products/customized-corporate/CUSTOMIZED-PAGE.md`, `WORKFLOW.md` and the rules carry the standing rules,
so a kickoff only needs what changes per job. Start a **new session per page** (`shared/rules/token-saving.md`).
Sessions start at the project root.

## 0. Shortest kickoff (any agent)
```
Customized page job: <Country>
```
Claude Code: `/customized-page <Country>`. The agent works out the stage from the files, asks the first-page decisions
on a new domain, and stops at each checkpoint. Add a stage (`stage 3`, `tweaks`, `status`, `audit`) to jump there.

## 1. Full kickoff (new domain + page)
```
New Customized Corporate Training job.

Country:     <Pakistan>                 (folder: countries/<Country>/customized-corporate/)
Domain:      https://<pakistan>.knowlesti.com/   (wp-admin: /wp-admin/)
Mock-ups:    countries/<Country>/customized-corporate/templates/  (<4> images, template-1.png … in order)
Words:       products/customized-corporate/rules/customized-checklist.md, mock-up copy for gaps. There is no existing page.
Page:        create a new page at /wp-admin/post-new.php?post_type=page. Keep it a Draft; I publish.
Run:         Stage 0 → Stage 4 in one pass with the defaults, then stop with the draft preview for my review.
             (or: "stop after section-map.md for my approval")

Decisions (leave a line out to use the default in brackets):
- Look: follow the mock-ups; reuse the technique of the Pakistan build, not its look  [default]
- Testimonials: real reviews from the domain's reviews page / remove the section  [real reviews]
- Photos: ~4 (hero, fit-to-team, enquiry landmark, CTA); topic cards as icon cards  [yes]
- Hide photos on phones (≤767px)  [yes]
- Footer: the global KTI footer in-page, theme footer hidden  [yes]
- Checks: quick (one width, numbers) / full (5 widths + screenshots)  [full before hand-off]

Notes for this job:
- <anything different, e.g. "skip the testimonials section", "use green buttons">
```

## 2. Tweaks (always one numbered list, 3+ items)
```
Tweaks:
1. Hero — make the green panel narrower.
2. Topics — use the mock-up's photos instead of icons.
3. FAQ — shorten answer 4 to 2 sentences.
```

## 3. Give a rule mid-job
```
New rule (all products | Customized | <Country> only): <rule>.
```
The agent records it where `AGENTS.md` rule 11 says, with the date.
