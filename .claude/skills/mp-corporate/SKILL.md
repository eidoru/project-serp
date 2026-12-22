---
name: mp-corporate
description: Build, continue, tweak, push or audit a Knowles Training Institute corporate mother page ("Corporate Training Courses in <Country>", the corporate training courses hub that lists every course of a domain in categories; the mp-corporate product) on any country's WordPress site. There are no mock-ups: the page replicates the look of that domain's leadership mother page. The work is saved on a new draft page the agent creates; the existing live hub is backed up first and only replaced when the user says "push to live". Covers setup (Stage 0) with the course catalogue from the live hub, intake with the section map, building and saving the draft (Elementor or Avada sites), review tweaks, the push, the final photos, and read-only audits. Use when the user types /mp-corporate, mentions mp-corporate, the corporate mother page, the corporate training courses hub or "Corporate Training Courses in <Country>", or sends tweaks for it or says "push to live" for it.
argument-hint: <Country> [stage 0–4 | tweaks | push | status | audit] [— answers, approvals, tweak list, "push to live"]
---

# /mp-corporate

Arguments: `$ARGUMENTS` — the country, an optional mode, and the user's answers (approvals, decisions, a numbered tweak
list, "push to live"). Treat every answer in them as given up front: don't ask again later.

1. `python3 -I shared/tools/job.py mp-corporate <Country>` (`--tweaks` for a tweak list, `--audit` for an audit). It prints the session's
   title: first name and file the session (`.claude/sessions.md`).
2. Read every file it lists in **one** batch of parallel reads, then follow `shared/pipeline.md` and
   `products/mp-corporate/guide.md`.
3. Browser and bridge: `CLAUDE.md`. Every save goes to the draft page; the live page changes only on "push to live".

Sample commands (fuller kickoffs in `products/mp-corporate/prompt.md`):
- `/mp-corporate <Country> — new job`
- `/mp-corporate <Country> — section map approved`
- `/mp-corporate <Country> tweaks — 1. Categories: … 2. Catalogue: … 3. …`
- `/mp-corporate <Country> push — push the draft to the live page`
