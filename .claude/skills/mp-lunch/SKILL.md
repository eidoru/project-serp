---
name: mp-lunch
description: Build, continue, tweak, push or audit a Knowles Training Institute lunch mother page ("Lunch Talks in <Country>", the lunch talks hub that lists every lunch talk of a domain; the mp-lunch product) on any country's WordPress site. Every page has one fixed layout (the starter); its colours and motifs come from the page's own mock-ups, which the user supplies. The work is saved on a new draft page the agent creates; the existing live hub is backed up first and only replaced when the user says "push to live". Covers setup (Stage 0) with the mock-ups and the talk catalogue from the live hub, intake with the section map, building and saving the draft (Elementor or Avada sites), review tweaks, the push, the final photos, and read-only audits. Use when the user types /mp-lunch, mentions mp-lunch, the lunch mother page, the lunch talks hub or "Lunch Talks in <Country>", or sends tweaks for it or says "push to live" for it. Not for one lunch talk page (that is /serp-lunch).
argument-hint: <Country> [stage 0–4 | tweaks | push | status | audit] [— answers, approvals, tweak list, "push to live"]
---

# /mp-lunch

Arguments: `$ARGUMENTS` — the country, an optional mode, and the user's answers (approvals, the theme, decisions, a
numbered tweak list, "push to live"). Treat every answer in them as given up front: don't ask again later.

1. `python3 -I shared/tools/job.py mp-lunch <Country>` (`--tweaks` for a tweak list, `--audit` for an audit). It prints the session's
   title: first name and file the session (`.claude/sessions.md`).
2. Read every file it lists in **one** batch of parallel reads, then follow `shared/pipeline.md` and
   `products/mp-lunch/guide.md`.
3. Browser and bridge: `CLAUDE.md`. Every save goes to the draft page; the live page changes only on "push to live".
4. The mock-ups may lie in a folder such as `~/Downloads/<Country>/`: `python3 -I shared/tools/new-country.py add-product mp-lunch
   "<Country>" --templates <folder>`.

Sample commands (fuller kickoffs in `products/mp-lunch/prompt.md`):
- `/mp-lunch <Country> — new job`
- `/mp-lunch <Country> — section map approved`
- `/mp-lunch <Country> tweaks — 1. Theme: … 2. Topics: … 3. …`
- `/mp-lunch <Country> push — push the draft to the live page`
