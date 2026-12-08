# Stage 0 — set up a country (every product)

First written 2026-11-19 (Qatar, Pakistan), split into a country part and a product part on 2026-11-21, updated
2026-11-26 (defaults instead of first-page questions, the bridge, one map per country). Paths are from the project root.

- **Country part** (N1–N4, N7), **once per country**: folders, sign-in, site checks, map, stand-in photos, country
  content → the country part of `countries/<Country>/DOMAIN.md`. Do it in **one** session before any other session of
  that country starts (India, 2026-11-25: three sessions at once overwrote one map config and one border download, and
  hit Nominatim's limit). See *One session first* below.
- **Product part** (N5, N6), **once per country × product**: the page to build on and the enquiry form → that product's
  part of `DOMAIN.md`. A second product **rechecks the site facts** (N4): they change (Avada 7.16 → 7.17 between two jobs).
- There are no first-page questions any more: each product's job guide has **defaults**; a job command's other answers
  are noted in `DOMAIN.md` with the date. Read the open items in `shared/ideas.md` first.

## One session first (user, 2026-12-08)
A country with no folder (or with its country part still open) gets **one** session, whatever the product. Every other
session of that country waits until this one has finished the country part (user, 2026-12-08: a leadership and a corporate
mother page started together on one new country got in each other's way). `shared/tools/job.py` prints the reminders:
1. **First line to the user** in that session: *"New country: start no other <Country> session until I say Stage 0 is
   done."*
2. **When `check "<Country>"` shows no country-part issue** (usually at the end of N7, before the product part is
   finished), one line: *"<Country> is set up: other <Country> sessions can start now."* Say it again in the closing
   message.
3. **A second session** that finds the country part still open asks the user in one line whether another session of
   that country is still running; if so it stops and says to come back when that one says Stage 0 is done. (A session
   the user started to carry on an interrupted setup just goes on.)
4. **Mother pages, a stricter order:** the corporate page copies the leadership page's enquiry form and look, so start
   `/motherpages-corporate` only once the leadership page is built (`job.py` stops it while the leadership part is
   still at intake). The lunch mother page has mock-ups of its own and only waits for the country part.

The product parts of different products (N5, N6) may then run in parallel sessions: they write different parts of
`DOMAIN.md` and different folders.

## The script
```bash
python3 -I shared/tools/new-country.py new "<Country>" [--subdomain ae] [--iso2 ae --iso3 ARE] [--json]
python3 -I shared/tools/new-country.py add-product <lunch-talks|customized|courses|leadership|corporate|lunch-mother|about|contact> "<Country>" [--templates <folder>] [--json]
python3 -I shared/tools/new-country.py check "<Country>" [--json]
```
It never prompts and never touches a website; `new` and `add-product` never overwrite a file; `check` is read-only.
`--json` gives `{ok, exit, next, issues:[{part, step, msg}], warnings, info}`. Exit `0` = done · `1` = open items ·
`2` = usage error. Do `next` first, then run `check` again, until it exits 0. Names match folders case-insensitively.

| Product key | Folder | Form to export (`shared/rules/forms.md`) | Page target |
|---|---|---|---|
| `lunch-talks` | `countries/<C>/lunch-talks/` | India **82478** (`shared/rules/forms.md`) | live page: the staging post *10 Ways To Overcome A Fear Of Networking Lunch Talk*; the work: a new draft page, pushed onto it |
| `customized` | `countries/<C>/customized-corporate/` | Pakistan **84464** | a new draft page (Stage 2): pushed onto the site's Customized page, or published if there is none |
| `courses` | `countries/<C>/corporate-training/` | Taiwan **82783** (the course form) | live page: the *21st Century Skills in the Workplace* course page; the work: a new draft page, pushed onto it |
| `leadership` | `countries/<C>/motherpages-leadership/` | none: reuses the domain's Customized form | a new draft page (Stage 2); the live *Leadership Training Courses in <Country>* page is backed up and only replaced on "push to live" |
| `corporate` | `countries/<C>/motherpages-corporate/` | a copy of the domain's leadership enquiry form, own subject | a new draft page (Stage 2); the live *Corporate Training Courses in <Country>* hub is backed up and only replaced on "push to live"; **no mock-ups** (the leadership page is the design) |
| `lunch-mother` | `countries/<C>/motherpages-lunch/` | a copy of the domain's leadership enquiry form (none: the newest lunch form of another domain), own name and subject | a new draft page (Stage 2); the live *Lunch Talks in <Country>* hub is backed up and only replaced on "push to live"; **mock-ups of its own** since 2026-12-08 (`--templates <folder>`; before: the leadership page's structure, a theme of its own) |
| `about` | `countries/<C>/about-us/` | none: the page has no form (its buttons go to the Contact page) | a new draft page (Stage 2); the live *About Us* page (from the site menu; `/about/` only redirects, usually to `/about-us/`) is backed up and only replaced on "push to live" |
| `contact` | `countries/<C>/contact-us/` | a copy of the domain's Customized form, own name and subject (Pakistan 84464 when it has none) | a new draft page (Stage 2); the live *Contact Us* page (from the site menu: `/contact/` or `/contact-us/`) and its old form keep working until "push to live" |

## Guardrails
- Stage 0 changes one thing on the website: it imports the enquiry form (N6). A session the user calls "setup" changes
  nothing on the website, so it skips N6.
- The user signs in and enters every password, reCAPTCHA key and 2FA code. One browser.
- Facts go into `DOMAIN.md`, with the date. Never only in chat or in an agent's memory.

---

## Country part (once per country)

### N1 · Folders (files only)
`new "<Country>"` creates `countries/<Country>/` with `DOMAIN.md` (from `shared/DOMAIN-TEMPLATE.md`) and `map/`.
`add-product` adds the product folder with `templates/` and `images/`, the mock-ups copied in as `template-1.png…` in
name order, a `DESIGN.md` stub and that product's part of `DOMAIN.md`.

### N3 · Access and the browser helpers
Open wp-admin in the browser; a login page or a 404 (hidden login) → the user signs in. Start the bridge and install the
helpers on this site (`shared/PIPELINE.md` → The bridge). Record the access row (date, agent, browser).

### N4 · Site checks (one list for every product)
In a signed-in tab: `eval(localStorage.ktiTools); await kti.siteCheck([<paths>])` (read-only) answers most of this in one
call: give it every URL you are about to record (home, hubs, contact, about, privacy, terms, reviews, footer course
links, category pages). **A 200 is not proof:** it reports each page's content length, and a page flagged `EMPTY?` is not
used as a link (India, 2026-11-25: 49 of 53 category pages answered 200 with no content). Record each answer in the
country part of `DOMAIN.md`.
1. Theme and editor (Avada Builder Code Block). First check `shared/domains.md`: on an **Elementor** domain, stop and
   tell the user (no Elementor pipeline yet; user, 2026-11-21).
2. Header position (a side header needs container queries) and the fonts the theme already loads.
3. The full-width template name (`100-width.php`) and the Avada page options. Code Block encoding.
4. Forminator installed (the user installs it if not), the WP Mail SMTP sender (`it@` or `clyde@ssgc.group`), reCAPTCHA.
5. URLs: home, corporate training courses hub (category tabs and their `#tab-` hashes), lunch talks hub, Customized
   page, contact, about, privacy, terms, reviews page, site logo, footer course links, social links.
6. Server stability: repeated HTTP 500s → report before building.
7. Stand-in images: 3–4 Media Library IDs with people in them (`kti.media('office')`…).
8. **Country content:** contact details (Contact Us page: office, phone, hours + time zone), the national goal or vision
   (official name + year, with a source), 3–5 key sectors. **Never invent them:** whatever no page shows goes into one
   message to the user, all together.

On a country that already has a product, **recheck** every row and update its date; a changed fact gets the new value
and a note of the old one.

### N7 · Map (`countries/<Country>/map/`): one map for every product
**A page without a map** (user, Seychelles mother pages 2026-12-04: "map: none, as the leadership page"): put a row
`| Map | none (<who, date: why>) |` in that product's part of `DOMAIN.md`; `check` then needs no map for it. The map is
made only when a product of the country shows one.

If the country already has a map, check its cities match the *Cities* row and you're done. Otherwise:
1. Copy `countries/Qatar/map/map-config.json`; set `iso3`, `iso2`, `out`, the ADM1 → region `groups` and the place names
   (value `null`).
2. `python3 -I shared/tools/make-map-data.py countries/<Country>/map/map-config.json` downloads geoBoundaries borders
   (it refuses an empty or broken download), looks the places up on Nominatim and prints every hit. **Check every hit**
   (the arrow marks the pick); fix wrong ones by hand in the config, then re-run. Large or island countries: raise
   `tolerance_deg` / `min_area` until the SVG path stays small.
3. Add the **`page` block** to `map-config.json` (the drawn map: projection, the cities shown grouped by region, label
   sides, leader lines for a dense cluster, internal borders yes/no; format in `shared/tools/kti_build.py` →
   `country_map`), then `python3 -I shared/tools/map-preview.py "<Country>"` and look at the PNG. Every product of the
   country draws exactly this map; the first page's build may fine-tune the labels here, never in a builder.
4. The borders' yes from the user, once per country: an *Open question* (default: as drawn) in the first checkpoint
   report; the answer goes in the *Map borders approved* row.
5. **Reusing a map already on the site** (user, Taiwan 2026-12-01: "reuse the existing Taiwan map on the web page"): save
   its SVG(s) and CSS into `map/` and add a `reuse` block to `map-config.json` (`svg`, `css`, `from`); `check` then needs no
   geoBoundaries data and no `page` block, and every product of the country shows that map. (Taiwan redrew its map the
   same day: a reused SVG can't take the shared looks such as the floating map; the builders don't inline one yet, ideas #40.)

---

## Product part (once per country × product)

### N5 · Page target
- `lunch-talks`: find the staging post (`kti.find('Fear Of Networking')`) and record its title, URL, post ID, edit URL
  and template; check the draft slug `<its slug>-draft` is free. Also whether the Customized page and a privacy page
  exist (published).
- `customized`: is there a Customized page already (`kti.find('Customized Corporate Training')`)? Yes → record it as the
  live page (post ID, URL, builder, template) and check the draft slug `customized-corporate-training-in-<country>-draft`
  is free. No → check the slug `customized-corporate-training-in-<country>` is free (the draft takes it).
- `leadership`: the live *Leadership Training Courses in <Country>* page (post ID, builder, template), the draft slug
  `leadership-training-courses-in-<country>-draft` free, the Customized form ID to reuse
  (`products/motherpages-leadership/LEADERSHIP-PAGE.md` → Stage 0). No map needed.
- `corporate` (2026-12-03): the live *Corporate Training Courses in <Country>* hub (post ID, builder, its category tabs),
  the draft slug `corporate-training-courses-in-<country>-draft` free, `course-catalogue.md` from the hub
  (`products/motherpages-corporate/tools/hub-catalogue.py`), the corporate form (N6: the leadership form copied with its
  own name and subject). The map is the country's one map (it is on the page). Best after the domain's leadership page.
- `lunch-mother` (2026-12-03): the live *Lunch Talks in <Country>* hub (post ID, builder, what it holds), the draft slug
  `lunch-talks-in-<country>-draft` free, `talk-catalogue.md` from the hub (`products/motherpages-lunch/tools/hub-talks.py`:
  the hub has no categories, the tool suggests areas), the lunch form (N6: the leadership form copied with its own name
  and subject). The map is the country's one map. Best after the domain's leadership page.
- `courses`: the domain's live *21st Century Skills in the Workplace Training Course in <Country>* page: post ID, edit
  URL, status, template (not found → ask); the draft slug `<its slug>-draft` free. The per-country content of its part: currency and the 4 prices from the
  domain's own course pages (**never invented**; none published → ask), and the top 6 course category pages.
- `about` (2026-12-08): the live About page **from the site menu's "About Us" link** (follow the redirect: `/about/` is
  WordPress guessing), its post ID, builder and template; the draft slug `<live slug>-draft` free; *Enquiry form ID* =
  `none`; the Contact page's real URL in the country part (the page's buttons go there). Map optional.
