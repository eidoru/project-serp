# India design system (india.knowlesti.com) · Customized Corporate Training

From this site's own mock-ups, colours read from the PNGs, 2026-11-25. Current look only (page 82397; tweaks 5, 2026-11-27).

## Site setup that shapes the layout
- Left side header 330 px (Avada 100% Width body class): page column ≈ 1095 px at 1440 → container queries on `.ct-page`.
- Site loads Raleway and PT Sans. Mock-up type: **Newsreader** (600/700) headings, **Hind** (400–700) body, from Google Fonts.

## Look
| Element | India choice |
|---|---|
| Palette | navy `#002641` (hero, strip, footer tone) · magenta `#A9195A` (primary, CTA `#991B57`→`#7B1B4C`) · teal `#089698` (checks, icons) · gold `#CC910D` (H1 accent, icons) · blue `#044B9C` · cream page `#FCFBF7` · navy text |
| Icon rotation | magenta `#A9195A` · teal `#026D74` · gold `#CC910D` · navy `#002641`; where white text or icons sit on gold it is the darker `#9E6B06`; gold on navy is `#F2A72B` |
| Headings | bold tight serif, navy, no two-tone except the hero's gold "in India"; small magenta uppercase eyebrow, gold on navy; **no hero eyebrow** (U23) |
| Motifs | **backdrops are images only, no drawn SVG scenery** (user, 2026-11-25; U22): engraved line art, white on black (`screen`) on navy, blue-grey on white (`multiply`) on cream. **They sit behind the content and take no height or width of their own** (U24); **the fades stay, but light: the art stays clearly visible** (user, tweaks 5, 2026-11-27): BG-01 mandala, hero corner, 16% · BG-02 India Gate and BG-05 Charminar behind the why / journey heading row, right, 46% (30% when the page is ≤960px, where text crosses them) · BG-03 Taj at the foot of the navy panel, 28% · BG-04 / 06 / 07 skylines at the foot of approach, locations and FAQ, 40%, full for the bottom 70px, fading out by 190px. BG-08 floral corner (the course page's image 82444) top right of topics, 64%, fade 42% → 86% · BG-09 mandala (82418 again) right of the reviews heading, 36%, round fade from 76% (48% / 28% ≤960px): both white-on-black art, inverted with a blue-grey `#2F5675` screened over it; never at the top of a section whose neighbour above has a foot skyline (fit, reviews' top) (tweaks 4). Empty slot = a faint wash. Hidden ≤767px · pastel speech bubbles · "STEP 0n" circles with arrows · big serif numbers · the map stays SVG |
| Cards | tints pink `#FCF0F0` · teal `#EFF9F8` · amber `#FCF6E5` · green `#E8F6EA` · blue `#E6F5F8` |
| Sections | hero navy · strip navy · why cream · enquiry cream with navy panel · approach cream · fit white · journey cream · topics pale blue `#EDF3F7` · locations cream · reviews pale blue · FAQ cream · CTA magenta photo band. Padding 48px, 36px on phones |
| Approach cards | number + pill, title, then text with the 60px icon beside it (bottom right), no icon row (tweaks 2) |
| Topic tiles | **tweaks 5** (user: redesign, an arrow instead of the "Explore courses" link): white card, 4px top rule and a soft circle top right in the topic's colour, the icon 30px on a 56px colour tile, the name in Newsreader 20.5px, one line on what it covers, then a foot row: number 01–07 in the colour, a hairline, a 42px round arrow button (outline; fills on hover / keyboard focus). The whole card is the link, `aria-label` "Explore <topic> courses (opens in a new tab)". Colours m · t · g · **b** (Sales) · t · g · m; See all = navy card, gold rule / tile / arrow, "All courses". Phones: icon · name and line · arrow in one row |
| Locations | the country's one map (`../map/map-config.json` → `page`, the Lunch Talk's 16 cities in 5 regions, state borders; user, 2026-11-26), coloured magenta · teal · gold · navy · blue by region, land `#D9E3E6`, labels 20px (22px on phones); the region list beside it: dot + region, cities below |
| Reviews | logo, quote, company only: no course, no date (user, 2026-11-26). **Tweaks 5** card: white, 16px corners, soft shadow, 4px top rule in m · t · g; logo left with a round tinted quote mark right; the quote 17.2px; the company under a hairline with a short colour dash. Logo / quote / name rows shared (subgrid) |
| FAQ | two columns of 5 (1–5 left, 6–10 right), closed rows one height; one column when the page is under 720px wide (user, 2026-11-25) |
| Buttons | magenta solid, white solid on navy, cream on the CTA; 8px corners |
| Phones (≤767px) | no photos, single column |

## Build values (read by `build-page.py`)
| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"n": "#002641", "ink": "#26384D", "m": "#A9195A", "m2": "#7B1B4C", "t": "#089698", "g": "#CC910D", "b": "#044B9C", "cr": "#FCFBF7"}` | the page wrapper's colour variables |
| `ROT` | `["m", "t", "g", "n"]` | icon / card colour rotation |
