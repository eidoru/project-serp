---
name: mp-leadership
description: Build, continue, tweak, push or audit a Knowles Training Institute leadership mother page ("Leadership Training Courses in <Country>", the mp-leadership product) on any country's WordPress site. The work is saved on a new draft page the agent creates; the existing live page is backed up first and only replaced when the user says "push to live". Covers setup (Stage 0), intake with the course catalogue and section map, building and saving the draft (Elementor or Avada sites), review tweaks, the push to the live page, the final photos, and read-only audits. Use when the user types /mp-leadership, mentions mp-leadership, a leadership mother page or "Leadership Training Courses in <Country>", or sends tweaks for it or says "push to live".
argument-hint: <Country> [stage 0–4 | tweaks | push | status | audit] [— answers, approvals, tweak list, "push to live"]
---

# /mp-leadership

Arguments: `$ARGUMENTS` — the country, an optional mode, and the user's answers (approvals, decisions, a numbered tweak
list, "push to live"). Treat every answer in them as given up front: don't ask again later.

1. `python3 -I shared/tools/job.py mp-leadership <Country>` (`--tweaks` for a tweak list, `--audit` for an audit). It prints the session's
   title: first name and file the session (`.claude/sessions.md`).
2. Read every file it lists in **one** batch of parallel reads, then follow `shared/pipeline.md` and
   `products/mp-leadership/guide.md`.
3. Browser and bridge: `CLAUDE.md`. Every save goes to the draft page; the live page changes only on "push to live".
4. The domain's corporate mother page takes its look from this one: say so in a look tweak's report when the domain has one.

Sample commands (fuller kickoffs in `products/mp-leadership/prompt.md`):
- `/mp-leadership <Country> — section map approved`
- `/mp-leadership <Country> tweaks — 1. Hero: … 2. Catalogue: … 3. …`
- `/mp-leadership <Country> push — push the draft to the live page`
