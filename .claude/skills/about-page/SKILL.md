---
name: about-page
description: Build, continue, tweak, push or audit a Knowles Training Institute "About Us" page (the about-us product) on any country's WordPress site (https://<country>.knowlesti.com/about-us/; /about/ redirects there), from template images to a rebuilt page with ChatGPT image prompts. The work is saved on a new draft page the agent creates; the live About page is backed up first and only replaced when the user says "push to live". Covers new-domain setup (Stage 0), intake with the section map, company facts and SEO, building and saving the draft (Avada or Elementor sites), review tweaks, the push, the final photos, and read-only audits. The page has no form: its buttons go to the Contact page. Use when the user types /about-page, asks for an About Us page or "about page" for a country (e.g. "About Us page for Malaysia"), wants to continue, check on or audit an About page job, or sends tweaks for it or says "push to live" for it. Not for the Contact Us page (that is /contact-page).
argument-hint: <Country> [stage 0–4 | tweaks | push | status | audit] [— answers, approvals, tweak list, "push to live"]
---

# /about-page

Arguments: `$ARGUMENTS` — the country, an optional mode, and the user's answers (approvals, decisions, a numbered tweak
list, "push to live"). Treat every answer in them as given up front: don't ask again later.

1. `python3 -I shared/tools/job.py about <Country>` (add `--tweaks` for a tweak session). **Every job session**: first
   name and file this session as `CLAUDE.md` → *Sessions in the Claude app* says (`About Us Page · …`; a new country:
   create its sidebar section).
2. Read every file it lists in **one** batch of parallel reads, then follow `shared/PIPELINE.md` and
   `products/about-us/ABOUT-PAGE.md` (the agent-neutral rules; don't copy them here).
3. "The browser" is the built-in browser pane; the bridge is `preview_start` "kti-bridge" (`CLAUDE.md`).
4. Every save goes to the **draft page** (`DOMAIN.md` → Draft post ID). The live About page changes only with "push to
   live". Find the live page from the site menu's "About Us" link, never from a guessed `/about/` redirect.
5. Facts only from `ABOUT-PAGE.md` → *Facts KTI publishes*, the live page or the user: never a mock-up's statistics.

Sample commands (fuller kickoffs in `products/about-us/PROMPT.md`):
- `/about-page Malaysia — new job; mock-ups are in templates/; use the defaults`
- `/about-page Malaysia — section map approved`
- `/about-page Malaysia tweaks — 1. Hero: … 2. Story: … 3. …`
- `/about-page Malaysia push — push the draft to the live page`  ·  `/about-page Malaysia — images uploaded`
