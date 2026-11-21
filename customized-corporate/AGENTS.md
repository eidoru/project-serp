# Customized Training Courses — Template-to-Web-Page Workflow

**This is the entry point for any AI agent** working in this folder (Claude Code, Codex, Cursor, Copilot,
Gemini CLI or another). Agents that read `AGENTS.md` load it automatically; Claude Code loads it through `CLAUDE.md`.
The details live in the files it links to.

**To start or continue a job, follow [`CUSTOMIZED-PAGE.md`](CUSTOMIZED-PAGE.md).** It works out the step from the
files on disk and lists what to read for that step. Trigger phrase for any agent:
`Customized page job: <Country> [step 0–8 | tweaks | status | audit]` (Claude Code: `/customized-page <Country>`).

**What a finished page looks like:** [`../_shared/VISUAL-PATTERNS.md`](../_shared/VISUAL-PATTERNS.md) (the family look of
all live Customized and Lunch Talk pages, with reference screenshots): the visual language only, not the contents, and not a strict guide. Read it at Step 1 and in review. The
rules files and the domain's `DESIGN.md` win where they differ.

## Words used in these files
- **"Claude"** in the rules and logs means **whichever AI agent is running the job** (the files were first written
  with Claude). **"Team Claude SOP"** is the name of a document, not an agent.
- **"The browser"** means the one browser this agent drives for the job (see *What the agent needs*). Older notes
  call it "the built-in browser" or "the pane", which is Claude's in-app browser.
- **"Session"** means one conversation with the agent. Start a fresh one for each page.

## What the agent needs
| Need | Why |
|---|---|
| Read and write files in this folder, **`../Lunch Talks/`** and **`../_shared/`**, run `python3` | `build-page.py`, shared rules and `tools/`, the new-country pipeline (`../_shared/NEW-COUNTRY.md`) |
| **See images** | the templates are PNG mock-ups, read for design **and** copy |
| **A browser the user is signed in to** (wp-admin of the domain) that the agent can open pages in, read, and **run JavaScript in the page** | building in the Avada editor, `tools/ct-browser-helpers.js`, `../Lunch Talks/tools/lt-browser-helpers.js`, REST checks |
| Screenshots at set widths (only when the look itself is the question) | review |
| Network access for `../Lunch Talks/tools/make-map-data.py` (geoBoundaries, OpenStreetMap Nominatim) | the locations map, once per domain |

Use **one** browser for the whole job, and never a second editor on the same page. An agent without a browser that
can run page JavaScript can still do Step 1 (section map) and Step 5 (image prompts) but not the build: say so and
stop rather than improvise another way of saving the page.

## What this project is
We turn **template images** (full-page design mockups) of a Knowles Training Institute (KTI)
**"Customized Corporate Training in <Country>"** page into a **working web page** on that country's
WordPress site. It is the sister project of `../Lunch Talks/`: **the templating work is the same**,
but there are four big differences (user, 2026-11-19):

| | Lunch Talks | **Customized Training (this project)** |
|---|---|---|
| Content basis | the existing staging post | **the user's checklist** (`rules/customized-checklist.md`), with the template's copy for anything it leaves open (there is no existing page) |
| Where we build | an existing, published staging post | **a brand-new page** that the agent creates, guided by the user |
| Saving | Preview Changes on a published page | the new page stays a **Draft**; the agent only saves a draft / preview, **never Publish** |
| Checklist | `../Lunch Talks/rules/lunch-talk-checklist.md` (SOP, 13 sections) | `rules/customized-checklist.md` (user, 12 sections) |

- **The agent:** reads the templates (design **and** copy), builds the page in a new draft with **stand-in Media
  Library images**, and writes the **image prompts** for ChatGPT.
- **ChatGPT (third party):** generates the images.
- **User:** guides page creation, approves each stage, uploads images, and publishes.

