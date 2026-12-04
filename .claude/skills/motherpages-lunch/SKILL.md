---
name: motherpages-lunch
description: Build, continue, tweak, push or audit a Knowles Training Institute lunch mother page ("Lunch Talks in <Country>", the lunch talks hub that lists every lunch talk of a domain; the motherpages-lunch product) on any country's WordPress site. There are no mock-ups: the page takes the structure of that domain's leadership mother page in a wholly different theme of its own (another palette, other card layouts). The work is saved on a new draft page the agent creates; the existing live hub is backed up first and only replaced when the user says "push to live". Covers setup (Stage 0) with the talk catalogue from the live hub, intake with the theme and the section map, building and saving the draft (Elementor or Avada sites), review tweaks, the push, the final photos, and read-only audits. Use when the user types /motherpages-lunch, mentions motherpages-lunch, the lunch mother page, the lunch talks hub or "Lunch Talks in <Country>", or sends tweaks for it or says "push to live" for it. Not for one lunch talk page (that is /lunch-talk).
argument-hint: <Country> [stage 0–4 | tweaks | push | status | audit] [— answers, approvals, tweak list, "push to live"]
---

# /motherpages-lunch

Arguments: `$ARGUMENTS` — the country, an optional mode, and the user's answers (approvals, the theme, decisions, a
numbered tweak list, "push to live"). Treat every answer in them as given up front: don't ask again later.

1. `python3 -I shared/tools/job.py lunch-mother <Country>` (add `--tweaks` for a tweak session). **Every job session** (not only
   `tweaks`; user, 2026-12-04): first name and file this session as `CLAUDE.md` → *Sessions in the Claude app* says (`MP Lunch Talks · …`; a new country: create its sidebar section).
2. Read every file it lists in **one** batch of parallel reads, then follow `shared/PIPELINE.md` and
   `products/motherpages-lunch/LUNCH-MOTHER-PAGE.md` (the agent-neutral rules; don't copy them here).
3. "The browser" is the built-in browser pane; the bridge is `preview_start` "kti-bridge" (`CLAUDE.md`).
4. Every save goes to the **draft page** (`DOMAIN.md` → Draft post ID). The live hub changes only with "push to live".
5. No mock-ups: the **structure** is the domain's leadership mother page, read at build time by
   `shared/tools/kti_mother.py` with `recolour=<the lunch theme>`; the **theme** (palette, card layouts) is this page's
   own (`P/DESIGN.md`). Never copy the leadership CSS into this page's builder, and never let its colours through.

Sample commands (fuller kickoffs in `products/motherpages-lunch/PROMPT.md`):
- `/motherpages-lunch Nigeria — new job`
- `/motherpages-lunch Nigeria — section map approved; theme A`
- `/motherpages-lunch Nigeria tweaks — 1. Theme: … 2. Topics: … 3. …`
- `/motherpages-lunch Nigeria push — push the draft to the live page`
