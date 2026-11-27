# Review notes: India · Customized Corporate Training

Signed off: 2026-11-25 (user: "Layout approved"). Layout only: the open questions below are not answered yet.

Draft 82397, Code Block sha 49868994cab68c3e = `page-copy.html`.

## Round 1 (2026-11-25): first build against the mock-ups
| Section | Result | Notes |
|---|---|---|
| 1 Hero | matches | navy panel, gold "in India", magenta + white buttons in one row. On purpose: mandala ring instead of the lotus, no monument drawing, no company logo; description line added (checklist) |
| 2 Strip | matches | navy, gold line icons, dividers; 5 facts |
| 3 Why | matches | 4 pastel speech bubbles with tails, white promise card. The India Gate line art is kept, simplified |
| 4 Enquiry | differs on purpose | solid navy panel (decision 7) with the Taj skyline at its base and a contact line; Nigeria form fields, not the mock-up's. Panel and form card are the same height |
| 5 Approach | matches | 3 tinted cards, big numbers, pills, icons bottom right. Added: band with a button. Eyebrow between two rules instead of an uppercase heading |
| 6 Fit | matches | photo as tall as the 2×3 cards; cards lightly tinted so they show on white (D3) |
| 7 Journey | matches | "STEP 0n" circles + arrows; gold circle darkened (`#9E6B06`) so white text is readable |
| 8 Topics | differs on purpose | tinted panel + ring pattern instead of photos (checklist); section on pale blue so the white tiles show |
| 9 Locations | matches | true pins; intro above, city list left, map centre, checks right |
| 10 Reviews | matches | no stars; section on pale blue (was "white" in DESIGN.md) so the white cards show (D3) |
| 11 FAQ | matches | one column, "+", 10 rows of one height |
| 12 CTA | matches | magenta wash, cream button; text left, photo shows right |
| Footer | differs on purpose | global KTI footer |

