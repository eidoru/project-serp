# Knowles Training Institute — page building (all products)

**This is the entry point for any AI agent** (Claude Code, Codex, Cursor, Copilot, Gemini CLI or another). Agents that
read `AGENTS.md` load it automatically; Claude Code loads it through `CLAUDE.md`. **Sessions start here, at the project
root, and every path in every file is written from here.**

## Start a job
| Product | Job guide | Trigger (any agent) | Claude Code |
|---|---|---|---|
| Lunch Talks | `products/lunch-talks/LUNCH-TALK.md` | `Lunch Talk job: <Country> [stage 0–4 \| tweaks \| push \| status \| audit] [answers]` | `/serp-lt <Country> …` |
| Customized Corporate Training | `products/customized-corporate/CUSTOMIZED-PAGE.md` | `Customized page job: <Country> […]` | `/serp-cc <Country> …` |
| Corporate Training Courses | `products/corporate-training/COURSE-PAGE.md` | `Course page job: <Country> […]` | `/serp-ct <Country> …` |
| Leadership mother page (*motherpages-leadership*) | `products/motherpages-leadership/LEADERSHIP-PAGE.md` | `Leadership page job: <Country> [stage 0–4 \| tweaks \| push \| status \| audit] [answers]` | `/mp-leadership <Country> …` |
| Corporate mother page (*motherpages-corporate*: the corporate training courses hub, no mock-ups) | `products/motherpages-corporate/CORPORATE-PAGE.md` | `Corporate page job: <Country> [stage 0–4 \| tweaks \| push \| status \| audit] [answers]` | `/mp-corporate <Country> …` |
| Lunch mother page (*motherpages-lunch*: the lunch talks hub; mock-ups of its own since 2026-12-08, before: the leadership page's structure in a theme of its own) | `products/motherpages-lunch/LUNCH-MOTHER-PAGE.md` | `Lunch mother page job: <Country> [stage 0–4 \| tweaks \| push \| status \| audit] [answers]` | `/mp-lunch <Country> …` |
| About Us page (*about-us*: the domain's company page, `/about-us/`; no form) | `products/about-us/ABOUT-PAGE.md` | `About page job: <Country> [stage 0–4 \| tweaks \| push \| status \| audit] [answers]` | `/about-page <Country> …` |
| Contact Us page (*contact-us*: the domain's contact page, `/contact/` or `/contact-us/`) | `products/contact-us/CONTACT-PAGE.md` | `Contact page job: <Country> [stage 0–4 \| tweaks \| push \| status \| audit] [answers]` | `/contact-page <Country> …` |
| **All three child pages of a country** (the Lunch Talk, Customized and course pages; one change list) | `shared/PIPELINE.md` → All three child pages at once | `All child pages job: <Country> [tweaks \| status \| audit] [list]` | `/serp-all <Country> …` |
| **All three mother pages of a country** (one change list) | `shared/PIPELINE.md` → All three mother pages at once | `All mother pages job: <Country> [tweaks \| status \| audit] [list]` | `/mp-all <Country> …` |

The Claude Code commands were renamed on 2026-12-17 (user): `/serp-lt` `/serp-cc` `/serp-ct` `/serp-all` were `/lunch-talk`
`/customized-page` `/course-page` `/all-childpages`; `/mp-leadership` `/mp-corporate` `/mp-lunch` `/mp-all` were
`/motherpages-leadership` `/motherpages-corporate` `/motherpages-lunch` `/all-motherpages`. Older logs keep the old names.

Every job runs as **`shared/PIPELINE.md`** says. First call: `python3 -I shared/tools/job.py <product> <Country>`: it
finds the stage from the files and lists what to read. Kickoff prompts that give every answer up front (so the agent asks
nothing later): `products/<product>/PROMPT.md`. A new country starts with Stage 0: `shared/NEW-COUNTRY.md`.

## What this project is
We turn **template images** (full-page design mock-ups) of a KTI page into a **working page** on that country's
WordPress site (`https://<country>.knowlesti.com/`). One site holds all three products.
- **The agent:** reads the mock-ups, builds the page with stand-in Media Library photos, **saves every change straight to
  the site** (user, 2026-11-26) on a new **draft page**, pushes it to the live page on the user's word (2026-12-02), writes the image prompts, and puts the final photos in.
- **ChatGPT (third party):** generates the images and saves them as `.webp` into the page's `images/` folder (rule 11).
- **User:** answers in the job commands, approves each checkpoint, uploads the images to the Media Library, says when the
  draft page is pushed to the live page (or published), and tests the enquiry forms themself, outside the runs.

## The stages (the same for every product)
0 set up country · 1 read mock-ups (section map + SEO) · 2 build and save · 3 review and tweaks · 4 photos (last).
Each ends with a **checkpoint**; the user's answer comes with the next session's command. Detail: `shared/PIPELINE.md`.

## Folder layout
```
AGENTS.md  CLAUDE.md  .claude/ (skills, launch.json)   ← entry points
shared/
├── PIPELINE.md        ← how every job runs: stages, sessions, saving, the bridge, checks, token rules
├── NEW-COUNTRY.md     ← Stage 0 for every product
├── DOMAIN-TEMPLATE.md ← becomes countries/<Country>/DOMAIN.md
├── domains.md         ← every domain and its page builder (old = Avada, new = Elementor)
├── ideas.md           ← "next time" ideas, with a status
├── VISUAL-PATTERNS.md ← the family look of the live pages (reference only)
├── FORM-TEST.md       ← the user's own form-test values (agents don't read it)
├── rules/             ← design, layout, content, fidelity, footer, forms, image prompts, WordPress, SVG styles
├── icons/             ← SVG Style D icon library for every product: icon files, gallery, index (see its README)
├── tools/             ← job.py, bridge.py, kti-browser.js, new-country.py, the builders' modules, the checkers
└── archive/           ← finished project documents
products/<product>/    ← lunch-talks · customized-corporate · corporate-training · motherpages-leadership · motherpages-corporate
                          · motherpages-lunch · about-us · contact-us (2026-12-08)
├── <JOB>.md           ← this product's specifics: page, words, defaults, stage notes
├── PROMPT.md          ← kickoff prompts for the user
├── rules/             ← the checklist (and fixed words: fixed-content.json for courses)
└── tools/             ← the starter builder
countries/<Country>/   ← spaces → hyphens (Saudi-Arabia)
├── DOMAIN.md          ← site facts: a country part + one part per product (with its Status row)
├── map/               ← map-config.json + <country>-map.json: ONE map for every product
└── <product>/         ← DESIGN.md · build-page.py · live-page.html (the page before the job) · templates/ ·
                          images/ · image-prompts.md · section-map.md · review-notes.md · audit-log.md · retro.md
```
One page per product per country. There is no local copy of a page: after the first save, the website (and its
revisions) is the only copy.

## Words used in these files
- **"Claude"** in older rules and logs means whichever AI agent runs the job. **"Team Claude SOP"** is a document.
- **"The browser"** is the one browser this agent drives for the job (Claude: the built-in browser pane).
- **"Child pages"** = the Lunch Talk, Customized and course pages: the single pages, as against the **mother pages**
  (the hubs) (user, 2026-12-08).
- **"Session"** = one conversation with the agent. **"Stage"** = a step of the pipeline (older logs: "step"; old stage
  numbers 0–8 in dated logs are history).
- `C` = `countries/<Country>/` · `P` = `countries/<Country>/<product>/`.

## What the agent needs
| Need | Why |
|---|---|
| Read and write files here, run `python3` (and `node --check` for the browser helper) | builders, tools |
| **See images** | the mock-ups are PNG files |
| **A browser the user is signed in to** (the domain's wp-admin) that can run JavaScript in the page and open `http://127.0.0.1:8765` | saving by REST, the bridge, the checks |
| Network access for `shared/tools/make-map-data.py` (geoBoundaries, Nominatim) | the map, once per country |

Use **one** browser for the whole job. An agent without such a browser can still do Stage 1 (section map) and the image
prompts, but not save: say so and stop rather than improvise another way of saving.

## Sources and which one wins
1. **The user's direct instructions** (recorded in the files with dates).
2. **The product's `rules/`** and job guide, then **`shared/rules/`** where the product says nothing.
3. **The product checklist:** what every section contains.
4. **Template images:** layout and look (plus copy, for Customized and courses, wherever the checklist leaves it open).
5. **Team Claude SOP** (Google Doc, *read-only, never edit it*, even though the link grants Editor):
   https://docs.google.com/document/d/1RIN_QgO4bSVYdOU2YMimmK69DHTc0Q9fjqzuZxkLYuc. Already distilled into
   `shared/rules/`. Re-read it only if the user says it changed.

## Rules for every product
1. **Soul and essence, not a copy** (`shared/rules/fidelity.md`). Capture the mock-up's feel; simplify tedious parts.
2. **Never invent proof or prices** (`shared/rules/content-rules.md` → Honesty). Real reviews, word for word.
3. **Save straight to the website** (user, 2026-11-26), **on a draft page first** (user, 2026-12-02: every product's new
   country gets a new draft page; when the user is satisfied it is **pushed to the live page**, only on the user's word):
   every change is a save of the draft (or, for pages built before 2026-12-02, an Update of the live page), done by the
   agent, checked and logged (`shared/PIPELINE.md` → Saving, Draft page and push). Never Schedule, change Visibility or a
   published page's slug.
4. **Back up once, keep no copy:** before the job's first change, the page's saved content → `P/live-page.html`,
   committed. WordPress revisions keep every later save. No `page-copy.html`.
5. **Stand-in photos** (existing Media Library images) until the final photos at Stage 4, the last stage. Icons are
   inline SVG.
6. **Sections only.** No logo / menu top bar: the theme provides it.
7. **Email:** always **contact@knowlesti.sg**, whatever the mock-up shows.
8. **Forms: our forms win** (user, 2026-11-26): Forminator, imported from our reference export (`shared/rules/forms.md`);
   a mock-up never changes the fields. Never WPForms. **The form test is the user's, outside the runs.**
9. **One map per country, the same on every product** (user, 2026-11-26): `C/map/`, drawn by the shared module.
10. **One browser, signed in by the user. Never enter secrets:** passwords, reCAPTCHA keys and 2FA codes are always
    entered by the user. Deleting anything on the site (forms, media, revisions) needs the user's OK each time.
11. **Images (ChatGPT / any image tool):** save only the final `.webp` files, with the names in `image-prompts.md`
    (generic and unique: `kti-<slot>-<section>-<code>.webp`, no country or topic words, user 2026-12-16),
    into `countries/<Country>/<product>/images/`. **Never create another folder** (no `generated_images/`) or leave any
    other file in the project; convert to `.webp` first (user, 2026-11-26).
12. **Ask up front, not midway** (user, 2026-11-26): use the job guide's defaults and the job command's answers; open
    questions go, with their defaults, into the checkpoint report. Stop to ask only for what no default can answer.
13. **Rules grow over time.** A new rule or correction goes into a file straight away, with the date. Never only in
    chat or in an agent's private memory: the files are what every agent shares.

    | The lesson is about… | It goes in |
    |---|---|
    | every product | `shared/rules/*.md` (or `shared/PIPELINE.md` for the procedure) |
    | one product | `products/<product>/rules/*.md` or its job guide |
    | one site's facts (URLs, IDs, theme, plugins) | `countries/<Country>/DOMAIN.md` |
    | this product's look on one site | `countries/<Country>/<product>/DESIGN.md` (the current look only) |
    | fixed words used on every site | `products/<product>/fixed-content.json` |
    | a tool or process change for later | `shared/ideas.md` (with a status) |
14. **Save tokens** (`shared/PIPELINE.md` → Token rules): one session per stage group, fewer and bigger tool calls,
    bulk text through the bridge, one numbered tweak list per session.
15. **Setup and audit sessions stay read-only** on the website.
16. **Commit at each checkpoint** (and the backup before the first change), so nothing on disk is lost.