- `contact` (2026-12-08): the live Contact page **from the site menu's "Contact Us" link** (Philippines: `/contact/`
  redirects to a lunch talk, the page is `/contact-us/`), its post ID, builder, template and the form it shows now; the
  draft slug free; *Contact details* in the country part (only what the domain's pages show); the contact form (N6). The
  map is the country's one map.
- **Every product** works on a draft page from Stage 2 and changes the live page only by the push, on the user's word
  (user, 2026-12-02: `shared/PIPELINE.md` → Draft page and push).
- `kti.page(<ID>)` on an existing page: `revisions` > 0 means WordPress keeps revisions (record it in the *Revisions*
  row). Revisions off → say so: then the backup is the only way back.

### N6 · Enquiry form
Export the reference form, localise it, check it, import it (`shared/rules/forms.md`: the method, all through the
bridge). Record the form ID in the product's part of `DOMAIN.md`. The user adds the reCAPTCHA keys if the site has none.

### Then: check
`check "<Country>"` reports every unfilled row and missing map data. **Stage 0 is done when it exits 0.** Commit. The
job goes straight on to Stage 1 in the same session (Intake).

## Adding a product
Add an entry to `PRODUCTS` in `shared/tools/new-country.py` and `shared/tools/job.py`, a row to the table above, a part
to `shared/DOMAIN-TEMPLATE.md`, and `products/<product>/` (job guide, `PROMPT.md`, `rules/`, `tools/`).
