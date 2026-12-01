# Review notes — Customised Corporate Training in Taiwan (test draft 82727 → live 82690)

Signed off: 2026-12-01 (user: "signed off. Push this immediately to the live page before we proceed with the next stages.")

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

## Round 1 · Tweaks 1 (2026-12-01)
The user's list (word for word, numbered here):
1. "Remove all handwritten taglines." → the 4 Caveat lines (§1, §5, §8, §11) and the Caveat font are gone; the builder now
   asserts none is left.
2. "Fix the bottom page strip for the hero section. Make sure that it spans the entire width of the page and equalize." →
   the facts strip is a full-width white band along the hero's foot (edge to edge, no floating card), five equal columns,
   a teal icon over a centred line; 3 + 2 below ~960 px, a list on phones.
3. "Fix the aside bar in the enquiry section, there's too much whitespace. Consider a redesign." → the panel now opens with
   the live page's consultant photo (82689, new slot IMG-02), which takes the spare height so the panel stays as tall as
   the form (U28), then "Talk to our training consultants" and the 4 live items in a compact list. Photo hidden on phones.
4. "Redesign the cards in the flexible ways to work together" → white cards, a coloured top edge, a solid icon circle and
   a large pale number 01–03; titles and lines aligned across the cards (subgrid).
5. "Redesign the cards in from enquiry to impact" → numbered circles on a thin colour rail above four white step cards
   (short colour rule, STEP 0n, title, line), cards the same height (U26).
6. "Redesign the cards in training topics, theres whitespace." → compact cards (tinted icon tile + round arrow, title,
   line), no art band; the side column is gone: "Other popular topics include:" as chips + a "Browse all 1,500+ courses"
   button in one full-width band under the grid (D8).
7. "Redesign the layout for multi-site solutions. It looks too dense and cramped on the left of the map" → heading on
   top; left only the count (17 locations · 5 regions) and the 5 regions; the map right; the 4 planning options as white
   cards in a row below, the 5 delivery chips centred under them.
8. "The button labels in CTA must match the labels in hero" → "Start Your Enquiry" + "Browse Corporate Courses" (already
   the checklist's rule, `customized-checklist.md` → *Closing CTA buttons = hero buttons*; Stage 2 had kept the live
   CTA's labels by mistake).
9. "Make sure that the draft looks and feels like the live page … just the vibe." → the live page's palette and motifs:
   deep-teal headings (`n` #12403C), a short teal rule over every label, rust-red buttons (`c` #B9472B), white and pale-mint
   bands; the CTA as the live page's: deep teal, copy left, the dusk photo fading in from the right (its own mask, no
   overlay over it: U16 now holds), the 4 benefits as ticks in two columns.

Photo slots renumbered top to bottom: IMG-01 hero · IMG-02 enquiry consultant · IMG-03 fit · IMG-04 CTA (section map →
Images). Saved over the builder's own output (f8c98da50d27a11b → 81af83f2bdd9e312), then one fix from the report (the location count was
10 px too wide at 320 px) → **52dbaefc720eeff2** = the builder's output: the builder = the page after this round. `kti.report`
(preview, signed in): clean at 320 / 375 / 768 / 1440 / 1920 (one H1, 10 FAQs closed, form 82723, no sideways scroll, no uneven
rows, no broken images).

