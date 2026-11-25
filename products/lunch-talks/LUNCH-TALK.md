# Lunch Talk job (any country, any agent)

**Start a job** by telling the agent: `Lunch Talk job: <Country> [stage 0–8 | tweaks | status]`
(Claude Code: `/lunch-talk <Country>`). Then follow this file. Paths are from the project root.
`C` = `countries/<Country>/`, `P` = `C/lunch-talks/`.

The rules live in the project files, not here: `AGENTS.md`, `products/lunch-talks/WORKFLOW.md`,
`shared/rules/stages.md`, `shared/rules/*.md`, `products/lunch-talks/rules/*.md`, `C/DOMAIN.md` and `P/DESIGN.md`. This
file only works out **where the job is, what to read for that stage, and where to stop**. If this file and a rules file
disagree, the rules file wins: say so and fix this file.

## About Lunch Talks
- **The page:** each domain's existing, published staging post *10 Ways To Overcome A Fear Of Networking Lunch Talk*.
  Its post ID is **different on every domain**: always read it from `C/DOMAIN.md`.
- **The words** come from the staging post; **the mock-ups are design only** (`rules/content-notes.md`).
- **Checklist:** `products/lunch-talks/rules/lunch-talk-checklist.md` (13 sections, from the SOP). Behaviour:
  `shared/rules/design-rules.md`.
- **Reference builds:** `countries/Qatar/lunch-talks/build-page.py` and `countries/Pakistan/lunch-talks/build-page.py`.
  Reuse their code and behaviour, never their look.

## Guardrails (every stage, every domain)
- Edit **only the staging post** whose ID is in `C/DOMAIN.md`.
- **Preview Changes only. Never Update or Publish** unless the user asks, each time. After an Update they asked for, run
  the Stage 7 live check straight away.
- Save the post's content as `P/live-page.html` and commit before every paste. Only one editor open on the post.
- One browser for the whole job (`AGENTS.md` → What the agent needs). The user signs in, and enters every password,
  reCAPTCHA key and 2FA code.
- Email is always `contact@knowlesti.sg`. Forms are Forminator, never WPForms. No logo/menu bar.
- A session the user calls "setup" is read-only on the website.
- One session per page: when a page is published, suggest a fresh session for the next one.

## 1. Work out the job (do this first, in a few tool calls)
1. Parse the arguments. Country folder = `countries/<Country>/`, spaces → hyphens (`Saudi Arabia` →
   `countries/Saudi-Arabia/`). With no country given, ask which one.
2. Find the state:

| What exists | State | Go to |
|---|---|---|
| no `C/DOMAIN.md`, or no Lunch Talks part in it | new domain or new product here | Stage 0 |
| Lunch Talks part, but its *First-page decisions* are blank | decisions open | ask them (§3), then Stage 1 |
| no `P/section-map.md`, or no "Approved" line in it | read mock-ups | Stage 1 |
| `section-map.md` approved, no `P/page-copy.html` | build | Stages 2–3 |
| `page-copy.html`, no "Signed off" line in `P/review-notes.md` | review / tweaks | Stage 4 |
| signed off, no `P/image-prompts.md`, or one with backdrop prompts only (no `IMG-01` block) | photos | Stage 5 |
| `image-prompts.md`, `data-standin=` still in `page-copy.html` | waiting for images | Stage 6 when the user says they're uploaded |
| no `data-standin=` left, Status in `C/DOMAIN.md` not "Live, checked" | SEO / Update / live check | read the last rows of `P/audit-log.md` |

3. Read the last rows of `P/audit-log.md` if it exists: they say what is live and what is preview-only.
4. Tell the user in one line, e.g. *"Malaysia · Lunch Talk: Stage 1 (read mock-ups). Nothing built yet."*, then go on.
5. **`tweaks` argument: a tweak session** (user, 2026-11-24). One session = one numbered tweak list, during Stage 4 or
   after the page is live. Check the page exists (`P/page-copy.html`), then skip the stage table and read only
   `P/DESIGN.md`, the last round in `P/review-notes.md` and the last rows of `P/audit-log.md`. No list in the message →
   ask for it. Run **one** tweak round (§4), log it in `review-notes.md` + one audit row, commit, and stop. The next
   list goes in a fresh tweak session. Quick follow-ups on what this round just changed ("a bit more") stay here.
   Record a sign-off if the user gives one, but never start Stage 5 in a tweak session. (Claude: naming in `CLAUDE.md`.)
   **Learn before you commit** (user, 2026-11-24): sort each item of the list, and write each lasting one down with the date
   where `AGENTS.md` rule 11 says:
   - **one-off** (this page's words or a fix of your own mistake) → `review-notes.md` only;
   - **this product's look on this site** (sizes, spacing, colours, a section's layout) → update `P/DESIGN.md`;
   - **would come up again on the next page or country** (the user said "always" / "never", or it corrects what a rule
     or the builder does by default) → the product's `rules/` or `shared/rules/`, and the builder default if there is one;
   - **unsure** → ask the user in one line, e.g. "Rule for every Lunch Talk, or just this site?".
   End by listing what you wrote and where, so the user can say "no, one-off".

## 2. Each stage: read only this, make this, stop here
Read the matching stage of `products/lunch-talks/WORKFLOW.md` and `shared/rules/stages.md` every time. Read the other
files **only at the stage that needs them** (`shared/rules/token-saving.md`). `R` = `shared/rules/`.

