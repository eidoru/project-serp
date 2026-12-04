# Seychelles design system (seychelles.knowlesti.com) · Leadership Mother Page

The current look only (2026-12-04). This page was **built outside this project** (redesign 2026-12-03): there is no
`build-page.py`, so no build values live here. The page itself (live 10624 = draft 15039) is the source; the look before
the Seychelles tweaks is in `reference-10624.html`.

- **Markup:** one Elementor HTML widget; classes `sl-` / `sc2-` (wrapper `.sc2`, content `.sc2 .w` 1240px, 24px sides,
  16px on phones); no `<prefix>-page` wrapper and an in-page © line, so `kti.lint` reports 2 old errors: save with `force`
  after checking the edit adds none; `kti.layoutAt` does not know `.sc2`, so check by hand at 5 widths.
- **Palette:** navy `#0F2B4F`, teal `#0F8B8D`, coral `#E8553F` on aqua tints.
- **Hero:** photo 12302 (2560×918, hidden at 768px and under), eyebrow "Leadership training for every level"; no eyebrow
  on the page has a teal line (the 18 others removed 2026-12-04, Tweaks 2; the `.rule` CSS is left unused); no gap under the site header (container padding-top 0).
- **Site header on the content width** (All mother pages Tweaks 1, user 2026-12-04): page CSS at the end of `sl-css` puts the Astra header row (logo, menu) on the 1240px wrap: desktop row max 1192px, sides `calc(24px - (100vw - 100%)/2)` (16px ≤600), since `.sc2` is centred on 100vw.
- **Photos:** hero 12302, context 15046 `sc-lead-context.webp`, CTA backdrop 15047 `sc-lead-cta.webp`; no map; no form
  (buttons open `/contact/`).
- The Seychelles corporate (15057) and lunch (15053) mother pages take their look from this page by hand (their own
  builders), not from a leadership builder.
