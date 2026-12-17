---
name: mp-leadership
description: Build, continue, tweak, push or audit a Knowles Training Institute leadership mother page ("Leadership Training Courses in <Country>", the motherpages-leadership product) on any country's WordPress site. The work is saved on a new draft page the agent creates; the existing live page is backed up first and only replaced when the user says "push to live". Covers setup (Stage 0), intake with the course catalogue and section map, building and saving the draft (Elementor or Avada sites), review tweaks, the push to the live page, the final photos, and read-only audits. Use when the user types /mp-leadership (or the old names /motherpages-leadership, /leadership-page), mentions motherpages-leadership, a leadership mother page or "Leadership Training Courses in <Country>", or sends tweaks for it or says "push to live".
argument-hint: <Country> [stage 0–4 | tweaks | push | status | audit] [— answers, approvals, tweak list, "push to live"]
---

# /mp-leadership (was /motherpages-leadership until 2026-12-17, /leadership-page until 2026-12-03)

Arguments: `$ARGUMENTS` — the country, an optional mode, and the user's answers (approvals, decisions, a numbered tweak
list, "push to live"). Treat every answer in them as given up front: don't ask again later.

1. `python3 -I shared/tools/job.py leadership <Country>` (add `--tweaks` for a tweak session). **Every job session** (not only `tweaks`; user,
   2026-12-04): first name and file this session as `CLAUDE.md` → *Sessions in the Claude app* says (`MP Leadership Training · …`; a new
   country: create its sidebar section).
2. Read every file it lists in **one** batch of parallel reads, then follow `shared/PIPELINE.md` and
   `products/motherpages-leadership/LEADERSHIP-PAGE.md` (the agent-neutral rules; don't copy them here).
3. "The browser" is the built-in browser pane; the bridge is `preview_start` "kti-bridge" (`CLAUDE.md`).
4. Every save goes to the **draft page** (`DOMAIN.md` → Draft post ID). The live page changes only with "push to live".
5. The domain's corporate mother page (`/mp-corporate`) reads its look from this page's builder: a look tweak
   here reaches it at its next build (say so in the round report when that domain has one).

Sample commands (fuller kickoffs in `products/motherpages-leadership/PROMPT.md`):
- `/mp-leadership Nigeria — section map approved`
- `/mp-leadership Nigeria tweaks — 1. Hero: … 2. Catalogue: … 3. …`
- `/mp-leadership Nigeria push — push the draft to the live page`
