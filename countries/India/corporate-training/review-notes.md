Signed off: 2026-11-25 (user, "Layout signed off.", after round 4 / Tweaks 2; preview `55fd26643c9cfecb`). Layout only.

# Review notes — India · Corporate Training Course page (81923)

## Round 1 · 2026-11-25 · first build (sha 1188625f64f58929), preview only, waiting for the user's review

Preview saved with Preview Changes. The live page is unchanged: modified 2024-06-07, content sha 8b8b3a3cb0a82522, old title.

**Layout check on the preview** (kti.layout, 320 / 375 / 768 / 1440 / 1920; page column 1095 px at 1440, 1575 px at 1920): no sideways
scroll, nothing too wide, card rows even, no text under 12 px, section padding the same everywhere (48 px, 36 px on phones), no broken
images, FAQs closed, form 82396 with its CAPTCHA, photos not shown or downloaded at 375. kti.check: 28 sections, 10 modules all in the agenda,
14 sessions, 6 breaks, 4 prices, 3 reviews, 22 pins, 10 FAQs, no dead links (the one 404 is Forminator's admin-only edit link).
"2 H1" = ours + the theme's title bar, hidden by the page CSS; it goes when *title bar = Hide* is set (below).

| # | Section | Mock-up vs page | Verdict |
|---|---|---|---|
| 1 | Hero | pale panel left, photo right, raspberry + teal blocks at the foot; 5 skills → 4 fixed facts | matches |
| 2 | Glance | tinted cards with icon circles, faint skyline, handwritten line | matches |
| 3 | Why | added section, 2×2 tinted cards | differs on purpose (not in the mock-ups) |
| 4 | Challenges | 6 cards → three tinted columns with arrows (checklist flow) | differs on purpose |
| 5 | Outcomes | teal band, 6 near-white cards; landmark strip dropped | matches |
| 6 | Apply | 8 short labels beside the photo | differs on purpose (section map) |
| 7 | Framework | 5 linked cards | matches |
| 8 | Curriculum | numbered tinted cards, 10 instead of 8, card band | matches |
| 9 | Scenarios | added; the mock-up's photo with teal block | differs on purpose |
| 10 | Choose | tinted cards 3×2, landmark faint behind the heading | matches |
| 11 | Audience | mint + pink panels, photo right | matches |
| 12 | Prerequisites | 3 tinted cards + indigo strip | matches |
| 13, 14, 21 | Assess, Local, Evidence | added, same cards | differs on purpose |
| 15, 16 | Customisation, Formats | tinted cards; the banner goes to the form (Q3) | matches |
| 17, 27 | Learn, Process | step cards with arrow circles; 5 steps | matches |
| 18 | Agenda | teal and pink timetables; no third column | matches, simplified |
| 19 | Resources | 5 cards + photo | matches, simplified |
| 20 | Pricing | tinted head, white body, pink discount band; no button per card | matches |
| 22 | Reviews | white cards, coloured quote marks, no stars | matches |
| 23 | FAQ | two columns, coloured numbers, plus signs | matches |
| 24 | Top 6 | icon cards, no photos | differs on purpose (section map) |
| 25 | Locations | real borders, 22 true pins, five region cards; on phones only the 8 biggest cities are labelled on the map, the cards list all 22 | matches |
| 26 | CTA | raspberry panel + photo, geometric rosette instead of the floral pattern | matches |
| 28 | Enquire | white form card + solid teal panel (Pakistan styling rule) instead of the pale pink one | differs on purpose |

**Decided in the build (say if you want any of these changed)**
- §28 intro: the fixed sentence "It's quick, and there's no obligation." is left out (section map §28: not a published promise here).
- Section padding 48 px / 36 px on phones, as the other two India pages.
- Footer *Course Categories* = the six categories in DOMAIN.md + View All (the other two India pages list 8, using more hub tabs).
- Handwritten lines in 7 sections; generic skyline in 2; no lotus, no tricolour stroke, no monument art.
- §17 has a second band to the form (section map Q3).

**Needs the user**
1. **Review logos:** solved in round 2.
2. Map border against the Survey of India: still open.
3. Photos are stand-ins (most are 300×200 px, so blurry).

**Not set yet, on purpose:** template 100% Width, title bar Hide, footer widgets/copyright No, Show First Featured Image No, Yoast. A preview
save writes page options to the live page (`wordpress-rules.md`), so they are set at Stage 6 in the tab the user clicks Update in. The page CSS gives
the same look in the preview. The corrected title is in the preview only.

## Round 2 · 2026-11-25 · "Swap the two reviews" (user; sha a02c28b30db29600), preview only
- Global PSA and Mitsubishi (logos 404) → **Nanyang Polytechnic** (Strategic Thinking, July 08, 2021) and **FrieslandCampina** (Critical Thinking,
  January 05, 2021), word for word from the India reviews page; School of the Arts stays. One-off. Logo box 66 px high (was 50).
- The Nanyang quote is published cut off ("…courses which h…"); ours ends "courses…". FrieslandCampina is on the Customized page too (another sentence of
  the same review). Only six logos work on the site: the other choices were the Customized page's three and Singapore Police Force ("helpful to an extent").
- Checked on the preview: 3 logos load, cites on one line at 768 and 1440, nothing too wide at 375 / 768 / 1440. `check-page.py`: 0 placeholders.

## Round 3 · 2026-11-25 · Tweaks 1 (user, 2 items; sha f6a391df8ea75159), preview only
| # | Item | Done | Kind |
|---|---|---|---|
| 1 | §2 glance: third card's text on two lines like the others | "Clearer decisions, stronger teamwork, confident use of digital tools" → "Clearer decisions, stronger teamwork and digital confidence" (Course facts) | this site's look (`DESIGN.md`) |
| 2 | §22 reviews: remove the course title and date on all cards | logo + company name only; both stay in the Course facts | every course page (checklist §22, `deviations.md`): New Zealand asked the same on 2026-11-24 |

- Checked on the preview at 375 / 768 / 1024 / 1440 / 1920: glance text 2·2·2 lines at 1920 (was 2·2·3), 3·3·3 at 1440 (was 3·3·4); cards in a row
  always the same height; the third is never taller than its neighbours. Review cards even, 3 logos load, no sideways scroll.
- FrieslandCampina's full name still takes two lines (as before); the other two take one.
- **The user clicked Update at 14:59** (before this round): live = round 2 (a02c28b30db29600). `kti.check` signed out: 28 sections, form 82396 with
  CAPTCHA, no dead links. Live now shows **11 stand-ins**, 2 H1 (theme title bar), no Yoast description: all Stage 6.

## Round 4 · 2026-11-25 · Tweaks 2 (user, 4 items; sha 55fd26643c9cfecb), preview only
| # | Item | Done | Kind |
|---|---|---|---|
| 1 | Vector backdrops → images as per the mock-ups, with ChatGPT prompts | 3 image slots: BG-01 CTA floral (T8 §23), BG-02 get in touch heading, BG-03 its teal panel (T8 §24). Prompts in `image-prompts.md`. Until the images are uploaded the old drawings hold the slots (`data-standin="drawn"`, 14 stand-ins in all) | this site's look; "image slot from the first build" → `layout-rules.md` |
| 2 | 2–3 sections between two handwritten lines | 9 lines, §2 5 8 11 15 18 21 24 27 (gaps of 2, once 3). Taken out of §4; added to §15 "Your context. Our expertise." (T5 §14), §21 "Skilled people, stronger India" (T6 §18), §24 "More skills, stronger organisations" (T7 §20). The builder stops if the spacing breaks | **every course page** (user, 2026-11-25): checklist, `starter-build.py` |
| 3 | Hero: offshoot rectangle and "Skills for a stronger tomorrow" out | the teal block with the words and the raspberry wedge under it, both gone. §9 and §11 photos keep theirs; §5 keeps the same words as its handwritten line | this site's look |
| 4 | Glance: no vector backdrop behind "A more capable India at work" | removed; §2 has no backdrop and no image slot | this site's look |

- Checked on the preview at 375 / 768 / 1024 / 1440 / 1920: 28 sections, no sideways scroll, nothing broken, form there, FAQs closed; handwritten lines at least
  37 px from the heading text, hidden below a 900 px column; CTA and get-in-touch content not moved. CTA, §2 and panel looked at on screenshots at 1440.
- BG-02 and BG-03 only show beside the form layout (column ≥900 px); BG-01 from 768 px. The final-image look (blend, opacity) is not tried yet: check it at Stage 6.
- **The user clicked Update at 15:19**: live = round 3 (f6a391df8ea75159).
- The server hung for about four minutes during the save (524 on the first preview page; the second try worked). The autosave holds the new version, live unchanged.

## Sign-off · 2026-11-25 · what carries into Stages 5 and 6
- Checked just before recording it (REST, read-only): live = f6a391df8ea75159 (Tweaks 1, modified 15:19:45), autosave 82402 = 55fd26643c9cfecb. **The signed-off
  version is the preview, not the live page.**
- `image-prompts.md` holds only BG-01…03; the prompts for **IMG-01…IMG-11 are not written yet** (Stage 5).
- U22 (no drawn landmarks or skylines, not even as stand-ins; written after Tweaks 2): the 3 drawn backdrops (`data-standin="drawn"`) are still in the page. Replace them
  with BG-01…03 at Stage 6; if those are late, make the slots `data-standin="empty"`.
- Open: the map border (Survey of India), the form test, page settings + Yoast (Stage 6), the Customized links (§15, §17, footer) once that page's link is wanted: it has been live since 2026-11-25 15:20.

## Stage 5 · 2026-11-25 · photo prompts IMG-01…11 written (`image-prompts.md`, BG blocks unchanged)
- Checked first (REST, read-only): live = f6a391df8ea75159, autosave 82402 = 55fd26643c9cfecb, as at the sign-off. No `course-india-` photo in the Media Library yet.
- Measured on the preview at 768 / 820 / 920 / 1024 / 1200 / 1280 / 1440 / 1920 / 2560 px (slots change shape with the column, not only the screen: 1200 px gives the tablet
  layout, 1280 the narrowest split). Ratios chosen so that the crop stays even across the range; safe areas count on the builder's `object-position`.

| Slot | Shape (w:h, narrowest–widest) | Prompt | Mock-up photo it follows |
|---|---|---|---|
| IMG-01 hero | 0.83–2.06 | 1800×1440 | T1 §01: facilitator in black blazer, dome in the window |
| IMG-02 apply | 0.87–1.78 | 1600×1280 | T7 §20 *Critical thinking* (man, coloured notes) + colleagues: T4 §10's own photo is Parliament, the checklist wants a team leader guiding a discussion |
| IMG-03 scenarios | 0.56–1.78, tag + wedge on it | 1600×1600 | T3 §09: woman in beige blazer, two colleagues |
| IMG-04 choose | 1.23–3.61, 30% opacity | 1600×800 | T7 §19: India Gate, trees |
| IMG-05 audience | 0.82–2.5, tag + wedge on it | 1600×1200 | T4 §11: standing team leader, four around a table |
| IMG-06 assess | 0.64–1.78 | 1600×1600 | none; T7 §20 *Communication* (woman in black blazer) as a small review meeting |
| IMG-07 local | 0.59–1.78 | 1600×1600 | T6 §16: four colleagues, India Gate |
| IMG-08 formats | 0.66–1.78 | 1600×1600 | T7 §20 *Leadership* (man in navy suit, tablet, seated group) |
| IMG-09 resources | 0.70–1.78 | 1600×1280 | T2 §04: woman thinking, pen, laptop |
| IMG-10 evidence | 0.64–1.78 | 1600×1280 | none; T5 §13 domed sandstone building as a New Delhi city view |
| IMG-11 CTA | 0.98–2.86, left 24% fades | 1800×1200 | T8 §23: four colleagues, laptop |

- Left out of the mock-up photos, as the rules say: words, boards, lanyards and badges. The amber wall panel stays, plain.

## Stage 6 · 2026-11-25 · final photos + SEO (sha 28063c31c924c098), preview only, waiting for the user's Update
- All 14 images uploaded by the user (82431–82444); served files = `images/` (sha, all 200). `check-photos.py` passes, `check-page.py --final` OK (0 stand-ins, 0 placeholders).
- Before the paste: live raw b4771debb6ee5b28 = `live-page.html`, live f6a391df8ea75159, autosave 55fd26643c9cfecb. Saved with Preview Changes: autosave 82402 = 28063c31c924c098, live unchanged.
- **Photos:** 11 photos with their alt text. `object-position` set per slot so that no head or face is cut where the slot is a low band (§1 8% · §9 12% · §11 8% · §16 14% · §19 8% · §26 18% down)
  and whole faces stay in the narrow slots (§6 20% · §13 10% · §14 75% across).
- **Backdrops:** BG-01…03 in place of the drawn ones; the drawn skyline, the rosette and their CSS are out of the builder (U22). BG-02 at 60% on its pale line art: about a third of full strength by eye;
  U24 check: with every decoration hidden, no section height changes at 320 / 375 / 768 / 1024 / 1280 / 1440 / 1920.
- **Customized links** (§15, §17, footer) → the live page (200 in a browser, H1, 12 sections; one plain curl request got a 406, the next five 200).
- Also fixed: a doubled quote in the class of the §10 and §26 photos (no visible effect).
- Preview checked at 320 / 375 / 768 / 1024 / 1280 / 1440 / 1920: no sideways scroll, nothing too wide, rows even, no broken images, text ≥12 px, 14 images shown from 1024 px, 12 at 768 px, none ≤767 px. `kti.check`: 28 sections,
  form 82396 + CAPTCHA, 10 FAQs closed, no dead links (the one 404 is Forminator's admin-only edit link). "2 H1" = ours + the theme's title bar, gone once title bar = No is live.
- **Unsaved, in the editor tab the user clicks Update in:** template 100% Width · title bar No · footer widgets/copyright No · Show First Featured Image No · `_thumbnail_id` 82441 · Yoast: SEO title and breadcrumb = H1,
  keyphrase "21st Century Skills training course in India", meta (132) "Two-day 21st Century Skills training course in India: critical thinking, communication, teamwork and AI awareness, onsite or online.", Facebook and X image = hero 82441. `check-seo.py`: OK.
- **Media Library alt text** set on the 11 photos (user: "Yes, set alt text", 2026-11-25), same text as on the page, read back; the 3 backdrops stay empty (decorative).

## Stage 7 · 2026-11-25 · live check after the Update (sha 28063c31c924c098), live
- **User, 2026-11-25: "Update for me."** One-off, for this Update only: the agent clicked Update once (17:36). Rule 3 (the user clicks Update) still stands for every other save.
- Found first: the editor tab had been **reloaded** since the settings were set (it held the live version f6a391df8ea75159, template default, no featured image, empty Yoast). Clicking Update there would have
  published the old page without its settings. Pasted the autosave (28063c31c924c098, sha checked) back into the Code Block, set the same approved SEO values and page settings again, checked every field, then clicked Update.
- REST after the Update: modified 17:36:48, content = `page-copy.html` (28063c31c924c098), raw 1d808851639600e4, template 100-width.php, featured 82441, slug and status unchanged. Editor: "Page updated", title bar No, footer No,
  Show First Featured Image No.
- Signed out (`?v=82`): 200, one H1 (the theme title bar is gone), `<title>` = H1, meta 132, Facebook/X image = hero 82441 (1800 px), breadcrumb Home › H1, canonical, index/follow, 28 sections, 10 modules all in the agenda,
  14 sessions, 6 breaks, 4 prices, 3 reviews, 22 pins, 10 FAQs closed and one open at a time, form 82396 + reCAPTCHA, no WPForms, no stand-ins, placeholders or bad words, 3 links to the Customized page, no dead page links.
- Layout live at 320 / 375 / 768 / 1440 / 1920: no sideways scroll, nothing too wide, rows even, no broken images, text ≥12 px; photos shown 14 (≥1024), 12 (768), 0 on phones and none downloaded at 375. Page column 1095 px at 1440.
- Only 404s on the page are the theme's: its mobile logo (`2016/04/agency_logo_mobile*.png`, known) and Cloudflare's email script.
- **Open with the user:** the form test (send one enquiry and check it arrives at contact@knowlesti.sg), the map border against the Survey of India.

## Tweaks 3 · 2026-11-26 · tags out of two photos, map cities = the Lunch Talk's (sha 1bda092c6adf95c7), live
User's list: "ctc-scenarios: remove ctc-tag in ctc-frame · ctc-audience: remove ctc-tag in ctc-frame · ctc-locations: redo cities and base it on lunch talk cities".
- §9 scenarios (IMG-03) and §11 audience (IMG-05): the teal `ctc-tag` block ("Real learning. / Real impact.", "Different roles. / One stronger team.") removed; the raspberry bar stays. `.ctc-tag` CSS left in (unused).
- §25 locations: 22 cities → the Lunch Talk's 16, in its regions and order: North New Delhi (Delhi NCR), Gurugram, Noida, Jaipur · West Mumbai, Pune, Ahmedabad · South Bengaluru, Hyderabad, Chennai, Kochi · East Kolkata · Central Bhopal, Indore, Raipur, Nagpur.
  Out: Chandigarh, Lucknow, Surat, Coimbatore, Bhubaneswar, Guwahati. Map pins, map aria-label, region cards and the "where and how" FAQ answer all follow (one `[Cities]` list). Labels kept as they were.
- How: builder changed (REGIONS, the two `framed()` calls); old and new builds diffed; four find/replace ops (applying them to the old build gives exactly the new build) sent over the bridge, matched once each on the live page, one `kti.edit` 28063c31c924c098 → **1bda092c6adf95c7**.
- `kti.report` live, 320 / 375 / 768 / 1440 / 1920: 16 pins, 0 tags, 28 sections, form 82396 + CAPTCHA, 10 FAQs closed, SEO and social image OK, no sideways scroll, nothing too wide, rows even, no broken images.
  "Heading over photo" at 768 / 1440 / 1920 = the §choose background photo (IMG-04) and the CTA photo (IMG-11), both designed overlays this round didn't touch. The check is stricter since helper 2026-11-26c, and both sections were like this at the Stage 7 check.

## Tweaks 4 · 2026-11-26 · reviews, course cards, prerequisites, backdrops in plain sections (sha 8da4e23c33134bb0), live
User's list: "What participants tell us: redo the testimonial cards, too much whitespace, I don't like the look · Continue building future-ready capability: redo the course cards, too short, they can be mistaken for info strips · Open to diverse learners: cards have too much whitespace, find a better way of showing them · General: some sections are just solid background and look bland; choose which should have a subtle background image".
- §22 reviews: three tall equal cards → the longest quote (FrieslandCampina) featured in a deep-teal panel spanning two rows (amber quote mark, white text, logo chip + company); Nanyang Polytechnic and School of the Arts as compact white cards with a raspberry / indigo left edge, faint quote mark, logo chip + company on one line. Quotes word for word; no course or date (as before). Stacked on phones.
- §24 top 6: icon + text strips → course tiles: coloured gradient head (white icon chip, "Training courses", a large faint icon), name, tagline, "Explore courses →" foot line; 3 / 2 / 1 per row. Same six links.
- §12 prerequisites: three roomy cards + strip → one cream spec panel: three cells with a large value (None · All levels · 1–25) and a short line (No formal prerequisites · From early career to senior leaders · Participants per session), the "How the course adapts" note as its indigo foot band. Same facts as the checklist's three points.
- Backdrops: the three line-art images reused in four plain sections, behind the free right side of the header, hidden on phones and in a column under 900 px: §4 challenges BG-02 Taj + tree (45%) · §7 framework and §20 pricing BG-01 floral, turned 180° (32%) · §17 learn BG-03 landmarks (24%). BG-01/03 inverted and sepia-toned with `multiply`, so they read as warm grey line art on cream and white. No new Media Library files.
- How: builder changed; old and new builds diffed into 18 find/replace ops (old build + ops = new build exactly); all matched once on the live page; one `kti.edit` 1bda092c6adf95c7 → **8da4e23c33134bb0**. The live page keeps its older top-of-page base CSS (the shared starter changed since; not part of this round).
- `kti.report` live, 320 / 375 / 768 / 1440 / 1920: 1 H1, 28 sections, 10 FAQs closed, form 82396 + CAPTCHA, 3 reviews, 16 pins, SEO and social image OK, no sideways scroll, nothing too wide, no broken images, no stand-ins. Flags: "uneven rows" `.ctc-revs` at 1440 / 1920 = the featured review spanning two rows (by design); "heading over photo" = the §10 choose background photo and the CTA photo, the designed overlays from earlier rounds.
- Written down: `DESIGN.md` (Reviews, Prerequisites, Top 6 courses rows; backdrop placements). Treated as this site's look, not a rule for every product: say "rule" to make any of them one.

### Tweaks 4, follow-up · 2026-11-26 · equal reviews, photo backdrops instead of line drawings, deep bands (sha 3f1f19df214974f4), live
User: "I don't want a featured review. They should be equal. I don't want line drawings. Please write ChatGPT prompts for them. I want you to do a deeper look at the sections because looking from afar it looks bland."
- Looked at the whole page zoomed out (five columns of the 1440 px page side by side): from the hero to §25 only §5 teal was a strong band; §6–§25 read as one pale run of pastel cards, and cream and mist looked the same.
- §22 reviews: three equal white cards (raspberry / teal / indigo top edge), logo chip + company on top over a rule, quote below, a large faint quote mark at the foot. Source order. No featured card.
- Deep bands, so there's a strong band about every five sections (§5 teal · §10 · §15 · §21 · §26 CTA · §28): §10 "Why choose" → navy, with the India Gate photo (IMG-04) behind the right 58% · §15 customisation → raspberry · §21 track record → indigo. White headings, amber eyebrows, near-white cards; the handwritten lines on §15 and §21 turn white. Mist deepened `#EDF1F1` → `#E6EEEE`.
- Backdrops: the four reused line drawings removed. Five new photo-backdrop slots BG-04…08 (§3 bottom left; §7, §17, §20, §23 top right), empty for now with a faint colour wash (U22); soft high-key photo prompts added to `image-prompts.md`. §15 and the other sections with a handwritten line are skipped (U21); none adjacent (U19). The line-art BG-01…03 on the CTA and §28 are kept.
- One `kti.edit` (18 ops, builder diff) 8da4e23c33134bb0 → **3f1f19df214974f4**. `kti.report` 320 / 375 / 768 / 1440 / 1920: content clean, no sideways scroll, nothing too wide, rows even, no broken images; 5 stand-ins = the empty BG-04…08 slots; "heading over photo" = §10's background photo (now behind the whole navy band, by design) and the CTA photo.
- Written down: `DESIGN.md` (Mood, Bands, Backdrop images, Reviews rows). Kept as this site's look; say "rule" to make "equal review cards" or "a deep band about every five sections" a rule for every page.

### Images uploaded · 2026-11-26 · photo backdrops BG-04…08 in (sha a60a153d5ac774d6), live
User: "images uploaded (BG-04 to BG-08)".
- `check-photos.py`: 19 prompted, 19 in `images/`, names and sizes right. Media Library: BG-04 82461 (1600×900) · BG-05 82460 · BG-06 82459 · BG-07 82458 · BG-08 82457 (1600×800), one upload each.
- The five empty slots → `<picture>` backdrops like BG-01…03 (blank GIF on phones, empty alt, `data-media`); `object-position` 0 100% for §3's bottom-left slot, 100% 0 for the four top-right ones. Builder `BACKDROPS` updated to match.
- One `kti.edit` (6 ops) 3f1f19df214974f4 → **a60a153d5ac774d6**. `kti.report` 320 / 375 / 768 / 1440 / 1920: 0 stand-ins, no broken images, 8 backdrops shown at 1440 / 1920 and none on phones, no sideways scroll, rows even; "heading over photo" = §10's background photo and the CTA photo, as before. Looked at 1440: all five soft and behind the free space, text clear.
- Follow-up (user: "I don't like that the text overlaps the backdrop image in the Skills for a stronger, more capable India at work section … Please redo."): §3's text column fills almost the whole section height (text 69–499 px of 569 at 1440), so no corner was free. BG-04 is now a full-width foot band: the section gets 210 px more bottom padding (≥900 px column only) and the image fills exactly that space (top = the content's bottom, 521 px), fading up and to the right; the plant and window sill sit at the bottom left. Tried in the page tab first. One `kti.edit` (2 ops) a60a153d5ac774d6 → **2791b63dbec2df0b**; `kti.report` 5 widths clean (same designed overlays). Written down: `DESIGN.md` (Backdrop images: never under body text; say "rule" to make it one for every product).

## Tweaks 5 · 2026-11-26 · cards span the photo-backdrop bands (sha a6aa0ee682758ef0), live
User's list: "1. In the /course-page India — images uploaded (BG-04 to BG-08), make sure the cards span the length of the band. You may add more margin between the cards or add padding, whatever."
- Measured the five BG sections (§3 why · §7 framework · §17 learn · §20 pricing · §23 FAQ). At 1440 the 1268 px wrap already fills the band (cards 374–1381 in 330–1425). On wider screens it did not: at 1920 the band is 330–1905 and the backdrop photo runs to its right edge, but the cards stopped at 528–1708 (about 200 px short on each side).
- Fix, only in those five sections and only when the page column is ≥1300 px wide (`@container ctc (min-width:1300px)`): the wrap has no max width, gutter `clamp(44px,4cqi,72px)` (63 px at 1920); wider gaps between cards (`clamp(14px,1.5cqi,24px)`, FAQ columns up to 32 px, §3 split gap up to 56 px), a little more padding inside the §3, §7 and §17 cards. At 1920 the cards now run 393–1842 in all five; §3's card grid 1033–1842. 1440 and narrower are unchanged.
- Tried in the page tab first (DOM only). Builder updated (the same block after the 1060 px block). One `kti.edit` (1 op) 2791b63dbec2df0b → **a6aa0ee682758ef0** (the page had moved on from a60a153d5ac774d6: the §3 foot-band follow-up, audit row 32).
- `kti.report` 320 / 375 / 768 / 1440 / 1920: 1 H1, 10 FAQs closed, form 82396 + CAPTCHA, 3 reviews, 16 pins, 0 stand-ins, no broken images, no sideways scroll, nothing too wide, rows even, 8 backdrops at 1440 / 1920 and none on phones; "heading over photo" = §10's background photo and the CTA photo, as before.
- Side effect at ≥1300 px: the headings of these five sections start further left (393 px at 1920) than the other sections' (528 px). Written down: `DESIGN.md` (Spacing). Kept as this site's look; say "rule" to make it one, or "all sections" to widen the rest so the left edges line up.

### Tweaks 5, follow-up · 2026-11-26 · §3 backdrop out (sha 9eb9e6731b5a4447), live
User: "In the Skills for a stronger, more capable India at work section, can you please remove the backdrop image and return the height of the section as before? I don't like the look and feel. Perhaps we could look into a different UI design for the section while maintaining the feel and vibe of the webpage's theme?"
- §3: BG-04 `<figure>` removed, the 210 px foot padding and the BG-04 CSS removed; §3 also left out of the Tweaks 5 wide-band rule (no band to span now), so it lines up with §2 and §4 again. Height at 1440 back to 569 px (as before the foot band). BG-04 (Media 82461, `images/` file) stays unused; nothing deleted.
- Builder updated the same way (`backdrop("BG-04", "why")` out). One `kti.edit` (10 ops) a6aa0ee682758ef0 → **9eb9e6731b5a4447**. `kti.report` 320 / 375 / 768 / 1440 / 1920: clean, 7 backdrops at 1440 / 1920, no sideways scroll, rows even; "heading over photo" = §10 / CTA as before.
- New look for §3: three options shown in the page tab only (nothing saved), same words: **A** road to 2047 (heading and intro side by side, the four points as nodes on a raspberry→indigo rail ending in an amber "Viksit Bharat 2047" pill) · **B** one cream panel split in four by thin rules, coloured top ticks, faint "2047" numeral · **C** numbered list 01–04 in the four colours beside the heading, gradient rule on the left, tinted icon chips. Waiting for the user's pick.
- **User picked option C** ("Option C"): saved. §3's 2×2 card grid → `<ol class="ctc-wl">`: rows 01–04 (number in the row's colour, 44 px from 900 px, 34 px below, 28 px on phones), title + line, tinted icon chip (hidden ≤459 px), thin rules between rows, gradient bar on the left; split 44 / 56 with a 56 px gap from 900 px; the old `.ctc-s-why .ctc-card` rule out. Same words and icons. Builder updated to match. One `kti.edit` (4 ops) 9eb9e6731b5a4447 → **9e0dd0f74dc2cf92**. `kti.report` 320 / 375 / 768 / 1440 / 1920: clean (1 H1, 10 FAQs, form 82396 + CAPTCHA, 0 stand-ins, no sideways scroll, nothing too wide, rows even); "heading over photo" = §10 / CTA as before. §3 height: 546 px at 1440 (was 569), 523 at 1920, 674 at 768, 997 at 375. Written down: `DESIGN.md` (new "Why it matters (§3)" row), as this site's look.

