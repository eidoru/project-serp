# Knowles Training Institute — page building (all products)

**This is the entry point for any AI agent** (Claude Code, Codex, Cursor, Copilot, Gemini CLI or another). Agents that
read `AGENTS.md` load it automatically; Claude Code loads it through `CLAUDE.md`. **Sessions start here, at the project
root, and every path in every file is written from here.**

## Start a job
Pick the product, then follow its job guide. It works out the stage from the files on disk and says what to read.

| Product | Job guide | Trigger (any agent) | Claude Code |
|---|---|---|---|
| Lunch Talks | `products/lunch-talks/LUNCH-TALK.md` | `Lunch Talk job: <Country> [stage 0–8 \| tweaks \| status]` | `/lunch-talk <Country>` |
| Customized Corporate Training | `products/customized-corporate/CUSTOMIZED-PAGE.md` | `Customized page job: <Country> [stage 0–8 \| tweaks \| status \| audit]` | `/customized-page <Country>` |
| Corporate Training Courses | `products/corporate-training/COURSE-PAGE.md` | `Course page job: <Country> [stage 0–8 \| tweaks \| status \| audit]` | `/course-page <Country>` |

A new country starts with Stage 0: `shared/NEW-COUNTRY.md`.

## What this project is
We turn **template images** (full-page design mock-ups) of a KTI page into a **working page** on that country's
WordPress site (`https://<country>.knowlesti.com/`). One site holds all three products.

| | Lunch Talks | Customized | Corporate Training Courses |
|---|---|---|---|
| Page | the existing staging post *10 Ways To Overcome A Fear Of Networking Lunch Talk* | a new page the agent creates | the existing *21st Century Skills in the Workplace* course page |
| Words come from | the staging post (mock-ups = design only) | the user's checklist + mock-up copy | the user's checklist + the old page's course facts + mock-up copy |
| Saving | Preview Changes; the user clicks Update | Save Draft; the user publishes (then as Lunch Talks) | Preview Changes; the user clicks Update |
| Checklist | `products/lunch-talks/rules/lunch-talk-checklist.md` (13 sections) | `products/customized-corporate/rules/customized-checklist.md` (12) | `products/corporate-training/rules/course-checklist.md` (28 + footer) |
| Form | Lunch Talk form (Qatar 90291 export) | Nigeria Customized form (Pakistan 84407 export) | a course copy of the domain's Customized form |

- **The agent:** reads the mock-ups, builds the page with **stand-in Media Library images**, and writes the **image
  prompts** for ChatGPT.
- **ChatGPT (third party):** generates the images. The user saves and uploads them.
- **User:** approves each stage, uploads images, tests the enquiry form (independent of the stages: it holds up nothing, 2026-11-25), and clicks Update / Publish.

## The stages (the same for every product)
0 set up country · 1 read mock-ups · 2 build · 3 put on website · 4 review and tweaks · 5 photos (image prompts) ·
6 final photos + SEO · 7 live check · 8 learn. Each product's `WORKFLOW.md` has the detail. Each stage ends with a
**checkpoint**: the agent stops and the user approves.

## Folder layout
```
AGENTS.md  CLAUDE.md  .claude/skills/       ← entry points (this folder)
shared/
├── NEW-COUNTRY.md        ← Stage 0 for every product
├── DOMAIN-TEMPLATE.md    ← becomes countries/<Country>/DOMAIN.md (country part + one part per product)
├── domains.md            ← every domain and its page builder (old = Avada, new = Elementor)
├── VISUAL-PATTERNS.md    ← the family look of the live pages (visual language only, not a strict guide)
├── ideas.md              ← "next time" ideas from retros, with a status
├── rules/                ← rules for every product (design, layout, WordPress, forms, content, photos, tokens, footer)
├── tools/                ← tools for every product (new-country.py, make-map-data.py)
├── reference/            ← reference screenshots
└── archive/              ← finished project documents (the 2026-11-21 restructure plan + Phase E report)
products/<product>/       ← lunch-talks · customized-corporate · corporate-training
├── <job guide>.md        ← how to run a job: find the stage, what to read, where to stop
├── WORKFLOW.md           ← Stages 0–8 for this product
├── PROMPT.md             ← kickoff prompts
├── rules/                ← only what is different for this product (checklist, form notes, content notes)
└── tools/                ← this product's tools
countries/<Country>/      ← spaces → hyphens (Saudi-Arabia)
├── DOMAIN.md             ← site facts: a country part + one part per product
├── map/                  ← map-config.json + <country>-map.json (one map for every product)
└── <product>/            ← one folder per product, the same files in each:
    ├── DESIGN.md             ← this product's look on this site (the current look only)
    ├── build-page.py         ← builds the page → page-copy.html
    ├── page-copy.html        ← exactly what was last pasted into the page
    ├── live-page.html        ← the page's saved content, fetched before every paste, then committed
    ├── templates/            ← template-1.png… (the mock-ups, no spaces in names)
    ├── images/               ← final ChatGPT images (.webp), as uploaded
    ├── image-prompts.md      ← every ChatGPT prompt in one file
    ├── section-map.md        ← mock-up sections → checklist sections (approved before any HTML)
    ├── review-notes.md       ← mock-up vs page, review rounds, sign-off
    ├── audit-log.md          ← one row per action, written as you go
    └── retro.md              ← end of job: Slow / Broke / Learned / Next time
```
One page per product per country: no page-slug folders. Country folders always go under `countries/`.

