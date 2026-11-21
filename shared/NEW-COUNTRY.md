# Stage 0 — set up a country (every product)

**Use this file for Stage 0 of any product.** Each product's `WORKFLOW.md` Stage 0 points here and adds only what is
special to it. First written 2026-11-19 from the Qatar (Lunch Talks) and Pakistan (Customized) setups; split into a
country part and a product part on 2026-11-21. Paths are from the project root.

Stage 0 has **two parts**:
- **Country part** (N1–N4, N7), done **once per country**, whatever the product: folders, sign-in, site checks, map,
  stand-in photos and the country content. It fills the country part of `countries/<Country>/DOMAIN.md`.
- **Product part** (N5, N6, N8), done **once per country × product**: the page to build on, the enquiry form and the
  first-page decisions. It fills that product's part of `DOMAIN.md`.

Adding a second product to a country skips the country part, but **rechecks the site facts** (N4): they change.
Before starting, read the open items in `shared/ideas.md`.

## The script
```bash
python3 -I shared/tools/new-country.py new "<Country>" [--subdomain ae] [--iso2 ae --iso3 ARE] [--json]
python3 -I shared/tools/new-country.py add-product <lunch-talks|customized|courses> "<Country>" [--templates <folder>] [--json]
python3 -I shared/tools/new-country.py check "<Country>" [--json]
```
- It **never prompts** and **never touches a website**. `new` and `add-product` never overwrite a file; `check` is
  read-only.
- `--json` gives one JSON object on stdout: `{ok, exit, next, products:[{product, folder, status, issues:[{step, msg}],
  warnings, info}]}`. **Exit codes:** `0` = done · `1` = open items · `2` = usage or setup error.
- Each issue is tagged with its step (N2–N8). **Do `next` first**, then run `check` again, until it exits 0.
- Country names match existing folders case-insensitively (`pakistan` reuses `countries/Pakistan/`).

| Product key | Folder | Form to export | Page target |
|---|---|---|---|
| `lunch-talks` | `countries/<C>/lunch-talks/` | Qatar **90291** or Seychelles 12274 | the existing staging post *10 Ways To Overcome A Fear Of Networking Lunch Talk* |
| `customized` | `countries/<C>/customized-corporate/` | Pakistan **84407** or Nigeria 8531 | a new Draft page, created in Stage 3 |
| `courses` | `countries/<C>/corporate-training/` | the Customized form of that domain, or Pakistan **84407** | the domain's live *21st Century Skills in the Workplace* course page, `/21st-century-skills-in-the-workplace-training-course-in-<country>/` |

## Guardrails
- Stage 0 changes only one thing on the website: it imports the enquiry form (N6). A session the user calls "setup"
  changes nothing on the website, so skip N6 there.
- The user signs in and enters every password, reCAPTCHA key and 2FA code. One browser, one editor.
- Facts go into `DOMAIN.md`, with the date. Never only in chat or in an agent's memory.

---

## Country part (once per country)

### N1 · Folders (files only, no browser)
`new "<Country>"` creates `countries/<Country>/` (spaces become hyphens) with `DOMAIN.md` (from
`shared/DOMAIN-TEMPLATE.md`, country filled in) and `map/`. `add-product` adds `countries/<Country>/<product>/` with
`templates/` and `images/`, the mock-ups copied in as `template-1.png…` in name order, a `DESIGN.md` stub and that
product's part of `DOMAIN.md`.

### N3 · Access
Open `wp-admin` in the browser. If you see a login page or a 404 (the login URL may be hidden by WPS Hide Login), the user
signs in. Record the access row (date, agent, browser).

### N4 · Site checks (one list for every product)
In a wp-admin tab, `eval(localStorage.ktiTools); await kti.siteCheck([<paths to test>])` (read-only) answers most of
this list in one call. Record each answer in the country part of `DOMAIN.md`. Each one caused rework on Qatar or Pakistan.
1. Theme and **editor**: Avada Builder (classic) Code Block, or the block editor's Custom HTML block. Versions.
   First check `shared/domains.md`: on an **Elementor** domain, stop and tell the user (no Elementor pipeline yet; user, 2026-11-21).
