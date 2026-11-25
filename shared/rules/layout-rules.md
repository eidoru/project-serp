# Layout Rules — Translating Templates into HTML

Written for Lunch Talks; holds for every product. What the page must *contain* is in the product's checklist
(`products/<product>/rules/*-checklist.md`). How it must *behave* is in
`design-rules.md`. This file covers how to turn a template image into HTML.

## Fidelity
- **Read `fidelity.md` first.** Keep the template's soul (palette, type, header pattern, section
  layout, icon style, one signature motif), and simplify tedious details the way the Seychelles page did.
- **Template text is not used.** Its words only show length and tone (e.g. a 3-phrase tagline, a short
  card line). The copy comes from the staging post's topic (see AGENTS.md → Where the content comes
  from) and must meet the checklist (e.g. FAQ count,
  duration names).
- Decorative backgrounds (skyline line-art, geometric lattice, diagonal corners, scenery) are
  **optional** (SOP). Drop them or make them image slots, never drawn scenery (design rule U22). They are never image-prompt targets,
  **unless the user asks for backdrop images** (India Lunch Talk, user, 2026-11-25): then each is an image slot, prompted at Stage 5.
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
  ChatGPT's final image arrives. **Don't upload anything new.**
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
- Number slots top to bottom across the whole page (`IMG-01`, `IMG-02`…). Expect about 4 (`fidelity.md`).
- Record each slot in `section-map.md` / `image-prompts.md` as: ID · section · ratio · stand-in media ID.
- Final images use the low-end-device technique in design rule D11.

## Icons and illustrations
- Icons are **not** image prompts. Use inline SVG and keep the template's icon colour coding
  (it also drives the hover-shadow colour, D4).
- **SVG-style cards** replace tedious template parts **only when the user explicitly asks**, naming
  the section. Follow `svg-style-guide.md` (3 reference styles: wave banner, scene tile, course card).
- §9 map: an inline SVG from real country borders, with pins at true positions (user, 2026-11-18: "as accurate
  as possible", styled like the template). Method (Qatar):
  - Borders: geoBoundaries gbOpen ADM0 + ADM1 GeoJSON (country outline + municipality borders), simplified with
    **`shared/tools/make-map-data.py countries/<Country>/map/map-config.json`** (any country, 2026-11-19; it downloads the borders and
    looks up the places) into `countries/<Country>/map/<country>-map.json`. This is reusable by every talk on that domain.
    Example config: `countries/Qatar/map-config.json` (it reproduces `qatar-map.json` exactly).
  - Places: OpenStreetMap Nominatim (`countrycodes=<cc>`, generic User-Agent, 1 request/s). Check each hit is
    the town/suburb, not a road or the municipality centroid, and store `[lon, lat]` in the JSON.
  - Drawing: equirectangular projection true at the country's mid-latitude, simplified ~1px. Styling follows the
    domain's template (Qatar's is in `countries/Qatar/DESIGN.md`): land fill, internal borders, pins in the brand colour, white-halo labels.
  - A dense city cluster (e.g. Greater Doha): dots at true positions inside a dashed box, labels in west/east
    columns with thin leader lines. Render-check the SVG locally with `rsvg-convert` before pasting.

## Interactive parts
- FAQ → `<details>/<summary>` accordion, 10 items, one open at a time (D7).
- Customisation (template §08 sliders) → static visual bars, not real inputs.
- Enquiry form → **Forminator**, styled like the template (see `wordpress-rules.md` → Forms).
- Email addresses → always `contact@knowlesti.sg`.

## Responsive
- Must work from **320px to 1920px** with no sideways scroll, nothing cut off and even card rows.
  Check at 375 / 768 / 1440 / 1920.
