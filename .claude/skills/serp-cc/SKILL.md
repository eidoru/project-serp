---
name: serp-cc
description: Build, continue, tweak or audit a Knowles Training Institute "Customized Corporate Training in <Country>" page on any country's WordPress site, from template images to a new draft page with ChatGPT image prompts. Covers new-domain setup (Stage 0), intake with the section map and SEO, creating and saving the draft page on the site, review tweaks, pushing it onto the site's live Customized page (or publishing it, when there is none) on the user's word, the final photos, and read-only audits. Use when the user types /serp-cc (or the old name /customized-page), asks for a new Customized page (e.g. "Customized Training page for Malaysia"), wants to set up a new country, continue, check on or audit a Customized job, or sends a batch of tweaks, says "push to live" / "publish" or says the images are uploaded.
argument-hint: <Country> [stage 0–4 | tweaks | push | status | audit] [— answers, approvals, "publish when built", tweak list]
---

# /serp-cc (was /customized-page until 2026-12-17)

Arguments: `$ARGUMENTS` — the country, an optional mode, and the user's answers (approvals, decisions, "publish", a
numbered tweak list). Treat every answer in them as given up front: don't ask again later.

1. `python3 -I shared/tools/job.py customized <Country>` (add `--tweaks` for a tweak session). **Every job session** (not only `tweaks`; user,
   2026-12-04): first name and file this session as `CLAUDE.md` → *Sessions in the Claude app* says (`Customized Page · …`; a new
   country: create its sidebar section).
2. Read every file it lists in **one** batch of parallel reads, then follow `shared/PIPELINE.md` and
   `products/customized-corporate/CUSTOMIZED-PAGE.md` (the agent-neutral rules; don't copy them here).
3. "The browser" is the built-in browser pane; the bridge is `preview_start` "kti-bridge" (`CLAUDE.md`).

Sample commands (fuller kickoffs in `products/customized-corporate/PROMPT.md`):
- `/serp-cc Malaysia — mock-ups are in templates/; use the defaults; publish when built`
- `/serp-cc Malaysia — section map approved`
- `/serp-cc Malaysia tweaks — 1. Hero: narrower panel. 2. Topics: icons bigger. 3. …`
- `/serp-cc Malaysia — layout signed off; publish`  ·  `/serp-cc Malaysia — images uploaded`
- `/serp-cc Malaysia push — push the draft to the live page` (new countries work on a draft page: `shared/PIPELINE.md` → Draft page and push)
