# Customized Corporate Training page job (any country, any agent)

**Start a job** by telling the agent: `Customized page job: <Country> [step 0–8 | tweaks | status | audit]`
(Claude Code: `/customized-page <Country>`). Then follow this file.

The rules live in the project files, not here: `AGENTS.md`, `WORKFLOW.md`, `rules/*.md`, `../Lunch Talks/rules/*.md`,
`countries/<Country>/DOMAIN.md` and `DESIGN.md`. This file only works out **where the job is, what to read for that
step, and where to stop**. If this file and a rules file disagree, the rules file wins: say so and fix this file.
First written 2026-11-19 from the Pakistan job (page 84403, the first finished Customized page).

## Guardrails (every step, every domain)
- **New page, Draft only.** Save with **Save Draft** (`tools/ct-browser-helpers.js` → `ctSaveDraft`, which refuses
  on a page that is no longer a draft). **Never Publish, Schedule or change Visibility.** The user publishes.
- **Once the user has published**, the page follows the Lunch Talks rule: **Preview Changes only**
  (`../Lunch Talks/tools/lt-browser-helpers.js` → `ltApply` / `ltPreview`), the user clicks Update.
  Check the status by REST before every save (`ctStatus`): it may have changed since the last session.
- Back up the saved page before overwriting it (`backups/backup-<date>.html`, then `…b`, `…c`). One editor only.
- One browser for the whole job (`AGENTS.md` → What the agent needs). The user signs in, and enters every
  password, reCAPTCHA key and 2FA code. Deleting anything (forms, media) needs the user's OK each time.
- **Checklist = content** (`rules/customized-checklist.md`); **template = look** + copy the checklist leaves open.
  Never invent proof (`rules/content-rules.md` → Honesty).
- Email is always `contact@knowlesti.sg`. Forms are Forminator (the Nigeria form), never WPForms. No logo/menu bar.
- A session the user calls "setup" or "audit" is read-only on the website.
- One session per page: when a page is published, suggest a fresh session for the next one.

## 1. Work out the job (do this first, in a few tool calls)
1. Parse the arguments. Country folder = `countries/<Country>/`, spaces → hyphens (`Saudi Arabia` →
   `countries/Saudi-Arabia/`). Page folder = `countries/<Country>/customized-corporate-training/`.
   With no country given, ask which one.
2. Find the state (`P` = the page folder). Check from the **bottom up**: the lowest row that matches wins (a published
   page whose old section map has no "Approved" line is still published). If DOMAIN.md has a post ID, read its REST
   status first (`ctStatus`).

| What exists | State | Go to |
|---|---|---|
| no `countries/<Country>/DOMAIN.md` | new domain | Step 0 |
| DOMAIN.md, but its *First-page decisions* are blank | domain set up, decisions open | ask them (§3), then Step 1 |
| no `P/templates/template-*.png` | waiting for templates | ask the user to drop them in `P/templates/` |
| no `P/section-map.md`, or no "Approved" line in it | intake | Step 1 |
| section map approved, no page post ID in DOMAIN.md | create the page | Step 2 |
| post ID, no `P/page-copy.html` | build | Step 3 |
| `page-copy.html`, no `P/image-prompts.md` | review / tweaks | Step 4, then 5 |
| `image-prompts.md`, `data-standin=` still in `page-copy.html` | waiting for images | Step 6 when the user says they're uploaded |
| no `data-standin=` left, REST status `draft` | SEO, proof, test enquiry | Step 6, then hand off for publishing |
| REST status `publish` | live | Step 7 sweep, then Step 8. Later tweaks: Preview Changes only |

3. Read the last rows of `P/audit-log.md` if it exists: they say what is saved, what is live, and the open items.
4. Tell the user in one line, e.g. *"Malaysia · Customized: Step 1 (intake). Nothing built yet."*, then go on.

## 2. Each step: read only this, make this, stop here
Read the matching section of `WORKFLOW.md` for every step. Read the other files **only at the step that needs them**
(`../Lunch Talks/rules/token-saving.md`). `LT` = `../Lunch Talks`.

