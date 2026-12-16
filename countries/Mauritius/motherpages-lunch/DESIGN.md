# Mauritius design system (mauritius.knowlesti.com) · Lunch Mother Page

The current look only. Source: this page's **own mock-ups** (`templates/template-1.png`, `template-2.png`, user
2026-12-08, from `~/Downloads/Mauritius motherpages-lunch/`; slices in `templates/sections/`). The second lunch mother
page built from lunch mock-ups (after Portugal). No leadership page is read (`kti_mother` is not used). The section set
is Portugal's (`products/motherpages-lunch/rules/lunch-mother-checklist.md`); the look below is Mauritius's own.

## Feel
Bright, clean "topic directory": near-white page (`#F9FBFD`), white cards with soft shadows and ~14px radii, **deep navy**
headings and buttons, a **turquoise** pill, a **vivid orange** tagline and list numbers, and **one bright colour per
area** (icons and the count pills cycle cyan, purple, green, orange, blue, pink). Lighter and more colourful than
Portugal (no tile pattern). **Mauritian motifs:** **Le Morne Brabant** behind the hero's team (the photo) and a
**turquoise lagoon wave** in the promo tile's corner; the "We're Here to Help" panel is pale aqua with a rising bar chart.

## Fonts
- Headings (H1, H2, card titles, help-card H3, facts figures, "Get in Touch", "We're Here to Help"): a **heavy geometric
  sans** (round bowls, flat terminals, tight spacing). Candidates to match at Stage 2 (`shared/rules/layout-rules.md`
  U31): **Plus Jakarta Sans 800** (named in the theme CSS) · Google Sans Display 700 (requested by the home page) ·
  Poppins 700. Default: Plus Jakarta Sans 800.
- Body, buttons, pills, lists, form: **Inter** (loaded by Astra), 400 / 500 / 600 / 700.

## Build values (read by `build-page.py`)
Measured with `pick-colours.py` on the whole mock-ups and on crops of the buttons, pills, icons and badges (2026-12-08).
The same keys as Portugal's `VARS` (so one builder serves both), plus `teal` and `aqua`.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#07082C", "navy": "#022754", "navy2": "#0A3A73", "blue": "#1554C9", "orange": "#E0560A", "orange2": "#F85F07", "gold": "#FCB441", "cream": "#FFF4DE", "sky": "#4DE3DF", "teal": "#00BFC6", "aqua": "#EEFBFD", "bg": "#F9FBFD", "band": "#F3F7FB", "band2": "#E3F5FA", "line": "#D9DBE4", "ink": "#1A1C2E", "muted": "#4F5363", "white": "#FFFFFF"}` | the page wrapper's colour variables |
| `AREA` | `{"leadership": "#1D5FD0", "communication": "#924FFB", "feedback": "#FCB441", "networking": "#7533F0", "productivity": "#2FA84F", "learning": "#2B83F5", "mindset": "#7533F0", "wellbeing": "#FD337D", "hr": "#047EF9", "project": "#FE820F", "sales": "#2FA84F", "compliance": "#10B39A", "creativity": "#FCBA07", "technology": "#2B83F5", "customer": "#7533F0", "finance": "#F2A900", "ai": "#00A3B4"}` | each area's icon colour (from the area strip; icon fills only, never text) |
| `PILL` | `["#0379A8", "#6D28D9", "#2F7D12", "#C2570A", "#1D5FD0", "#C8174A"]` | the count pills' fills, in the mock-up's rotation (cyan, purple, green, orange, blue, pink), darkened for white 12px bold text (≥ 4.5:1) |

Contrast (`shared/rules/design-rules.md`): the tagline orange `#F85F07` is ≈3:1 on the page, so it is used as `orange`
`#E0560A` (≈3.6:1) for the tagline only because it is large bold text (≥ 24px, 3:1 allowed); list numbers and small
text use navy or `#C2410C` (5:1). The pill turquoise `#4DE3DF` carries navy text (9.4:1), never white. The mock-up's
count pills (cyan `#06B7F0`, green `#5EC234`, orange `#FE820F`: 2.3–2.5:1 with white) are drawn in the darker `PILL`
values. Link blue `#1554C9` (6.4:1).