### Tweaks 5, follow-up 2 · 2026-11-26 · one content line again (sha 61df6b8f84333c5a), live
User: "Some sections have gone way beyond the supposed padding line of the rest of the sections. It does not look cohesive anymore. Please adjust."
- Measured every section at 1920: §7 framework, §17 learn, §20 pricing and §23 FAQ ran 393–1842 px (the Tweaks 5 wide-band rule); the other 24 ran 528–1708. At 1440 all were already on one line (374–1381).
- The whole Tweaks 5 wide-band block (`@container ctc (min-width:1300px)`: wrap without max width, wider gaps, roomier card padding) taken out of the page and the builder. Now all 28 sections share one content line: 528–1708 at 1920, 374–1381 at 1440. The BG-05…08 photos still run to the band's edge behind the content, as before Tweaks 5.
- One `kti.edit` (1 op) 9e0dd0f74dc2cf92 → **61df6b8f84333c5a**. `kti.report` 320 / 375 / 768 / 1440 / 1920: clean (1 H1, 10 FAQs, form 82396 + CAPTCHA, 0 stand-ins, no sideways scroll, nothing too wide, rows even, 7 backdrops); "heading over photo" = §10 / CTA as before.
- Written down: `DESIGN.md` (Spacing: every section keeps the same content line). Say "rule" to make it one for every product.

