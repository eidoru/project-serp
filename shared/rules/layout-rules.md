# Layout Rules — Translating Templates into HTML

Written for Lunch Talks; holds for every product. What the page must *contain* is in the product's checklist
(`products/<product>/rules/*-checklist.md`). How it must *behave* is in
`design-rules.md`. This file covers how to turn a template image into HTML.

## Fidelity
- **Read `fidelity.md` first.** Keep the template's soul (palette, type, header pattern, section
  layout, icon style, one signature motif), and simplify tedious details the way the Seychelles page did.
- **Mock-up text:** Lunch Talks don't use it (design only: its words only show length and tone, e.g. a 3-phrase
  tagline; the copy comes from the staging post). Customized and course pages use it wherever the checklist leaves the
  wording open (`content-rules.md`). Either way the checklist's counts win (FAQ count, duration names).
- Decorative backgrounds (skyline line-art, geometric lattice, diagonal corners, scenery) are
  **optional** (SOP). Drop them or make them image slots, never drawn scenery (design rule U22). They are never image-prompt targets,
  **unless the user asks for backdrop images** (India Lunch Talk, user, 2026-11-25): then each is an image slot, prompted at Stage 4 (photos, the last stage).
  Asked again on the India course page the same day ("replace all vectorized backdrops … into images as per the template"): where a mock-up's
  landmark or plant backdrop is kept, **make it an image slot from the first build, never a finished vector drawing**. U19 still holds.
  A kept backdrop sits **behind the content and gets no height of its own** (U24; user, 2026-11-25), even where the mock-up gives it a band.
  Size a scene by its **height and anchor it to its corner** (`height:100%;width:auto;right:0;bottom:0` in an `overflow:hidden` box), not `object-fit:cover`:
  on wide screens cover cuts the tops of the monuments, the height rule always shows the whole picture (India Lunch Talk, 2026-11-25).

## Structure
- **Skip the logo/menu top bar** in templates. Only build the sections (user, 2026-11-18).
- One `<section>` per checklist section, `id="lt-<name>"` (e.g. `lt-hero`, `lt-about`,
  `lt-framework`), in **checklist order**.
- **No big section numbers** (design rule D1). Keep the template's small label + thin line,
  minus the number: `—— LUNCH TALK`.
- Exactly **one H1** (the hero title). Section headings are H2.
- Text stays as real HTML text and is never baked into images.

## Image slots (stand-in images from the Media Library) (user, 2026-11-18)
- Every photo slot uses an **existing image from the domain's Media Library** as a stand-in until
  ChatGPT's final image arrives (Stage 4, the last stage). **Don't upload anything new.**
