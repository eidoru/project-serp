---
name: serp-lunch
description: Build, continue, tweak or audit a Knowles Training Institute "Lunch Talk" page for any country's WordPress site, from template images to the finished, live staging post with ChatGPT image prompts. Covers new-domain setup (Stage 0), intake with the section map and SEO, building and saving on a new draft page (new countries), review tweaks, the push to the live staging post on the user's word, and the final photos. Use when the user types /serp-lunch, asks for a new Lunch Talk (e.g. "Lunch Talk for <Country>"), wants to set up a new country, continue or check on an existing Lunch Talk job, or sends a batch of tweaks, says "push to live" or says the images are uploaded.
argument-hint: <Country> [stage 0–4 | tweaks | push | status | audit] [— answers, approvals, tweak list]
---

# /serp-lunch

Arguments: `$ARGUMENTS` — the country, an optional mode, and the user's answers (approvals, decisions, a numbered tweak
list). Treat every answer in them as given up front: don't ask again later.

1. `python3 -I shared/tools/job.py serp-lunch <Country>` (`--tweaks` for a tweak list, `--audit` for an audit). It prints the session's
   title: first name and file the session (`.claude/sessions.md`).
2. Read every file it lists in **one** batch of parallel reads, then follow `shared/pipeline.md` and
   `products/serp-lunch/guide.md`.
3. Browser and bridge: `CLAUDE.md`. Every save goes to the draft page; the live page changes only on "push to live".

Sample commands (fuller kickoffs in `products/serp-lunch/prompt.md`):
- `/serp-lunch <Country> — mock-ups are in templates/; use the defaults`
- `/serp-lunch <Country> — section map approved; 3: keep the mock-up's order`
- `/serp-lunch <Country> tweaks — 1. Hero: buttons side by side. 2. FAQ: answer 4 in two sentences. 3. …`
- `/serp-lunch <Country> — layout signed off`  ·  `/serp-lunch <Country> — images uploaded`
- `/serp-lunch <Country> push — push the draft to the live page`
