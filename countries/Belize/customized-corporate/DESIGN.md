# Belize design system (belize.knowlesti.com) · Customized Corporate Training

Written at Stage 1, 2026-11-26, from this site's own mock-ups (`templates/template-1…4.png`). The current look only.

## Feel
Caribbean and calm: cream and pale-sea sections alternating, deep navy serif headings, coral buttons, teal and amber
accents. Light, airy cards with soft shadows. The mock-ups lean on turquoise sea, palms and a thatched pier.

## Fonts (Google Fonts, loaded by the page)
- Headings: **Source Serif 4** 700 (sturdy, slightly condensed serif, navy), tight tracking.
- Body and labels: **Inter** 400/500/600.
- Signature tagline: **Caveat** 600 ("Stronger people, brighter Belize", the hero board's words), hero only.

## Motifs
- Handwritten tagline (above) in teal, **in the hero only** (U21 spacing; the CTA has its photo there; Stage 2, 2026-11-26).
- Eyebrow: small letter-spaced uppercase label in navy (no section numbers, D1).
- Colour-coded icons rotating coral · teal · amber · navy, in soft tinted circles.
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
| 1 | Hero | cream panel left, photo right with a curved edge; H1 navy serif; coral + outlined buttons; tagline |
| 2 | Formats | pale-sea band, 5 facts with coloured icons and thin dividers |
| 3 | Why | cream; 4 pastel quote cards in a row (blue, yellow, teal, pink); 3 white icon cards |
| 4 | Enquiry | deep-teal panel left (heading, intro, icon list), white form card right on pale sea |
| 5 | Approach | pale sea; 3 white cards with number circles (navy, amber, coral), coloured tags |
| 6 | Fit | cream; photo left bleeding to the edge, 3×2 white icon cards |
| 7 | Journey | pale sea; 4 numbered circles on a colour-changing line |
| 8 | Topics | cream; 4×2 icon tiles + coral tick list and outlined button right |
| 9 | Locations | sea backdrop (slot BG-01 on the page = the section map's IMG-04) faded; text left, map centre, white tick card right |
| 10 | Testimonials | cream; 3 white quote cards, logos |
| 11 | FAQ | cream; two columns of 5 outlined rows, navy chevrons |
| 12 | CTA | deep-teal band, IMG-03 fading in from the right, coral + outlined white buttons (the hero's) |
| — | Footer | global KTI footer, teal accent |
