# Layout rules: from mock-up to HTML (every page)

## Structure
- One `<section id="<prefix>-<name>">` per section, in the section map's order. Exactly **one H1**; section headings H2.
- Real HTML text, never text baked into images. No logo / menu bar (U1), no section numbers (D1).
- Keep the mock-up's soul and simplify as `fidelity.md` says.

## Image slots (stand-ins from the Media Library)
- Every photo slot uses an **existing image of the site's Media Library** until the final photos at Stage 4. Upload
  nothing. Pick the closest fit (people, office, meeting, the country's skyline).
```html
<figure class="x-img" data-img="IMG-01" style="aspect-ratio:16/10">
  <img src="<media URL>" alt="" data-standin="<media ID>" style="width:100%;height:100%;object-fit:cover">
</figure>
```
- The slot sets the shape, so swapping the photo never moves the layout. Stand-ins have an empty `alt`.
- **Wide enough:** at least as wide as its slot at 1920 (a full-bleed hero 1920px or more), with `srcset`.
- **Not a picture another page of the site shows**, judged by the picture, not the media ID (a `-1` suffix is the same
  photo uploaded again). List the uploads the site's public pages show and pick one that is in none of them.
- Number the slots top to bottom (`IMG-01`…; backdrops `BG-01`…) and record each in `section-map.md`: ID · section · ratio ·
  stand-in ID.
- **Backdrops** only where the user or the mock-up's kept design asks (U22): an image slot from the first build. Size a
  scene by its height and anchor it to its corner (`height:100%;width:auto;right:0;bottom:0`), not `object-fit:cover`.

## Icons
Inline SVG, never image prompts; keep the mock-up's colour coding (it drives the hover shadow, D4). Styles, the library and
card banners: `icons.md`.

## The map
- **One per country, the same on every page** (U6): real borders, true pin positions, the same cities. It lives in
  `countries/<Country>/map/` and is made once at Stage 0 (`shared/new-country.md` → N7).
- `kti_build.country_map(<country folder>)` draws the SVG and the city list from the `page` block of `map-config.json`. A
  page never picks its own pins or projection; its CSS colours the classes (`km-land`, `km-borders`, `km-pin`,
  `km-label`, `km-r1`…) with its palette.
- Country-wide looks, set in `map-config.json`, never per page: `page.float` (shadow and raised edge, no card behind the
  map) · `page.reef` (a glow round the coast) · `page.gradient` · `page.districts` (one pastel per region).

## Interactive parts
FAQ: `<details>` accordion (D7). Sliders in a mock-up: static bars, not inputs. Enquiry form: ours (`forms.md`), the card
around it styled like the mock-up. Email: always `contact@knowlesti.sg`.

## Responsive
- **320 to 1920px** with no sideways scroll, nothing cut off, even card rows (`kti.layoutAt`).
- The layout breaks with **container queries** (`.x-page{container-type:inline-size}`, `@container`, `cqi`), never viewport
  `@media` or `vw`: a side header makes the page column narrower than the window. A container query never styles the
  container itself: set such variables on its children.
- **Side-header sites:** the menu appears from about 1150px, so an ordinary laptop leaves an 850–950px column. Hero and CTA
  photo layouts stay side by side down to the phone breakpoint, and the report also runs at **1180 and 1280**.
- Give new graphics inside a card their own class: older rules that target every `svg` in it catch them too.
