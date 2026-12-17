---
name: mp-corporate
description: Build, continue, tweak, push or audit a Knowles Training Institute corporate mother page ("Corporate Training Courses in <Country>", the corporate training courses hub that lists every course of a domain in categories; the motherpages-corporate product) on any country's WordPress site. There are no mock-ups: the page replicates the look of that domain's leadership mother page. The work is saved on a new draft page the agent creates; the existing live hub is backed up first and only replaced when the user says "push to live". Covers setup (Stage 0) with the course catalogue from the live hub, intake with the section map, building and saving the draft (Elementor or Avada sites), review tweaks, the push, the final photos, and read-only audits. Use when the user types /mp-corporate (or the old name /motherpages-corporate), mentions motherpages-corporate, the corporate mother page, the corporate training courses hub or "Corporate Training Courses in <Country>", or sends tweaks for it or says "push to live" for it.
argument-hint: <Country> [stage 0–4 | tweaks | push | status | audit] [— answers, approvals, tweak list, "push to live"]
---

# /mp-corporate (was /motherpages-corporate until 2026-12-17)

Arguments: `$ARGUMENTS` — the country, an optional mode, and the user's answers (approvals, decisions, a numbered tweak
list, "push to live"). Treat every answer in them as given up front: don't ask again later.

1. `python3 -I shared/tools/job.py corporate <Country>` (add `--tweaks` for a tweak session). **Every job session** (not only `tweaks`; user,
   2026-12-04): first name and file this session as `CLAUDE.md` → *Sessions in the Claude app* says (`MP Corporate Training · …`; a new
   country: create its sidebar section).
2. Read every file it lists in **one** batch of parallel reads, then follow `shared/PIPELINE.md` and
   `products/motherpages-corporate/CORPORATE-PAGE.md` (the agent-neutral rules; don't copy them here).
3. "The browser" is the built-in browser pane; the bridge is `preview_start` "kti-bridge" (`CLAUDE.md`).
4. Every save goes to the **draft page** (`DOMAIN.md` → Draft post ID). The live hub changes only with "push to live".
5. No mock-ups: the look is the domain's leadership mother page, read at build time by `shared/tools/kti_mother.py`.
   Never copy its CSS into this page's builder.

Sample commands (fuller kickoffs in `products/motherpages-corporate/PROMPT.md`):
- `/mp-corporate Nigeria — new job`
- `/mp-corporate Nigeria — section map approved`
- `/mp-corporate Nigeria tweaks — 1. Categories: … 2. Catalogue: … 3. …`
- `/mp-corporate Nigeria push — push the draft to the live page`