## One row per section
| Section | Look |
|---|---|
| Hero | two columns on the near-white page: left the turquoise pill (navy text), H1 in deep navy heavy sans (2 lines at 1440), the orange tagline, 2-line intro, a white search field (magnifier left) with a square navy search button, two buttons (filled navy with an arrow, outlined navy with a download icon); right the photo bleeding to the right edge, its **left edge cut on a slant** (top wider than the foot), Le Morne behind the team |
| Area strip | one white rounded panel with a soft shadow (no band): 2 rows of icon tiles (9 + 8 in the mock-up), each a bright flat icon over the short name, no tile borders |
| Library | H2 "All Lunch & Learn Topics (n)" heavy sans left; right a search field and an outlined "Filter Topics" button with a funnel; 5 columns of white cards at 1440 in the mock-up (→ 3 on the page, below): icon + 2-line title + a coloured count pill top right, orange numbers "1. 2. 3." before 3 talks, "View all n topics →" in link blue; the promo tile **deep navy** with a gold star, a thin white rule, white heavy heading and a **turquoise wave** at its foot-right |
| Help cards | 3 white cards in a row: a big round soft-tinted icon disc (orange magnifier, purple sliders, green calendar-check) left of a bold 1–2-line H3 and 2 lines; a centred deep-navy button with an arrow, 8px radius |
| Facts strip | one white rounded panel: 7 columns divided by thin vertical rules; each a solid colour circle with a white icon (purple book, yellow clock, blue laptop, green people, red target, blue building, magenta people), a big heavy figure or a bold phrase, a label |
| Get in Touch | left a white card: "Get in Touch" big heavy sans, 3 badges in a row divided by rules (gold bolt, gold handshake, orange target), the form (8px radius inputs, full-width deep-navy "Send Enquiry" with an arrow); right a pale aqua rounded panel: "We're Here to Help", 4 lines, phone / email / web rows with solid green icon discs, a rising blue bar chart with a gold arrow, a rule, the KTI globe mark with the italic tagline |

## Motifs (SVG / CSS, no images)
- Hero photo's slanted left edge: `clip-path: polygon(14% 0, 100% 0, 100% 100%, 0 100%)` (≈ the mock-up's angle).
- Lagoon wave: two overlapping turquoise curves (`teal`, `sky`) in the promo tile's bottom-right corner.
- Bar chart: 4 rising bars (cyan → blue gradient) with a gold arrow, as the mock-up.
- Area and fact icons: SVG Style D (`shared/icons/`), filled in the area's or the fact's colour.

## Section backgrounds (Tweaks 1, 2026-12-08, user: "Bring back the sectioning … Refer to the motherpages-leadership"; design rule U37; Tweaks 2: square, full width, U38)
Hero (white → page gradient) · area strip (page colour) · **library on an aqua band** · help (page colour) · **facts on a
deep navy band** (teal and blue glows) · **Get in Touch on a sand band** (Mauritian beach and lagoon). Bands: `.mlt-panel`
edge to edge, square corners, no drop shadow (aqua and sand: a hairline top and bottom), 48px inside (32px on phones).
Cards inside keep their 16px corners.

## Areas (since Tweaks 6, 2026-12-16: Qatar's 17; below, the 8 of Tweaks 1 to Tweaks 5, history)
User: *"Follow Qatar's categories and adjust accordingly"*: the 17 catalogue areas (`talk-catalogue.md`, AI & Digital from
Technology + Sales), the short names as Qatar (Leadership · Communication · Feedback · Networking · Productivity ·
Learning · Mindset · Well-being · HR & Workplace · Project Management · Sales · Compliance · Creativity · Technology ·
AI & Digital · Customer Service · Finance); icon colours `AREA` (AI & Digital `#00A3B4`), icons as `build-page.py` → ICON.

### Before (Tweaks 1, 2026-12-08, user: "You don't have to follow all 18 categories … Please reduce")
The catalogue's 16 areas are shown as **8** (`build-page.py` → `GROUPS`; `talk-catalogue.md` keeps the 16 as the source):
Leadership & Management (16) · Communication & Relationships (communication, feedback, networking: 46) · Productivity &
Time (18) · Business, Projects & Technology (project, technology, finance: 28) · Learning, Thinking & Creativity (33) ·
Mindset & Well-being (38) · Workplace, HR & Compliance (33) · Sales & Customer Service (20). Icon colours: blue, purple,
green, orange, sky, pink, teal, gold (icons only, never text).

## Changed in review (Tweaks 1, 2026-12-08)
- **Hero search:** a suggestion list under the field (suggested searches on focus; areas, talks and "See all" while
  typing) and a "Try:" row of four searches.
- **Library:** a spin-off of Nigeria's leadership course list (user): the areas down the left (not sticky since
  Tweaks 4: as tall as the list, it stays level with it), numbered talk
  cards in columns of 8 with an area-colour edge and orange numbers, a page at a time (3 / 2 / 1 columns), arrows + dots.
