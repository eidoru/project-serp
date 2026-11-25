# India design system (india.knowlesti.com) · Customized Corporate Training

From this site's own mock-ups, colours read from the PNGs, 2026-11-25. Current look only (page 82397; tweaks 1, 2026-11-25).

## Site setup that shapes the layout
- Left side header 330 px (Avada 100% Width body class): page column ≈ 1095 px at 1440 → container queries on `.ct-page`.
- Site loads Raleway and PT Sans. Mock-up type: **Newsreader** (600/700) headings, **Hind** (400–700) body, from Google Fonts.

## Look
| Element | India choice |
|---|---|
| Palette | navy `#002641` (hero, strip, footer tone) · magenta `#A9195A` (primary, CTA `#991B57`→`#7B1B4C`) · teal `#089698` (checks, icons) · gold `#CC910D` (H1 accent, icons) · blue `#044B9C` · cream page `#FCFBF7` · navy text |
| Icon rotation | magenta `#A9195A` · teal `#026D74` · gold `#CC910D` · navy `#002641`; where white text or icons sit on gold it is the darker `#9E6B06`; gold on navy is `#F2A72B` |
| Headings | bold tight serif, navy, no two-tone except the hero's gold "in India"; small magenta uppercase eyebrow, gold on navy; hero eyebrow "Knowles Training Institute" above the H1 (user, 2026-11-25) |
| Motifs | **backdrops are images only, no drawn SVG scenery** (user, 2026-11-25; U22): engraved line art, white on black (`screen`) on navy, blue-grey on white (`multiply`) on cream. BG-01 mandala, hero corner · BG-02 India Gate beside the why heading · BG-03 Taj at the foot of the navy panel · BG-04 / 06 / 07 skyline strips under approach, locations and FAQ · BG-05 Charminar beside the journey heading. Empty slot = a faint wash. Hidden ≤767px · pastel speech bubbles · "STEP 0n" circles with arrows · big serif numbers · the map stays SVG |
| Cards | tints pink `#FCF0F0` · teal `#EFF9F8` · amber `#FCF6E5` · green `#E8F6EA` · blue `#E6F5F8` |
| Sections | hero navy · strip navy · why cream · enquiry cream with navy panel · approach cream · fit white · journey cream · topics pale blue `#EDF3F7` · locations cream · reviews pale blue · FAQ cream · CTA magenta photo band. Padding 48px, 36px on phones |
| Topic tiles | tinted art area (124px) with the topic's SVG icon, 42px in its colour on a 78px white circle; no pattern, no badge; See all = navy with a gold icon. Phones: icon left, name right (user, 2026-11-25) |
| Reviews | quote, course, logo + company; no date (user, 2026-11-25) |
| FAQ | two columns of 5 (1–5 left, 6–10 right), closed rows one height; one column when the page is under 720px wide (user, 2026-11-25) |
| Buttons | magenta solid, white solid on navy, cream on the CTA; 8px corners |
| Phones (≤767px) | no photos, single column |

## Build values (read by `build-page.py`)
| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"n": "#002641", "ink": "#26384D", "m": "#A9195A", "m2": "#7B1B4C", "t": "#089698", "g": "#CC910D", "b": "#044B9C", "cr": "#FCFBF7"}` | the page wrapper's colour variables |
| `ROT` | `["m", "t", "g", "n"]` | icon / card colour rotation |
