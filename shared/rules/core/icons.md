# Icons and SVG-style cards (every page)

## Icons
- **SVG Style D is the reference for every icon:** a big flat glyph in two tones with cut-outs. The library is `shared/icons/`
  (`svg/`, `icons.json`, `README.md`; `gallery.html` is written by the export below).
- **The library is a guide, not the set:** draw an icon for each card's **own topic** in that style, in the page's builder. Reuse a
  library icon only when it truly fits. `pick_icon(title)` is a suggestion.
- A new library set repeats no subject already in it. After a change run `python3 -I shared/tools/kti_cardart.py export` and
  commit the folder; never edit its files by hand. For a Greek look: `shared/tools/kti_greek.py`.
- Look at a new icon on a light and a dark ground before it goes on a page.

## SVG-style cards: when
- **Only when the user asks, naming the section**, or the product's checklist says so. Change only that section.
- The user may attach a reference image: match it. A converted card has no photo: drop its `IMG-xx` slot and prompt (mark the ID
  *retired*; no renumbering).

## The styles (`shared/rules/reference/svg-style-*.png`)
| Style | Card | Good for |
|---|---|---|
| **A · Wave banner** | the top ~45% a soft gradient in a pale tint with a wavy lower edge, flat rounded shapes at the right; body: solid round icon badge, bold title, one grey line. Each card its own hue | benefits, audiences, topics |
| **B · Scene tile** | a white card with an inset pale panel holding one small flat scene on a ground line; footer: round icon badge + serif title. Three rotating colours, 4 per row | category grids |
| **C · Course card** | a diagonal pastel gradient band with a tiny KNOWLES TRAINING INSTITUTE label, a bold title and one abstract motif; white body, one line, a full-width outlined "View Course →" | course and topic links |
| **D · Icon scene banner** | a drawn backdrop in one deep colour (**hills**, **city** or **waves**) with one big topic icon in the centre, a category pill (HTML text) at the top left; white body, title, 1–2 lines, link | any topic, talk or course grid |

**Style D** is drawn by `shared/tools/kti_cardart.py`: `palette(deep, ground)` from the domain's colours,
`svg(icon, …)` / `banner(icon, …, tag=…)` (`icon` = a library name or the page's own function `f(g, g2, d)` → markup in a
100×100 box), `css(scope)`. Check a palette or icon with
`python3 -I shared/tools/kti_cardart.py gallery <scratch>.html <deep> <ground>`. Its hills and city are allowed inside the
banner only (U22). One scene and one palette per card set (U25): only the icon and pill change.

## Build rules
- Inline SVG with a `viewBox`; decorative ones `aria-hidden="true"`.
- Flat rounded shapes, 2–3 tints of one hue, gradients only in the banner backgrounds of A, C and D, no outlines except line icons.
- Colours from the domain's palette, with enough contrast (D3, C10). The badge's deep colour drives the hover shadow (D4).
- Grids stay even from 320 to 1920px; banners keep their aspect ratio; links open in a new tab (D5).
