# Kickoff prompts — Lunch Talks

`AGENTS.md`, `products/lunch-talks/LUNCH-TALK.md`, `WORKFLOW.md` and the rules carry the standing rules, so a kickoff
only needs what changes per job. Start a **new session per page** (`shared/rules/token-saving.md`). Sessions start at
the project root.

## 0. Shortest kickoff (any agent)
```
Lunch Talk job: <Country>
```
Claude Code: `/lunch-talk <Country>`. The agent works out the stage from the files, asks the first-page decisions on a
new domain, and stops at each checkpoint. Add a stage (`stage 4`, `tweaks`, `status`) to jump straight there.

## 1. Full kickoff (to give the decisions up front)
```
New Lunch Talk job.

Country:       <Qatar>                       (folder: countries/<Country>/lunch-talks/)
Mock-ups:      countries/<Country>/lunch-talks/templates/  (<5> images: template-1.png … in order)
               Words come from the staging post; the mock-ups are design only.
Staging post:  use the ID in countries/<Country>/DOMAIN.md
Start at:      <Stage 1 — read mock-ups>

Notes for this job:
- <anything different from the usual rules, e.g. "skip section 09", "use red CTA buttons">

Decisions (leave a line out to use DESIGN.md or the default):
- Look: same as countries/<Country>/lunch-talks/DESIGN.md  |  new domain: follow the mock-ups
- "Hybrid" delivery: yes / no
- Section padding: 24px / 64px
- Hide photos on smaller screens (hero ≤1279px, big photos ≤1024px): yes / no
- Supervisor-checklist fixes to apply: all / none / <list>
- Checks: quick (one width, numbers) / full (5 widths + screenshots)
```

## 2. New domain
```
Lunch Talk job: <Country> stage 0
```
The agent finds the *10 Ways To Overcome A Fear Of Networking Lunch Talk* page, records its post ID and fills in
`countries/<Country>/DOMAIN.md` (`shared/NEW-COUNTRY.md`). It tells you when you need to log in.

## 3. Tweaks (always one numbered list, 3+ items)
```
Tweaks:
1. Hero — the two buttons are stacked; put them side by side.
2. Related topics — use SVG illustrations instead of photos (reference attached).
3. FAQ — answer 4 is too long; shorten it to 2 sentences.
```

## 4. SVG-style cards for a tedious section
```
Apply SVG style <A wave banner | B scene tile | C course card> on the <section / cards>.
<attach a reference image if it's a new style>
```
Only that section changes. See `shared/rules/svg-style-guide.md`.

## 5. Give a rule mid-job
```
New rule (all products | Lunch Talks | <Country> only): <rule>.
```
The agent records it where `AGENTS.md` rule 11 says, with the date.
