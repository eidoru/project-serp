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

## Build values (read by `build-page.py`)
Written at Stage 2 from the leadership page's `VARS` / `ROT` (its `DESIGN.md` → Build values), plus this page's own
layer.
