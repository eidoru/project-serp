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
  part for: the 280-course directory (below), section scroll offsets, the handshake icon, the fact strip in one column below
  375px.
- **Wrapper:** every widget part is `<div class="mc-page sc2">` (the checkers need a `<prefix>-page` class; `.sc2`
  carries the leadership styles).

## Look (the leadership page's, read from the reference)
- **Content width** (Tweaks 3, user 2026-12-04: *"Change the content width to motherpages-lunch"*): **1240px** as the
  Seychelles lunch mother page (`.mc-page.sc2 .w`, over the leadership page's 1180px); sides 24px, 16px on phones. The
  *What it covers* tiles start their text at the top (a 2-line description beside a 3-line one at this width).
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
  `<div class="head"><span class="kick">…</span></div><h2>…</h2><p class="lead">…</p>`. **No line** before any label
  (Tweaks 4, user 2026-12-04: the leadership page's `<span class="rule">` removed from the hero, then *"remove the line
  from all sections"*).
- **Hero:** the leadership `sl-hero` (full-bleed photo, heading over its faded left side) + `sl-facts` strip.
  Its eyebrow reads *Workplace Training for Teams* (Tweaks 4, user 2026-12-04: *"Remove the horizontal line and change
  the eyebrow label that fits the page content"*).
  **Fact strip** (Tweaks 5, 2026-12-04): each line on one line; every text block 175px wide (`.mc-page .sl-fact>div`
  min-width, the leadership page's widest), so each icon sits 33px from its divider as on the leadership page. A new fact
  line or title must stay under 175px (13px / 16px bold), or the spacing goes uneven again.
  **CTA:** `sl-cta` (dark overlay over a photo). Both put text over a photo by design (`kti.layoutAt` reports
  `headingOverPhoto` at 1440/1920: differs on purpose).
- **Course directory** (Tweaks 1, user 2026-12-04: *"Replace the course directory with the one in Nigeria's
  motherpages-corporate. The current pill implementation for the categories look cramped"*): Nigeria's layout in this
  page's parts. Head on the left, the leadership `sl-search` on the right; *All courses* + the 14 categories as a white
  list card on the left (`mc-fb`: tone icon from `CAT_LOOK`, name, count pill; the chosen one teal); every course once,
  A–Z, numbered per view (coral numbers, teal arrow), 3 columns × 11 rows a page at 1440 (`ROWS`: the list sets the
  height), paged sideways with `sl-prev` / `sl-next` and `sl-pdot` dots, "Page n of N" past 9 pages. ≤1150: 2 columns;
  ≤900: the list card above, 2 columns of categories; ≤767: one scrolling row of categories; ≤640: 1 column.
  The course cards span the category card's height (the list box adds no height of its own, `contain:size`; the rows
  share it) and the "Showing … + pager" row sits under the course column, 12px below (user, 2026-12-16, Tweaks 6, as
  Nigeria's); stacked (≤900px) it runs full width under the list.
- **Photos** (stand-ins, Tweaks 1): hero **12290** (1915 × 821, `21st-century-skills-seychelles-who-bg`: a team round a
  table, Mahé hills behind; `srcset` 1536 / 1915; Tweaks 5, user 2026-12-04: *"It has the same image with leadership"*:
  never 12302, the leadership page's hero; 12290 is also a background on the 279 course pages, on no other hub);
  the hero fade reaches 8% further right than the leadership page's (`.mc-page .sl-hero .hero-pic::after`: .93 to 42%,
  .6 at 56%, clear at 70%; Tweaks 5, user: "Move the blur … to the right");
  local **12280** (two professionals, Mahé hills and the marina); CTA **12277** (1914 × 822, facilitator with a team,
  `srcset` 1536 / 1914; list 2).
- **No enquiry section** (Tweaks 1 list 2, user 2026-12-04): the hero's second button reads **Help Me Choose a Course**
  and opens the site's Contact page (`/contact/`) **in a new tab** (user, 2026-12-04); same tab for *Get a Recommendation*, *Discuss Your Use Cases*,
  *Help Me Choose* and the CTA's *Request a Proposal*; the page ends with the CTA band, then the site footer. (Before:
  the family's `.ct-g` block with form 15052 and a one-panel side, Tweaks 1 Option A.)
- **Own icon:** Popular Courses → Sales uses `mc-handshake` (this page's sprite): a clearer handshake with amber cuffs
  on the dark banner (user: the white `sl-hand` line icon was hard to read).
- **Journey** (Tweaks 8, user 2026-12-16: Option A, *"constrain the description to only 3 lines"*): own layer, not the
  leadership `sl-jour`: five white step cards in a row (`.mc-jcards`: tone top border, number dot on the top edge, a
  tone gradient line linking them) and the outcomes as one band below (`.card.mc-jout`: heading left, 6 points in 3
  columns). Each description is **3 lines at most** (clamped, with a 3-line min-height so the cards match): a new step
  line must fit 3 lines in a 224px card (1280px and up, ~60 characters). ≤1279.98px 3 + 2 cards, ≤820px 2 + 2 + 1, ≤560px 1.
- **Local section:** the leadership page's *in the Seychelles context* (`sl-ctx`: 4 cards, places line, `ctxpic`
  photo), no map (user: "map: none").
