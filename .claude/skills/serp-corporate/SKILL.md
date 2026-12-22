---
name: serp-corporate
description: One course page, not the Customized Corporate Training page (that is /serp-customized). Build, continue, tweak or audit a Knowles Training Institute corporate training course page ("<Course> Training Course in <Country>", e.g. 21st Century Skills in the Workplace) on any country's WordPress site, from template images to the rebuilt, live course page with ChatGPT image prompts. Covers new-domain setup (Stage 0), intake with the section map, course facts and SEO, rebuilding the existing course page on a new draft page (new countries) with every change saved straight to the site, review tweaks, the push to the live course page on the user's word, the domain's image library, and read-only audits. One template page per country: the 21st Century Skills course page. Use when the user types /serp-corporate, asks for a course page or CTC (e.g. "course page for <Country>"), wants to set up a new country for course pages, continue, check on or audit a course job, or sends a batch of tweaks, says "push to live" or says the images are uploaded.
argument-hint: <Country> [stage 0–4 | tweaks | push | status | audit] [— answers, prices, approvals, tweak list]
---

# /serp-corporate

Arguments: `$ARGUMENTS` — the country, an optional mode, and the user's answers (approvals, decisions, prices, a
numbered tweak list). Treat every answer in them as given up front: don't ask again later.

1. `python3 -I shared/tools/job.py serp-corporate <Country>` (`--tweaks` for a tweak list, `--audit` for an audit). It prints the session's
   title: first name and file the session (`.claude/sessions.md`).
2. Read every file it lists in **one** batch of parallel reads, then follow `shared/pipeline.md` and
   `products/serp-corporate/guide.md`.
3. Browser and bridge: `CLAUDE.md`. Every save goes to the draft page; the live page changes only on "push to live".

Sample commands (fuller kickoffs in `products/serp-corporate/prompt.md`):
- `/serp-corporate <Country> — mock-ups are in templates/; use the defaults; prices as the site's course pages`
- `/serp-corporate <Country> — section map and course facts approved`
- `/serp-corporate <Country> tweaks — 1. Agenda: lighter break rows. 2. Pricing: highlight the 2-day card. 3. …`
- `/serp-corporate <Country> — layout signed off`  ·  `/serp-corporate <Country> — images uploaded`
- `/serp-corporate <Country> push — push the draft to the live page`
