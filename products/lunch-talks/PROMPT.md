# Kickoff Prompt (optimized)

**Shortest start (2026-11-19):** `/lunch-talk <Country>` in Claude Code (e.g. `/lunch-talk Malaysia`), or with any other
agent `Lunch Talk job: <Country>` (it follows `LUNCH-TALK.md`). Either one finds the
step from the files on disk, asks the first-page decisions on a new domain, and reads only what each step needs.
Use the long form below when you want to give the decisions and notes up front.

Copy, fill in the `< >` fields, and paste to start a new job. Because `AGENTS.md` (loaded by `CLAUDE.md` for Claude) and the
`rules/` files carry the standing rules, the prompt only needs what changes per job.

---

```
New Lunch Talk job.

Domain:        <Qatar>                       (folder: countries/<Domain>/)
Talk:          <the staging post's topic, e.g. 10 Ways to Overcome a Fear of Networking>
               (talk folder slug: <fear-of-networking>). Content comes from the staging post, templates are design only.
Templates:     countries/<Domain>/<talk-slug>/templates/  (<5> images: template-1.png … in order)
Staging post:  use the ID in countries/<Domain>/DOMAIN.md
Start at:      <Step 1 — Intake>               (see WORKFLOW.md)

Notes for this job:
- <anything different from the usual rules, e.g. "skip section 09", "use red CTA buttons">

Decisions (saves design rounds; leave a line out to use countries/<Domain>/DESIGN.md or the default):
- Look: same as countries/<Domain>/DESIGN.md  |  new domain: follow the templates
- "Hybrid" delivery: yes / no
- Section padding: 24px / 64px
- Hide photos on smaller screens (hero ≤1279px, big photos ≤1024px): yes / no
- Supervisor-checklist fixes to apply: all / none / <list>
- Checks: quick (one width, numbers) / full (5 widths + screenshots)
- Publish: I click Update / you click Update when I say so
```
Start a **new session per page** (see `rules/token-saving.md`).

---

## New domain? Use this one first

```
New domain setup: <Country>.          (or just: /lunch-talk <Country>)
wp-admin: https://<country>.knowlesti.com/wp-admin/
Find the "10 Ways To Overcome A Fear Of Networking Lunch Talk" page, record its post ID,
and fill in countries/<Country>/DOMAIN.md (Step 0 in WORKFLOW.md). Tell me if you need me to log in.
```

## Asking for tweaks (token-saving, from the SOP)
Send changes **in one numbered list (3 or more at a time)**, not one per message:
```
Tweaks:
1. Hero — the two buttons are stacked; put them side by side.
2. Related topics — use SVG illustrations instead of photos (reference attached).
3. FAQ — answer 4 is too long; shorten it to 2 sentences.
```

## Swapping a tedious section for SVG-style cards
```
Apply SVG style <A wave banner | B scene tile | C course card> on the <section / cards>.
<attach a reference image if it's a new style>
```
Only that section changes. See `rules/svg-style-guide.md`.

## Giving rules mid-job

```
New design rule: <rule>.
```
Claude adds it to `rules/design-rules.md` (or the correct rules file) and applies it from then on.

---

### What changed from the original prompt, and why
| Original | Optimized | Why |
|---|---|---|
| All rules explained in one long message every time | Standing rules live in `AGENTS.md` + `rules/` | The agent loads them every session, and the kickoff stays 6 lines |
| "Qatar is a subdirectory, post ID 79666" | Per-domain facts in `countries/<Domain>/DOMAIN.md` | Post IDs differ per domain, so one file per domain prevents mix-ups |
| Templates loose in the domain folder | `countries/<Domain>/<talk-slug>/templates/` | Several talks per domain won't overwrite each other's outputs |
| "Translate the images to HTML" | Steps 1–7 with a checkpoint after each | You approve the section map *before* any HTML is written, so problems are caught early |
| "Use placeholders" | Numbered `IMG-xx` IDs shared by HTML and prompts | Every ChatGPT image maps 1:1 to a spot on the page |
| "Instruct ChatGPT where to place images" | Each prompt has placement + clear-space + exact ratio | Images fit without cropping text or cards |
| — | Back up before editing, ask before Update | The staging page is public, so a bad save is visible live |
