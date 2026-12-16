# Columbia design system (columbia.knowlesti.com) · Corporate Mother Page

Written at Stage 1 (2026-12-16). The current look only. No mock-ups: the look is the domain's leadership mother page
(`products/motherpages-corporate/CORPORATE-PAGE.md` → About the look).

## Where the look comes from
- **The Columbia leadership mother page, live 8495** (pushed 2026-12-16): its widget as served is saved as
  `countries/Columbia/motherpages-leadership/reference-8495.html` (live sha 604cea1f33cceb01, byte for byte the
  leadership builder's output that day). The corporate builder reads its fonts link, stylesheet and scripts **at build
  time**, `ml-` → `mc-` (as Costa Rica's, Greece's and Qatar's corporate builders); nothing of its CSS is copied into
  `build-page.py`. Re-read on the user's word after a leadership look tweak.
- **Each section in the leadership page's own parts** (`countries/Columbia/motherpages-leadership/DESIGN.md` → Section
  looks): the deep-green hero panel (`#0A4535`) with the rounded edge over the photo and the white fact strip at its
  foot, Poppins 700 H2s, Plus Jakarta Sans 800/700 for the H1, card titles and buttons, Inter for text, the green
  eyebrow with a short yellow bar, light tones per section (off-white `#F9F9F8` · mint `#EEF6EE` · cream `#FDF8EC` ·
  white), pastel card tints, the six-colour icon rotation, yellow `#FCD253` buttons, pale-yellow and green card bands, the
  full-width green CTA band. Leadership level chips become **category** chips (the hub has no levels).
- **This page's own layer** holds only what the leadership page has no part for: the 280-course directory (§5: Qatar's
  corporate directory, `countries/Qatar/motherpages-corporate/build-page.py` → `mc-dir`, in Columbia's colours: deep
  green for the chosen category, the Search button, dots and arrows; yellow accents), category chips, the related row of
  three (§19), scroll offsets. Before naming an own `mc-` class, grep the leadership builder for the same name with
  `ml-` (Mauritius' coral-line lesson).
- **Tweaks 1 (2026-12-16):** the hero photo anchored right, a 2:1 banner under the copy at 1180px and below; §19 related cards
  with a Style D "waves" banner (`kti_cardart`, the card's tone); §18 lines 3 at most; §20 ends with a card band.
- **No form, no map.** Every enquiry button → `/contact/` (220), new tab. The site's own footer.

## Build values (read by `build-page.py`)
The leadership page's (its `DESIGN.md` → Build values; its `TONES` are read from that file by the builder); this page's own
layer (`DIR`) added at Stage 2 (2026-12-16).

| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"n": "#0A4535", "ink": "#16191F", "a": "#FCD253", "b": "#E3EEE3"}` | the page wrapper's colour variables: deep green, text, yellow, mint |
| `ROT` | `["green", "orange", "red", "blue", "purple", "yellow"]` | icon / card colour rotation (the leadership page's) |
| `DIR` | `{"pick": "#0A4535", "pick2": "#0E5A45", "num": "#8A6100", "pill": "#EEF6EE", "line": "#E1E6DF"}` | §5 directory (own layer, Stage 2): chosen category, Search button, dots and pager arrows · card numbers and arrows (dark gold, 5:1 on white) · count pills and hovers (mint) · card lines |
