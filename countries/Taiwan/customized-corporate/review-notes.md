# Review notes — Customised Corporate Training in Taiwan (test draft 82727)

Special run (user, 2026-12-01): the live page 82690's words, facts and photos, the mock-ups' look, saved to the **draft test
page 82727** (`customized-corporate-training-in-taiwan-test`, form 82723). 82690 is not touched (sha fa6a1fec78af4a4c).

## Stage 2 · Build (2026-12-01)
Built by `build-page.py` (first paste sha 6964b23198ec8df6, then one re-paste of the builder before any review:
f8c98da50d27a11b = the builder's output now). Editor once: page options (title bar, first featured image, footer widgets
and copyright `no`: the last two by their field names, `DOMAIN.md`) + Yoast (title = H1, keyphrase, meta 137 chars,
breadcrumb). `kti.report` on the preview link, signed in, 320 / 375 / 768 / 1440 / 1920: **ok**, nothing at any width
(one H1, 10 FAQs closed, no sideways scroll, no uneven rows, no broken images, no heading over a photo, no title bar or
slideshow). Left on purpose: 3 stand-ins (the kept live photos, Stage 4), og:image = the site logo until Stage 4 sets the
featured image, the footer logo's 11 px subline (shared footer), the Forminator "edit form" link (signed-in only, hidden).

Measured: form card = panel 991 px (U28) · fit photo = grid 585 px (U13) · H1 two lines at 1440.

| # | Section (slice) | Verdict | Note |
|---|---|---|---|
| 1 | Hero (T1 §01) | matches | text left, photo right with the long smootherstep fade (U27), red + navy-outline buttons (no arrows, U32), hand line under the buttons (not over the photo, U21). No eyebrow (U23). Hero photo also shows on phones (section map) |
| 2 | Formats strip (T1 §01 foot) | differs on purpose | white card overlapping the hero, teal circle icons, dividers; the live **5** facts in **3 + 2** (five never fit one line in the 1200 px column, U30: no wrapping); one column on phones |
| 3 | Start with what you see (T1 §02 left) | matches | 4 pastel speech bubbles (4 across, 2 × 2 under ~1060 px) + 3 tinted promise rows with solid icons, full width (Q4) |
| 4 | Enquiry (T1 §02 right) | differs on purpose | the form card with the heading inside (T1) + the deep-teal panel beside it, as tall as the card (U28): its 4 live items spread over the card's height. Panel title "Talk to our training consultants" is new (short, from the live wording) |
| 5 | Three ways (T2 §01–02) | matches | tinted cards mint · cream · lavender, number badge + line icon; hand line "Built around your people" at the right of the heading. The mock-up's watercolour scenery dropped (Q5) |
| 6 | Fit (T2 §02) | matches | photo left as tall as the 2 × 3 white icon cards (U13), icon colours as T2 |
| 7 | Journey (T2 §03) | matches | 4 steps, solid numbered circles teal · orange · purple · green, STEP 0n, thin teal arrows on the circles' rail (U26); 2 × 2 under ~1060 px, no arrows |
| 8 | Topics (T3 §01) | differs on purpose | 4 × 2 white tiles with icon art (no photos) and the live lines; side panel "Other popular topics include:" (5 course pages with content) + "Browse all 1,500+ courses" card (no brochure exists); below ~1180 px the side panel moves under the tiles |
| 9 | Locations (T3 §02) | matches | heading, 4 planning options, "How we deliver" as chips, the 5 regions with region-coloured pins left; the floating country map right, no card |
| 10 | Testimonials (T3 §03) | matches | 3 white cards, teal quote mark, live quotes word for word, logo box + name only. Logos at their size: Alexandra Hospital and Eu Yan Sang read clearly at 132 px (Q8: kept) |
| 11 | FAQ (T4 §01) | matches | white rows with a + (turns to ×), 2 columns of 5, the live 10; hand line at the right of the heading |
| 12 | CTA (T4 §02) | differs on purpose | the live dusk photo under a deep-teal overlay (approved section map; U16 would say no overlay: lightened to ~60–85 % so Taipei 101 stays visible), centred heading, red + white-outline buttons, the 4 benefits as one line of spaced capitals with dots (U33: not like the hero strip) |
| — | Footer | matches | global footer in teal, © 2026–2027, Customized Training in Quick Links (the live page) |

### For the checkpoint (defaults applied, nothing waits)
1. **Map labels:** on the shared Taiwan map "Magong (Penghu)" sits close to "Chiayi" (`map/map-config.json` → labels; the
   same map on every Taiwan page). *Default: unchanged;* say "move the Magong label" to change it on every page.
2. **CTA overlay:** kept (approved section map) but lighter. *Default: as built;* say "Belize-style CTA" for a teal band
   with the photo fading in from the right and no overlay (U16).
3. **Strip 3 + 2** instead of five in a row. *Default: as built.*
