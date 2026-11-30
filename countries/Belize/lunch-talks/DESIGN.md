# Belize design system (belize.knowlesti.com) · Lunch Talks

Written at Stage 1, 2026-11-26, from this site's own 5 Lunch Talk mock-ups (`templates/template-1…5.png`). The current
look only. Not the Customized page's look (that one has serif headings); the two share the cream / sea / coral family.

## Site setup that shapes the layout
- **Left side header** (`DOMAIN.md`) → container queries (`.lt-page{container:lt / inline-size}`), no viewport `@media`.
  Measure the page column at Stage 2.
- The theme loads no Google Fonts: the page loads its own.

## Feel
Caribbean, fresh and friendly: a **deep-teal hero and CTA band** framing cream and pale-mint sections, white and pastel
cards with soft shadows, coral buttons, colourful solid icons. The sea and palms live in the photos only.

## Fonts (Google Fonts, loaded by the page)
Tweaks 1, 2026-11-26 (user: "find a better font"): Outfit + Inter replaced.
- Headings: **Plus Jakarta Sans** 800 (h3 800 too), tracking −0.02 to −0.035em: the mock-ups' heavy, tight geometric sans.
- Body and labels: **Figtree** 400/500/600/700, 16.5px.
- Handwritten taglines: **Caveat** 700.

