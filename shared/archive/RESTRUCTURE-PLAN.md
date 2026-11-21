# Restructure plan: step by step

Written 2026-11-21 from the stage-by-stage review (Stages 0–8, all agreed).
**Done before Phase A (2026-11-21):** Lunch Talks Pakistan's `session-audit.md` folded into its `retro.md` (short retro on top, full audit below).
**Phase A done** (commit 691afca). **Phase B done** (c9ce162). **Phase C done** (2026-11-21, commits bc56e24 + the next one).
What Phase C did differently from the table below:
- Added `shared/rules/stages.md` (what every stage does, every product), so the three `WORKFLOW.md` files only hold what is special to their product.
- Added `shared/DOMAIN-TEMPLATE.md` (one template). The three product `DOMAIN-TEMPLATE.md` files stay until D2, because the old `new-country.py` still reads them.
- Pakistan's map holds **11** cities (the 7 + Rawalpindi, Gujranwala, Sialkot, Hyderabad); each page keeps the pins it shows today.
- Dated history (audit logs, retros, review-round history, old section-map notes) keeps its old paths and step numbers.
- Still old until Phase D: `shared/tools/new-country.py`, the 3 product `new-country.py` shortcuts, `check-course.py`.

**Phase D done** (2026-11-21, commits 6063df2 … b35252a). Differences from the table below:
- D3: the 4 existing builders keep their own CSS (so the live pages don't change); they read site facts from
  `DOMAIN.md` and their palette line + colour rotation from `DESIGN.md` → *Build values*. The base CSS with the theme
  fixes lives in `shared/tools/kti_starter.py`, used by the new starters (D6).
- D4: all checkers are plain Python (no Pillow on this machine); `check-photos.py --convert` needs `cwebp` or Pillow.
- D5: `shared/tools/kti-browser.js`. Tested read-only on the live pages; the signed-in parts (`kti.save`, `kti.seo`,
  `kti.media`, `kti.siteCheck`, form export/import) are checked on their first real use, with the user signed in.
- D7: the local server is blocked from the pane (tested again), so the route is `shared/tools/wp-page.py` (REST +
  an Application Password the user creates per site, saved in git-ignored `shared/secrets/`). Each phase ends with a git commit, so any phase can be undone.
**Phase E done** (2026-11-21, commits 3a5923b … this one). Full report: `shared/archive/PHASE-E-REPORT.md`. In short:
- E1 pass (Pakistan and Qatar). E2 pass, but **through the user's sign-in in the browser**, not `wp-page.py`: the user
  cannot make an Application Password without a 2FA code from a colleague. E3: all 4 Code Blocks = `page-copy.html`.
- E4 pass, with things to fix later (not fixed here): Qatar Lunch Talk has 2 broken links (`/privacy-policy/` and
  `/leadership-skills-training-courses-workshops-in-Qatar/` both 404); Pakistan course page 83811 uses the default
  template, not 100% Width (the user sets it and clicks Update, at its Stage 7); `kti.layout` false alarm on cropped photos.
- E5 pass: 2 leftovers fixed; 1 CSS comment in the course builder waits for its next rebuild. E6 pass (user, all 3 skills).
Phases A–C only move and edit files. Phase D builds tools. Phase E checks that everything still works.
The website is only **read** until Phase E, and nothing is saved there without your OK.

---

## Where things end up

```
AGENTS.md  CLAUDE.md  .claude/skills/        ← sessions start here (root)
shared/                                       ← was _shared/
  rules/   tools/   reference/   ideas.md
products/
  lunch-talks/   customized-corporate/   corporate-training/
    WORKFLOW.md  rules/  tools/  fixed-content.json  starter builder
countries/
  Pakistan/
    DOMAIN.md                                 ← one file: country part + one part per product
    map/                                      ← one map, 10 cities
    lunch-talks/  customized-corporate/  corporate-training/
  Qatar/
    DOMAIN.md   map/   lunch-talks/
```

Each `countries/<Country>/<product>/` folder has the same files:
`DESIGN.md` · `build-page.py` · `page-copy.html` · `templates/` · `images/` · `image-prompts.md` · `live-page.html` ·
`section-map.md` · `review-notes.md` · `audit-log.md` · `retro.md`.

---

## Phase A · Safety first

| # | What | Done when |
|---|---|---|
| A1 | Add `.gitignore`: `__pycache__/`, the WordPress password file (for later), editor junk. **My default: keep the mock-ups and photos in git** (about 55 MB in all), because Stage 1 and Stage 5 need them and they are hard to get back. | file exists |
| A2 | **First commit** of everything as it is now: "Before restructure". The old `backups/` folders are saved in this commit. | `git log` shows 1 commit |

## Phase B · Move files (no text changes)

Moves only, with `git mv`, so git keeps each file's history. One commit.

| From | To |
|---|---|
| `_shared/` | `shared/` |
| `<product>/rules/`, `tools/`, `WORKFLOW.md`, `PROMPT.md`, page guide (`LUNCH-TALK.md` / `CUSTOMIZED-PAGE.md` / `COURSE-PAGE.md`) | `products/<product>/` |
| `<product>/.claude/skills/<skill>/` | `.claude/skills/<skill>/` |
| `lunch-talks/countries/<C>/fear-of-networking/*` | `countries/<C>/lunch-talks/` |
| `customized-corporate/countries/Pakistan/customized-corporate-training/*` | `countries/Pakistan/customized-corporate/` |
| `corporate-training/countries/Pakistan/21st-century-skills/*` and the country-level `image-prompts.md` | `countries/Pakistan/corporate-training/` |
| `<product>/countries/<C>/DESIGN.md` | `countries/<C>/<product>/DESIGN.md` |
| `<product>/countries/<C>/DOMAIN.md` | `countries/<C>/DOMAIN-<product>.md` (for now; merged in C2) |
| map files | `countries/<C>/map/` (for now, all copies; merged in C3) |
| `build-course.py` | `countries/Pakistan/corporate-training/build-page.py` |
| `staging-copy.html` | `page-copy.html` |
| `lunch-talks/tools/make-map-data.py` | `shared/tools/` |

**Deleted in this phase** (still in the Phase A commit if ever needed):
- `backups/` folders (Phase E replaces them with `live-page.html`)
- `comfyui-prompts.md`
- the 4 `countries/*/.claude/settings.json` (they point to the old folder name `Knowles Training Institute`; sessions now start at root)
- `make-pakistan-map-data.py`, `make-qatar-map-data.py` (rule: no per-country map script; `map-config.json` stays)

Kept for now, removed in C/D: `course.json`, `course-template.json`, `check-course.py`, the 3 `DOMAIN-TEMPLATE.md`,
the 3 product `AGENTS.md` / `CLAUDE.md`.

## Phase C · Merge files and fix the words

Text edits only. One commit at the end, or one per step if it gets big.

| # | What |
|---|---|
| C1 | **Root `AGENTS.md` + `CLAUDE.md`** made from the three product copies: rules shared by all products go to the root, product-only rules go to that product's `WORKFLOW.md` or `rules/`. Delete the product copies. |
| C2 | **One `DOMAIN.md` per country.** Pakistan: merge the 3 files. The country part holds site facts, access, stand-in photos, contact details, sectors and the national vision, and the per-country photo style (Stage 5). Each product part holds its page target, form ID and first-page decisions. Prices stay in the Corporate Training part. Where the 3 files disagree, the newest dated value wins and I list the conflicts for you. |
| C3 | **One map per country.** Pakistan: the 10-city map (Lunch Talks and Corporate Training have 10, Customized has 7). Check that Customized's 7 cities are in the 10. Pakistan gets a `map-config.json` (it never had one; its map came from a one-off script), so `make-map-data.py` can remake it. |
| C4 | **`shared/rules/`**: one `content-rules.md`, one `forminator-form.md` (+ a short note per product), and the Lunch Talks rules that hold for every product (`wordpress-rules`, `token-saving`, `image-prompt-rules`, `layout-rules`, `design-rules`, `svg-style-guide`, `fidelity`, `footer`, `reference/`). Checklists stay with their product. |
| C5 | **The three `WORKFLOW.md` files use the same stages 0–8**, with: the Stage 0 country part / product part split, the Stage 1 section-map layout, the Stage 8 "where a lesson goes" table, the audit-log layout and the retro headings. |
| C6 | **Course facts**: move `course.json` into a "Course facts" block in Corporate Training Pakistan's `section-map.md`. Delete `course.json`, `course-template.json`. |
| C7 | **`DESIGN.md` = the current look only.** Move Corporate Training Pakistan's "Review round 1–10" history into its `review-notes.md`. |
| C8 | **`shared/ideas.md`** started from the "Next time" lines in the 3 retros and the Lunch Talks session audit, each with a status (done, planned in this restructure, or open). |
| C9 | **Fix old names** (~87 places): `Lunch Talks/`, `Customized Corporate Training/`, `Corporate Training Courses/`, `_shared`, `staging-copy`, `build-course`, `course.json`, `DOMAIN-TEMPLATE`, `backups/`. Done when a search finds none of them. |

## Phase D · Tools

Each tool gets its own commit and a test. Order follows what depends on what.

| # | Tool | Stage | Test |
|---|---|---|---|
| D1 | Shared small tools into `shared/tools/`: `make-map-data.py`, `pack.py`, `unpack.py`, `prune-css.py`, `list-margins.py`, and **one** diff tool (`mkdiff.py` and `linediff.py` merged) | 2–4 | each runs on an existing page |
| D2 | **`new-country.py` rewrite**: `new`, `add-product`, `check`; one `DOMAIN.md` template. Delete the 3 `DOMAIN-TEMPLATE.md` and the 3 product shortcut scripts. | 0 | `check Pakistan` and `check Qatar` pass; `new Testland --dry-run` shows the right folders |
| D3 | **Shared build helper** + builders read site facts from `DOMAIN.md` and colours/fonts from the `DESIGN.md` table; `fixed-content.json` for each product (Lunch Talks and Customized don't have one yet). Delete `check-course.py`. | 2 | rebuild all 4 pages; `page-copy.html` comes out the same as now (or only with differences I explain) |
| D4 | **Checker scripts**: pre-paste checker, photo checker + webp converter, SEO checker, form JSON checker, colour picker, mock-up slicer | 1, 2, 5, 6, 0 | each runs on the existing Pakistan and Qatar files |
| D5 | **One shared browser helper** (merges `lt-`, `ct-`, `ctc-browser-helpers.js`): save command with safety checks, 5-width layout check, live check, site check, form export/localise/import, Media Library lookup, Yoast + featured image helper | 0, 3–7 | read-only calls on the live Pakistan pages; nothing saved |
| D6 | **Starter builder per product** (theme fixes built in) | 2 | builds a sample page that passes the pre-paste checker |
| D7 | **Stage 3 route**: try a local-server fetch from the WordPress page first. If that fails, a Python script with a WordPress Application Password in a git-ignored file. You create the password. The script is preview/read only and runs only with your OK. | 3 | reads one page's content to disk |

## Phase E · Prove it works

| # | Check |
|---|---|
| E1 | `new-country.py check` passes for Pakistan and Qatar. |
| E2 | Fetch each of the 4 live pages into `live-page.html` with the Stage 3 route; commit. |
| E3 | Compare each `page-copy.html` with its `live-page.html`. Differences are listed, not fixed. |
| E4 | Run the live check + 5-width layout check on the 4 pages (read-only), one report. |
| E5 | Search for old names and old file types again: none left. |
| E6 | You start one test session at the root with each skill (`/lunch-talk Pakistan`, and so on) and check that it finds the right stage. |

**All of Phase E is done (2026-11-21).**

## Not in this move (later)
- A skill that starts a new country.
- Your call on the Customized Pakistan hero (2 MB PNG with a readable whiteboard, media 84423).
