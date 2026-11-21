# Qatar design system (qatar.knowlesti.com)

**Qatar-only.** Built from the Qatar templates and the user's choices on 2026-11-18 (first page: Fear of Networking).
Later Qatar pages reuse this look (one look per site). **Other domains don't copy it**: they take the
*essence* rules from `rules/design-rules.md` and get their own look from their own templates.
Reference build: `countries/Qatar/lunch-talks/build-page.py` (copy it for the next Qatar talk and change only the content).

## Site setup that shapes the layout
- **Left vertical side header (~360px).** The page column is ~1035–1095px at a 1440px window, so the layout uses
  **container queries** (`.lt-page{container:lt / inline-size}`, `@container lt (max-width:1100/900/640px)`, `cqi`).
- Avada needs: template **100% Width**, title bar **Hide**, footer widgets + copyright **No**,
  **Show First Featured Image = No**, and page-scoped CSS that removes `#main` padding, the 1170px row and column spacing.
- Fonts: the site loads Raleway only → Google Fonts **Source Serif 4** (600/700) + **Inter** (400–700).
- Form: **Forminator 90291** "Lunch Talks Enquiry in Qatar" (reuse it). Map data: `countries/Qatar/map/qatar-map.json`.

## Look
| Element | Qatar choice |
|---|---|
| Palette | maroon `#7B1E3A` / `#5A1229`, navy `#14213D`, gold `#C9962B`; icon rotation maroon · blue `#1F4FA3` · gold · teal `#0F7B6C` · purple `#5B2A86`; section tint `#F3F4F9` |
| Headings | serif, two-tone (one phrase maroon), `—— LABEL` eyebrow, short gold rule under the intro |
| Motifs | maroon diagonal corner triangles; maroon top-left corner bracket on cards |
| Section padding | 24px (SOP D2). A 64px trial was undone; undecided |
| Hero | text left (54%), **photo fills the hero's full height** on the right (hero prompt 1:1, central safe area), photo fades into white; 5-item facts strip overlapping its base (24px inside, 20px per item); no extra space below |
| Framework | 10-segment colour ring (inline SVG) + 10 numbered cards; long intro beside the ring |
| Agenda | 5 duration cards ("Most popular" on 60) + 5 coloured chevron stages |
| Workplace | photo left, **exactly as tall as the 6 cards** at desktop |
| Customisation | 5 option cards with static sliders, titles in equal 2-line boxes; band → Customized page (new tab) |
| Locations | accurate map (geoBoundaries + OSM), pale blue-grey land, maroon pins, Greater Doha label columns; **no sea/country labels**; 5 region cards |
| Related | 6 link cards, icon + serif title, faint large icon, maroon corner; smooth hover |
| Order | … Related → **FAQ → CTA → Get in touch** (user override of D9) |
| Closing CTA | **photo is the full-width band background, evenly blurred (`blur(3px)`, `scale(1.04)`), no overlay of any kind**; navy heading + maroon phrase with soft white text glow; **solid maroon "Request" + frosted-glass "Browse Lunch Talk Topics"** (white 55%, 10px backdrop blur, thin maroon border, soft shadow); 24px section + 48px text padding (36px phones) |
| Get in touch | only the small "GET IN TOUCH" label, then the info panel + form (no heading, intro, rule or promises) |
| Footer | in-page KTI footer, maroon accents, theme footer hidden |
| Phones (≤767px viewport) | **no photos at all** (hero, workplace, delivery, CTA: `<source>` GIF stops the download, wrappers hidden); **hero facts = vertical list, one item per row** (icon + text on one line, thin dividers). **Small screens (≤640px page width): the last "Commonly known as" chip and the delivery-strip items are left-aligned, not centred; the strip stacks one item per row** (user, 2026-11-19). Tablet/desktop unchanged (user, 2026-11-19) |

## Tried and rejected (don't re-propose)
- CTA: maroon band; maroon/white gradient overlays; partial (masked) blur; heavy blur (7px); white haze;
  fully transparent Browse button; plain white Browse button with a maroon border.
- Map: sea and neighbouring-country labels; the Customized page's map copied as-is; inset-box style for Doha.
- Green "Need a programme built around your team?" band (supervisor checklist).

## Build values (read by `build-page.py`)
Change a value here, then rebuild. `VARS` is the page wrapper\'s colour line. Colours typed straight into older CSS
rules (fallbacks such as `var(--c,#D2612E)`) still need changing by hand.

| Name | Value (JSON) | What it is |
|---|---|---|
| `COL` | `{"m": "#7B1E3A", "b": "#1F4FA3", "g": "#C9962B", "t": "#0F7B6C", "p": "#5B2A86"}` | accent colours: maroon, blue, gold, teal, purple |
| `ROT` | `["m", "b", "g", "t", "p"]` | icon / card colour rotation |
| `VARS` | `{"m": "#7B1E3A", "m2": "#5A1229", "n": "#14213D", "g": "#C9962B", "b": "#1F4FA3", "t": "#0F7B6C", "p": "#5B2A86", "ink": "#3D4659", "mut": "#6B7385", "line": "#E3E5EE", "tint": "#F3F4F9"}` | the page wrapper's colour variables (`.lt-page{--…}`), in this order |
