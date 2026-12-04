# Seychelles · Lunch mother page · review notes

## Stage 2 (2026-12-04) · draft 15053 created, sha 0f5b6784d0880ba3

Built by `build-page.py` (the starter copied, only the domain's own changed: DEMONYM *Seychellois*, the leadership URL set
in the builder, palette A hue rules in `theme()`, stand-ins 12317 / 12318 / 12301, the three review logos 12267–12269, the
order of the Seychelles leadership page: **19 sections** without *practice* and *insights*, the enquiry block with form
15051 after the CTA). `check-page.py` OK. Element caching on this site: **1 day** (Elementor → Settings → Performance), so
every save ends with `kti.elFlush` (`kti.elCreate` does it). Yoast by `kti.seoMeta` (the section map's four fields).

- **`#mlt-local` without a map** (open question 6, approved default): 2×2 delivery cards beside the photo IMG-03 (stand-in
  12301) and, under both, the places line *Also available in* + the 25 places, after the Seychelles leadership page's
  "in the Seychelles context" (template-4). The photo is hidden on phones (a 1×1 GIF there, as every `pic()` slot). Its
  stats strip ("1,000+ organisations · 30+ industries") is not used: no published source.
- **Checks** (`kti.report` on the preview, signed in, 320 / 375 / 768 / 1440 / 1920, directory filters
  `.mlt-chip` / `.mlt-tiles > li`): **no problems at any width** (no spill, out-of-box, dead space, uneven rows, text
  starts, filter size changes). One H1, 10 FAQs closed, form 15051 with reCAPTCHA, no WPForms, no `<p>`/`<br>` added,
  description 138 characters, og image = the hero stand-in. By hand: an area chip (Well-being: 19 of 232, all in the
  area), a search finding a talk of another area (*telephone* → Telephone Etiquette, chip back to All), the empty search
  and its reset, the pager's last page (20 of 20, 4 tiles), a featured card (opens its talk in a new tab).
- **Links:** 236. The sweep met 32 × HTTP 520/522 (Cloudflare, many at once): fetched one at a time all 32 answer 200.
  202 talk links answer through a 301 to the same URL with a trailing slash (the catalogue's URLs have none, as the
  hub's own links): harmless, left as the catalogue has them.
- **Compared with the leadership page 10624 at 1440:** the same section family and order; no shared colour (it: aqua
  hero, navy, teal, coral; this page: plum hero, hibiscus, mango on warm sand). The hero differs on purpose: a photo hero
  in plum (the lunch family's, `section-map.md` §1), not the leadership page's light hero.
- **Live hub 277 untouched:** content sha d0bfd623014775a2, modified 2026-11-10 (= the backup).

**Still open** (default · where recorded): photos (stand-ins 12317 hero, 12318 CTA, 12301 local until Stage 4, on the
user's word · `section-map.md` Q9) · reCAPTCHA keys on this site (the user checks Forminator → Settings → CAPTCHA ·
Q8) · at the push: live title "Lunch Talks", slug `lunch-talks-seychelles` and its empty Yoast title kept, description
and keyphrase taken (Q10) · the "Top 33" download band (dropped until the user supplies the PDF · Q12).
