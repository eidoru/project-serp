# New country: one scaffolding pipeline for every product

**Use this file for Step 0 (domain setup) of any product**: Lunch Talks, Customized Corporate Training, Corporate
Training Courses, and any product added later. Each product's `WORKFLOW.md` Step 0 points here. This file sets the **order and the definition
of done**. The product's own files still hold what is specific to it (its `DOMAIN-TEMPLATE.md`, its form, its checklist).
First written 2026-11-19 from the Qatar (Lunch Talks) and Pakistan (Customized) setups.

**Each product has its own shortcut**, so an assigned task never needs the product key. From the product folder:
`python3 -I tools/new-country.py new "<Country>"` and `python3 -I tools/new-country.py check "<Country>"`.
The shortcut fills in its product and runs `_shared/tools/new-country.py`, the one script that holds the logic.
Call the shared script directly (`… new <product|both|all> "<Country>"`) only to set up a country for several products at
once (`both` = Lunch Talks + Customized, `all` = every product).

### For agents (the script's contract)
- It **never prompts** and **never touches a website**. `new` never overwrites a file, and `check` is read-only.
- Add **`--json`** for one JSON object on stdout:
  `{ok, exit, next, products:[{product, folder, status, issues:[{step, msg}], warnings, info}]}`.
- **Exit codes:** `0` = done (for `check`, Step 0 complete) · `1` = open items · `2` = usage or setup error (`{ok:false, error}`).
- Each issue is tagged with its step (N2–N8 below). **Do `next` first**, then run `check` again. Repeat until it exits 0.
- Country names are matched to existing folders case-insensitively (`pakistan` reuses `countries/Pakistan/`), so a
  differently typed name never makes a duplicate folder.
- Warnings (`!`) need the user: missing templates, a Customized page that already exists, ISO placeholders.

| Product key | Folder | Page folder | Form to export | Page target |
|---|---|---|---|---|
| `lunch-talks` | `Lunch Talks/` | `<talk-slug>/` (default `fear-of-networking`) | Qatar **90291** or Seychelles 12274 | the existing staging post "10 Ways To Overcome A Fear Of Networking Lunch Talk" |
| `customized` | `Customized Corporate Training/` | `customized-corporate-training/` | Pakistan **84407** or Nigeria 8531 | a new Draft page, created in Step 2 |
| `courses` | `Corporate Training Courses/` | `<course-slug>/` (**required**: `--page 21st-century-skills`) | the Customized form of that domain, or Pakistan **84407** | the **course staging page**: the domain's live 21st Century Skills course page, `/21st-century-skills-in-the-workplace-training-course-in-<country>/` (user, 2026-11-20) |

## Guardrails (same as every step)
- Step 0 changes only one thing on the website: it imports the enquiry form (N6). A session the user calls
  "setup" (setting up the workflow files themselves) changes nothing on the website, so skip N6 there.
- The user signs in and enters every password, reCAPTCHA key and 2FA code. One browser, one editor.
- Facts go into files, with the date. Never only in chat or in an agent's memory.

## The pipeline (N1–N8, all part of Step 0)

### N1 · Scaffold (files only, no browser)
```bash
python3 -I tools/new-country.py new "<Country>" [--subdomain ae] [--iso2 ae --iso3 ARE] \
    [--page <talk-slug>] [--templates <folder with the PNGs>] [--json]
```
`--page` is the page folder: the talk slug for Lunch Talks, the course slug for Corporate Training Courses (required there).
This creates `countries/<Country>/` (spaces become hyphens) with:
- `DOMAIN.md`, made from the product's `DOMAIN-TEMPLATE.md` with the country filled in;
- a `DESIGN.md` stub;
- the map files;
- `<page>/templates/`, `images/` and `backups/`, with the templates copied in as `template-1.png…` in name order.

It **never overwrites** a file. Use `--dry-run` to see what it would do.

### N2 · Reuse what the other products already know
If another product already has this country, the script copies (Customized first, then Lunch Talks; the first filled value wins):
- the **site facts** (login, theme, header position, fonts, form sender, URLs, footer links, cities, server) into the
  new `DOMAIN.md`, each marked *copied from …, recheck*;
- the **map** (`map-config.json`, `<country>-map.json`).

