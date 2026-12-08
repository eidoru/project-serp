---
name: contact-page
description: Build, continue, tweak, push or audit a Knowles Training Institute "Contact Us" page (the contact-us product) on any country's WordPress site (https://<country>.knowlesti.com/contact/ or /contact-us/, whichever the site menu links), from template images to a rebuilt page with our Forminator contact form, the country map and ChatGPT image prompts. The work is saved on a new draft page the agent creates; the live Contact page (and its old form) is backed up first and only replaced when the user says "push to live". Covers new-domain setup (Stage 0) with the contact form import and the real contact details, intake with the section map and SEO, building and saving the draft (Avada or Elementor sites), review tweaks, the push, the final photos, and read-only audits. Use when the user types /contact-page, asks for a Contact Us page or "contact page" for a country (e.g. "Contact page for Malaysia"), wants to continue, check on or audit a Contact page job, or sends tweaks for it or says "push to live" for it. Not for the About Us page (that is /about-page).
argument-hint: <Country> [stage 0–4 | tweaks | push | status | audit] [— answers, approvals, tweak list, "push to live"]
---

# /contact-page

Arguments: `$ARGUMENTS` — the country, an optional mode, and the user's answers (approvals, decisions, a numbered tweak
list, "push to live"). Treat every answer in them as given up front: don't ask again later.

1. `python3 -I shared/tools/job.py contact <Country>` (add `--tweaks` for a tweak session). **Every job session**: first
   name and file this session as `CLAUDE.md` → *Sessions in the Claude app* says (`Contact Us Page · …`; a new country:
   create its sidebar section).
2. Read every file it lists in **one** batch of parallel reads, then follow `shared/PIPELINE.md` and
   `products/contact-us/CONTACT-PAGE.md` (the agent-neutral rules; don't copy them here).
3. "The browser" is the built-in browser pane; the bridge is `preview_start` "kti-bridge" (`CLAUDE.md`).
4. Every save goes to the **draft page** (`DOMAIN.md` → Draft post ID). The live Contact page and its old form keep
   working until "push to live". Find the live page from the site menu's "Contact Us" link: `/contact/` can redirect to
   an unrelated page (Philippines, 2026-12-08).
5. A phone, address or hours only from `DOMAIN.md` → Contact details: never a mock-up's.

Sample commands (fuller kickoffs in `products/contact-us/PROMPT.md`):
- `/contact-page Malaysia — new job; mock-ups are in templates/; use the defaults`
- `/contact-page Malaysia — section map approved`
- `/contact-page Malaysia tweaks — 1. Hero: … 2. Enquiry: … 3. …`
- `/contact-page Malaysia push — push the draft to the live page`  ·  `/contact-page Malaysia — images uploaded`