### Tweaks 5, follow-up 3 · 2026-11-26 · seamless hero fade (sha b9bf3f5cb17fd16a), live
User: "I can still discern the separation between the hero image and the solid background, make the fade seamless."
- The hero photo faded in over only its first 14% (about 72 px at 1440) in a straight ramp, and its bottom edge stopped hard above the facts strip: both read as edges.
- Now (≥900 px column): a long eased left fade (5% → 22% → 50% → 80% → full at 44% of the photo's width) intersected with a soft bottom fade (full from 22% up). Tried in the tab first; a version that also shifted the photo 120 px left under the copy put the faint start under the H1 (`kti.report` flagged it), so the photo stays inside its column (starts at 910 px at 1440; the H1 ends at 886).
- Two `kti.edit`s (1 op each): 61df6b8f84333c5a → 9428d9a28b3df06f (shifted version) → **b9bf3f5cb17fd16a** (in its column). Builder updated. `kti.report` 320 / 375 / 768 / 1440 / 1920: clean (1 H1, 10 FAQs, form 82396 + CAPTCHA, 0 stand-ins, no sideways scroll, nothing too wide, rows even, OG image = hero); "heading over photo" = §10 / CTA as before. Phones unchanged (no hero photo ≤767 px).
- Written down: `DESIGN.md` (new "Hero photo" row).
