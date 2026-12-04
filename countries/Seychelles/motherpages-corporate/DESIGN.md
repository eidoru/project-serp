# Seychelles design system (seychelles.knowlesti.com) · Corporate Mother Page

The current look only. **No mock-ups** for this product. The user named the reference (2026-12-04): *"There's an
existing Seychelles motherpages-leadership page on the live web. Use it as a reference and guide:
https://seychelles.knowlesti.com/leadership-training-courses-in-seychelles/. Follow its look and feel."* Its 7 mock-ups
are in `countries/Seychelles/motherpages-leadership/templates/` for anything the live page leaves unclear.

## Where the look comes from (user, 2026-12-04, rewritten at the Stage 2 redo)
The first build (draft 15057, sha 9c0abd0acd8ca524) used the leadership **starter** (`kti_mother.py`, Nigeria's family
look) recoloured to the Seychelles palette. The user rejected it: *"This does not match the look and feel of the
Seychelles's leadership page at all. You overfitted Afghanistan's look and applied it to other country pages … you
actually followed Seychelles's leadership page look and design?"* The Seychelles leadership page (post 10624) was built
outside this project and is **not** the Nigeria family in other colours: its hero, fact strip, tiles, wave-topped
challenge cards, hill-topped featured cards, directory, tables, flow and CTA are its own.

So, from 2026-12-04:
- **The reference file:** `countries/Seychelles/motherpages-leadership/reference-10624.html` = page 10624's Elementor
  widget exactly as served (Google font link, the `sc2` base stylesheet ~74 KB, `<style id="sl-css">` ~28 KB, the SVG
  icon sprite, the markup, the FAQ and directory scripts, the FAQ JSON-LD). Fetched 2026-12-04. If the leadership page
  changes on the site, save it again (same file name) and rebuild.
- **`build-page.py` reads at build time** the two stylesheets, the sprite and the FAQ script from that file (never
  copied into the builder) and writes every section in **that page's own markup** for the same part (classes `sc2-` /
  `sl-`, root `.sc2`, icons `<use href="#sc2-…">`). It does **not** use `kti_mother.py` or the starter.
- **This page's own layer** (`<style id="mc-css">`, `OWN` in the builder) holds only what the leadership page has no
  part for: the 280-course directory's extras (three rows of compact cards, 2 on phones; a status + search bar beside
  wrapping chips; "Page n of N" past 9 pages; names clamped to 2 lines), section scroll offsets, the enquiry card's inner
  parts (*What happens next*), the fact strip in one column below 375px.
- **Wrapper:** every widget part is `<div class="mc-page sc2">` (the checkers need a `<prefix>-page` class; `.sc2`
  carries the leadership styles).

## Look (the leadership page's, read from the reference)
- **Fonts:** the leadership page's own (its Google font link, taken from the reference).
- **Colours:** the `.sc2` variables of its base sheet (`--teal:#0f8b8d; --teal2:#0b6f73; --navy:#10283f; …`). Cards
  take a **tone** through `--hc` / `--hd` (rgb triples) and `t-<tone>` classes:

  | Tone | `--hc` | `--hd` |
  |---|---|---|
  | teal | 15,139,141 | 11,111,115 |
  | coral | 232,85,63 | 196,61,40 |
  | amber | 217,139,20 | 163,99,4 |
  | violet | 108,92,231 | 84,68,200 |
  | blue | 42,118,201 | 30,92,165 |
  | green | 47,145,80 | 31,112,58 |
- **Sections** alternate `sec` and `sec pale`. Every head (but the hero's):
  `<div class="head"><span class="rule"></span><span class="kick">…</span></div><h2>…</h2><p class="lead">…</p>`.
- **Hero:** the leadership `sl-hero` (full-bleed photo, heading over its faded left side) + `sl-facts` strip.
  **CTA:** `sl-cta` (dark overlay over a photo). Both put text over a photo by design (`kti.layoutAt` reports
  `headingOverPhoto` at 1440/1920: differs on purpose).
- **Categories:** each of the 14 has a tone and a pill icon (`CAT_LOOK` in the builder); course cards take an icon by
  keyword (`KEYICON`).
- **Enquiry:** the family's *Get in touch* block from the same base sheet (`.ct-g`: `.ct-form` card with the Forminator
  styles + `.ct-side` cards). The leadership page itself has none (it links `/contact/`).
- **Local section:** the leadership page's *in the Seychelles context* (`sl-ctx`: 4 cards, places line, `ctxpic`
  photo), no map (user: "map: none").