| Step | Also read | Make | Stop for |
|---|---|---|---|
| 0 Domain setup | **`../_shared/NEW-COUNTRY.md`** (N1–N8), `DOMAIN-TEMPLATE.md`, `LT/rules/wordpress-rules.md` (Known setup), `rules/forminator-form.md` | scaffold with `python3 -I tools/new-country.py new <Country>` (done when `… check <Country>` exits 0; copies Lunch Talks' site facts + map if it has this country); `countries/<Country>/DOMAIN.md` with every row filled, the Customized form (editor, header position, fonts, Forminator, URLs, category pages + hub tabs, reviews page, logo, SMTP sender, stand-ins, server stability); **no page exists yet** check | DOMAIN.md complete + the first-page decisions (§3) |
| 1 Intake | `rules/customized-checklist.md`, `rules/content-rules.md`, `rules/deviations.md`, `LT/rules/fidelity.md`, `LT/rules/layout-rules.md` (slots, maps); the templates top to bottom | `section-map.md` (template sections → the 12 checklist sections, in template order; transcribed copy + *Corrections*; Keep / Simplify / Add; `IMG-xx` slots; real reviews picked; 10 FAQ answers from KTI's published info; open questions with defaults), `DESIGN.md` (first page of the domain), map data (§3) | the user approves `section-map.md` (or the kickoff said "use defaults") |
| 2 Create the page | WORKFLOW Step 2, DOMAIN.md page options | new page at `post-new.php?post_type=page`: title = H1, 100% Width, title bar Hide, footer No, Show First Featured Image No, one Code Block; **Save Draft**; post ID + edit/preview URLs → DOMAIN.md | empty draft exists, ID recorded |
| 3 Build | `LT/rules/design-rules.md`, `LT/rules/wordpress-rules.md` (Pasting), `LT/rules/footer.md`, `rules/forminator-form.md`, `DESIGN.md`, the closest `build-page.py` | the Forminator form if the domain has none (export → localise → import); `build-page.py` → `page-copy.html` with stand-ins; pasted (`LT/tools/pack.py` + `ltPasteFull`), `ctSaveDraft`, preview | the user reviews the preview |
| 4 Review / tweaks | `P/review-notes.md` | tweak rounds (§4); `review-notes.md` (matches / differs on purpose / needs fix) | layout signed off |
| 5 Image prompts | `LT/rules/image-prompt-rules.md`, `rules/customized-checklist.md` → Photos | `image-prompts.md` (one file; ratios **measured** at 820 / 1024 / 1440 / 1920 px; safe areas; people as medium shots; ChatGPT only generates) | the images are in the Media Library |
| 6 Images, SEO, proof | `LT/rules/wordpress-rules.md` (Yoast + featured image), `rules/customized-checklist.md` → SEO | final images in `build-page.py` (alt text), Yoast, `_thumbnail_id`, Media Library alt text (ask first), no `data-placeholder` left, test enquiry (the user ticks reCAPTCHA, confirms the email), `ctSaveDraft` | **the user publishes** |
| 7 Live sweep | WORKFLOW Step 7 | `ctCheck()` on the live URL (logged out) + layout numbers at 320 / 375 / 768 / 1440 / 1920 | final sign-off |
| 8 Learn | — | new rules into the right file, `audit-log.md` rows, 3–5 line `retro.md` | — |
| audit | `P/audit-log.md`, `P/backups/` | read-only: rebuild = `page-copy.html`? backup shas = log? REST content sha = `page-copy.html`? `ctCheck()` on preview or live. Append an *Audit check* section + open items to `audit-log.md` | — |

## 3. A new country: what changes from Pakistan
Pakistan is the finished reference build. Reuse its **code and behaviour**, never its **look**.
- **Ask the first-page decisions in one message** (table in `DOMAIN-TEMPLATE.md`), record the answers in the domain's
  DOMAIN.md. On Pakistan the checklist, the form and the footer all changed after the first build: asking first
  avoids that rebuild.
- **`DESIGN.md`:** write a new one from this domain's own templates (Pakistan's is the model for the *format*:
  site setup, palette, icon rotation, headings, motifs, one row per section). Sample colours from the PNGs.
- **`build-page.py`:** copy `countries/Pakistan/customized-corporate-training/build-page.py`. Change, in this order:
  1. constants: `SITE`, `COURSES`, `FORM_ID`, `YEAR`, `TAB` (hub tab hashes), stand-ins `S_*`, final images `F_*`, alt `A_*`;
  2. the palette (`.ct-page{--gd…}` CSS variables), fonts (check what the site already loads), container-query breakpoints
     (from the page column width in Step 0);
  3. the signature motifs and section layouts from the section map's *Keep* lines;
  4. content lists: hero strip, example quotes, approach, fit, journey, `topics` (real category pages or hub tabs),
     `plans`, testimonials (word for word + logo + date), `FAQS` (10), CTA `bens`;
  5. the map block (below) and the footer localisation (`LT/rules/footer.md`: `quick`, `cats`, logo, description, © line).
  Then `grep -i pakistan build-page.py` must return nothing.
- **Map:** copy `LT/countries/Qatar/map-config.json` to `countries/<Country>/map-config.json`, set `iso3`, `iso2`, `out`,
  the ADM1 → region `groups` and the place names (value `null`), run
  `python3 -I "../Lunch Talks/tools/make-map-data.py" countries/<Country>/map-config.json`, **check every Nominatim hit**,
  and fix wrong ones by hand. In `build-page.py` point `MAP` at the new JSON, match its key names, set `LON0`, `LAT0`, `K`
  and the `CX` latitude from its `bbox` / `mid_lat`, and re-place the labels (`LBL`). The location count line uses the
  country's own regions. Render-check with `rsvg-convert`. (Pakistan used its own `make-pakistan-map-data.py`
  before the shared tool existed.)