## Look
| Element | Belize Lunch Talk choice |
|---|---|
| Palette | cream `#F8F9F6` · pale mint `#DFF2F1` · deep teal `#033648` (hero, CTA, "Choose the right duration" tab) · navy-black headings `#061E34` · body `#3C5464` · teal accent words `#0A6370` · coral `#F35C46` (buttons, number 1) · bright teal `#0D9FB0` · amber `#F0AE34` · green `#2E845F` · blue `#328FD5` · purple `#5B42CC` |
| Two-tone headings | navy heading with its last words in teal (`#0A6370`); in the hero and CTA (on deep teal) white with the accent word in amber / mint. Sans, not Qatar's serif |
| Icon rotation | coral → teal → amber → green → blue (purple once in §8): **solid icons / solid number circles with white numbers**. Icons are **two-tone** (Tweaks 1): the closed shapes of each line icon get a soft fill of its colour (26%; white 30% inside solid circles) |
| Card tints | pink `#FDEAE2` · blue `#DEF4F9` · amber `#FDF3DD` · green `#DCF2EB` · lilac `#ECE8FA` (one per card, in the rotation) with a coloured bar or slider along the bottom (§5, §8) |
| Section header | small letter-spaced UPPERCASE label with a short teal line (no section number: D1) · two-tone H2 · 1–2 line intro |
| Signature motifs | (1) **thin teal connector line with ringed dots** (SVG): dropped from headings and photos (user, Tweaks 1 follow-ups: none on photos, in §3 or beside the §8 heading; no ringed dots between the §3 cards); only the plain line behind the §8 cards remains · (2) **handwritten Caveat tagline** with a short teal underline, top right of §1, §2, §4, §6, §10 and §11 in the mock-ups → built in **§4 and §10** (Tweaks 2, user: §7's removed; U21 differs on purpose) (Tweaks 1: the hero and CTA photos now fill their bands, and U21 forbids a tagline over a photo; §10's is the mock-up's own). In a heading block the tagline sits at the **top right**, level with the label, not at the foot (user, Tweaks 1 follow-up) |
| Buttons | solid coral · outlined white on deep teal (hero) · text link (CTA); **no arrows in the hero and CTA buttons** (U32, All pages · Tweaks 1, 2026-11-30) |
| Photo shape | User, Tweaks 1 and its follow-up (2026-11-26): **hero and CTA:** full-bleed right ~45%, the full height of the band, the photo itself **fading out** on its left (a CSS mask, so no seam with the band), **no lines or dots on it**. **§6:** no photo (Tweaks 2). **§7:** a rounded photo left, as tall as the stack of 3 cards beside it (Tweaks 2); **never a photo inside a card**. No wave cuts. ≤920px column: hero and CTA photos become rounded 16:9 blocks |
| Section spacing | 48px top and bottom, 36px on phones (default 7) |
| Photos on phones | all hidden ≤767px (default 6) |
| Dropped | logo bar (U1), section numbers (D1), palm fronds and leaf corners (U22), the pier pictures in §2 and §13, the compass and sea art of the map, the related-talk photos, the mock-up footer |

## Sections
| # | Section | Layout from the mock-up |
|---|---|---|
| 1 | Hero | deep-teal band: text left (label, H1 with the accent word in amber, 1 sentence, 2 buttons), full-height faded photo right **no benefit items** (user, Tweaks 1 follow-ups: not above the buttons, then not at all); pale-mint 5-fact strip (teal line icons) straddling the band's foot, half on cream |
| 2 | About | heading + "What is this lunch talk about?" left; "Commonly known as" row of 5 tinted pills; **3 cards** with a tinted header strip and an icon list (mock-up: 2) |
| 3 | Framework | pale-mint section; 10 white cards 5×2, 16px apart (Tweaks 2 follow-up), solid number circles top left, coloured icon, title, 1 line; no connectors, no heading line |
| 4 | Formats | 5 tinted flow cards with number circles and round chevrons between; a timeline with 5 ringed dots over 5 tinted duration tiles; a deep-teal "Choose the right duration" tab at the left; 60 min badge |
| 5 | Audience | 5 tinted cards, centred icon, title, line, coloured bottom bar |
| 6 | Workplace | heading; 3×2 tinted icon cards exactly as wide as the card band under them (no photo: Tweaks 2); the card band |
| 7 | Delivery | heading (no tagline); below: photo left (≈40%), Onsite, Virtual and Hybrid stacked right as equal-height horizontal cards in a **flat** tint (no gradient, Tweaks 2 follow-up): solid icon circle, title, teal sub-line, text, 3 tick chips in a 2-column grid (Tweaks 2) |
| 8 | Customise | 5 tinted cards on a connector line, icon, title, line, a slider bar at the foot; mint card band with a chat icon |
| 9 | Locations | text and the **floating map** left (no card or backdrop behind it: the country map's own shadow and raised edge, each district its own pastel, a faint reef glow round the coast;  `map-config.json` → `float`; All pages · Tweaks 1, 2026-11-30); white "Our Delivery Locations" list right (coloured pin, place, one line) |
| 10 | Related | 3×2 tall white cards (≈300px, Tweaks 2): tinted top with a corner circle, ring and dot patch (no tag: Tweaks 2 follow-up), the icon disc on its lower edge; title, line; dashed footer "View this talk" + round arrow (no photos); card band with the coral button |
| 11 | CTA | deep-teal band, full-height faded photo right, coral button + text link (no arrows, U32); the translucent dark strip across the foot (over the photo) holds **ticked trust chips** (rounded outlined pills, amber tick, title only): Conversation skills · Connected teams · More confidence · Inclusive culture. Each Belize page has its own CTA strip (U33; All pages · Tweaks 1, 2026-11-30) |
| 12 | FAQ | 2 columns of white rows, pale-mint number circles with teal numbers, chevrons |
| 13 | Get in touch |  white form card left (a coral mail icon in the header); right: "Why enquire with us?" (3 promises in solid circles) and a mint "reach out directly" panel (website, email); 1.3fr / 1fr; **the side column exactly as tall as the form** (Tweaks 2: stretched, the promises spread; the help list dropped) |

## Build values (read by `build-page.py`)
From `python3 -I shared/tools/pick-colours.py templates/*.png --md` (2026-11-26); the small-share icon colours were
sampled from the icons themselves (number circles 1–4, the blue chat icon, the purple §8 icon).

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"n": "#061E34", "ink": "#3C5464", "d": "#033648", "t": "#0A6370", "c": "#F35C46", "c2": "#D2412C", "b": "#0D9FB0", "a": "#F0AE34", "g": "#2E845F", "bl": "#328FD5", "p": "#5B42CC", "cr": "#F8F9F6", "m": "#DFF2F1"}` | the page wrapper's colour variables |
| `ROT` | `["c", "b", "a", "g", "bl"]` | icon / card colour rotation |

`n` headings · `ink` body · `d` deep teal bands · `t` teal accent words and labels · `c` coral buttons (`c2` darker:
hover and small coral text) · `b` bright teal · `a` amber (only behind white icons, never as text on white) · `g` green ·
`bl` blue · `p` purple (§8) · `cr` cream page · `m` pale mint sections.
