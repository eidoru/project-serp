---
name: contact-page
description: Build, continue, tweak, push or audit a Knowles Training Institute "Contact Us" page (the contact-us product) on any country's WordPress site (https://<country>.knowlesti.com/contact/ or /contact-us/, whichever the site menu links), from template images to a rebuilt page with our Forminator contact form, the country map and ChatGPT image prompts. The work is saved on a new draft page the agent creates; the live Contact page (and its old form) is backed up first and only replaced when the user says "push to live". Covers new-domain setup (Stage 0) with the contact form import and the real contact details, intake with the section map and SEO, building and saving the draft (Avada or Elementor sites), review tweaks, the push, the final photos, and read-only audits. Use when the user types /contact-page, asks for a Contact Us page or "contact page" for a country (e.g. "Contact page for <Country>"), wants to continue, check on or audit a Contact page job, or sends tweaks for it or says "push to live" for it. Not for the About Us page (that is /about-page).
argument-hint: <Country> [stage 0–4 | tweaks | push | status | audit] [— answers, approvals, tweak list, "push to live"]
---

# /contact-page

Arguments: `$ARGUMENTS` — the country, an optional mode, and the user's answers (approvals, decisions, a numbered tweak
list, "push to live"). Treat every answer in them as given up front: don't ask again later.

1. `python3 -I shared/tools/job.py contact-page <Country>` (`--tweaks` for a tweak list, `--audit` for an audit). It prints the session's
   title: first name and file the session (`.claude/sessions.md`).
2. Read every file it lists in **one** batch of parallel reads, then follow `shared/pipeline.md` and
   `products/contact-page/guide.md`.
3. Browser and bridge: `CLAUDE.md`. Every save goes to the draft page; the live page changes only on "push to live".
4. A phone, address or hours only from `DOMAIN.md` → Contact details: never a mock-up's.

Sample commands (fuller kickoffs in `products/contact-page/prompt.md`):
- `/contact-page <Country> — new job; mock-ups are in templates/; use the defaults`
- `/contact-page <Country> — section map approved`
- `/contact-page <Country> tweaks — 1. Hero: … 2. Enquiry: … 3. …`
- `/contact-page <Country> push — push the draft to the live page`  ·  `/contact-page <Country> — images uploaded`
