# Belize design system (belize.knowlesti.com) · Customized Corporate Training

Written at Stage 1, 2026-11-26, from this site's own mock-ups (`templates/template-1…4.png`). The current look only
(updated Tweaks 1–7, 2026-11-27; Tweaks 9 and All pages · Tweaks 1, 2026-11-30).

## Feel
Caribbean and calm: cream and pale-sea sections alternating, deep navy serif headings, coral buttons, teal and amber
accents. Light, airy cards with soft shadows. The mock-ups lean on turquoise sea, palms and a thatched pier.

## Fonts (Google Fonts, loaded by the page)
- Headings: **Merriweather** 700 at optical size 72 (`font-variation-settings:'opsz' 72`; the condensed, wedge-serif bold
  of the template's headlines; 400 for review quotes), navy, tracking −.008em (H1 −.012em). Tweaks 2: replaced Fraunces,
  picked by rendering ten serifs beside the template's H1 and H2 (Merriweather and Newsreader closest; Merriweather's
  narrower letters won).
- Body and labels: **Source Sans 3** 400/500/600/700 (the template's narrow body sans), sized up with
  `font-size-adjust: ex-height .53` on the page so the existing pixel sizes read as before (headings `none`). Tweaks 2:
  replaced Inter.
- No handwritten line anywhere (Tweaks 1: the template has none; Caveat no longer loaded).

## Motifs
- Eyebrow: small letter-spaced uppercase label in navy (no section numbers, D1).
- **Duotone icon set** (Tweaks 1): 1.8 line + a 20% tint of the same tone + solid accents, in rounded-square tiles
  (`.ct-tile`, tone gradient 17%→6%; white tiles in the fact strips, flat, no glow: Tweaks 2). The why promises keep the
  template's solid icons (doc, clock, chat). Tones rotate coral · teal · amber · navy (+ deep teal).
- **Fact strip** (`.ct-strip`): icon tile + one title line + one short line, hairline dividers, on **deep navy `#07284F`**
  (Tweaks 5, the user's pick of navy · teal · white; mint and sand were turned down): white titles, 76% white lines, icons
  in brightened tones on 10% white tiles, amber link. Palette table `STRIPS` in the builder. The CTA no longer ends with this strip (All pages · Tweaks 1, U33): it has its own points strip (§12).
- **Card band** (`.ct-band`): a white row with an icon, a bold line + one sentence and a coral button (approach, topics).
- No backdrop photos behind content sections (Tweaks 2: the locations one was "too distracting"); only the enquiry
  section is image-led (BG-02).
- Dropped: palm fronds and leaf corners (U22). The sea lives in the photos (IMG-03, BG-02).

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
| 1 | Hero | cream panel, height from its content (min 440–500px) so the strip starts about 34px under the buttons (Tweaks 5); photo fills the right, its left side **fading softly into the cream** (mask: see-through at its left edge, solid from 44% of its width; tablets: the top 30% fades) (Tweaks 7; was a concave cut); H1 in 3 lines (max 9.1em) and the photo starts after it (never under the H1 box); coral + outlined buttons, the outline navy like its text (Tweaks 7), no arrows (U32, 2026-11-30) |
| 2 | Formats | deep-navy band (Tweaks 5), 5 facts: icon tile + one title line + one short line (no wrap, so all the same height); 3+2 below a 1060px column |
| 3 | Why | cream; the template's layout (Tweaks 2): heading + intro, a row of 4 flat pastel statement cards in quotes (blue, amber, mint, pink; 2×2 below 1060), a row of 3 white promise cards with the solid icon left (stacked below 960); no shadows or effects |
| 4 | Enquiry | image-led: BG-02 (the template's beach and pier) full bleed under a deep-teal wash, strongest left; the text left straight on the wash, no card (Tweaks 4), centred beside the white form card: heading, intro, 3 points between hairlines, the email line; form unchanged |
| 5 | Approach | pale sea; 3 cards, each a head tinted in its tone (number circle navy / amber / coral, coloured tag, title) over a white body with the description, no icon there (Tweaks 2); heads and bodies line up (subgrid); card band below |
| 6 | Fit | cream; photo card (40%) beside one white panel of the 6 elements, 2 columns × 3 rows with hairlines, each icon tile + title + line, centred in its cell (Tweaks 2) |
| 7 | Journey | pale sea; 4 white step cards: big Merriweather numeral in the step's tone + icon tile over a tinted rule, title, line; a chevron in each gap (2×2 below 1060) (Tweaks 2) |
| 8 | Topics | cream; 4×2 cards: a tinted art area filled by the 64px icon, then the title and a short line left with a round tone arrow button right (Tweaks 3: no "Explore" label) (See all in the same style); a card band with the coral "Request a Customized Training Plan" button below; no goals list (Tweaks 2) |
| 9 | Locations | pale sea, no backdrop (Tweaks 2); heading and intro on top; left: the compact card of the 4 planning options (40px tiles) over a white card with the stat line "9 LOCATIONS | 5 DISTRICTS" and a hairline table (district left, its towns right); right: the bigger map column (1 : 1.3, map ~510px at 1440), the **floating map** with no card behind it (its own shadow and raised edge, each district its own pastel, a faint reef glow round the coast;  All pages · Tweaks 1, 2026-11-30); both columns the same height (Tweaks 5) |
| 10 | Testimonials | warm sand band; heading with the reviews link at its right; 3 white cards with a coloured quote badge on the top edge, Fraunces quote, logo plate + name |
| 11 | FAQ | cream; two columns of 5 outlined rows, navy chevrons |
| 12 | CTA | deep-teal band, IMG-03 fading in from the right with no visible edge: the photo has its own mask (see-through at its left edge, solid from 70% of its width) under an eased teal overlay (solid to 44%, 12% at the right) (Tweaks 9; tablets: no mask, the faint full-width photo); coral + outlined white buttons, **no arrows** (U32); 40px under them a **points strip** as the section's full-width foot band in darker teal `#022F3E` (All pages · Tweaks 1, U33, replacing the navy facts strip and the 4 tick benefits): Tailored to your goals · Practical learning · Support across Belize · Results that matter, each an amber line icon, bold title, one short line, hairline dividers; 4 → 2 (≤1060 px) → 1 (≤640 px) columns |
| — | Footer | global KTI footer, teal accent; Quick Links include Customized Training (Tweaks 6: linked to this page's slug even as a draft) |
