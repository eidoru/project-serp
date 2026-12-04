# Nigeria design system (nigeria.knowlesti.com) · Leadership Mother Page

Written at Stage 1 (2026-12-02) from the 7 Nigeria mock-ups (`templates/`, slices in `templates/sections/`). The current
look only. The same family as the live Nigeria Customized page (8417: Inter + Source Serif 4, deep green, amber accents),
so the two pages sit together on the site.

## Look (round 3, 2026-12-02: the Afghanistan reference's design in Nigeria's colours)
User, 2026-12-02: *"Can we try emulating Afghanistan's look and structure? But keep the color palette in Nigeria. Also,
remove the handwritten taglines in all sections."* The page is built on the reference's own design system
(`products/motherpages-leadership/reference/afghanistan-reference.html`: `.klw` sections and cards, `.kaf` page blocks);
`build-page.py` reads that stylesheet and recolours it to the palette below.
- **Fonts:** Plus Jakarta Sans 800 headings, Inter text (as the reference).
- **Colours:** the reference's deep greens → Nigeria's deep greens (`#034836` family) · its rust → dark amber `#AD6B0B`-ish
  (buttons, H2 highlights `#B8740C`) · its gold → amber (`#F2B33D` on dark) · its creams → Nigeria's pale greens · accents
  green `#065C40`, amber `#C27C0E`, indigo `#3D3FB8`, teal `#1C9D84`, coral `#D2413A` · headings navy `#0F2235`.
- **Parts:** deep-green photo hero (photo right, fading in; copy beside it, not over it), white H1 with "in Nigeria" in
  amber, glass fact chips · eyebrows with a short bar, H2 with an amber second half · compact picture cards (a deep-green strip
  with a two-tone drawing per course on the left, text on the right) · area list (All + 9 areas) beside a numbered, paged course list with search, both the same height · under the what-is fact strip a centred "Available courses: 44 courses across 9 capability areas" link to the list (book icon, bold italic, green underline; user, 2026-12-04, All mother pages · Tweaks 3: the corporate and lunch pages say theirs) · stage cards, glass pathway cards,
  dark-headed compare cards, journey steps as one-row cards, step panels, a dark-headed formats table · deep-green card
  bands with an amber glow · "real feedback" cards (white logo band on top, quote, organisation; rows lined up) · delivery cards beside the floating country map (no card), legend under it · a deep-green range band with a
  photo · FAQ in two columns. **No enquiry section** (user, 2026-12-04, All mother pages · Tweaks 4: "Remove all enquiry
  sections"): the page ends with the CTA band, and every enquiry link (hero, CTA, the in-section bands) opens the site's
  Contact page. Hero buttons "Browse All Courses" · "Help Me Choose a Course" (the lunch page: "Browse All Talks" ·
  "Help Me Choose a Talk"; same day). Cards in a row share their row lines where they hold rows (practice, feedback: subgrid); where one title wraps more than the rest, that title is shortened instead (insights, Tweaks 6).
- **Tweaks 4 (2026-12-02):** icons on the featured cards are Phosphor duotone (MIT), white + amber · hero H1 "Leadership
  Training / Courses in Nigeria", the photo blended by a long eased fade (no blurred copy: it doubled the image) · capability cards
  numbered 01–04 · problem cards with a tinted "Recommended course" footer · related cards with a round arrow · feedback
  cards with the logo beside the name · FAQ numbered on a tinted band · course list pager (dots) under the list.
- **Order (user, 2026-12-04, All mother pages · Tweaks 2):** the mock-ups' numbers 01–21 (hero · what is · problems · featured ·
  all courses · pathways · compare · journey · skills · applications · in Nigeria · delivery · formats · standard vs customised ·
  facilitators · testimonials · practice · insights · related · FAQ · CTA), no enquiry after it (removed 2026-12-04); white and tinted backgrounds
  alternate. The corporate and lunch mother pages follow the same 21 sections.
- **Dropped:** the organisations' logo strip (user, 2026-12-04: not in the mock-ups), handwritten taglines (user), skyline backdrops, the section photos the reference has no place for, the hero breadcrumb (user, 2026-12-04, all three mother pages; U36): the hero copy has a 16px top padding, the eyebrow 40px from the hero top.

## Build values (read by `build-page.py`)
From `python3 -I shared/tools/pick-colours.py templates/*.png --md` (2026-12-02): `#034836` (3.2 %) and `#065C40` are the
greens, `#070A2B` / `#1A223C` the text navies, `#F9FBFA` the page background (73.7 %), `#DCEBF0` the pale blue tint.
Accent hues (amber, indigo, coral, teal) are too small a share to be picked: taken from the Nigeria Customized page's
palette, which the mock-ups match.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#034836", "green": "#065C40", "green2": "#0B5640", "navy": "#0F2235", "ink": "#33424F", "mut": "#5F6D78", "bg": "#F9FBFA", "tint": "#EEF5F1", "blue": "#DCEBF0", "line": "#D3E0D9", "amber": "#E3A21A", "indigo": "#3D3FB8", "coral": "#E5534B", "teal": "#1C9D84"}` | the page wrapper's colour variables |
| `ROT` | `["green", "amber", "indigo", "coral", "teal"]` | icon / card colour rotation |
| `FONTS` | `{"head": "Source Serif 4", "body": "Inter", "hand": "Caveat"}` | Google Fonts (Inter is already on the site) |