- **Facts:** bento tiles (the user's pick of six): 230+ as one big gradient tile, the other three figures and the three
  phrases as glass tiles round it.
- **Get in Touch:** no badges; the privacy line stays.
- **Footer:** the global KTI footer in the page (blue accent `#1554C9`); the site's one-line footer hidden here.

## Changed in review (Tweaks 2, 2026-12-08)
- **Library items:** the number tight to the title (no divider, no 48px column; 12px gap, 14px orange number).
- **Help cards:** B2 only: the middle card 1.45× wide, all three level, the same 168px banner height (≥961px), a plain
  1px border, no hover on the cards.
- **Card beside the form:** A (navy, contact tiles, next steps) with four real talks as chips at its foot; no bottom
  padding for the wave; ends level with the form.
- **Form note:** left-aligned, 8px under the button.
- **Facts:** a visible head (eyebrow, H2, one line) over the options below.

## Changed in review (Tweaks 2 follow-up, 2026-12-08)
- **Directory:** items with the number in a 32px chip of the area colour (no edge bar); every row 60px; the list 536px
  (8 rows) and the sidebar fixed at the same height.
- **Facts:** "At a Glance" after the Nigeria About Us company profile: a white card on the navy band, photo (IMG-02) with
  a figure badge, pill, H2, orange rule, a 2-column icon / label / value grid, area chips.

## Changed in review (Tweaks 3, 2026-12-08)
- **Area strip:** A, area cards with counts (4 × 2 white cards, tinted icon square, name, "n topics", arrow, area colour
  along the foot).
- **Library head:** "All Lunch & Learn Topics", no count.

## Changed in review (Tweaks 3 follow-ups, 2026-12-08)
- **Facts (E, the user's pick):** no card; the Port Louis photo (BG-02, no blur) fills the band, faded in from the right
  under navy (.96 → .9 to the text's edge, → .06 at the right; under 960px a photo strip on top fading down); one 680px
  text column: pill, H2, orange rule, the profile grid, "Topic areas" as frosted glass rows (2 × 4: white icon square,
  full name, count, area-colour left edge).
- **Hero + area strip: one section** (`#mlt-hero` holds `.mlt-hero__top` and `#mlt-areas`), one white → page gradient
  behind both; the photo 678px tall at 1440 (foot 132px), fading out over its last 160px; the area cards pulled up 84px
  over it (≥768px).

## Changed in review (Tweaks 5, 2026-12-16)
- **Help cards:** no "Tailored to your team" pill in the middle card ("Need a customised topic?" heads it).

## Changed in review (Tweaks 6, 2026-12-16)
- **Area strip:** 17 tiles (icon on a tint square, short name, no count) on one white panel over the photo's foot, rows of
  9 · 6 · 4 · 3 (`ul.mlt-cats`); the 8 area cards are gone.
- **Library:** the sidebar with All + 17 in 18 even rows; the list 12 rows of 60px (`--rows`, 8 on phones), level with
  the sidebar; on phones the areas scroll sideways in one row. Report filter `{buttons: '.mlt-dir__fb', items: '.mlt-dir__list>li'}`.
- **At a Glance:** as Columbia: "How a lunch talk works", four numbered glass steps (gold numbers) under the profile grid,
  in place of the area list.
- **Library (follow-up, user: "Use Qatar's library"):** Qatar's family catalogue (Columbia's port) in this page's
  colours: search field (blue magnifier, focus ring), "Showing n–m of N", All + 17 pills in a sideways-scrolling row
  with arrows (aqua count badges, navy when chosen), fixed 216px cards (4 / 3 / 2 / 1 columns, 12 a page) with banners
  cyan `#0379A8` / navy / orange on aqua `#E3F5FA` or pale navy `#E8EEF6`, Pager B (7 fixed slots, navy current page),
  the hidden `ol.mlt-src`; the promo tile under it. The sidebar directory and the 12-row list above are gone. Report
  filter `{buttons: '.mlt-lvM__chips button', items: '.mlt-lvM__grid > li'}`.
- **Follow-up 2:** the **area strip a page-width white band** under the hero (3px turquoise / lagoon / orange rule on top,
  a line and soft shadow under it, eyebrow "Browse by topic area", tiles in rows of 9 · 6 · 4 · 3 with the icons on one
  line, 60px gradient icon squares that lift on hover); the hero's foot 56px (32px on phones), no overlap with the
  photo. **At a Glance steps:** one height for all four, text at most 2 lines.
- **Follow-up 3:** the **hero has no search** (field, suggestions and Try row removed: the library has its own); the
  buttons 28px under the intro.