Recheck every copied row in N4: the site may have changed.
**A site fact found later in one product goes into both `DOMAIN.md` files** (`check` reports values that differ).

### N3 · Access
Open `wp-admin` in the browser. If you see a login page or a 404 (the login URL may be hidden by WPS Hide Login), the user signs in. Record
the access row (date, agent, browser).

### N4 · Site checks (one list for every product)
Record each answer in `DOMAIN.md`. Each one caused rework on Qatar or Pakistan.
1. Theme and **editor**: Avada Builder (classic) Code Block, or the block editor's Custom HTML block.
2. **Header position**: a side header needs container queries. Fonts the theme already loads.
3. The full-width template name. Page options: title bar, footer widgets/copyright, **Show First Featured Image**.
4. Forminator installed (the user installs it if not). WP Mail SMTP sender (`it@` or `clyde@ssgc.group`).
5. URLs: home, corporate training courses hub (category tabs and their `#tab-` hashes), lunch talks hub,
   Customized page, contact, about, privacy, terms, reviews page, site logo, footer course links, social links.
6. **Server stability**: repeated HTTP 500s mean you report it before building.
7. Stand-in images: 3–4 Media Library IDs with people in them.
8. `courses` only, the **per-country content** rows of its `DOMAIN-TEMPLATE.md`: currency and the 4 prices, the national
   goal or vision, key sectors, contact details (office, phone, hours + time zone), the top 6 course category pages.
   Read them from the domain's existing pages (course pages, Contact Us). **Never invent a price**: ask the user.

### N5 · Page target (product-specific)
- `lunch-talks`: find the staging post and record its title, URL, **post ID** and edit URL. The ID is different on every domain.
- `customized`: confirm **no Customized page exists** yet. If one does, stop and ask. Check that the slug
  `customized-corporate-training-in-<country>` is free. The page itself is created in Step 2.
- `courses`: the course staging page, the domain's live *21st Century Skills in the Workplace Training Course in <Country>*
  (the script pre-fills its URL; the slug is the same on every domain except the country name). Open it, record its
  **post ID** and edit URL. The ID is different on every domain. Not found → ask.
  Other courses are built on their own course pages, found in each course job's Step 1 (user, 2026-11-20).

### N6 · Enquiry form (every product, done once per domain)
Export the reference form from the table above, localise it, then import it on the target domain (leave "Change all recipients…" unticked).
The localisation checklist (the same for every product):
- **Country name**, including the lowercase `form_name` slug.
- `phone_international_country` = iso2, and the phone placeholder.
- **Subject** (the product's `rules/forminator-form.md`).
- From name `Knowles Training Institute <Country>`, and **From address** = the SMTP sender.
- **Brand colour**.
- Recipient `contact@knowlesti.sg`.

Then search the JSON for the old country's name and code: nothing must be left. Record the form ID in `DOMAIN.md`.
The user adds the reCAPTCHA keys.

### N7 · Map data
If N2 copied the map, check that the regions and cities match the cities row and you're done. Otherwise:
1. In `map-config.json`, set `iso3`, `iso2`, the ADM1 → region `groups`, and the place names (value `null`).
2. Run `python3 -I "../Lunch Talks/tools/make-map-data.py" countries/<Country>/map-config.json`.
3. **Check every Nominatim hit** and fix any wrong ones by hand.

Don't write a new per-country map script.

### N8 · First-page decisions, then verify
Ask the product's first-page decisions (the table in its `DOMAIN-TEMPLATE.md`) **in one message**, and record them with the date.
Then run:
```bash
python3 -I tools/new-country.py check "<Country>" [--json]
```
**Step 0 is done when `check` reports no open items** (exit code 0). It lists unfilled `DOMAIN.md` rows, blank decisions,
missing map data, a missing form ID, and site facts that differ from the other product.

**Checkpoint:** `check` passes, and the user has seen the decisions.

## Adding a product
Add an entry to `PRODUCTS` in `_shared/tools/new-country.py` (folder, page folder, fixed and later fields) and a row
to the table above. Copy `Lunch Talks/tools/new-country.py` into the new product's `tools/` and change `PRODUCT`
and the docstring. The product needs a `DOMAIN-TEMPLATE.md` with a `| Field | Value |` table and a decisions table whose blank
row is `| 1–N | | |`.
