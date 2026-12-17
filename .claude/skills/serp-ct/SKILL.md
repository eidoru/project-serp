---
name: serp-ct
description: Build, continue, tweak or audit a Knowles Training Institute corporate training course page ("<Course> Training Course in <Country>", e.g. 21st Century Skills in the Workplace) on any country's WordPress site, from template images to the rebuilt, live course page with ChatGPT image prompts. Covers new-domain setup (Stage 0), intake with the section map, course facts and SEO, rebuilding the existing course page on a new draft page (new countries) with every change saved straight to the site, review tweaks, the push to the live course page on the user's word, the domain's image library, and read-only audits. One template page per country: the 21st Century Skills course page. Use when the user types /serp-ct (or the old name /course-page), asks for a course page or CTC (e.g. "course page for Malaysia"), wants to set up a new country for course pages, continue, check on or audit a course job, or sends a batch of tweaks, says "push to live" or says the images are uploaded.
argument-hint: <Country> [stage 0–4 | tweaks | push | status | audit] [— answers, prices, approvals, tweak list]
---

# /serp-ct (was /course-page until 2026-12-17)

Arguments: `$ARGUMENTS` — the country, an optional mode, and the user's answers (approvals, decisions, prices, a
numbered tweak list). Treat every answer in them as given up front: don't ask again later.

1. `python3 -I shared/tools/job.py courses <Country>` (add `--tweaks` for a tweak session). **Every job session** (not only `tweaks`; user, 2026-12-04): first name and file this session as `CLAUDE.md` → *Sessions in
   the Claude app* says (`Corporate Page · …`; a new country: create its sidebar section).
2. Read every file it lists in **one** batch of parallel reads, then follow `shared/PIPELINE.md` and
   `products/corporate-training/COURSE-PAGE.md` (the agent-neutral rules; don't copy them here).
3. "The browser" is the built-in browser pane; the bridge is `preview_start` "kti-bridge" (`CLAUDE.md`).

Sample commands (fuller kickoffs in `products/corporate-training/PROMPT.md`):
- `/serp-ct Malaysia — mock-ups are in templates/; use the defaults; prices as the site's course pages`
- `/serp-ct Malaysia — section map and course facts approved`
- `/serp-ct Malaysia tweaks — 1. Agenda: lighter break rows. 2. Pricing: highlight the 2-day card. 3. …`
- `/serp-ct Malaysia — layout signed off`  ·  `/serp-ct Malaysia — images uploaded`
- `/serp-ct Malaysia push — push the draft to the live page` (new countries work on a draft page: `shared/PIPELINE.md` → Draft page and push)
