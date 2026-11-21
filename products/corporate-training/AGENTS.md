# Corporate Training Courses — Template-to-Web-Page Workflow

**This is the entry point for any AI agent** working in this folder (Claude Code, Codex, Cursor, Copilot,
Gemini CLI or another). Agents that read `AGENTS.md` load it automatically; Claude Code loads it through `CLAUDE.md`.
The details live in the files it links to.

**To start or continue a job, follow [`COURSE-PAGE.md`](COURSE-PAGE.md).** It works out the step from the files on
disk and lists what to read for that step. Trigger phrase for any agent:
`Course page job: <Country> <course-slug> [step 0–7 | tweaks | status | audit]` (Claude Code: `/course-page <Country> <course-slug>`).

**What a finished page looks like:** [`../_shared/VISUAL-PATTERNS.md`](../_shared/VISUAL-PATTERNS.md) (the family look of
the live Customized and Lunch Talk pages). It covers the visual language only, not the contents. Read it at Step 1 and
in review. The rules files and the domain's `DESIGN.md` win where they differ.

Scaffolded 2026-11-20 from the user's CTC checklist (*Course Page Template*, 28 sections, based on the UAE page
*21st Century Skills in the Workplace*, ae.knowlesti.com page 89481) and the Lunch Talks + Customized projects.
**No CTC page has been built yet.** Rules marked *(default, check on the first page)* are guesses to confirm.

## Words used in these files
- **"Claude"** in the rules and logs means **whichever AI agent is running the job**. **"Team Claude SOP"** is a document.
- **"CTC"** = Corporate Training Course, one page per course (e.g. *21st Century Skills in the Workplace Training
  Course in Pakistan*). A domain has many course pages; each one is a **course job**.
- **"The browser"** means the one browser this agent drives for the job (see *What the agent needs*).
- **"Session"** means one conversation with the agent. Start a fresh one for each course page.
- **Per course / Fixed / Per country**: the checklist's tags (`rules/course-checklist.md`). They decide which file the
  text lives in (see *Three content tiers*).

## What the agent needs
| Need | Why |
|---|---|
| Read and write files in this folder, **`../Lunch Talks/`**, **`../Customized Corporate Training/`** and **`../_shared/`**, run `python3` | the builder, shared rules and `tools/`, the new-country pipeline (`../_shared/NEW-COUNTRY.md`) |
| **See images** | the templates are PNG mock-ups, read for design **and** copy |
| **A browser the user is signed in to** (wp-admin of the domain) that can open pages, read them and **run JavaScript in the page** | pasting into the Avada editor, `tools/ctc-browser-helpers.js`, `../Lunch Talks/tools/lt-browser-helpers.js`, REST checks |
| Screenshots at set widths (only when the look itself is the question) | review |
| Network access for `../Lunch Talks/tools/make-map-data.py` | the locations map, once per domain |

Use **one** browser for the whole job, and never a second editor on the same page. An agent without a browser that
can run page JavaScript can still do Step 1 (section map + `course.json`) and Step 4 (image prompts) but not the build:
say so and stop.

## What this project is
We turn **template images** (full-page mock-ups) of a Knowles Training Institute (KTI) **course page** into a working
page on that country's WordPress site. It is the third sister project. The templating work is the same as Lunch Talks
and Customized; what differs (user, 2026-11-20):

