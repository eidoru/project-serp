# Costa Rica design system (costarica.knowlesti.com) · Corporate Mother Page

Written at Stage 1 (2026-12-16). The current look only. No mock-ups: the look is the domain's leadership mother page
(`products/motherpages-corporate/CORPORATE-PAGE.md` → About the look).

## Where the look comes from
- **The Costa Rica leadership mother page, live 7330** (pushed and signed off 2026-12-16): its widget as served is saved
  as `countries/Costa-Rica/motherpages-leadership/reference-7330.html` (live sha f686ac88ade42357, byte for byte the
  leadership builder's output that day). The corporate builder reads its fonts link, stylesheet, sprite and scripts
  **at build time**, `ml-` → `mc-` (as Greece's and Qatar's corporate builders); nothing of its CSS is copied into
  `build-page.py`. Re-read on the user's word after a leadership look tweak.
- **Each section in the leadership page's own parts** (`countries/Costa-Rica/motherpages-leadership/DESIGN.md` → Section
  looks): the light hero with the green-hills edge and 4 white fact tiles, Plus Jakarta Sans 800 + Inter, pale-green
  eyebrow pills, a light tone per section, the five-accent icon set (green · blue · orange · purple · magenta), the
  deep-green tables, bands and CTA. Leadership level chips become **category** chips (the hub has no levels).
- **This page's own layer** holds only what the leadership page has no part for: the 280-course directory (§5: **Qatar's
  corporate directory**, user 2026-12-16, `countries/Qatar/motherpages-corporate/build-page.py` → `mc-dir`, in Costa
  Rica's colours: deep green `#00543E` for the chosen category, the Search button, dots and arrows; orange `#E2661A` for
  the card numbers and arrows; the category icons in deep green), category chips, the related row of three (§19), scroll offsets. Before
  naming an own `mc-` class, grep the leadership builder for the same name with `ml-` (Mauritius' coral-line lesson).
- **No form, no map.** Every enquiry button → `/contact/` (194), new tab. The site's own footer.
- **Tweaks 1 (user, 2026-12-16), own layer:** card bands in all eight places, as the leadership page (§10, §14, §20 too); the
  hero photo always shows its whole width (over 1100px the box is at most width / 2.33 tall and starts right of the H1,
  left fade 45%; 768–1100px a 7:3 banner over the copy); §4 cards one size, the line right under the title, meta audience ·
  "Onsite or online"; §11 photo at 90% 56% drawn 1.4×; §3 headings and §12 items two lines each.

## Build values (read by `build-page.py`)
Written at Stage 2 from the leadership page's `VARS` / `ROT` (its `DESIGN.md` → Build values), plus this page's own
layer.

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"deep": "#00543E", "green": "#046B51", "green2": "#036149", "navy": "#0B1B2B", "ink": "#2B3442", "mut": "#5B6470", "bg": "#FAFBFB", "tint": "#E6F3E8", "blue": "#E3EEF2", "line": "#DDE6E3", "amber": "#E2661A", "leaf": "#2D9035", "sky": "#147CBE", "orange": "#EE7223", "purple": "#9F49AF", "magenta": "#B722A7", "chipF": "#DDF5DE", "chipI": "#DCEBFA", "chipA": "#F1E1F5", "blush": "#FAEEF6", "eyebrow": "#1E7A36"}` | the leadership page's colours (its `DESIGN.md` → Build values): icons and tints in the markup |
| `ROT` | `["leaf", "sky", "orange", "purple", "magenta"]` | tone rotation (the 14 categories cycle through it) |
| `DIR` | `{"pick": "#00543E", "pick2": "#004734", "num": "#E2661A", "pill": "#EEF4F1", "line": "#DDE6E3"}` | §5 directory (own layer): chosen category, Search button, dots and pager arrows · card numbers and arrows · count pills · card lines |
