# Design rules (every page)

Behaviour and must-haves. The mock-ups decide layout and look; **where a rule here conflicts with a mock-up, the rule
wins**. A country's `DESIGN.md` holds its own look (colours, hero, CTA treatment). Finish and polish: `craft.md`.
The numbers are fixed names (code, checkers and country files use them); a number missing here belongs to one group or
one product and is in its own rules.

## From the SOP
| # | Rule |
|---|---|
| D1 | **No section numbers.** Keep only the small label. Numbers inside a section's own list (steps, FAQs) are fine |
| D2 | **Section padding:** 24px top and bottom, or the product's or the domain's own |
| D3 | **Cards contrast with their section background.** No pale card on a same-colour pale section |
| D4 | **Card hover:** a quiet lift (`translateY(-3px)`) with a shadow in the icon's colour (one CSS variable per card); nothing else changes |
| D4a | The lift animates smoothly on **every** card, link cards too. A general `a{transition}` rule overrides it, so scope it: `.x-page .x-hover{transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s}` |
| D5 | **Links to other pages open in a new tab** (`target="_blank" rel="noopener"`), the domain's Contact page included. Same-page anchors do not |
| D6 | Same-page buttons scroll smoothly: CSS `scroll-behavior:smooth` + a small JS fallback |
| D7 | **FAQs: exactly 10**, all closed on load, one open at a time (`<details name="…">` + JS fallback), in two columns of five, one column on phones, whatever the mock-up shows. A product whose page has no FAQ says so in its checklist |
| D8 | **Buttons outside the hero and closing CTA sit in a card band:** a full-width card with icon, short heading, one line and the button(s). The form's submit button is exempt. See U34, U38, U39 |
| D9 | **At least one section between the closing CTA and the enquiry form**, unless the product's checklist sets another order |
| D10 | **The hero spans the full width** and its photo shows no cut-off faces (`object-position`) |
| D11 | **Photos are hidden, and not downloaded, on phones (≤767px):** `<picture>` with a media `<source>` whose `srcset` is a 1×1 transparent GIF. Never `display:none` on a plain `<img>` (it still downloads). Hero `fetchpriority="high"`, others `loading="lazy"` |
| D12 | **The global KTI footer**, localised (`footer.md`) |

## Page and sections
| # | Rule |
|---|---|
| U1 | Never build the logo / menu top bar from a mock-up |
| U2, U3 | Pages and sections span the full width: neutralise the theme's padding, row max-width and column spacing with page-scoped CSS |
| U36 | **No visible breadcrumb.** Yoast's breadcrumb title and hidden schema stay as they are |
| U37 | **Sections never all share one background.** Plain sections alternate with tinted panels and dark bands, never two of one kind in a row; a white box on the page colour is not a section of its own |
| U38 | **Sections run edge to edge with square corners;** only their content keeps to the content width. **Card bands span the content width**, with rounded corners (16px, as the cards) |
| U39 | **Card bands sit 2–3 sections apart, never in neighbouring sections.** A band too close to another becomes a plain centred row: bold lead-in, line, outline button |
| U34 | **A card band only where there is a button.** A line without one is a centred statement or a note |
| U24 | **Content leads, decoration sits behind it.** No height, padding, row or column just to show a skyline or pattern. Decoration is absolute, at the section's foot, 20–35% strength (12% behind an H1), fading upwards (`mask-image`). Check: hide every decoration and no section height changes |
| U19 | **No two neighbouring sections with a background image**, on screen too (a strip at one section's foot and an image at the next one's top touch) |
| U22 | **No drawn (SVG) landmarks, skylines or scenery**, not even as stand-ins, except inside a Style D banner (`icons.md`). A kept backdrop is an image slot (`BG-01…`, `data-standin="empty"`), placed as U24 says |
| U15 | Fill space beside a large visual with copy, not air |

## Hero and closing CTA
| # | Rule |
|---|---|
| U10 | Button pairs sit side by side in one row; they stack only on phones |
| U12 | No extra space under the hero's content on wide screens |
| U32 | **No arrow icons in hero and CTA buttons.** Arrows stay allowed on card links and bands |
| U33 | **The CTA is not a copy of the hero.** Its bottom strip never looks like the hero's facts strip, and each page of a country has its own strip design. Contact facts belong in the enquiry section |
| U30 | **A facts strip lines up:** titles and lines do not wrap; four across only where all fit, then 2×2, then one column. If text must wrap, the facts are top-aligned |
| U16 | Text over a photo: **no colour overlay or haze**; a soft text-shadow, and the photo stays recognisable |
| U27 | **A photo that fades into a background fades long:** a smooth S-curve (about 14 stops of `t³(6t²−15t+10)`) from transparent to solid at about 55% of its width, faces past the solid point. Give a masked box a whole-pixel width (`round(down,50%,1px)`) or a light line shows at its edge |

## Cards and rows
| # | Rule |
|---|---|
| U25 | **One style per card set:** same background, shape and parts; only the accent changes |
| U14 | **Titles and descriptions line up across a row** (subgrid or a shared title height). When one title wraps differently from most of its row, reword that title (shorter or longer, same meaning) instead of leaving a gap |
| U40 | **Card text is never cut off: rephrase it to fit.** No "…" at any width from 320 to 1920; a line clamp is only a guard. Check that every clamped element has `scrollHeight ≤ clientHeight` |
| U13 | A photo beside a card grid is exactly as tall as the grid (reset the grid's 24px top margin; `grid-auto-rows:1fr`) |
| U17 | Lifts are smooth on every card (D4a) |
| U26 | **Step rows breathe:** arrows or connectors run on their own rail, at least 24px between cards; cards under ~170px → a vertical timeline |
| U28 | **The enquiry form's side column is exactly as tall as the form card** where they sit side by side. Too much side content → drop the least needed part |
| U29 | **A card never stands out by its shadow alone** on white or near-white: add a border and colour (tinted header, tinted tray) |
| U35 | **One glyph colour per icon set.** White glyphs on every tile; darken a light accent until white reads on it |

## Type and maps
| # | Rule |
|---|---|
| U31 | **Fonts match the mock-ups, measured, not by taste:** crop an H1, an H2 and a body line, render 8–12 Google Fonts beside them at the same ink height, rank by width ratio, then check the glyphs (a, g, y, t, numerals) and the weight |
| U6 | **One accurate map per country, the same on every page**, no sea or neighbouring-country labels (`layout.md` → The map) |

## The family look (where the mock-ups and the rules say nothing)
- White alternates with one or two pale tints; one or two strong dark bands at most.
- Section header: small uppercase label in the accent colour, H2 of 1–2 lines, 1–2 sentences of intro.
- One accent colour for buttons, labels and the accent word; 2–3 supporting colours rotate through the icons.
- Content column about 1180–1240px; about 4 photos of local professionals, everything else icons or SVG.

## Not applied unless the job command asks
Hero hidden ≤1279px · big photos hidden ≤1024px · 64px section padding · no lift under reduced motion.
