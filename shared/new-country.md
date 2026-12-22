# Stage 0: set up a country (every product)

- **Country part** (N1–N4, N7), **once per country**, in one session: folders, access, site checks, map, country content.
- **Product part** (N5, N6), **once per country × product**: the page to build on and the enquiry form. A second product
  **rechecks the site facts** (N4): they change.
- Facts go into `C/DOMAIN.md` with their date, never only in chat. Read `countries/ideas.md` first, if there is one.

## One session first
A country whose country part is still open gets **one** session, whatever the product: two at once overwrite each other's files.
`job.py` prints the reminders:
1. First line to the user: *"New country: start no other <Country> session until I say Stage 0 is done."*
2. When `check "<Country>"` shows no country-part issue: *"<Country> is set up: other <Country> sessions can start now."* Say it
   again in the closing message.
3. A second session that finds the country part open asks in one line whether another session is still running; if so it stops.

Then the product parts of different products may run in parallel. A product that takes its look from another page
(`product.json` → `look_from`) waits until that page is built.

## The script
```bash
python3 -I shared/tools/new-country.py new "<Country>" [--subdomain ae] [--iso2 ae --iso3 ARE] [--json]
python3 -I shared/tools/new-country.py add-product <product> "<Country>" [--templates <folder>] [--json]
python3 -I shared/tools/new-country.py check "<Country>" [--json]
```
It never prompts, never touches a website and never overwrites a file; `check` is read-only. Exit `0` = done · `1` = open items ·
`2` = usage error. Do `next`, then `check` again, until it exits 0.

## Guardrails
- Stage 0 changes one thing on the site: it imports the enquiry form (N6). A session the user calls "setup" skips N6.
- The user signs in and enters every password, key and code.

## Country part (once per country)

### N1 · Folders
`new` makes `C/` with `DOMAIN.md` (`shared/domain-template.md`) and `map/`. `add-product` makes the product folder with
`templates/` and `images/`, copies the mock-ups in as `template-1.png…`, and adds a `DESIGN.md` stub and the product's part of
`DOMAIN.md`.

### N3 · Access and the browser helpers
Open wp-admin; a login page or a 404 → the user signs in. Start the bridge and install the helpers (`shared/pipeline.md` → The
bridge). Record the access row.

### N4 · Site checks
In a signed-in tab: `eval(localStorage.ktiTools); await kti.siteCheck([<paths>])` with every URL you are about to record. **A 200 is
not proof:** a page flagged `EMPTY?` is not used as a link. Record each answer in `DOMAIN.md`:
1. **Page builder**, theme and editor, read in wp-admin → Plugins and Themes. If `countries/domains.md` exists and disagrees, ask the
   user. A product that cannot be saved on this builder stops here (`shared/rules/core/wordpress.md` → The sites).
2. Header position (top or side) and the fonts the theme loads.
3. Avada: the full-width template name (`100-width.php`), page options, Code Block encoding.
4. Forminator installed (else the user installs it), the WP Mail SMTP sender, reCAPTCHA.
5. URLs: home, courses hub (with its category tabs' `#tab-` hashes), lunch talks hub, Customized page, contact, about, privacy, terms,
   reviews, logo, footer course links, social links. **Take pages from the site menu's links**, never from a guessed address: WordPress
   redirects a wrong one to some other page.
6. Server stability: repeated 5xx → report before building.
7. Stand-in images: 3–4 Media Library IDs with people in them (`kti.media('office')`…).
8. **Country content:** demonym, cities, contact details, the national goal or vision (official name, year, source), 3–5 key sectors.
   **Never invent them:** whatever no page shows goes into one message to the user.

### N7 · Map (one per country, for every page)
Made only when a product of the country shows one. A page without: a row `| Map | none (<date: why>) |` in its part of
`DOMAIN.md`.
1. Fill in `C/map/map-config.json` (format: `shared/map-config.template.json`): `iso3`, `iso2`, `out`, the region `groups`, place names
   (value `null`).
2. `python3 -I shared/tools/make-map-data.py C/map/map-config.json` downloads the borders (geoBoundaries) and looks the places up
   (Nominatim). **Check every hit** is the town, not a road or a region's centre; fix wrong ones in the config and run it again.
   Large or island countries: raise `tolerance_deg` / `min_area` until the SVG path stays small.
3. Add the **`page` block**: projection, cities by region, label sides, leader lines, internal borders (format:
   `shared/tools/kti_build.py` → `country_map`). `python3 -I shared/tools/map-preview.py "<Country>"` and look at the PNG.
4. The user's yes to the borders, once per country: an *Open question* (default: as drawn); the answer goes in *Map borders
   approved*.
- **Reusing a map already on the site:** save its SVG and CSS into `map/` and add a `reuse` block (`svg`, `css`, `from`). The
  builders cannot draw one yet, and it cannot take the shared looks: redrawing is usually better.

## Product part (once per country × product)

### N5 · Page target
The guide → Stage 0 names the live page and what else to record. For every product:
- Record the live page's title, URL, post ID, edit URL, builder and template. Not found → ask.
- Check that the draft slug (`<live slug>-draft`) is free.
- `kti.page(<ID>)`: `revisions` > 0 → record it. Revisions off → say so: then the backup is the only way back.

### N6 · Enquiry form
`shared/rules/core/forms.md` → Making it. No import when the *form ID* row already says `none`: that page has no form (unless the user asks for one).

### Then: check
**Stage 0 is done when `check "<Country>"` exits 0.** Commit, and go on to Stage 1 in the same session.

## Adding a product
Add `products/<product>/` with `product.json` (its fields: `shared/tools/kti_products.py`), `domain-part.md`, `guide.md`, `prompt.md`,
`checklist.md` and `starter.py`, a skill, and a row in `AGENTS.md`. The tools find it by its folder.
If its builder needs a course or talk list, add `sample.py` too. Then `python3 -I shared/tools/self-test.py` must pass: it sets up two
made-up countries in a temporary copy and builds every page and form.