**Checks on the preview** (320 / 375 / 768 / 1024 / 1440 / 1920): no side scroll, nothing too wide, card rows even, section
padding 48px (36px phones), one H1, no duplicate ids, 0 broken images, photos hidden at 320/375, FAQ one open at a time,
hero button jumps to the form, all page links 200 (except this page's own link: still a draft), form 82395 + one reCAPTCHA
shown (not submitted). Smallest text: 11px, the footer logo line (as on the other sites).
**Photo slots** (w×h at 768 / 1024 / 1440 / 1920): IMG-01 753×424, 464×556, 504×508, 725×536 · IMG-02 717×403, 408×587,
446×516, 492×516 · IMG-03 753×407, 1009×435, 1095×489, 1575×494. Measure again at Stage 5.

**Measured again at Stage 5 (2026-11-25):** w×h at 820 / 880 / 920 / 1024 / 1280 / 1360 / 1440 / 1920 (no change of layout, IMG-01's
1024 value above was from before the hero-column fix):
| Slot | 820 | 880 | 920 | 1024 | 1280 | 1360 | 1440 | 1920 | Prompt |
|---|---|---|---|---|---|---|---|---|---|
| IMG-01 | 805×453 | 865×487 | 905×509 | 434×490 | 935×526 | 436×492 | 471×508 | 725×536 | 1600×1600 |
| IMG-02 | 741×417 | 801×451 | 841×473 | 408×587 | 871×490 | 411×587 | 446×516 | 492×516 | 1600×1600 |
| IMG-03 | 805×409 | 865×412 | 905×414 | 1009×435 | 935×415 | 1015×435 | 1095×489 | 1575×494 | 2400×1000 |

## Open questions for the user
1. **Soft Skills** tile and footer link open the hub's *Career* tab (no Soft Skills tab, the category page is blank).
2. **"Support from India-based experts"** (checklist benefit, CTA): no India office is on file. Keep or reword?
3. **Map borders** come from geoBoundaries, not compared with a Survey of India map: please look. The Lakshadweep islands
   are too small for the map file and are not drawn; Andaman and Nicobar are.
4. The site's chat and WhatsApp widgets cover part of the page on phones (site-wide, not ours).

**Answers (user, 2026-11-25: "Use defaults"):** 1 keep the Career tab · 2 reworded to "Support for teams across India" · 3 keep the
map, but the user looks at the borders and says it is fine **before publishing** (not said yet) · 4 leave the widgets.

## Stage 6 (2026-11-25): final photos, draft sha d98a1eae7956c5ee
- IMG-01 `object-position` 50% 30% · IMG-02 62% 30% · IMG-03 75% center. No faces, hands or the monument lost at 768 / 1024 / 1280 / 1440 / 1920.
- Layout clean at 320 / 375 / 768 / 1440 / 1920: no side scroll, nothing too wide, rows even, photos hidden on phones, no broken images.
- IMG-02: a faint, half-hidden mark on the laptop lid, a few pixels on the page and unreadable: left. The man at the right of IMG-01
  is cut by the photo's own edge.
- `kti.check` on the preview lists `/wp-admin/admin.php` (Forminator's "Edit form" link, shown to admins only) and the page's own link
  (404 until published): both expected.

## Round 2 · 2026-11-25 · Tweaks 1 (user, 5 items; sha bcb2af59819df6bf), preview only
| # | Item | Done | Kind |
|---|---|---|---|
| 1 | All vector backdrops, depictions, skylines → ChatGPT images | all drawn art out (mandala, India Gate, Gateway, Taj, 3 skylines; `skyline.py` deleted, 13 KB less). 7 slots BG-01…07, empty with a faint wash until the images arrive; prompts appended to `image-prompts.md` (subjects from the mock-ups). Kept: the **map** (true borders + labelled pins, U6) and icons | rule U22 (already there) |
| 2 | Hero eyebrow back | "Knowles Training Institute" above the H1, gold, as on Pakistan's page | **taken back** (user, same day): see the follow-up below |
| 3 | Topic art = SVG icons | large icon on a white circle in a tinted area; mandala and badge out; See all navy + gold | checklist 8 |
| 4 | No dates in reviews | removed on all 3; company name beside the logo stays | every Customized page (second product asked the same day) → checklist 10, `deviations.md` |
| 5 | FAQ two columns, 5 each | two independent columns, 1–5 left, 6–10 right | every Customized page (Pakistan has it too) → checklist 11 |

- **The user published the page at 15:20** (live = d98a1eae7956c5ee = the old `page-copy.html`), so this round is Preview Changes; live unchanged.
- Checked on the preview at 320 / 375 / 768 / 1440 / 1920 (1024 on the version before the drawings came out): no side scroll, rows even, no broken images, one H1, FAQ closed on load and
  one open at a time, backdrops hidden on phones, panel and form card same height. `kti.layout` names the hero `.ct-bd` at 768: it is cut off by the panel on purpose.
- Image mode tried **locally in Firefox with dummy line art** (screen and multiply): the plain grounds disappear, strips sit under the content. The real
  images are not tried. Slots w×h at 768 / 1024 / 1440 / 1920: BG-01 340×340 · BG-02, 05 190×119, 252×158, 274×171, 310×194 · BG-03 480×240, 426×213, 466×233, 480×240 ·
  strips: the image is 3:1 at full width (753–1575), 15.6% of the width is kept free for it, the rest lies behind the cards.
- First saved with the old drawings as stand-ins (8fd08c19da4f9a3a), replaced at once by the version without them (U22, written by the Lunch Talk session meanwhile).
- **Live check (signed out, read-only):** 200, 1 H1, 10 FAQs, form 82395 + reCAPTCHA, no dead links. **Open: no Yoast description, no featured image, social image = the logo** (Stage 6 SEO was never set); the map borders and the form test are still the user's.

### Follow-up (user, same day; sha 9cb5cd2ef6adfe7e), preview only
- Hero eyebrow out again: rule **U23** (`design-rules.md`), the three checklists, the starters. Checked at 375 / 768 / 1440: no eyebrow, hero 508px at 1440 as before, nothing broken.
- Older pages that don't follow U23 yet (not touched): Lunch Talks India, New Zealand ("Lunch Talk · Networking Confidence") and Pakistan ("Corporate Lunch Talk · Networking Confidence"); Pakistan Customized ("Knowles Training Institute"). The three course pages and the Qatar Lunch Talk already do.

### Backdrops in (2026-11-25; sha 17cfe962f229197e), preview only
- Art: no text, true landmarks, grounds 254 of 255 (white) and 0–1 (black), so they disappear. Tops empty as asked; only a finial and birds of BG-07 reach above the strip.
- 320 / 375 / 768 / 1024 / 1440 / 1920: no side scroll, rows even, nothing broken, 1 H1, FAQ closed. Not downloaded on a clean phone load (375). The `.ct-bd` named at 768 is the cut mandala, on purpose.
- `?page_id=82397&preview=true` redirects to the live page once published: use the preview URL `kti.save` returns.
- Found, not this page: the theme's mobile logo `2016/04/agency_logo_mobile1x.png` is broken on this site (alt text shows ≤1024).

## Round 3 · 2026-11-25 · Tweaks 2 (user, 1 item; sha cee477bcb745bc4c), preview only
User: "For each page section, make the primary content the main visual focus, not the decorative backgrounds. Reduce any extra vertical space used
just to showcase decoration, and if there's an illustration like a skyline, keep it subtle by anchoring it behind the content instead of giving it
its own big area. Make this into a shared design rule as well." → rule **U24** (`design-rules.md`).

| Section | Before | Now | Height at 1440 |
|---|---|---|---|
| 1 Hero | mandala 20%, behind the H1's end | 12% | 508 = 508 |
| 2 Strip | no decoration | unchanged | 88 = 88 |
| 3 Why | India Gate at full strength; the heading was narrowed to leave it room | 36%, behind the heading row, foot hidden by the cards; heading at its full width | 624 = 624 |
| 4 Enquiry | Taj 50%; 160px kept free under the panel's content | 22%, behind the content; padding even, content truly centred | 922 = 922 (the form sets it; stacked: 112px less) |
| 5 Approach | skyline strip with its own 171px + 26px gap; icons in a row of their own | skyline 28% behind the foot of the section, fading out upwards; icon beside the text | 818 → **596** |
| 6 Fit | no decoration (photo = card height, U13) | unchanged | 780 = 780 |
| 7 Journey | Charminar at full strength; heading narrowed | 36%, behind the heading row; heading at its full width | 512 = 512 |
| 8 Topics | 124px art area for a 78px icon circle | 100px | 650 → **602** |
| 9 Locations | skyline strip with its own 171px + 26px gap | 28% behind the foot, under the columns | 854 → **705** |
| 10 Reviews | no decoration | unchanged | 696 = 696 |
| 11 FAQ | skyline strip with its own 171px + 26px gap | 28% behind the foot | 782 → **634** |
| 12 CTA | the photo is the section's background (checklist 12), no height of its own | unchanged | 489 = 489 |

Page at 1440: **567px shorter**. The approach icons and the topic art area are this session's reading of "extra vertical space used just to showcase
decoration": one-off, easy to take back.
- Checked on the preview at 320 / 375 / 768 / 1024 / 1440 / 1920: no side scroll, rows even, nothing broken, 1 H1, FAQ closed, panel = form card. Hiding every
  `.ct-bd` changes no section height (U24's check). Backdrops hidden on phones and not downloaded on a clean load (375). The `.ct-bd` named at 768 is the cut mandala, on purpose.
- The two monuments stay at the heading row: the foot of §3 is a solid white card, and §7 has plain text there. The skylines' tops are covered by the cards and faded, so no dome
  shows in a gap; what stays is arcades and trees along the foot. All 7 images are kept; no new prompt needed.
- Text stays readable: at 28% on cream the skyline lines are far paler than the text; the monuments drop to 22% where the intro crosses them.

**Older pages that don't follow U24 yet (found in the code, not touched, not measured):**
- India Lunch Talk: `.lt-sky` adds 62px under §framework and the CTA for BG-03 / BG-07; `.lt-scene` keeps a header column (`--sw`) free for its drawings. Its images are not in yet: best
  changed when they go in.
- India course page: BG header drawing in the enquiry (`.ctc-bd--enq`, 225px band, full strength) and `.ctc-aside` / CTA drawings at 30%: look at their strength when the images go in.
- New Zealand course page: mountain bands at 60–70% (`.ctc-mt`, `.ctc-s-curriculum`), behind the content but stronger than U24.
- Pakistan course page: none (its drawn mosque is defined in the builder but not used on the page). Pakistan Customized: the enquiry panel's landmark photo is the panel background, fine.
- Qatar, Pakistan and New Zealand Lunch Talks: no skyline or scenery band found.

## Live check (2026-11-25 17:16; sha cee477bcb745bc4c)
Tweaks 2 approved (user). Clean, details in `audit-log.md` 24. 768 names the cut mandala again, on purpose. Images on a 375 load: none on clean loads; 10 entries only
right after the pane shrank from 768 (not a page fault as far as seen). Map borders OK (user, 2026-11-25). Still the user's: form test (later).

## SEO hand-over (user, 2026-11-25: "With Tweaks 1"; done 17:15)
Values: `countries/India/DOMAIN.md` → *Featured image · Yoast* (approved, don't ask again). For the session that puts in BG-01…07:
1. Final preview first (now Tweaks 2, cee477bcb745bc4c), checked and approved by the user. The live page stays d98a1eae7956c5ee until the Update.
2. Then, in **that same editor tab**, `kti.seo({… imageId: 82405})`; check `#_thumbnail_id` = 82405, template 100-width.php, title bar No,
   Show First Featured Image No. **No preview save after it** (it would put Yoast live before the Update).
3. Media Library alt text for the 7 backdrops: ask first. Map borders: the user's yes before the Update.
4. The user clicks Update in that tab without reloading it. Then Stage 7, with `featured_media` = 82405 and the meta description, then Stage 8.

## For the retro
- 29 KB of packed HTML was typed into the editor in slices with a sha each: 13 of 17 slices of 1800 characters were right
  first time; 300-character slices were safer. `shared/tools/kti-browser.js` was already in the site's `localStorage`.
- A project file opened in the pane by `file://` becomes a `data:` snapshot that cannot navigate to the site, so it is no
  shortcut for getting a file into the editor.
- First page: shell shortcode (container + column + Code Block) set in `#content`, then the builder button, then `kti.save`.
- Repacking with `7z -tgzip -mx=9 -mfb=258 -mpass=15` and whole-number line art saved about 3 KB of base64.
- **Two rules disagree on whiteboards:** `customized-checklist.md` → Photos (2026-11-20) asks for readable boards, the shared
  `image-prompt-rules.md` (2026-11-21 and 2026-11-24) allows no text or handwriting and no new exception. The later, shared rule
  was followed: the two mock-up photos with a board were prompted without it. **Settled 2026-11-25 (user):** the shared rule wins; checklist line replaced.
- At 1280 the page column is 935 px, so a common laptop gets the stacked 16:9 hero and fit photos: measure 1280 too.
- In a hidden pane `decoding="async"` photos are loaded but not painted (the hero looked blank in screenshots; `img.decode()` timed
  out). `img.decoding='sync'` for the screenshot, or show the pane. `kti.layout` does not see it.
- The SEO approval ("save to the draft") came after the user had published and Tweaks 1 had saved a preview: re-read status, saved sha and
  autosave before acting on an answer. The publish also went out before the SEO values and the map look: ask for both before the publish hand-over.
- A 1.3 KB b64 copied by hand into the editor came out corrupt (`Failed to fetch` from gunzip). The 7 image swaps were one regular replace on the
  autosave content in the page, proved by the sha of `page-copy.html`: quicker than any diff.

## Tweaks 3 (2026-11-26; live sha cee477bcb745bc4c → a005aab89394b8ba)
User list: **ct-locations:** "redo map and cities and base it on lunch talk cities" · **ctc-tesimonials:** "remove the course title on the
testimonials" (read as this page's `ct-testimonials`).
1. **Map:** India's map is now the country's one map: the Lunch Talk's drawing (projection, 16 cities in North / West / South / East /
   Central, state borders, leader lines for Delhi NCR, Gurugram, Noida) went into `countries/India/map/map-config.json` → `page`, and the
   builder draws it with `kti_build.country_map` (was its own 8-city outline). Count "16 cities, in five regions of India"; the list shows
   each region (coloured dot) with its cities below; the FAQ "Where in India…" names the same 16 cities. Labels 20px above 480px.
2. **Reviews:** course line removed from the 3 cards (logo, quote, name: `content-rules.md` → Testimonial card format); cards share 2 rows.
Saves: a005aab89394b8ba after 22d804802c32032b and 19cfba9ad57c98ff (list layout and label size tried in the page first). `kti.report`
at 320 / 375 / 768 / 1440 / 1920 clean; 375 map and 1440 sections looked at. Builder output now goes to the bridge folder (no `page-copy.html`).

## Tweaks 4 (2026-11-26; live sha a005aab89394b8ba → 7b6269bcdd874102)
User list: **What does your team need to strengthen?:** "Redo the course cards. They look too bland and makes the section look soulless." ·
**General:** "Incorporate more background/backdrop images (subtle) to some of the sections … spaced out between sections so it does not look odd."
1. **Topic cards:** colour band (light → deep in the topic's colour) with a big serif number, the icon on a white badge over the band's edge,
   the name in Newsreader, one line on what the area covers (new copy, plain description, no claims), "Explore courses →". Sales blue instead
   of navy (it sat above the navy See all). See all: a navy card with a gold badge, "See all courses". The mock-up's photo tiles stay out
   (checklist 8: icons, not photos). Section about 100px taller at 1440 (cards 286 / 262px).
2. **Backdrops:** two more, both line art already in the Media Library (no new images to make): **BG-08** the course page's floral corner
   (82444) at the top right of topics · **BG-09** the hero mandala (82418) right of the reviews heading. Placed where no neighbour's backdrop
   is near: fit and the top of reviews sit right under a foot skyline (approach, locations), so fit got none and BG-09 sits 14px down on the
   right. Rhythm now: why R-top · enquiry panel · approach foot · journey R-top · topics R-top · locations foot · reviews R · FAQ foot.
   Tried and dropped: fit top left (behind the photo, touched approach's skyline), reviews bottom right (behind the cards).
Builder updated first; the old → new builder diff became 20 exact `kti.edit` pairs (each found once), and the saved sha matched the expected
page. The builder's full output differs from the page only in the shared starter CSS changed since (not pasted, on purpose).

## Tweaks 5 (2026-11-27; live sha 7b6269bcdd874102 → 8e1a356942192f56)
User list: **Backdrops:** "reduce the white gradient overlay … so more of the illustration shows through clearly, especially along the bottom" ·
**Start with what you see at work:** shorten "Ask before you commit" to two lines · **What does your team need to strengthen:** redesign the
cards, an arrow or other cue instead of "Explore courses", obvious and accessible · **Testimonials:** "not happy with the current look" → more
polished and cohesive, same text, logos, attributions.
1. **Backdrops:** every one stronger with shorter fades: skylines 28% → 46%, full for the bottom 120px (was 40px), gone by 250px (was 118px);
   India Gate / Charminar 36 → 52%; Taj 22 → 32%; hero mandala 12 → 18%; topics floral 55 → 72% (fade 50 → 92%); reviews mandala 30 → 42%
   (round fade from 84%); the ≤960px values up in step.
2. **Ask before you commit:** "Talk it through with our team first. No obligation." (2 lines at 1440 and 1920). Note: "No training brief
   needed" still takes 3 lines at 1440 (2 at 1920); not on the list, left as is.
3. **Topic cards:** white card, top rule + soft circle in the topic's colour, icon on a colour tile, name, line, then number · hairline · round
   arrow button (fills on hover and on keyboard focus; focus ring on the card). Each link has `aria-label` "Explore <topic> courses (opens in a
   new tab)". Phones: icon, text and arrow in one row. Cards 297 / 275px at 1440 (were 286 / 262).
4. **Reviews:** logo with a round quote mark on top, the quote, then the company under a hairline with a colour dash; top rule m · t · g;
   rows shared (subgrid). Text, logos and names unchanged.
Tried first in the page tab (DOM only). Builder updated; old → new builder output gave 33 exact pairs, all found once on the live page; one
`kti.edit`. `kti.report` at 320 / 375 / 768 / 1440 / 1920 clean; 375 topics and reviews, 1440 topics / reviews / backdrops looked at.
**Follow-up (same day; 8e1a356942192f56 → 0c4ed5ec686a9714):** user: "restore the gradient overlay on the backdrop, but keep it subtle so the
image remains clearly visible." Fades back, about halfway between before and Tweaks 5: skylines 40%, full for 70px, gone by 190px (was 28% /
40 / 118, then 46% / 120 / 250); India Gate / Charminar 46%; Taj 28%; hero 16%; floral 64% (fade 42 → 86%); reviews mandala 36% (from 76%);
≤960px 30 / 48 / 28%. 1 `kti.edit` (5 pairs), report clean at 5 widths.
