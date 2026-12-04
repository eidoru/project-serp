# Seychelles · Lunch mother page · review notes

## Tweaks 1 (2026-12-04) · draft 15053, sha 0f5b6784d0880ba3 → 8db54a2b8a741ac0

The user's list (session *MP Lunch Talks · Tweaks 1*):
1. *"The hero button labels should match Seychelles's leadership labels."* → the leadership page's pair, **"Browse All Courses
   →"** / **"Help Me Choose a Course"**, said for talks: **"Browse All Talks →"** (arrow icon, to the directory) and
   **"Help Me Choose a Talk"** (to the enquiry form on this page; the leadership page sends it to /contact/ because it has
   no form). Were "Browse all 232 topics" / "Request a proposal".
2. *"The icon sets used for the draft should be similar in design to the ones used in Seychelles's leadership icons."* →
   the leadership page uses line icons (stroke 2, round caps) in **rounded-square tiles with a pale tint of the icon's
   colour**, and in the featured banners a **large white line icon with a small spark** over flat hills. So: every gradient
   icon circle (`klw-gic`, `klw-tile3d`, the tailored round icons) is now a 14px-radius tinted tile with the icon in the
   area colour; the featured strips drop the filled card art (`kti_cardart`) for the area's line icon in white (54px,
   stroke 1.8) + a mango spark + hills (area colour · hibiscus · deep hibiscus), and the pill carries the area icon in a
   tinted dot, as the leadership banner.
3. *"Match Seychelles's design but with a different color palette … the overall vibe. But keep our current structure …
   we have elements where we use gradients whereas leadership doesn't."* → palette A and every section kept; the look
   moved to the leadership page's: **no colour gradients** (the builder's `flat()` turns each gradient background into one
   colour; only the photo fades stay, and the build asserts it), a **light hero** (warm-sand fade over the photo, plum H1
   with "in Seychelles" in hibiscus, a floating white facts bar with large coloured icons and dividers: was a dark plum
   hero), white cards with a thin line and a soft shadow that lift 3px with a shadow in the card's colour, no glass/blur,
   **7px-radius buttons** (solid hibiscus, plum outline on light), pale table heads, plain plum panels (CTA band, "Not
   sure"/"Planning a series" bands, compare heads, the enquiry side). Two green leftovers of the leadership layer (the
   hero and CTA photo fades began in `rgb(4,66,47)` / `rgb(7,98,71)`) are gone: hero now sand, CTA plum.

Saved by re-putting the builder's output (`kti.elPut`: the draft had no tweaks since Stage 2, its sha was the build's), in
three saves while checking the look: 70aee9df (items 1–3) → c6683544 (light hero, CTA fade) → **8db54a2b** (the hills
were caught by the old 72px card-art rule). **Checks** (`kti.report`, draft preview signed in, 320 / 375 / 768 / 1440 /
1920, the pane caps the last two at 1425; directory filters): no layout problems at any width; one H1, 10 FAQs closed,
form 15051 with reCAPTCHA, no WPForms, no `<p>` added, description 138. Links unchanged this round (the sweep hit
Cloudflare 522s in a burst, as at Stage 2). By eye at 1440 beside the leadership page 10624: hero, problems, featured,
pathways, compare, CTA; at 375: hero, facts bar, featured.

**Follow-up (same session): the hero photo's fade nearer the copy** (user: *"move the hero image blur bit further to the
left, closer to the contents"*). The photo box already began just after the text (x 770 of 1425), but its mask and the
sand overlay took ~60 % of it to fade in, so the photo only turned clear near x 1170. Now it fades in over its first
quarter (mask 0 → full at 24 %, overlay gone by 14 %): clear from about x 930. Moving the box under the text was tried
first (sha 92f73824): `kti.layoutAt` flagged `headingOverPhoto` at 1440 and 1920, so the box stays put. Saved
**13e3e9979f2c5f32**; `kti.layoutAt` at 320 / 375 / 768 / 1440 / 1920 (a 1920 viewport, so the wide frames are full
width): no problems. Also, `kti_mother.retheme()` now recolours plain `rgb()` (the green fades this round's `LOOK`
covered): the rebuild has no leadership green left. Seen at 1024 only (not one of the five widths, not changed this
round): dead space in the enquiry panel's fact list `.mlt-reqf`, and text starts in `.mlt-ways` / `.mlt-bens`.

**Written down:** `DESIGN.md` → *Look* (this page's look on this site; the hero fade). Unsure, kept to this site: *"a lunch mother page
takes the leadership page's look (no colour gradients, tinted icon tiles, light hero) in its own palette"*: say "rule" to
make it a product rule and a starter default.

**Still open** (default · where recorded): photos (stand-ins 12317 hero, 12318 CTA, 12301 local until Stage 4 · `section-map.md`
Q9) · reCAPTCHA keys on this site (the user checks Forminator → Settings → CAPTCHA · Q8) · at the push: live title
"Lunch Talks", slug `lunch-talks-seychelles` and its empty Yoast title kept, description and keyphrase taken (Q10) · the
"Top 33" download band (dropped until the user supplies the PDF · Q12).
Settled 2026-12-04 (user: *"Keep 'Talks'"*): item 1's wording stays "Browse All Talks" / "Help Me Choose a Talk".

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
