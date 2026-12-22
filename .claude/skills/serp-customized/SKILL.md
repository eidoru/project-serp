---
name: serp-customized
description: The Customized page, not a course page (that is /serp-corporate). Build, continue, tweak or audit a Knowles Training Institute "Customized Corporate Training in <Country>" page on any country's WordPress site, from template images to a new draft page with ChatGPT image prompts. Covers new-domain setup (Stage 0), intake with the section map and SEO, creating and saving the draft page on the site, review tweaks, pushing it onto the site's live Customized page (or publishing it, when there is none) on the user's word, the final photos, and read-only audits. Use when the user types /serp-customized, asks for a new Customized page (e.g. "Customized Training page for <Country>"), wants to set up a new country, continue, check on or audit a Customized job, or sends a batch of tweaks, says "push to live" / "publish" or says the images are uploaded.
argument-hint: <Country> [stage 0–4 | tweaks | push | status | audit] [— answers, approvals, "publish when built", tweak list]
---

# /serp-customized

Arguments: `$ARGUMENTS` — the country, an optional mode, and the user's answers (approvals, decisions, "publish", a
numbered tweak list). Treat every answer in them as given up front: don't ask again later.

1. `python3 -I shared/tools/job.py serp-customized <Country>` (`--tweaks` for a tweak list, `--audit` for an audit). It prints the session's
   title: first name and file the session (`.claude/sessions.md`).
2. Read every file it lists in **one** batch of parallel reads, then follow `shared/pipeline.md` and
   `products/serp-customized/guide.md`.
3. Browser and bridge: `CLAUDE.md`. Every save goes to the draft page; the live page changes only on "push to live".

Sample commands (fuller kickoffs in `products/serp-customized/prompt.md`):
- `/serp-customized <Country> — mock-ups are in templates/; use the defaults; publish when built`
- `/serp-customized <Country> — section map approved`
- `/serp-customized <Country> tweaks — 1. Hero: narrower panel. 2. Topics: icons bigger. 3. …`
- `/serp-customized <Country> — layout signed off; publish`  ·  `/serp-customized <Country> — images uploaded`
- `/serp-customized <Country> push — push the draft to the live page`