**Learned (where written):** the look → `DESIGN.md` (Build values, motifs, sections). One-off: items 1–7 and 9 (this page's
taste), item 8 (my mistake: the rule existed). Say "rule" to make any of them a rule (e.g. "no handwritten lines on
Customized pages", "facts strips as full-width bands").

## Round 2 · Tweaks 2 (2026-12-01)
The user's list (numbered here):
1. "The hero header … seems to have a slight padding. Fix that." → no CSS padding on the H1 (measured); the visible gap is
   the font's own space above the capitals at 60 px and the C sitting ~2 px right of the text edge. Now trimmed:
   `text-box: trim-both cap alphabetic` (no space above the capitals) and a −0.035em optical nudge.
2. "The ct-strip contents … should be constrained within the content width, not the full page width." → the band stays
   full width; its five equal columns sit inside the 1200 px content column.
3. "In the get started, add a background image" → **BG-01**: the live Taipei riverside photo (82686, unused so far) behind
   the form and the panel, at 42 % on the mint band, fading out at the top and bottom edges; behind the cards with no height
   of its own (U24); hidden and not downloaded on phones. A stand-in: Stage 4 keeps it or gives it its own prompt.
4. "Drop the pills in the ct-more … Add an SVG header design on the course cards." → the other topics are plain teal
   links with dot separators; every topic card has an abstract SVG header in its colour (circles, a wave, a dot grid;
   no scenery, U22) with the icon tile overlapping its edge and the arrow on it.
5. "Huge gap … between the description and the 17 locations 5 regions … Reduce the size of the map" → the map is
   400 px wide (was 540) and the region list starts right under the description (top-aligned, not centred on the map).
6. "Fix the look of How we deliver across Taiwan. I don't like the check pills." → a mint card: the heading left, the 5
   ways in five columns, each with its own teal line icon (office · venue · live online · quality · one programme) and
   dividers; 2 columns on tablets, a list on phones.

Saved over the builder's output (52dbaefc720eeff2 → **b00b58baaa525875** = the builder's output). `kti.report` (preview, signed in): clean at
320 / 375 / 768 / 1440 / 1920.

**Learned (where written):** the look → `DESIGN.md`; slots → section map → Images (BG-01). All one-off (this page's taste);
say "rule" for any (e.g. "facts strips inside the content width", "no pill chips").

## Round 3 · Tweaks 3 (2026-12-01)
1. "Reduce the height of the ct-formats strip … move it closer to the buttons." → the icon now sits beside its line
   (38 px circle, 14.5 px text): the strip is 85 px tall at 1440 (was ~140); the hero is shorter (min height 400–480 px,
   less padding under the buttons), so the strip starts 36 px under the buttons.
2. "Align the ghost preview number in the phone field to the +886" → the dial code was 16 px and the placeholder 15.5 px,
   with a 2 px top padding on the input: both are now 15.5 px and centred on one line, the placeholder ~5 px after "+886".
3. "Remove the unordered list in Other popular topics include" → no list: one sentence, "Other popular topics include:
   Change Management, Time Management, Emotional Intelligence, Critical Thinking and Public Speaking.", the topics as teal
   links; the course-hub button stays beside it (D8).
4. "ct-how is too tall … find a better way of making it shorter" → one slim row: the heading left, the 5 ways beside it,
   each with its icon to the left of the words (91 px tall at 1440, was ~150).
5. "Redesign ct-regions. It looks ugly." → two mint stat tiles (17 locations · 5 regions), then the 5 regions as white
   cards in two columns (the last one full width): a coloured left edge and pin in the region's map colour, the region
   name, a count badge, the places below.

Saved over the builder's output (b00b58baaa525875 → **2470e495ecd80a33** = the builder's output). `kti.report` (preview,
signed in): clean at 320 / 375 / 768 / 1440 / 1920.

**Learned (where written):** the look → `DESIGN.md`. Item 2 is a form-styling fix that may apply to every page with the
phone picker (dial code and placeholder at the same size); kept one-off here: say "rule" to put it in `shared/rules/forms.md`
and the starter's form CSS.

## Round 4 · Tweaks 4 (2026-12-01)
1. "Move the map above … a bit further up so ct-plans can move closer to ct-rgrid in multi-site solutions" → the map now
   starts at the top of the section, level with the label, beside the heading (left column: heading, stats, region cards;
   right: the map, 440 px). At 1440 the map ends ~170 px above the region cards' foot, so the planning options sit 36 px
   under the cards (was under the map). On narrow screens: heading, map, then the regions.

Saved over the builder's output (2470e495ecd80a33 → **e832988a6e4a19a3** = the builder's output). `kti.report` (preview,
signed in): clean at 320 / 375 / 768 / 1440 / 1920. One-off (this page's layout) → `DESIGN.md`.

## Round 5 · Tweaks 5 (2026-12-01)
1. "Remove the label 'Our training locations in Taiwan' as it is redundant" → removed; the stat tiles lead straight into
   the region cards.
2. "Move the map a bit lower" → the map is centred on the left column: at 1440 it starts 70 px below the label and ends
   70 px above the region cards' foot; the planning options stay 36 px under the cards.

Saved over the builder's output (e832988a6e4a19a3 → **e65e44281c80e8ab** = the builder's output). `kti.report` (preview,
signed in): clean at 320 / 375 / 768 / 1440 / 1920. One-off → `DESIGN.md`.

