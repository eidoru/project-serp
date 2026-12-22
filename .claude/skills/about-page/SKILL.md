---
name: about-page
description: Build, continue, tweak, push or audit a Knowles Training Institute "About Us" page (the about-us product) on any country's WordPress site (https://<country>.knowlesti.com/about-us/; /about/ redirects there), from template images to a rebuilt page with ChatGPT image prompts. The work is saved on a new draft page the agent creates; the live About page is backed up first and only replaced when the user says "push to live". Covers new-domain setup (Stage 0), intake with the section map, company facts and SEO, building and saving the draft (Avada or Elementor sites), review tweaks, the push, the final photos, and read-only audits. The page has no form: its buttons go to the Contact page. Use when the user types /about-page, asks for an About Us page or "about page" for a country (e.g. "About Us page for <Country>"), wants to continue, check on or audit an About page job, or sends tweaks for it or says "push to live" for it. Not for the Contact Us page (that is /contact-page).
argument-hint: <Country> [stage 0–4 | tweaks | push | status | audit] [— answers, approvals, tweak list, "push to live"]
---

# /about-page

Arguments: `$ARGUMENTS` — the country, an optional mode, and the user's answers (approvals, decisions, a numbered tweak
list, "push to live"). Treat every answer in them as given up front: don't ask again later.

1. `python3 -I shared/tools/job.py about-page <Country>` (`--tweaks` for a tweak list, `--audit` for an audit). It prints the session's
   title: first name and file the session (`.claude/sessions.md`).
2. Read every file it lists in **one** batch of parallel reads, then follow `shared/pipeline.md` and
   `products/about-page/guide.md`.
3. Browser and bridge: `CLAUDE.md`. Every save goes to the draft page; the live page changes only on "push to live".
4. Facts only from the guide's *Facts KTI publishes*, the live page or the user: never a mock-up's statistics.

Sample commands (fuller kickoffs in `products/about-page/prompt.md`):
- `/about-page <Country> — new job; mock-ups are in templates/; use the defaults`
- `/about-page <Country> — section map approved`
- `/about-page <Country> tweaks — 1. Hero: … 2. Story: … 3. …`
- `/about-page <Country> push — push the draft to the live page`  ·  `/about-page <Country> — images uploaded`