## Words used in these files
- **"Claude"** in the rules and logs means **whichever AI agent is running the job**. **"Team Claude SOP"** is a document.
- **"The browser"** means the one browser this agent drives for the job. Older notes call it "the built-in browser" or
  "the pane" (Claude's in-app browser).
- **"Session"** means one conversation with the agent. Start a fresh one for each page.
- **"Step"** in older logs = **"stage"** now. Old step numbers in dated logs are history: leave them.
- `C` = `countries/<Country>/` · `P` = `countries/<Country>/<product>/`.

## What the agent needs
| Need | Why |
|---|---|
| Read and write files in this folder, run `python3` | builders, `shared/tools/`, `products/*/tools/` |
| **See images** | the mock-ups are PNG files |
| **A browser the user is signed in to** (wp-admin of the domain) that can open pages, read them and **run JavaScript in the page** | building in the Avada editor, the browser helpers, REST checks |
| Screenshots at set widths (only when the look itself is the question) | review |
| Network access for `shared/tools/make-map-data.py` (geoBoundaries, OpenStreetMap Nominatim) | the map, once per country |

Use **one** browser for the whole job, and never a second editor on the same page. An agent without a browser that
can run page JavaScript can still do Stage 1 (section map) and Stage 5 (image prompts) but not the build: say so and
stop rather than improvise another way of saving the page.

## Sources and which one wins
1. **The user's direct instructions** (recorded in the files with dates).
2. **The product's `rules/`**, then **`shared/rules/`** where the product says nothing.
3. **The product checklist:** what every section contains.
4. **Template images:** layout and look (plus copy, for Customized and courses, wherever the checklist leaves it open).
5. **Team Claude SOP** (Google Doc, *read-only, never edit it*, even though the link grants Editor):
   https://docs.google.com/document/d/1RIN_QgO4bSVYdOU2YMimmK69DHTc0Q9fjqzuZxkLYuc. Already distilled into
   `shared/rules/`. Re-read it only if the user says it changed.

## Rules for every product
1. **Soul and essence, not a copy** (`shared/rules/fidelity.md`). Capture the mock-up's feel; simplify tedious parts.
2. **Never invent proof or prices** (`shared/rules/content-rules.md` → Honesty). Real reviews, word for word.
3. **Never Update or Publish.** The agent saves only a preview (or a draft, for a new Customized page). The user clicks
   Update / Publish. Never Schedule or change Visibility or the slug.
4. **Fetch before you paste.** Before every paste, save the page's current saved content as `P/live-page.html` and
   commit it. After the user's Update, check the live page straight away (Stage 7).
5. **Stand-in images** (existing Media Library photos) until ChatGPT's images arrive. Icons are inline SVG.
6. **Sections only.** No logo / menu top bar: the theme provides it.
7. **Email:** always **contact@knowlesti.sg**, whatever the mock-up shows.
8. **Forms:** Forminator (`shared/rules/forminator-form.md`). Never WPForms.
9. **One browser, signed in by the user.** Each agent's own file names which one (Claude: `CLAUDE.md`).
10. **Never enter secrets.** Passwords, reCAPTCHA keys and 2FA/recovery codes are always entered by the user.
    Deleting anything on the site (forms, media, revisions) needs the user's OK each time.
11. **Rules grow over time.** A new rule or correction goes into a file straight away, with the date. Never only in
    chat or in an agent's private memory: the files are what every agent shares. Where it goes:

    | The lesson is about… | It goes in |
    |---|---|
    | every product | `shared/rules/*.md` |
    | one product | `products/<product>/rules/*.md` |
    | one site's facts (URLs, IDs, theme, plugins) | `countries/<Country>/DOMAIN.md` |
    | this product's look on one site | `countries/<Country>/<product>/DESIGN.md` (the current look only) |
    | fixed words used on every site | `products/<product>/fixed-content.json` |
    | a tool or process change for later | `shared/ideas.md` (with a status) |
12. **Save tokens** (`shared/rules/token-saving.md`): one session per page; all image prompts in one file; tweaks in one
    numbered list, one rebuild and one paste per list.
13. **Setup and audit sessions stay read-only** on the website.
14. **Commit at each checkpoint** (and before every paste, rule 4), so nothing on disk is lost.