| | Lunch Talks | Customized | **Corporate Training Courses (this project)** |
|---|---|---|---|
| Pages per domain | one staging post | one page | **many: one per course** |
| Content basis | the staging post | the user's checklist + template copy | **the user's checklist** (`rules/course-checklist.md`) + the existing course page's facts + template copy for gaps |
| Where we build | the existing staging post | a new Draft page | **each course's own live course page** (21st Century Skills = the domain's first, the *course staging page*), rebuilt in place (old content backed up first) |
| Saving | Preview Changes; the user clicks Update | Save Draft; the user publishes | **Preview Changes only; the user clicks Update** (user, 2026-11-20; overrides the checklist's "publish every update right away") |
| Sections | 13 | 12 | **28** (+ footer) |
| Form | Lunch Talk form | Nigeria Customized form | **the Nigeria Customized form** (user, 2026-11-20; overrides the checklist's SG form layout) |
| Photos | ~4 per page | ~3 per page | **one image library per domain**, reused on every course page (every checklist image is *per country*) |

- **The agent:** reads the templates (design **and** copy), writes the course content, builds the page with
  **stand-in Media Library images**, and writes the domain's **image prompts** for ChatGPT.
- **ChatGPT (third party):** generates the images.
- **User:** approves each stage, uploads images, and clicks **Update** on the course page.

**Pages (user, 2026-11-20):** every course is built on **its own live course page** on the domain. The first course of
every domain, **21st Century Skills in the Workplace**, is at `https://<country>.knowlesti.com/21st-century-skills-in-the-workplace-training-course-in-<country>/`
(the slug is the same on every domain except the country name; Pakistan: page **83811**), so Step 0 records it as the
domain's *course staging page*. Other courses are **not** staged there: each one's own page is found in its Step 1.
Post IDs differ per domain: read them from `DOMAIN.md`.

## Three content tiers (why this project is laid out differently)
A course page is long, and a domain may get dozens of them. Most of the text is the same on every course page, so it
is written once and reused:

| Tier (checklist tag) | Lives in | Written | Example |
|---|---|---|---|
| **Fixed** | `rules/fixed-content.json` (all domains) | once, on the first approved course page | the 6 reasons, the 4 formats, the agenda break times, 7 of the 10 FAQ answers |
| **Per country** | `countries/<Country>/DOMAIN.md` → *Per-country content*, `DESIGN.md`, the map JSON, the image library | once per domain (Step 0, Step 1 of its first course, Step 4) | prices + currency, national vision, key sectors, contact details, cities, reviews, photos |
| **Per course** | `countries/<Country>/<course-slug>/course.json` | every course (Step 1) | subtitle, outcomes, framework, 10 modules = agenda sessions, scenarios, 3 FAQ answers |

The builder is **one per domain** (`countries/<Country>/build-course.py <course-slug>`): it reads the three tiers and
writes `<course-slug>/page-copy.html`. The second course on a domain is mostly a new `course.json`.
`tools/check-course.py` checks a `course.json` against the checklist counts before any HTML is built.

## Folder layout
```
Corporate Training Courses/
├── AGENTS.md               ← this file: the entry point for every agent
├── COURSE-PAGE.md          ← how to run a job: find the step, what to read, where to stop
├── CLAUDE.md               ← Claude Code only: loads this file + Claude-specific notes
├── .claude/skills/course-page/SKILL.md ← Claude's `/course-page <Country> <course-slug>`
├── PROMPT.md               ← kickoff prompts (new domain, new course, tweaks)
├── WORKFLOW.md             ← the step-by-step pipeline (Steps 0–7)
├── DOMAIN-TEMPLATE.md      ← becomes countries/<Country>/DOMAIN.md (site facts, per-country content, decisions, course pages)
├── course-template.json    ← copied to <course-slug>/course.json in Step 1 (every per-course field)
├── tools/
│   ├── ctc-browser-helpers.js  ← status, backup and final-sweep check for course pages (saving uses the Lunch Talks helpers)
│   ├── check-course.py         ← checks a course.json against the checklist (counts, agenda = modules, SEO lengths)
│   ├── unpack.py               ← writes a ctcBackup() result to backups/ (reverse of ../Lunch Talks/tools/pack.py)
│   └── new-country.py          ← Step 0: `new` / `check <Country>` (shortcut to ../_shared/)
├── rules/                  ← ONLY what differs from Lunch Talks / Customized
│   ├── deviations.md           ← Lunch Talks / Customized rule → course rule, one table (read this first)
│   ├── course-checklist.md     ← WHAT every course page must contain (28 sections) + SEO and final checks
│   ├── content-rules.md        ← where each text comes from, transcribe + correct, never invent proof or prices
│   ├── fixed-content.json      ← the Fixed text (data the builders read), written once, reused on every course page
│   └── forminator-form.md      ← the course enquiry form (Nigeria form) + email notification
└── countries/<Country>/
    ├── DOMAIN.md           ← site facts, per-country content, first-page decisions, Course pages table (one row per course)
    ├── DESIGN.md           ← that domain's look for course pages (from its first course's templates)
    ├── build-course.py     ← the domain's builder (written on its first course, Step 2)
    ├── map-config.json + <country>-map.json ← map inputs and the accurate map data
    ├── image-prompts.md    ← the domain's ChatGPT prompts (one file, every IMG slot)
    ├── images/             ← the domain's final images (.webp), reused on every course page
    └── <course-slug>/      ← one folder per course, e.g. 21st-century-skills/
        ├── course.json         ← the per-course content (Step 1)
        ├── section-map.md      ← template sections → checklist sections, transcribed copy, corrections, approval
        ├── page-copy.html      ← exact HTML last pasted into the course page
        ├── review-notes.md · audit-log.md · retro.md
        ├── templates/          ← template-1.png… (design AND copy; no spaces in names)
        └── backups/            ← the old course page content + backup-<date>[b,c…].html before each overwrite
```

## Shared rules (read them from the sister projects, don't copy them)
Everything not overridden in `rules/deviations.md` comes from `../Lunch Talks/rules/`:
- `fidelity.md` (soul and essence) · `design-rules.md` (D1–D12, U1–U18) · `layout-rules.md` (slots `IMG-xx`, stand-ins,
  icons, maps) · `wordpress-rules.md` (Avada, pasting, saving, Yoast) · `image-prompt-rules.md` · `token-saving.md` ·
  `footer.md` (the global footer)
- From `../Customized Corporate Training/rules/`: `customized-checklist.md` → *Styling rules from the Pakistan review*
  (blockquote reset, subgrid card rows, equal FAQ rows, theme `ul` and H2 specificity) and → *Photos* (prompt ratios,
  people framed close); `forminator-form.md` (the Nigeria form).
- Tools: `../Lunch Talks/tools/` (`pack.py`, `mkdiff.py`, `lt-browser-helpers.js`, `make-map-data.py`).
- **Reference builds:** `../Customized Corporate Training/countries/Pakistan/customized-corporate-training/build-page.py`
  (same domain, same section techniques: hero, map, reviews, FAQ, footer) and
  `../Lunch Talks/countries/Qatar/fear-of-networking/build-page.py`. Copy the technique, **never another domain's look**.

## Sources and which one wins
1. **The user's direct instructions** (recorded in `rules/`, `DESIGN.md` or `DOMAIN.md` with dates).
2. **This project's `rules/`**, then the sister projects' rules where this project says nothing.
3. **The checklist** (`rules/course-checklist.md`): what every section contains.
4. **The existing course page** (its course facts: modules, outcomes, audience) and **the template images** (layout,
   look, and copy wherever the checklist leaves it open).
5. **Team Claude SOP** (Google Doc, read-only, never edit): https://docs.google.com/document/d/1RIN_QgO4bSVYdOU2YMimmK69DHTc0Q9fjqzuZxkLYuc

## Non-negotiable rules
1. **Checklist = content, template = look.** Every section has the content `rules/course-checklist.md` lists. Template
   copy fills what the checklist leaves open, corrected (`rules/content-rules.md`).
2. **Never invent proof or prices.** No made-up testimonials, client names, ratings, statistics, certifications or
   prices. Reviews are real and quoted word for word; prices come from `DOMAIN.md` (the user's or the site's figures).
3. **Each course's own page, Preview Changes only.** A course's drafts go on its own live course page (21st Century
   Skills: the course staging page; IDs in `DOMAIN.md`). Back up the page's content before the first paste
   (`backups/`). Save with **Preview Changes** (`ltApply` / `ltPreview`). **Never click Update or Publish, and never
   change Visibility or the slug.** The user clicks Update. Delete old page content only when the user asks.
4. **Soul and essence, not a copy** (`../Lunch Talks/rules/fidelity.md`). 28 sections is long: simplify tedious parts.
5. **Stand-in images only** until the domain's image library is uploaded (`IMG-xx` slots).
6. **Sections only.** No logo / menu top bar (the theme provides it).
7. **Email:** always **contact@knowlesti.sg** (checklist §28's contact details come from the domain's Contact Us page).
8. **Forms:** Forminator, the Nigeria form (`rules/forminator-form.md`). Never WPForms.
9. **Browser:** one browser for the whole job, signed in by the user. Each agent's own file names which one.
10. **Never enter secrets.** Passwords, reCAPTCHA keys and 2FA/recovery codes are always entered by the user.
11. **Rules grow over time.** New rule or correction → add it right away with the date: every domain → `rules/*.md`;
    fixed text → `rules/fixed-content.json`; a domain's look → `countries/<Country>/DESIGN.md`; a site fact or per-country
    text → `DOMAIN.md`. Never only in chat or in an agent's private memory.
12. **Save tokens:** one session per course page; one image-prompt file per domain; tweaks in one numbered list.
13. **Setup and audit sessions stay read-only** on the website.
