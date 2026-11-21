# Lunch Talks — Template-to-Web-Page Workflow

**This is the entry point for any AI agent** working in this folder (Claude Code, Codex, Cursor, Copilot,
Gemini CLI or another). Agents that read `AGENTS.md` load it automatically. Claude Code loads it through `CLAUDE.md`.
The details live in the files it links to.

**To start or continue a job, follow [`LUNCH-TALK.md`](LUNCH-TALK.md).** It works out the step from the files on
disk and lists what to read for that step.

**What a finished page looks like:** [`../_shared/VISUAL-PATTERNS.md`](../_shared/VISUAL-PATTERNS.md) (the family look of
all live Lunch Talk and Customized pages, with reference screenshots): the visual language only, not the contents, and not a strict guide. Read it at Step 1 and in review. The
rules files and the domain's `DESIGN.md` win where they differ.

## Words used in these files
- **"Claude"** in the rules and logs means **whichever AI agent is running the job** (the files were first written
  with Claude). **"Team Claude SOP"** is the name of a document, not an agent.
- **"The browser"** means the one browser this agent drives for the job (see *What the agent needs*). Older notes
  call it "the built-in browser" or "the pane", which is Claude's in-app browser.
- **"Session"** means one conversation with the agent. Start a fresh one for each page (`rules/token-saving.md`).

## What the agent needs
| Need | Why |
|---|---|
| Read and write files in this folder **and `../_shared/`**, run `python3` | `build-page.py`, `tools/*.py`, the new-country pipeline (`../_shared/NEW-COUNTRY.md`) |
| **See images** | the templates are PNG mock-ups, read for design |
| **A browser the user is signed in to** (wp-admin of the domain) that the agent can open pages in, read, and **run JavaScript in the page** | building in the Avada editor, `tools/lt-browser-helpers.js`, compact JSON checks |
| Screenshots at set widths (only when the look itself is the question) | review |
| Network access for `tools/make-map-data.py` (geoBoundaries, OpenStreetMap Nominatim) | the §9 map, once per domain |

Use **one** browser for the whole job, and never a second editor on the same post (`rules/wordpress-rules.md` →
One editor only). An agent without a browser that can run page JavaScript can still do Steps 1 and 4 (section map,
image prompts) but not the build: say so and stop rather than improvise another way of saving the page.

## What this project is
We turn **template images** (full-page design mockups) of a Knowles Training Institute
"Lunch Talk" page into a **working web page** on that country's WordPress site.

- **The agent:** reads the templates, builds the page **directly on the staging post** with
  **stand-in Media Library images**, and writes
  the **image prompts** that tell ChatGPT what to generate and where each image goes.
- **ChatGPT (third party):** generates the images.
- **User:** approves each stage, uploads images, and has the final say before anything goes live.

## Folder layout
```
Lunch Talks/
├── AGENTS.md               ← this file: the entry point for every agent
├── LUNCH-TALK.md           ← how to run a job: find the step, what to read, where to stop (any country)
├── CLAUDE.md               ← Claude Code only: loads this file + Claude-specific notes
├── .claude/skills/lunch-talk/SKILL.md ← Claude's `/lunch-talk <Country>` command (points to LUNCH-TALK.md)
├── PROMPT.md               ← the optimized kickoff prompt to start a new job
├── WORKFLOW.md             ← the step-by-step pipeline (Steps 0–7)
├── DOMAIN-TEMPLATE.md      ← copy into a new domain folder as DOMAIN.md
├── tools/                  ← mkdiff.py, pack.py, lt-browser-helpers.js (paste + preview in one call),
│                             make-map-data.py (§9 map data for any country),
│                             new-country.py (Step 0: `new` / `check <Country>`, shortcut to ../_shared/)
├── rules/
│   ├── token-saving.md     ← how to keep a job cheap (read before Step 2)
│   ├── fidelity.md         ← how close to the template: keep the soul, simplify the rest
│   ├── lunch-talk-checklist.md ← WHAT every Lunch Talk page must contain (13 sections, from SOP)
│   ├── design-rules.md     ← how every page must behave (from SOP + user)
│   ├── layout-rules.md     ← how to translate templates → HTML
│   ├── wordpress-rules.md  ← WordPress/Avada, Forminator, saving, SEO
│   ├── image-prompt-rules.md ← how to write ChatGPT image prompts
│   ├── forminator-form.md  ← the Lunch Talk enquiry form + email notification + test values
│   ├── footer.md           ← the global footer used on all Lunch Talks
│   ├── svg-style-guide.md  ← SVG-style cards (only on explicit request)
│   └── reference/          ← user's reference images (footer, form, email, SVG styles) + Seychelles form CSS
└── countries/              ← all country sites live here, apart from rules/ and tools/
    └── <Domain>/           ← one folder per country site, e.g. countries/Qatar/
        ├── DOMAIN.md           ← URLs, staging post ID, site setup, first-page decisions for that domain
        ├── DESIGN.md           ← that domain's look (Qatar's is the model); other domains don't copy it
        ├── map-config.json     ← map inputs (iso codes, regions, places) for tools/make-map-data.py
        ├── <country>-map.json  ← accurate map data it produces
        └── <talk-slug>/        ← one folder per Lunch Talk, named after the staging topic (see WORKFLOW.md)
            ├── build-page.py       ← builds the page → staging-copy.html
            ├── staging-copy.html   ← exact HTML last pasted into the staging post
            ├── section-map.md      ← the 13 sections mapped to the templates (approved before any HTML)
            ├── image-prompts.md    ← all ChatGPT prompts in one file
            ├── review-notes.md     ← template vs page: matches / differs on purpose / needs fix
            ├── audit-log.md        ← what was done in the job
            ├── retro.md            ← 3–5 lines: what was slow, what broke, what to change
            ├── templates/          ← template-1.png, template-2.png… (design only; no spaces in names)
            ├── images/             ← final ChatGPT images (.webp), as uploaded to the Media Library
            └── backups/            ← backup-<date>.html: staging post content before each overwrite
```
Keep the talk folder's top level for working files; images, templates and backups go in their
subfolders. Country folders always go under `countries/`, never in the project root (user, 2026-11-19).

