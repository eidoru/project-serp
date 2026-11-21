# Lunch Talk job (any country, any agent)

**Start a job** by telling the agent: `Lunch Talk job: <Country> [talk-slug] [step 0–7 | tweaks | status]`
(Claude Code: `/lunch-talk <Country>`). Then follow this file.

The rules live in the project files, not here: `AGENTS.md`, `WORKFLOW.md`, `rules/*.md`,
`countries/<Domain>/DOMAIN.md` and `DESIGN.md`. This file only works out **where the job is, what to read
for that step, and where to stop**. If this file and a rules file disagree, the rules file wins:
say so and fix this file.

## Guardrails (every step, every domain)
- Edit **only the staging post**, whose ID is in `countries/<Domain>/DOMAIN.md` (it is different on every domain).
- **Preview Changes only. Never Update or Publish** unless the user asks, each time. After an Update they asked
  for, run the WORKFLOW Step 6 live check straight away.
- Back up the post before overwriting it (`<talk>/backups/backup-<date>.html`). Only one editor open on the post.
- One browser for the whole job (`AGENTS.md` → What the agent needs). The user signs in, and enters every
  password, reCAPTCHA key and 2FA code.
- Content comes from the **staging post**. Templates are **design only** (ignore their topic and text).
- Email is always `contact@knowlesti.sg`. Forms are Forminator, never WPForms. No logo/menu bar.
- A session the user calls "setup" is read-only on the website.
- One session per page: when a page is published, suggest a fresh session for the next one.

## 1. Work out the job (do this first, in a few tool calls)
1. Parse the arguments. Country folder = `countries/<Country>/`, spaces → hyphens (`Saudi Arabia` →
   `countries/Saudi-Arabia/`). The talk slug comes from the **staging post's topic**, e.g. `fear-of-networking`.
   With no country given, ask which one.
2. Find the state:

| What exists | State | Go to |
|---|---|---|
| no `countries/<Country>/DOMAIN.md` | new domain | Step 0 |
| DOMAIN.md, but its *First-page decisions* are blank | domain set up, decisions open | ask them (§3), then Step 1 |
| DOMAIN.md, no talk folder | new talk on a known domain | Step 1 |
| talk folder, no `section-map.md`, or no "Approved" line in it | intake | Step 1 |
| `section-map.md` approved, no `staging-copy.html` | build | Step 2 |
| `staging-copy.html`, no `image-prompts.md` | review / tweaks | Step 3, then 4 |
| `image-prompts.md`, `data-standin=` still in `staging-copy.html` | waiting for images | Step 5 when the user says they're uploaded |
| no `data-standin=` left | SEO / publish / sweep | read the last rows of `audit-log.md` |

3. Read the last rows of `<talk>/audit-log.md` if it exists: they say what is live and what is preview-only.
4. Tell the user in one line, e.g. *"Malaysia · fear-of-networking: Step 1 (intake). Nothing built yet."*, then go on.

## 2. Each step: read only this, make this, stop here
Read the matching section of `WORKFLOW.md` for every step. Read the other files **only at the step that needs them**
(`rules/token-saving.md`).

| Step | Also read | Make | Stop for |
|---|---|---|---|
| 0 Domain setup | **`../_shared/NEW-COUNTRY.md`** (N1–N8), `DOMAIN-TEMPLATE.md`, `rules/wordpress-rules.md` (Known setup, Forms), `rules/forminator-form.md` | scaffold with `python3 -I tools/new-country.py new <Country>` (done when `… check <Country>` exits 0); `countries/<Country>/DOMAIN.md` with every row filled (header position, builder, fonts, form, URLs, SMTP sender, server stability) and the Lunch Talk Forminator form | DOMAIN.md complete + the first-page decisions (§3) |
| 1 Intake | `rules/lunch-talk-checklist.md`, `rules/fidelity.md`, `rules/layout-rules.md` (image slots); the templates, top to bottom | backup of the staging post, templates as `templates/template-N.png`, `section-map.md` (13 sections in checklist order, Keep / Simplify / Add, `IMG-xx` slots, open questions) | the user approves `section-map.md` |
| 2 Build | `rules/design-rules.md`, `rules/layout-rules.md`, `rules/wordpress-rules.md` (Pasting, Saving, Page settings), `rules/footer.md`, `countries/<Country>/DESIGN.md`, the closest `build-page.py` | `build-page.py` → `staging-copy.html`, pasted with `tools/`, stand-in Media Library images, 100% Width + title bar hidden, Preview Changes | the user reviews the preview |
| 3 Review / tweaks | `<talk>/review-notes.md` | tweak rounds (§4), `review-notes.md` | layout signed off |
| 4 Image prompts | `rules/image-prompt-rules.md` | `image-prompts.md` (one file, exact slot ratios, set in this country) | images are in the Media Library |
| 5 Images + SEO | `rules/wordpress-rules.md` (Yoast + featured image) | final images with alt text, Yoast, `_thumbnail_id`, Show First Featured Image = No, Preview Changes | the user clicks Update |
| 6 Live sweep | WORKFLOW Step 6 | REST + logged-out checks, test enquiry (the user ticks reCAPTCHA) | final sign-off |
| 7 Learn | — | new rules into the right file, `audit-log.md` row, 3–5 line `retro.md` | — |