## Sign-off and push live (2026-12-01)
The signed-off HTML of the draft 82727 (e65e44281c80e8ab) saved over the live page **82690** (`kti.put` wrap; the saved
content was still the backed-up raw 2625d78e01723f60, sha fa6a1fec78af4a4c, so nobody had changed it). Editor once on 82690:
title bar off, first featured image off, footer widgets and copyright `no`, Yoast title / meta / keyphrase
"customised corporate training in Taiwan" (was "customised corporate training") / breadcrumb = the H1; featured 82684 kept.
`kti.report` on the live URL, **logged out**: clean at 320 / 375 / 768 / 1440 / 1920, no bad links, form 82723 with its
reCAPTCHA, one H1, 10 FAQs closed, meta 137. The form 82683 is no longer on any page (kept in Forminator). The site's Avada
lazy loading hides the image URLs from the checker (`DOMAIN.md` → Notes for this site); all 5 photos load for a visitor.
From now on every save (Stage 4 photos) goes to 82690.

## Stage 4 · Photos (2026-12-01)
User: "No need to write the image prompts. Since this is a special run, I approve all the photos in the live web." → no
prompts; the 5 photos marked final on 82690: `kti.edit` BG-01 82686 `data-standin` → `data-media` (decorative, empty alt),
then `kti.finalPhotos` IMG-01 82684 · IMG-02 82689 · IMG-03 82687 · IMG-04 82688 with their Media Library alt texts (already
written with the live page; set again, all ok), featured 82684 → sha **359405597b00f3ff**, the final lint passed (no
stand-ins). `kti.report` on the live URL, logged out: clean at 320 / 375 / 768 / 1440 / 1920, standins 0, placeholders 0,
no bad links, form 82723 + reCAPTCHA, og:image = the hero file. Status → done.

## Round 6 · Tweaks 6 (2026-12-01, on the live page 82690)
1. "Do not display the hero image in mobile." → the hero photo is hidden on phones (≤767 px) and not downloaded: a
   `<picture>` with the 1×1 source, as every other photo (D11); the phone hero is the copy, the buttons and the strip.
2. "Fix the testimonial card layout for mobile." → on phones the logo box (104 px) sits beside the name instead of a 150 px
   box above it, smaller quote mark and padding: the cards are 230–255 px tall (were 310–337). The quotes also showed in the
   theme's Raleway (Avada styles `blockquote`): now Inter at every width.

`kti.edit` on 82690 (359405597b00f3ff → **7b3faaa8e0bdfa0e**, live). `kti.report` logged out: clean at 320 / 375 / 768 /
1440 / 1920 (photos shown: 0 on phones, 4 from 768). The builder no longer equals the page (edits since the sign-off).
**Learned:** item 1 → `DESIGN.md` and the section map (one-off for this page; say "rule" to hide hero photos on phones on
every Customized page); the Raleway quotes → `shared/ideas.md` (the starter's blockquote reset leaves the theme's font).

## Round 7 · Tweaks 7 (2026-12-01, live 82690)
1. "If I resize my browser, the hero image and the CTA image just breaks the whole layout." → measured at 768–1920 px:
   the side menu appears from a ~1150 px window, so a 1180–1280 px window has an 850–950 px column, and the tablet layout
   (`≤960px`) stacked the hero photo under the text (480–530 px tall) and the CTA photo under the copy (CTA ~1,000 px tall).
   Now both stay side by side down to 768 px (hero text 62 % / photo from 46 %; CTA text ≤ 52 % / photo 52 %, benefits in one
   column), and stack only on phones, where both photos are hidden. The CTA text also stops where its photo starts fading
   in at every width (it ran ~200 px into the photo at 1366).
   Measured after: side by side at 768 / 900 / 1024 / 1100 / 1180 / 1280 / 1366 / 1920, no sideways scroll; hero 400–493 px,
   CTA 544–681 px tall.

`kti.edit` on 82690 (7b3faaa8e0bdfa0e → **f336c5a9a340252f**, live). `kti.report` logged out: clean at 320 / 375 / 768 /
1440 / 1920. **Learned:** a rule for every side-header page → `shared/rules/layout-rules.md` → Responsive; the check
widths → `shared/ideas.md`.