## Folder layout
```
Customized Training Courses/
├── AGENTS.md               ← this file: the entry point for every agent
├── CUSTOMIZED-PAGE.md      ← how to run a job: find the step, what to read, where to stop (any country, any agent)
├── CLAUDE.md               ← Claude Code only: loads this file + Claude-specific notes
├── .claude/skills/customized-page/SKILL.md ← Claude's `/customized-page <Country>` (points to CUSTOMIZED-PAGE.md)
├── PROMPT.md               ← kickoff prompts (new domain, new page, tweaks)
├── WORKFLOW.md             ← the step-by-step pipeline (Steps 0–8)
├── DOMAIN-TEMPLATE.md      ← copy into countries/<Country>/ as DOMAIN.md (incl. first-page decisions)
├── tools/
│   ├── ct-browser-helpers.js   ← Save Draft (refuses on a published page) + the final-sweep check
│   └── new-country.py          ← Step 0: `new` / `check <Country>` (shortcut to ../_shared/)
├── rules/                  ← ONLY what differs from Lunch Talks
│   ├── deviations.md           ← Lunch Talks rule → Customized rule, one table (read this first)
│   ├── content-rules.md        ← transcribe, correct, stay honest
│   ├── customized-checklist.md ← WHAT every Customized page must contain (12 sections) + styling rules
│   └── forminator-form.md      ← the Customized enquiry form + email notification
└── countries/<Country>/
    ├── DOMAIN.md           ← URLs, page ID, site setup, first-page decisions for that domain
    ├── DESIGN.md           ← that domain's look (from its templates)
    ├── map-config.json + <country>-map.json ← map inputs and the accurate map data
    └── customized-corporate-training/
        ├── build-page.py       ← builds the page → page-copy.html
        ├── page-copy.html      ← exact HTML last saved into the page
        ├── section-map.md      ← template sections → checklist sections, with the transcribed copy
        ├── image-prompts.md    ← all ChatGPT prompts in one file
        ├── review-notes.md · audit-log.md · retro.md
        ├── templates/          ← template-1.png, template-2.png… (design AND copy; no spaces in names)
        ├── images/             ← final ChatGPT images (.webp)
        └── backups/            ← backup-<date>[b,c…].html before each overwrite of a saved page
```

## Shared rules (read them from Lunch Talks, don't copy them)
Everything not overridden in `rules/deviations.md` comes from `../Lunch Talks/`:
- `rules/fidelity.md` (soul and essence, ~4 photos) · `rules/design-rules.md` (D1–D12, U1–U18)
- `rules/layout-rules.md` (slots `IMG-xx`, stand-ins, icons, maps) · `rules/wordpress-rules.md` (Avada, pasting, Yoast)
- `rules/image-prompt-rules.md` · `rules/token-saving.md` · `rules/footer.md` (the global footer)
- `tools/` (`pack.py`, `mkdiff.py`, `lt-browser-helpers.js`, `make-map-data.py`)
- **Reference builds:** `countries/Pakistan/customized-corporate-training/build-page.py` (this project, the first
  finished Customized page) and `../Lunch Talks/countries/Qatar/fear-of-networking/build-page.py`. Copy the
  technique (container queries, D11 photo hiding, subgrid cards, accordion), **never another domain's look**.

## Sources and which one wins
1. **The user's direct instructions** (recorded in `rules/` or `DESIGN.md` with dates).
2. **This project's `rules/`**, then **`../Lunch Talks/rules/`** where this project says nothing.
3. **Team Claude SOP** (Google Doc, read-only, never edit):
   https://docs.google.com/document/d/1RIN_QgO4bSVYdOU2YMimmK69DHTc0Q9fjqzuZxkLYuc (distilled into Lunch Talks `rules/`).
4. **Template images**: layout and look, plus copy wherever the checklist leaves it open.

## Non-negotiable rules
1. **Checklist = content, template = look.** `rules/customized-checklist.md` sets what every section contains.
   Transcribe the template's copy for anything the checklist leaves open, then correct it (`rules/content-rules.md`):
   typos, garbled AI text, wrong cities/emails/years, rule breaks (FAQ → 10).
2. **Never invent proof.** No made-up testimonials, client names, ratings, statistics or certifications
   (`content-rules.md` → Honesty). Real reviews are quoted word for word.
3. **New page, draft only.** The agent creates the page at `wp-admin/post-new.php?post_type=page`, records its
   post ID in `DOMAIN.md`, and saves it **only as a Draft / Preview**. **Never Publish, Schedule, or change
   Visibility.** The user publishes. After it is published, the Lunch Talks rule applies (Preview Changes only,
   the user clicks Update).
4. **Soul and essence, not a copy** (`../Lunch Talks/rules/fidelity.md`). Simplify tedious parts
   (e.g. 8 photo topic cards → icon cards).
5. **Stand-in images only.** Photo slots (`IMG-01`…) use existing Media Library images until ChatGPT's arrive.
6. **Sections only.** No logo / menu top bar (theme provides it).
7. **Email:** always **contact@knowlesti.sg**.
8. **Forms:** Forminator, the Nigeria Customized form (`rules/forminator-form.md`). Never WPForms.
9. **Browser:** one browser for the whole job, signed in by the user (see *What the agent needs*). Each agent's own
   file names which one (Claude: `CLAUDE.md`).
10. **Never enter secrets.** Passwords, reCAPTCHA keys and 2FA/recovery codes are always entered by the user.
11. **Rules grow over time.** New rule or correction → add it right away with the date: carries to every
    domain → `rules/*.md`; a domain's look → `countries/<Country>/DESIGN.md`; a site fact → `DOMAIN.md`.
    Never only in chat or in an agent's private memory or settings: the files are what every agent shares.
12. **Save tokens:** one session per page; all image prompts in one file; tweaks in one numbered list.
13. **Setup sessions stay read-only** on the website when the user says so. So do audits.
