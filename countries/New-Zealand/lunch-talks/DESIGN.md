# New Zealand design system (newzealand.knowlesti.com) · Lunch Talks

**New Zealand only.** Draft from this site's own 5 Lunch Talk mock-ups (2026-11-24). The current look only.

## Site setup that shapes the layout
- **Left side header**, Avada 7.17 → container queries (`.lt-page{container:lt / inline-size}`), no viewport `@media`.
- Fonts: the theme loads no Google Fonts → **Plus Jakarta Sans** (700/800, headings) + **Inter** (400–700, body) + **Caveat**
  (handwritten accents), as the site's newest pages 86852 and 86989 (user, 2026-11-24).

## Look
| Element | New Zealand choice |
|---|---|
| Mood | Airy and coastal: near-white aqua sections, generous white cards, one or two deep navy bands |
| Palette | navy-black headings `#0B1030` · body `#2B4156` · deep green `#0A5A51` (buttons) · green `#1D8963` · blue `#3894DE` · amber `#F4AE3E` · coral `#F56E5D` · purple `#9067DB` · dark band `#0A2839` · section aqua `#F0FAFC` |
| Icon rotation | green → blue → amber → coral → purple: **solid colour circles with white line icons** |
| Card tints | green `#E6F7F2` · blue `#EAF5FD` · amber `#FFF6E0` · coral `#FEEFEB` · purple `#F1EEFD` (deepened a little from the mock-ups so cards stand out, D3) |
| Headings | heavy (800), tightly tracked sans, one colour · small letter-spaced UPPERCASE green label above · 1–2 line intro |
| Signature motifs | (1) **thin flowing wave lines** (green/blue, 1–2 px SVG) at section edges and corners · (2) **handwritten Caveat tagline** at a slight angle, in a few sections only, never touching a photo (none in the hero since 2026-11-24) |
| Photo shape | a large **curved, wave-cut edge** (hero, delivery, CTA); Workplace uses the standard card frame: 16 px corners, thin border, soft shadow (user, 2026-11-24) |
| Buttons | solid deep green with "→" + white with a thin green outline; pill-ish 12 px radius |
| Section spacing | 48px top and bottom, 36px on phones (user, 2026-11-24; was 24px) |
| Dark bands | Framework and closing CTA on navy `#0A2839` with faint wave lines (CSS/SVG; no scenery photo) |
| Dropped | logo/menu bar (U1), section numbers "7." "8." "9." (D1), landscape photo backgrounds, the template's own footer, the silver fern beside section labels (user, 2026-11-24) |

## Sections
| Section | Layout from the mock-up |
|---|---|
| Hero | text left, wave-cut photo right to the edge; 2 buttons straight under the intro (no benefit pills, no handwritten label); full-width white strip of 5 facts, 24 px under the buttons, laid over the photo's lower part (the photo is anchored to the whole hero and ends 20 px above the strip's bottom) (user, 2026-11-24) |
| About | intro left + white "Commonly known as" card right (plain title, 5 rows with colour icons); 3 white cards with check lists + a narrow 4th "New Zealand workplace context" card |
| Framework | navy band, 10 white cards 5×2, number chip + icon circle |
| Formats | 5 tinted flow cards joined by a curved line; 5 tinted duration cards |
| Audience | 5 white cards, centred icon on top |
| Workplace | card-framed photo left, as tall as the 2×3 white cards right; no tagline |
| Delivery | 3 tinted cards with a small line illustration; wave-cut photo top right; white strip of 3 facts as wide as the cards |
| Customise | 5 white cards, icon left-aligned on top; pale green band, no tagline |
| Locations | text + one white panel of 5 regions (pin in the map's colour, towns on one line) left, map right; white strip of 3 ways to deliver below; no region cards and no closing band (user, 2026-11-24) |
| Related | 3×2 low cards (about 120 px), all the same height: tinted icon side, title with a small round arrow, 2-line text |
| FAQ | 2 columns, tinted number circles |
| CTA | navy band, wave-cut photo right, 2 buttons; 3 feature items in their own row below the photo; the photo's top follows the band's wavy edge (user, 2026-11-24) |
| Get in touch | white form card left; "here to help" + direct contact cards right |

## Build values (read by `build-page.py`)
| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"n": "#0B1030", "ink": "#2B4156", "mut": "#5B6B7C", "k": "#0A5A51", "k2": "#063C43", "g": "#1D8963", "b": "#3894DE", "a": "#F4AE3E", "c": "#F56E5D", "p": "#9067DB", "d": "#0A2839", "tint": "#F0FAFC"}` | the page wrapper's colour variables |
| `ROT` | `["g", "b", "a", "c", "p"]` | icon / card colour rotation |
