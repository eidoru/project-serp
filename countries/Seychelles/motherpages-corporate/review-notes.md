# Seychelles · Corporate mother page · review notes

## Stage 2 · Build (2026-12-04) · draft 15057, sha 9c0abd0acd8ca524

Section map approved 2026-12-04 with every default (user). No mock-ups: the look is the leadership starter's parts
(`kti_mother.py`) recoloured by `build-page.py` → `theme()` (DESIGN.md → `RECOLOUR`, other greens → teal hue 182), in
the Seychelles leadership page's section order (no practice, no insights). Draft **15057** "Corporate Training Courses in
Seychelles (Draft)", slug `corporate-training-courses-in-seychelles-draft`, template `elementor_header_footer`, Astra
layout from hub 28; Yoast title, description (140), keyphrase and breadcrumb set and printed.

**Checks** (draft preview, signed in): `kti.report` / `kti.layoutAt` at 320 / 375 / 768 / 1440 / 1920 with the catalogue
filters: one H1, form 15052 with reCAPTCHA, no `<p>`/`<br>` added, contact@knowlesti.sg only, no sideways scroll, nothing
too wide, no spill / dead space / formSide / textStarts / filterSizes / heading over a photo (after the fix below). By
hand: `#elementor-tab-title-23314` opens Teamwork & Collaboration (8) and `-2336` Leadership (33), each scrolling to the
catalogue; Strategy Tools shows 8; search "emotional intelligence" with a category chosen finds the 2 courses (back to
All); reset shows 280; 10 FAQs, all closed; *More ways to train* links the leadership page, the Customized page and
`/lunch-talks-seychelles/`.

**Fixed during the build** (saved, audit row 3):
- 768–800: the H1's second line "Courses in Seychelles" (longer than Nigeria's) ran 2px over the hero photo's faded left
  edge (`headingOverPhoto #mc-h1`) → on tablets (768–1023) the H1 is 5cqw instead of 5.2cqw.

**Differs on purpose** (the user decides):
- 320 / 375: `outOfBox .kaf-side ← .kaf-fb (cut off)`: on phones the 15 category buttons are one row of chips that
  scrolls sideways (as Nigeria), so the last chips sit past the edge until scrolled.
- §11 local: a photo (12283, La Digue coast) beside the 2×2 delivery cards and a places line with the 25 places, no map
  (user: "map: none"), as the Seychelles lunch mother page.

**Not a page fault:**
- The report's link sweep met 218 × HTTP 522 (Cloudflare, 284 links at once); re-fetched three at a time: all 200 with
  content. The one 404 is the admin bar's `/wp-admin/admin.php` (signed in only).
- `faq: 0` in the report: `kti.check` counts `details.mc-faq`; the page uses the leadership `klw-faq` (10, all closed):
  `shared/ideas.md` 55.
- At 1024 (not one of the five widths) the middle *Who it's for* card's line starts 22px lower ("Teams & front-line
  staff" wraps), as on Nigeria's page.

**Still open** (default · where recorded):
1. Push to live: only on the user's word; the live page keeps its title "Corporate Courses", slug and Yoast title, and
   takes the draft's meta description and keyphrase (default · `section-map.md` Q6).
2. Photos: stand-ins 12293 (hero), 12281 (CTA), 12283 (local) until Stage 4, on the user's word (default ·
   `section-map.md` Q3).
3. Parts the Seychelles leadership page draws its own way (its hero, the handwritten tagline): the starter's parts in the
   Seychelles colours; any part to match more closely → a tweak (default · `section-map.md` Q5).
4. reCAPTCHA keys on this site: the user checks (Forminator → Settings → CAPTCHA) (`section-map.md` Q8).