- Pick the closest fitting image you can find (people, office, meeting, the country's skyline). Find candidates
  in *Media → Library* (list view, search "office", "meeting", "team", the country name…).
- Each slot is tagged so it can be found and swapped later:
  ```html
  <figure class="lt-img" data-img="IMG-01" style="aspect-ratio:16/10">
    <img src="<media URL>" alt="" data-standin="<media ID>" style="width:100%;height:100%;object-fit:cover">
  </figure>
  ```
  - The **slot** (`figure` + `aspect-ratio`) sets the final shape, and `object-fit:cover` crops the
    stand-in to it, so swapping in the real image never moves the layout.
  - `data-standin` holds the media ID, so the final sweep can confirm none are left.
  - Stand-ins get an empty `alt`. The real alt text comes with the final image.
- **Wide enough for its slot** (Seychelles corporate mother page, Tweaks 1, user 2026-12-04: *"Find a better hero image
  and fix the blur"*: a 1254px square stand-in was stretched over a 1440–1920px hero): a stand-in is at least as wide
  as its slot at 1920 (a full-bleed hero or band: 1920px or more, landscape), with WordPress's own sizes as `srcset`
  when it has them. Check `media_details.width` before picking.
- **Not a picture another page of the site shows** (Greece corporate mother page, Tweaks 1, user 2026-12-14: *"Use a different
  hero image because Lunch Talk Topics already use it"*: hero stand-in 7059 `…-hero-1.webp` was 7052 `…-hero.webp` uploaded
  again, and the lunch hub had since taken 7052). Check **by picture, not by media ID**: a `-1` / `-2` suffix is the same
  photo re-uploaded. Before picking (and in a tweak round that touches a photo), list the uploads the site's public pages
  show (curl the home page, the mother pages and the child pages, `grep -o 'uploads/…webp'`, sizes stripped) and pick one
  that is in none of them.
- Number slots top to bottom across the whole page (`IMG-01`, `IMG-02`…). Expect about 4 (`fidelity.md`).
- Record each slot in `section-map.md` / `image-prompts.md` as: ID · section · ratio · stand-in media ID.
- Final images use the low-end-device technique in design rule D11.

## Icons and illustrations
- Icons are **not** image prompts. Use inline SVG and keep the template's icon colour coding
  (it also drives the hover-shadow colour, D4).
- **SVG-style cards** replace tedious template parts **only when the user explicitly asks**, naming
  the section. Follow `svg-style-guide.md` - **The map: one per country, the same on every product** (user, 2026-11-26; U6). Real borders and true pin positions
  ("as accurate as possible", user 2026-11-18), styled with the page's palette:
  - Data, once per country at Stage 0 (`shared/NEW-COUNTRY.md` → N7): geoBoundaries gbOpen ADM0 + ADM1, simplified by
    `shared/tools/make-map-data.py countries/<Country>/map/map-config.json` into `<country>-map.json`; places from
    OpenStreetMap Nominatim (`countrycodes=<cc>`, generic User-Agent, 1 request/s), each hit checked to be the town, not a
    road or a region's centre.
  - The drawn map, once per country (the first page that shows it): the `page` block of `map-config.json` holds the
    projection, the cities shown, their regions and label sides, leader lines for a dense cluster, and whether internal
    borders are drawn. `kti_build.country_map(<country folder>)` draws the SVG and the city list from it for **every**
    product, so the Lunch Talk, Customized and course pages show the same cities in the same places. A page never picks
    its own pins or projection. Check it once: `python3 -I shared/tools/map-preview.py <Country>` (SVG + PNG).
  - The SVG uses classes (`km-land`, `km-borders`, `km-pin`, `km-label`, `km-r1`…): each page's CSS colours them with
    its palette. No sea or neighbouring-country labels.
  - The user's yes to the borders is asked once per country (Stage 0), never per page.
  - **Floating map** (Belize, user 2026-11-30: "Generate a floating/transparent map. Apply the changes on all pages."):
    `map-config.json` → `page.float` adds a soft shadow and a thin raised edge under the land (`km-shadow`, `km-depth`;
    colours in `page.style` → `shadow`, `shadow_op`, `depth`), and the pages show the map with no card or backdrop behind
    it. Also `page.reef` (a turquoise glow round the coast) · `page.gradient` (land lit from the top left,
    `style.land` → `land2`) · `page.districts` (one pastel per region, `style.dists` in the data's order). Belize uses
    float + reef + districts (user picked from three styles shown side by side, 2026-11-30). A country decision like
    `style`, not a default (say "rule" to make it every country's).

-check the SVG locally with `rsvg-convert` before pasting.

## Interactive parts
- FAQ → `<details>/<summary>` accordion, 10 items, one open at a time (D7).
- Customisation (template §08 sliders) → static visual bars, not real inputs.
- Enquiry form → **Forminator**: our form, never the mock-up's fields; the card around it styled like the mock-up (`forms.md`).
- Email addresses → always `contact@knowlesti.sg`.

## Responsive
- Must work from **320px to 1920px** with no sideways scroll, nothing cut off and even card rows.
  Check at 320 / 375 / 768 / 1440 / 1920 in one call (`kti.layoutAt`).
- **Side-header sites: the column jumps** (Taiwan Customized, user 2026-12-01: "if I resize my browser, the hero image and the
  CTA image just breaks the whole layout"). The side menu appears from a ~1150 px window, so a 1180–1280 px window leaves an
  850–950 px column, narrower than a 1100 px window without it. A stacked photo layout written for tablets (`@container
  (max-width:960px)`: photo under the text) then shows on ordinary laptops as a huge photo band. **Hero and CTA photo
  layouts stay side by side down to the phone breakpoint** (stack only ≤767px, where their photos are hidden anyway), and
  the report also runs at **1180 and 1280** on a side-header site: `kti.layoutAt(url, [320, 375, 768, 1180, 1280, 1440, 1920])`.
