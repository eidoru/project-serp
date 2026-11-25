# India design system (india.knowlesti.com) · Customized Corporate Training

From this site's own mock-ups, colours read from the PNGs, 2026-11-25. Current look only; not built yet.

## Site setup that shapes the layout
- Left side header 330 px (Avada 100% Width body class): page column ≈ 1095 px at 1440 → container queries on `.ct-page`.
- Site loads Raleway and PT Sans. Mock-up type: **Newsreader** (600/700) headings, **Hind** (400–700) body, from Google Fonts.

## Look
| Element | India choice |
|---|---|
| Palette | navy `#002641` (hero, strip, footer tone) · magenta `#A9195A` (primary, CTA `#991B57`→`#7B1B4C`) · teal `#089698` (checks, icons) · gold `#CC910D` (H1 accent, icons) · blue `#044B9C` · cream page `#FCFBF7` · navy text |
| Icon rotation | magenta `#A9195A` · teal `#026D74` · gold `#CC910D` · navy `#063451` |
| Headings | bold tight serif, navy, no two-tone except the hero's gold "in India"; small magenta uppercase eyebrow |
| Motifs | fine grey engraved skyline line drawing at section bases (simplified SVG) · pastel speech bubbles · "STEP 0n" circles with arrows · big serif numbers |
| Cards | tints pink `#FCF0F0` · teal `#EFF9F8` · amber `#FCF6E5` · green `#E8F6EA` · blue `#E6F5F8` |
| Sections | hero navy · strip navy · why cream · enquiry cream with navy panel · approach cream · fit white · journey cream · topics white · locations cream · reviews white · FAQ cream · CTA magenta photo band |
| Buttons | magenta solid, white solid on navy, cream on the CTA; 8px corners |
| Phones (≤767px) | no photos, single column |

## Build values (read by `build-page.py`)
| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"n": "#002641", "ink": "#26384D", "m": "#A9195A", "m2": "#7B1B4C", "t": "#089698", "g": "#CC910D", "b": "#044B9C", "cr": "#FCFBF7"}` | the page wrapper's colour variables |
| `ROT` | `["m", "t", "g", "n"]` | icon / card colour rotation |
