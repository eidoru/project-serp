---
name: serp-lt
description: Build, continue, tweak or audit a Knowles Training Institute "Lunch Talk" page for any country's WordPress site, from template images to the finished, live staging post with ChatGPT image prompts. Covers new-domain setup (Stage 0), intake with the section map and SEO, building and saving on a new draft page (new countries), review tweaks, the push to the live staging post on the user's word, and the final photos. Use when the user types /serp-lt (or the old name /lunch-talk), asks for a new Lunch Talk (e.g. "Lunch Talk for Malaysia"), wants to set up a new country, continue or check on an existing Lunch Talk job, or sends a batch of tweaks, says "push to live" or says the images are uploaded.
argument-hint: <Country> [stage 0–4 | tweaks | push | status | audit] [— answers, approvals, tweak list]
---

# /serp-lt (was /lunch-talk until 2026-12-17)

Arguments: `$ARGUMENTS` — the country, an optional mode, and the user's answers (approvals, decisions, a numbered tweak
list). Treat every answer in them as given up front: don't ask again later.

1. `python3 -I shared/tools/job.py lunch-talks <Country>` (add `--tweaks` for a tweak session). **Every job session** (not only
   `tweaks`; user, 2026-12-04): first name and file this session as `CLAUDE.md` → *Sessions in the Claude app* says (`Lunch Talks Page · …`; a new country: create its sidebar section).
2. Read every file it lists in **one** batch of parallel reads, then follow `shared/PIPELINE.md` and
   `products/lunch-talks/LUNCH-TALK.md` (the agent-neutral rules; don't copy them here).
3. "The browser" is the built-in browser pane; the bridge is `preview_start` "kti-bridge" (`CLAUDE.md`).

Sample commands (fuller kickoffs in `products/lunch-talks/PROMPT.md`):
- `/serp-lt Malaysia — mock-ups are in templates/; use the defaults`
- `/serp-lt Malaysia — section map approved; 3: keep the mock-up's order`
- `/serp-lt Malaysia tweaks — 1. Hero: buttons side by side. 2. FAQ: answer 4 in two sentences. 3. …`
- `/serp-lt Malaysia — layout signed off`  ·  `/serp-lt Malaysia — images uploaded`
- `/serp-lt Malaysia push — push the draft to the live page` (new countries work on a draft page: `shared/PIPELINE.md` → Draft page and push)
