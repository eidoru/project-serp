# Belize design system (belize.knowlesti.com) · Customized Corporate Training

Written at Stage 1, 2026-11-26, from this site's own mock-ups (`templates/template-1…4.png`). The current look only
(updated Tweaks 1, 2026-11-27).

## Feel
Caribbean and calm: cream and pale-sea sections alternating, deep navy serif headings, coral buttons, teal and amber
accents. Light, airy cards with soft shadows. The mock-ups lean on turquoise sea, palms and a thatched pier.

## Fonts (Google Fonts, loaded by the page)
- Headings: **Fraunces** 700 (heavy, soft display serif closest to the template's H1; 400 for review quotes, 600 for the
  example bubbles), navy, tight tracking (H1 −.028em). Tweaks 1: replaced Source Serif 4.
- Body and labels: **Inter** 400/500/600.
- No handwritten line anywhere (Tweaks 1: the template has none; Caveat no longer loaded).

## Motifs
- Eyebrow: small letter-spaced uppercase label in navy (no section numbers, D1).
- **Duotone icon set** (Tweaks 1): 1.8 line + a 20% tint of the same tone + solid accents, in rounded-square tiles
  (`.ct-tile`, tone gradient 17%→6%; white tiles in the strip). Tones rotate coral · teal · amber · navy (+ deep teal).
- Dropped: palm fronds and leaf corners (U22). The sea lives in the photos (IMG-03, IMG-04).

## Build values (read by `build-page.py`)
From `python3 -I shared/tools/pick-colours.py templates/*.png --md` (2026-11-26).

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"n": "#07284F", "ink": "#2B4B6C", "c": "#FD6235", "t": "#034D64", "t2": "#1A99AA", "g": "#F7A800", "sea": "#DEF1F4", "cr": "#FAFBF9", "sand": "#FCF3DF"}` | the page wrapper's colour variables |
| `ROT` | `["c", "t2", "g", "n"]` | icon / card colour rotation |

`n` navy headings · `ink` body text · `c` coral buttons and ticks · `t` deep teal (enquiry panel, CTA band, form email) ·
`t2` bright teal (icons, step 01) · `g` amber · `sea` pale teal sections · `cr` cream page · `sand` warm tint.
`t2` and `g` are small shares, so they were sampled from the icons themselves (number circle 2, step 01, the strip's
icons; 8-level groups, 2026-11-26).

## Sections
| # | Section | Look |
|---|---|---|
| 1 | Hero | cream panel; photo fills the right, its left edge cut **concave** by the panel's big ellipse (template-1); H1 in 3 lines (max 9.1em) and the photo starts after it; coral + outlined (aqua `#52B5BD` border) buttons |
| 2 | Formats | mint band, 5 facts: white icon tile + one title line + one short line (no wrap, so all the same height); 3+2 below a 1060px column |
| 3 | Why | cream; heading + the 3 promises in one white card (left) · "Sound familiar?" board with the 4 examples as pastel speech bubbles, 2×2 staggered (right) |
| 4 | Enquiry | image-led: BG-02 (the template's beach and pier) full bleed under a deep-teal wash, strongest left; glass text panel left, white form card right (form unchanged) |
| 5 | Approach | pale sea; 3 white cards with number circles (navy, amber, coral), coloured tags |
| 6 | Fit | cream; photo card inside the content column (rounded, the grid's 14px gap, as tall as the grid), 3×2 white icon cards (2×3 below 1150) |
| 7 | Journey | pale sea; 4 numbered circles on a colour-changing line |
| 8 | Topics | cream; 4×2 white cards (icon tile, title, "Explore →"; See all in the same style), then the goals card: ticks in 2 columns + a white panel with the coral plan button |
| 9 | Locations | sea backdrop BG-01 faded; heading, "9 locations across 5 districts" and the district list left, the map in a white card right; the 4 delivery options as one row of icon cards below |
| 10 | Testimonials | warm sand band; heading with the reviews link at its right; 3 white cards with a coloured quote badge on the top edge, Fraunces quote, logo plate + name |
| 11 | FAQ | cream; two columns of 5 outlined rows, navy chevrons |
| 12 | CTA | deep-teal band, IMG-03 fading in from the right; 4 short benefits no wider than the two buttons; coral + outlined white buttons; a darker strip at the foot (reply time · email · delivery) |
| — | Footer | global KTI footer, teal accent |