## 3. A new country: what changes from Qatar
Qatar is the only finished reference build so far. Reuse its **code and behaviour**, never its **look**.
- **Ask the first-page decisions in one message** (table in `DOMAIN-TEMPLATE.md`), record the answers in the
  domain's DOMAIN.md, and don't ask them again on later talks of that domain.
- **`DESIGN.md`:** write a new one from this domain's own templates on its first page (Qatar's is the model for the
  *format*). Never carry over Qatar's maroon palette, two-tone serif headings or corner triangles, or Seychelles' look.
- **`build-page.py`:** copy the closest existing one (same domain: change content only). For a new domain change, in
  this order: the constants (`SITE`, `HUB`, customised page URL, Forminator form ID), the palette (`COL`, `ROT`, the CSS
  variables), fonts (check what the site already loads), the signature motifs and section layouts from the
  section map's *Keep* lines, the content lists, the map block, the footer localisation (`rules/footer.md`).
- **Container queries stay** on every domain: they work with a top header and a side header. Only the breakpoints
  change with the page column width found in Step 0.
- **Map (§9):** copy `countries/Qatar/map-config.json` to `countries/<Country>/map-config.json`, set `iso3`, `iso2`,
  `out`, the ADM1 → region `groups` and the place names (value `null`), then run
  `python3 -I tools/make-map-data.py countries/<Country>/map-config.json`. It downloads geoBoundaries borders, looks up the
  places on Nominatim and prints every hit: **check each one** is the town or suburb (the arrow marks the pick),
  fix any wrong one by hand in the config and re-run. In `build-page.py`, set the projection from the JSON's
  `bbox` / `mid_lat`, and re-place the labels and any dense-city cluster by hand. Render-check with `rsvg-convert`.
  Very large or island countries: raise `tolerance_deg` / `min_area` until the SVG path stays small.
- **Form:** import the Qatar or Seychelles Forminator export (`rules/forminator-form.md`), with the phone default set
  to this country's ISO-2 code and the subject `New Lunch Talks Enquiry in <Country>`. The user adds the reCAPTCHA keys.
- **Image prompts:** people, dress and landmarks of this country. ChatGPT project `KTI - <Country>`.
- **Anything in `rules/` marked "Qatar (…)" or "ask on the next domain"** is a question for the user, not a rule.

## 4. Tweak round (one per batch; the user sends 3+ items at once)
```bash
S=<scratchpad>; T=countries/<Country>/<talk>
python3 -I $T/build-page.py $S/new.html
python3 -I tools/mkdiff.py $T/staging-copy.html $S/new.html > $S/diff.json
python3 tools/pack.py $S/diff.json          # prints gz-b64 + sha
```
In the editor tab: `eval(localStorage.ltTools); await ltApply("<gz-b64>")`. If `ltTools` is missing on this origin,
install `tools/lt-browser-helpers.js` first (`localStorage.setItem('ltTools', …)`); the first full paste of a page
uses `ltPasteFull`. When `pasted` and `preview` are true, `mv $S/new.html $T/staging-copy.html`. Check by running JavaScript in the
preview tab that returns compact JSON (positions, counts, computed styles) at the widths the user asked for (quick = one width, full = 320/375/768/1440/1920),
screenshots only when the look itself is the question. Add one `audit-log.md` row with the new sha and
"preview only" or "live".

## 5. When the user gives a new rule or correction
Write it down straight away with the date. Behaviour or structure for every domain → `rules/*.md`.
This domain's look → `countries/<Country>/DESIGN.md`. A fact about the site → `DOMAIN.md`. Only routing or
step order belongs in this file. Never only in an agent's private memory.

## 6. End of every turn
Say what changed on the website (**preview only** or **live**), the sha of what is in the editor, and the next
checkpoint the user owes.