## Sources and which one wins
1. **The user's direct instructions** (recorded in the rules files with dates).
2. **Team Claude SOP** (Google Doc, *read-only, never edit it*, even though the link grants
   Editor): https://docs.google.com/document/d/1RIN_QgO4bSVYdOU2YMimmK69DHTc0Q9fjqzuZxkLYuc
   Relevant tabs: Forms, Design Rules (All Pages), Lunch Talk Page, Images, ChatGPT Guide, SVG
   Style Guide, Token-Saving Guide. Already distilled into `rules/`. Re-read it only if the
   user says it changed.
3. **Template images** decide layout and look, within the rules above. **Design only.**

## Where the content comes from (user, 2026-11-18)
- **The staging post's own content is the basis**, not the template. Templates show another talk's
  title and copy (e.g. Qatar's templates say "Active Listening"). **Ignore the template's topic and text.**
- The topic, H1, copy, framework, objectives and examples all come from the staging post
  (Qatar: *10 Ways To Overcome A Fear Of Networking Lunch Talk*). They are reshaped into the
  13 checklist sections. Where the staging post has no content for a required item, write it for that
  same topic. FAQ answers still come from KTI's published FAQ info.
- Image prompts show the **staging topic** (e.g. networking scenes), not the template's subject.

## Non-negotiable rules
1. **Soul and essence, not a copy.** Capture the template's feel (palette, type, header pattern,
   section layout, icon style, a signature motif). Simplify anything tedious, as the Seychelles page
   did (see `rules/fidelity.md`). Content must meet `rules/lunch-talk-checklist.md`, and behaviour must
   follow `rules/design-rules.md`.
2. **No generated images. Build straight on staging.** The page is written directly into the
   staging post, with no separate local preview. Photo slots (`IMG-01`…) use **existing Media Library
   images as stand-ins** until ChatGPT's images arrive. Icons are inline SVG (see layout-rules).
3. **Staging page only.** All edits go to the domain's staging post (the
   "10 Ways To Overcome A Fear Of Networking Lunch Talk" page). Its post ID is
   **different on every domain**, so always read it from `countries/<Domain>/DOMAIN.md`.
4. **Never Update or Publish unless the user explicitly asks, each time.** The staging page is public.
   The agent makes the changes in the editor and leaves them for the user to check in the preview.
   If asked to Update, check the live page right after (WORKFLOW Step 6). (See `rules/wordpress-rules.md` → Saving.)
5. **Sections only.** Do not build the logo / menu bar shown at the top of templates. The theme
   provides it. Start at the first numbered section.
6. **Email:** always use **contact@knowlesti.sg**, whatever email the template shows (template
   emails are known to be wrong).
7. **Forms:** use **Forminator** (company default), styled to look like the template.
   Never WPForms.
8. **Rules grow over time.** When the user gives a new rule or correction, add it right away (with the date):
   behaviour/structure that should carry to every domain → `rules/*.md`; a domain's look → `countries/<Domain>/DESIGN.md`.
   Don't keep it only in chat, and don't keep it in an agent's private memory or settings: the files are what
   every agent shares.
9. **Browser:** one browser for the whole job, signed in by the user (see *What the agent needs*). Each agent's
   own file names which one (Claude: `CLAUDE.md`).
10. **Never enter secrets.** reCAPTCHA keys, passwords and 2FA/recovery codes are always entered by
    the user.
11. **Save tokens:** all image prompts go in one `.md` file. Do tweaks in batches (the user
    sends 3+ changes in one message, and the agent applies them in one pass).
12. **Setup sessions stay read-only.** When the user says a session is for setting up the
    workflow, change nothing on the website. Only the workflow files are edited.