- **Form:** export Pakistan **84407** (or Nigeria 8531), localise it (`rules/forminator-form.md`), import. The user adds
  the reCAPTCHA keys.
- **Image prompts:** people, dress and landmarks of this country. ChatGPT project `KTI - <Country>`.
- **Anything in `rules/` marked "Pakistan (…)" or "ask on the next domain"** is a question for the user, not a rule.

## 4. Tweak round (one per batch; the user sends 3+ items at once)
```bash
S=<scratch dir>; P=countries/<Country>/customized-corporate-training
python3 -I $P/build-page.py $S/new.html
python3 -I "../Lunch Talks/tools/mkdiff.py" $P/page-copy.html $S/new.html > $S/diff.json
python3 -I "../Lunch Talks/tools/pack.py" $S/diff.json      # prints gz-b64 + sha
```
In the editor tab (install the helpers once per site origin, see each file's header):
- **Draft:** `eval(localStorage.ltTools); eval(localStorage.ctTools); await ctApplyDraft("<gz-b64>")`
- **Published:** `eval(localStorage.ltTools); await ltApply("<gz-b64>")` (Preview Changes; the user clicks Update)

Before applying, save the current saved content to `backups/` (`ltCurrent()` = the editor's Code Block). When the result
says `pasted` and `saved` (or `preview`) are true, `mv $S/new.html $P/page-copy.html`. Check by running JavaScript
in the preview tab that returns compact JSON (positions, counts, computed styles) at the widths the user asked for
(quick = one width, full = 320/375/768/1440/1920); screenshots only when the look itself is the question. Add one
`audit-log.md` row with the backup name, the new sha and **Draft saved** / **preview only** / **live**.

## 5. When the user gives a new rule or correction
Write it down straight away with the date. Behaviour or structure for every domain → `rules/*.md`.
This domain's look → `countries/<Country>/DESIGN.md`. A fact about the site → `DOMAIN.md`. Only routing or
step order belongs in this file. Never only in an agent's private memory.

## 6. End of every turn
Say what changed on the website (**Draft saved**, **preview only** or **live**), the sha of what is in the editor,
and the next checkpoint the user owes.
