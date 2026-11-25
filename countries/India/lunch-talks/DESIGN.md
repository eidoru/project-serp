# India design system (india.knowlesti.com) · Lunch Talks

**India only.** Draft from this site's own 5 Lunch Talk mock-ups (2026-11-25), colours read from the PNGs. The current look only.

## Site setup that shapes the layout
- **Left side header** (about 330 px, Customized session 2026-11-25: page column about 1095 px at 1440) → container queries
  (`.lt-page{container:lt / inline-size}`), no viewport `@media`. Measure again at Stage 3.
- Fonts (user, 2026-11-25): **Newsreader** 600/700 headings · **Hind** 400–700 body · **Caveat** handwritten accents.

## Look
Current build: `build-page.py`, preview after Tweaks 1, 2026-11-25 (not signed off yet).
| Element | India choice |
|---|---|
| Mood | warm cream pages, white and pastel cards, soft watercolour India; friendly and editorial |
| Palette | cream `#FCF8F0` · navy-black headings `#040C26` · body `#36425A` · rust `#C8501C` (buttons, labels; `#B84512` for small text) · teal `#046C74` · coral `#E2474D` · amber `#D89B2A` · purple `#5C3CA4` · peach chip `#FCD8B8` |
| Icon rotation | rust → teal → coral → amber → purple: **solid circles with white line icons** (amber and coral only behind white icons, never as text colour) |
| Card tints | green `#E4F0EA` · pink `#FDE5DF` · blue `#E0F0F8` · amber `#FDF0D2` · lilac `#E8E3F5` · peach `#FBE4D6` (as built: green `#E0EFE9`, pink `#FDE1DC`, blue `#DDEEF8`, amber `#FDEDC8`; deepened from the mock-ups so they show on cream, D3) |
| Extra blue | `#2E86C1` (mock-up §5), one card in §4, §5, §8 and §10 · white numbers use deeper tones (amber `#A06706`, coral `#CB3640`) |
| Section backgrounds | cream, alternating with a slightly deeper cream; a thin peach line between sections |
| Headings | bold tight serif, one colour; small letter-spaced UPPERCASE rust label above · 1–2 line intro. **Label, heading and intro share one left edge** (user, 2026-11-25): the line and dots (`.lt-lead`) hang in the left margin, 14px from the label (6px and a smaller dot on phones) |
| Side margins | `--gp`: 74px at a 1061px column and wider, 40px below, 18px on phones, so the hanging line and dots have room (2026-11-25). Text block 1144px at most |
| Signature motifs | (1) **thin rust connector line with coloured dots** (SVG), in the label lines, hero, CTA, §4 and §10; **not** in the framework or workplace sections (user, 2026-11-25) · (2) **handwritten Caveat tagline** with a short rust underline, in hero, framework and CTA, never over a photo |
| Photo shape | flowing **curve-cut edge** (hero, CTA) · §6 workplace is a plain rounded rectangle, 16px corners like the cards (user, 2026-11-25) |
| Buttons | solid rust with "→", white with a navy outline, 12 px radius |
| Skyline | faint peach line-art monuments (SVG) at section bases, in hero, framework and CTA; small line-art monuments on a soft wash beside the headings of About, Formats, Audience, Customise and Contact replace the watercolours |
| Section spacing | 48px top and bottom, 36px on phones (user, 2026-11-25) |
| Photos on phones | all hidden ≤767px (user, 2026-11-25) |
| Dropped | logo/menu bar (U1), section numbers (D1; the line + dot stay), lotus and palms, template footer |

## Sections
| Section | Layout from the mock-up |
|---|---|
| Hero | text left (H1, 1 sentence, 2 buttons; **no "Lunch Talk" pill and no benefit phrases**: user, 2026-11-25), curve-cut photo right; white 5-fact strip overlapping the bottom |
| About | heading left; white "also known as" card with 5 pills; 3 cards |
| Framework | 10 white cards 5×2, number discs overhang the top, no connector lines or dots (user, 2026-11-25) |
| Formats | 5 flow cards with overhanging circles on a wavy line; white strip of 5 tinted duration tiles |
| Audience | 5 tinted cards, centred |
| Workplace | 2×3 white cards left, rectangular photo card right, as tall as the cards and ending at the text block's right edge |
| Delivery | 3 tinted cards with a white benefit panel; one photo |
| Customise | 5 tinted cards, text left; white card band |
| Locations | heading full width; map in a pale blue card left, one white list of 5 regions right (solid pin circle, name, cities as tinted pills), 3 tinted delivery tiles under it; both columns end level (user asked for another layout, 2026-11-25) |
| Related | 3×2 tinted cards, icon, title, round arrow |
| CTA | cream band, photo right, 2 buttons |
| FAQ | 2 columns, solid number circles |
| Get in touch | white form card left (reCAPTCHA and Send button on one row), side panel right in three filled zones: 3 tinted promises, advice list, peach contact panel to the card's edges; both cards end level. One column below a 1061px column, with the side panel's lists in 3 columns (user: use the whitespace better, 2026-11-25) |

## Build values (read by `build-page.py`)
| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"n": "#040C26", "ink": "#36425A", "mut": "#5B6576", "k": "#C8501C", "k2": "#B84512", "t": "#046C74", "c": "#E2474D", "a": "#D89B2A", "p": "#5C3CA4", "cr": "#FCF8F0", "pe": "#FCD8B8"}` | the page wrapper's colour variables |
| `ROT` | `["k", "t", "c", "a", "p"]` | icon / card colour rotation |