2. **Header position**: a side header needs container queries. Fonts the theme already loads.
3. The full-width template name. Page options: title bar, footer widgets/copyright, **Show First Featured Image**.
4. Forminator installed (the user installs it if not). WP Mail SMTP sender (`it@` or `clyde@ssgc.group`). reCAPTCHA keys.
5. URLs: home, corporate training courses hub (category tabs and their `#tab-` hashes), lunch talks hub, Customized page,
   contact, about, privacy, terms, reviews page, site logo, footer course links, social links.
6. **Server stability**: repeated HTTP 500s mean you report it before building.
7. Stand-in images: 3–4 Media Library IDs with people in them.
8. **Country content:** contact details (Contact Us page: office, phone, hours + time zone), the national goal or vision
   (official name + year, with a source), 3–5 key sectors. **Never invent them**: ask the user.

On a country that already has a product, **recheck** every row and update its date. A fact that changed gets the new value
and a note of the old one.

### N7 · Map (`countries/<Country>/map/`)
If the country already has a map, check that its cities match the cities row and you're done. Otherwise:
1. Copy `countries/Qatar/map/map-config.json` to `countries/<Country>/map/map-config.json`; set `iso3`, `iso2`, `out`,
   the ADM1 → region `groups`, and the place names (value `null`).
2. Run `python3 -I shared/tools/make-map-data.py countries/<Country>/map/map-config.json`. It downloads geoBoundaries
   borders, looks up the places on Nominatim and prints every hit.
3. **Check every Nominatim hit** (the arrow marks the pick) and fix wrong ones by hand in the config, then re-run. Very
   large or island countries: raise `tolerance_deg` / `min_area` until the SVG path stays small.

One map per country, for every product: each page's builder picks the pins it shows. Don't write a per-country map script.

---

## Product part (once per country × product)

### N5 · Page target
- `lunch-talks`: find the staging post and record its title, URL, **post ID** and edit URL (different on every domain).
- `customized`: confirm **no Customized page exists** yet. If one does, stop and ask. Check that the slug
  `customized-corporate-training-in-<country>` is free. The page itself is created in Stage 3.
- `courses`: open the domain's live *21st Century Skills in the Workplace Training Course in <Country>* page, record its
  **post ID**, edit URL, status and template. Not found → ask. Also the per-country content of its `DOMAIN.md` part:
  currency and the 4 prices (from the domain's course pages; **never invent a price**: ask the user) and the top 6
  course category pages.

### N6 · Enquiry form
Export the reference form from the table above, localise it, import it on the target domain
(`shared/rules/forminator-form.md`: method and localisation checklist). Before importing, check the localised file:
`python3 -I shared/tools/check-form.py form.json --country "<Country>" --iso2 xx --sender <SMTP sender> --old <source> --old-iso2 yy`. Record the form ID in the product's part of
`DOMAIN.md`. The user adds the reCAPTCHA keys if the site has none.

### N8 · First-page decisions, then check
Ask the product's first-page decisions (its part of `shared/DOMAIN-TEMPLATE.md`) **in one message**, and record them with
the date. Then run `check "<Country>"`. **Stage 0 is done when `check` reports no open items** (exit code 0): unfilled
`DOMAIN.md` rows, blank decisions, missing map data, a missing form ID.

**Checkpoint:** `check` passes, and the user has seen the decisions. Commit.

## Adding a product
Add an entry to `PRODUCTS` in `shared/tools/new-country.py`, a row to the table above, a part to
`shared/DOMAIN-TEMPLATE.md`, and `products/<product>/` (job guide, `WORKFLOW.md`, `rules/`, `tools/`).