| Stage | Also read | Make | Stop for |
|---|---|---|---|
| 0 Set up country | **`shared/NEW-COUNTRY.md`**, `R/wordpress-rules.md` (Known setup), `R/forminator-form.md`, `rules/form-notes.md` | `python3 -I shared/tools/new-country.py new <Country>` (new country) + `… add-product lunch-talks <Country>` (done when `… check` exits 0); the Lunch Talks part of `C/DOMAIN.md`; the Lunch Talk form | `DOMAIN.md` complete + the first-page decisions (§3) |
| 1 Read mock-ups | `rules/lunch-talk-checklist.md`, `rules/content-notes.md`, `R/fidelity.md`, `R/layout-rules.md` (image slots); the mock-ups, top to bottom | `P/live-page.html`, `P/templates/template-N.png`, `P/section-map.md` | the user approves `section-map.md` |
| 2 Build | `R/design-rules.md`, `R/layout-rules.md`, `R/footer.md`, `P/DESIGN.md`, the closest `build-page.py` | `P/build-page.py` → `P/page-copy.html` with stand-ins | built and checked |
| 3 Put on website | `R/wordpress-rules.md` (Pasting, Saving, Page settings) | `P/live-page.html` committed, pasted with the tools, 100% Width + title bar hidden, Preview Changes | the user reviews the preview |
| 4 Review / tweaks | `P/review-notes.md` | tweak rounds (§4), `review-notes.md` | layout signed off |
| 5 Photos | `R/image-prompt-rules.md` | `P/image-prompts.md` (one file, measured slot ratios, set in this country) | images are in the Media Library |
| 6 Final photos + SEO | `R/wordpress-rules.md` (Yoast + featured image) | final images with alt text, Yoast, `_thumbnail_id`, Show First Featured Image = No, Preview Changes | the user clicks Update |
| 7 Live check | `shared/rules/stages.md` → Stage 7 | REST + logged-out checks at 5 widths; the user's form test is independent (it holds up nothing) | final sign-off |
| 8 Learn | `shared/rules/stages.md` → Stage 8 | rules, `retro.md`, `shared/ideas.md`, commit | — |

## 3. A new country: what changes
Reuse the reference builds' **code and behaviour**, never their **look**.
- **Ask the first-page decisions in one message** (the Lunch Talks part of `shared/DOMAIN-TEMPLATE.md`), record the
  answers in `C/DOMAIN.md`, and don't ask them again.
- **`P/DESIGN.md`:** write a new one from this domain's own mock-ups (Qatar's is the model for the *format*). Never carry
  over Qatar's maroon palette, two-tone serif headings or corner triangles, or Seychelles' look.
- **`build-page.py`:** start from `products/lunch-talks/tools/starter-build.py`; take techniques from the closest finished builder. Change, in this order: the constants (`SITE`, `HUB`, Customized page URL,
  Forminator form ID), the palette (`COL`, `ROT`, the CSS variables), fonts (what the site already loads), the signature
  motifs and section layouts from the section map's *Keep* lines, the content lists, the map block, the footer
  localisation (`shared/rules/footer.md`).
- **Container queries stay** on every domain: they work with a top header and a side header. Only the breakpoints change
  with the page column width found at Stage 0.
- **Map (§9):** the map comes from `C/map/` (Stage 0, `shared/NEW-COUNTRY.md` → map). In `build-page.py`, set the
  projection from the JSON's `bbox` / `mid_lat`, pick the pins this page shows, and place the labels by hand.
  Render-check with `rsvg-convert`.
- **Image prompts:** the mock-up's own photo for each slot, with this country's people, dress and places
  (`C/DOMAIN.md` → *Photo style*). ChatGPT project
  `KTI - <Country>`.
- **Anything in the rules marked "Qatar (…)" or "ask on the next domain"** is a question for the user, not a rule.

## 4. Tweak round (one per batch; the user sends 3+ items at once)
```bash
S=<scratchpad>; P=countries/<Country>/lunch-talks
python3 -I $P/build-page.py $S/new.html
python3 -I shared/tools/mkdiff.py $P/page-copy.html $S/new.html > $S/diff.json
python3 -I shared/tools/pack.py $S/diff.json          # prints gz-b64 + sha
```
In the editor tab: `eval(localStorage.ktiTools); await kti.apply("<gz-b64>", {expectId: <post ID>})`. If `ktiTools` is
missing on this origin, install `shared/tools/kti-browser.js` first (`localStorage.setItem('ktiTools', …)`); the first
full paste of a page uses `kti.pasteFull`. Before applying, save the editor content as `P/live-page.html` and commit. When
`pasted` and `preview` are true, `mv $S/new.html $P/page-copy.html`. Check with compact JSON at the widths the user asked
for (quick = one width, full = 320/375/768/1440/1920); screenshots only when the look itself is the question. Add one
`P/audit-log.md` row with the new sha and "preview only" or "live".

## 5. When the user gives a new rule or correction
Write it down straight away with the date, where `AGENTS.md` rule 11 says. Only routing or stage order belongs in this
file.

## 6. End of every turn
Say what changed on the website (**preview only** or **live**), the sha of what is in the editor, and the next
checkpoint the user owes.
