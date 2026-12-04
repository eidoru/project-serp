# Seychelles design system (seychelles.knowlesti.com) · Corporate Mother Page

Written at Intake (2026-12-04). The current look only. **No mock-ups** for this product. The user named the reference
(2026-12-04): *"There's an existing Seychelles motherpages-leadership page on the live web. Use it as a reference and
guide: https://seychelles.knowlesti.com/leadership-training-courses-in-seychelles/. Follow its look and feel."* Its 7
mock-ups are in `countries/Seychelles/motherpages-leadership/templates/` for anything the live page leaves unclear.

## Where the look comes from (user, 2026-12-04: "look: from the live leadership page")
The live leadership page (10624, one Elementor HTML widget, classes `sl-` / `sc2-`) was built outside this project, but
it is **the same family as Nigeria's**: the same 19 sections in the same order, the same heads (eyebrow + H2 + intro), the
same parts (problem cards, featured cards, a course directory with an area list, pathways, compare, journey, skills,
applications, formats table, standard vs customised, facilitators, testimonials, related topics, FAQ, CTA band). It has
no `build-page.py`, so `shared/tools/kti_mother.py` reads the **leadership starter** (the family's parts and stylesheet,
`ml-` → `mc-`) and the corporate builder passes **`recolour=`** a function that puts the Seychelles page's colours over
Nigeria's (below). Never copy the Seychelles page's CSS into the builder.
- **What changes against the starter:** the colours (all), the fonts (as below; the starter's are the same two), the
  **local section** (a photo beside the delivery cards, as the Seychelles page's *"in the Seychelles context"*, instead of
  the map), and the sections the Seychelles page lacks (practice, insights: left out).
- **What stays the starter's:** every part's shape and size. Where the Seychelles page draws a part differently (its
  hero, its handwritten Caveat tagline, its card details), the starter's part is used unless a tweak round says
  otherwise (Stage 3 compares the two side by side at 1440 and 375).

## Look
- **Fonts:** Plus Jakarta Sans 700/800 for headings, Inter 400–600 for text (both already loaded by the theme and the
  Seychelles page). No Caveat unless asked (the Seychelles page uses it for one tagline).
- **Colours** (the Seychelles page's own variables, `.sc2{--teal:#0f8b8d;--teal2:#0b6f73;--navy:#10283f;…}`, read
  2026-12-04): deep blue `#0C3550` / `#0E4A63` for the deep strips and panels, teal for the accent, coral for the second
  accent, amber only on the deep colour, aqua tints for the soft sections.
- **Contrast** (WCAG, 2026-12-04): white on teal2 5.94 (buttons, tags) · white on teal **4.12** (large text and icons only)
  · white on deep 12.8 · amber on deep 6.41 · ink on bg 9.05 · muted on tint 4.67, on white 5.05 · coral2 on white 4.64
  (white on coral **3.62**: coral only for icons and lines) · violet on white 4.86 · amber2 on white **2.74** (never text).
- **Own parts** (this page only): as Nigeria's corporate page (`countries/Nigeria/motherpages-corporate/DESIGN.md` → Own
  parts): the catalogue for 280 courses, *More ways to train*.

## Build values (read by `build-page.py`)
| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#0C3550", "green": "#0B6F73", "green2": "#0F8B8D", "navy": "#10283F", "ink": "#33475B", "mut": "#5F7180", "bg": "#F2FAFB", "tint": "#EEF8F9", "blue": "#DCEBF2", "line": "#E2ECEF", "amber": "#F2A93B", "amber2": "#D98B14", "gold": "#F2A93B", "indigo": "#6C5CE7", "coral": "#D0432F", "teal": "#0F8B8D"}` | colours of this page's own layer (the starter's names: `green` = the main accent, here teal) |
| `ICONS` | `{"g": "#FFFFFF", "g2": "#F2A93B", "d": "#0C3550"}` | the card icons: glyph, second tone, cut-outs (white + amber on deep blue) |
| `ZONE` | `["green", "amber", "indigo", "coral", "teal", "green"]` | colour rotation of the delivery cards (no map) |
| `RECOLOUR` | `{"#034836": "#0C3550", "#065c40": "#0B6F73", "#0b5640": "#0B6F73", "#0f2235": "#10283F", "#33424f": "#33475B", "#5f6d78": "#5F7180", "#4a5763": "#4A5D6E", "#8a97a0": "#8B9AA6", "#f9fbfa": "#F2FAFB", "#eef5f1": "#EEF8F9", "#d3e0d9": "#E2ECEF", "#e3a21a": "#F2A93B", "#c27c0e": "#D98B14", "#b8740c": "#D98B14", "#f2b33d": "#F2A93B", "#3d3fb8": "#6C5CE7", "#e5534b": "#D0432F", "#d2413a": "#D0432F", "#1c9d84": "#0F8B8D"}` | Nigeria's leadership colours → Seychelles (exact matches); any other green (hue 140–175) moves to teal hue 182 at the same lightness, other colours stay. Written at Stage 2 as the builder's `recolour` function |
