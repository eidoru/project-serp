# Review notes: Belize · Lunch Talks

Signed off: 2026-11-27 (user: "I signed off the layout. Please proceed with stage 3.")

## Stage 2 · 2026-11-26 (page 82619, sha b49cf1a006d94b51, live)
Built from `build-page.py` (starter + India techniques), saved with `kti.put` (first paste over `live-page.html`,
9b82536bd8cf9bb0), then once more before any tweak (Onsite photo moved to the top of its card). Template 100% Width;
editor: title bar, footer widgets, copyright and first featured image all `no` (footer fields set by hand:
`_fusion[footer_widgets]`, `_fusion[footer_copyright]`); Yoast title, meta (131), keyphrase and breadcrumb from the section map.
`kti.report`: clean at 320 / 375 / 768 / 1440 / 1920 (no sideways scroll, nothing too wide, even rows, padding 48 / 36,
one H1, 10 FAQs closed, form 84934 + reCAPTCHA, photos hidden on phones). Only small text: the shared footer's logo
subtitle (11px, `kti_starter.footer_css`). Page column: 1095px at a 1440px window (left side header).

| § | Mock-up slice | Verdict |
|---|---|---|
| 1 Hero | template-1-s01 | **matches**: deep-teal band, H1 with "Networking" in amber, 3 benefit items in solid circles, coral + outlined buttons, photo right with a curved top-left edge and the teal line with ringed dots, mint 5-fact strip 24px under the buttons. **Differs on purpose:** label "Lunch Talk" added (U23); the handwritten tagline sits above the photo, not over it (U21); facts and buttons per the checklist; palm backdrop dropped |
| 2 About | template-1-s02 | **matches**: two-tone heading, "Commonly known as" row of 5 tinted pills, tinted-header cards with icon lists. **Differs on purpose:** 3 cards (checklist), new workplace definition (question 2), pier photo and its tagline dropped (U21: the tagline moved, see §7) |
| 3 Framework | template-1-s03 | **matches**: pale-mint section, 10 white cards 5×2 with solid number circles, coloured icons, ringed-dot connectors, the connector line beside the heading. **Differs on purpose:** the staging page's 10 objectives (question 4) |
| 4 Formats | template-2-s01 | **matches**: 5 tinted flow cards with round chevrons, ringed-dot timeline over 5 duration tiles, deep-teal "Choose the Right Duration" tab, tagline. **Differs on purpose:** checklist flow (Open … Commit) and duration names, "Most popular" badge on 60 |
| 5 Audience | template-2-s02 | **matches**: 5 tinted cards, centred coloured icons, coloured bottom bars, the mock-up's five groups |
| 6 Workplace | template-2-s03 | **matches**: 2×3 → **3×2** tinted cards left (3 columns as the mock-up), wave-cut photo right as tall as the cards (U13), card band → §8. **Differs on purpose:** the tagline moved to §7 (U21: §4 and §6 have only one section between them) |
| 7 Delivery | template-3-s01 | **matches**: large Onsite card with photo and ticks, Virtual and Hybrid stacked with icon circles, teal sub-lines and short coloured bars. **Differs on purpose:** the Onsite photo sits on top of its card (side by side it was 245×656 at 1440); Virtual/Hybrid photos → icons; ticks added; handwritten line "Practical Confidence. Real Conversations." (from §6) |
| 8 Customise | template-3-s02 | **matches**: white panel, 5 tinted cards on a connector line, slider bars at the foot, mint band with a chat icon. **Differs on purpose:** button → the form until the Customized page is published (question 5) |
| 9 Locations | template-3-s03 | **matches**: map left on a pale-sea card, white "Our Delivery Locations" list right. **Differs on purpose:** the country's one map with its 9 places (question 6, U6); pins coral as the shared map; no compass, sea label or palms |
| 10 Related | template-4-s01 | **matches**: 3×2 white cards with icon disc, title, line, round arrow; card band with the coral button. **Differs on purpose:** photos → icons; real talks' pages (AI Productivity → Personal Productivity); handwritten line dropped (U21) |
| 11 CTA | template-4-s03 | **matches**: deep-teal band, photo right with the wave cut and teal line, coral button + text link, tagline right, 4-item benefit row. **Differs on purpose:** "Browse Lunch Talk Topics" (U11; mock-up "Browes All Lunch Talks"); the tagline hides ≤1200px column |
| 12 FAQ | template-4-s02 | **matches**: 2 columns of white rows, solid teal number circles, chevrons. **Differs on purpose:** 10 checklist questions (D7) |
| 13 Get in touch | template-5-s01 | **matches**: white form card with the coral mail icon and a mint header, "Why Enquire With Us?" with 3 promises in solid circles, mint "Prefer to reach out directly?" panel. **Differs on purpose:** our Forminator form 84934 (rule 8), "within 1 working day", "We're here to help with" list (forms.md); pier art dropped |
| Footer | template-5-s01 | **differs on purpose:** the global KTI footer (D12), © 2026–2027 |

**Needs fix:** none found. Open for the user's review: the look at their own screen sizes; stand-in photos until Stage 4.

## Tweaks 1 · 2026-11-26 (page 82619, sha a71a9a803dc95990 → 423250f600c4fda7, live)
The list (user): redo the look and feel closer to the templates; a better font; better photo placement, e.g. the hero
photo does not span the section's height.

| # | Change |
|---|---|
| 1 | **Fonts:** Plus Jakarta Sans 800 headings (bigger H1/H2, tighter tracking) + Figtree body; Caveat 700 |
| 2 | **Photos fill their section or card top to bottom:** hero and CTA full-bleed right, faded into the band with the arcing teal line; §6 right column, full section height to the right edge; §7 Onsite, Virtual and Hybrid each with a wave-cut photo on the card's right side (Virtual/Hybrid photos new, as template-3: slots IMG-04, IMG-05; CTA is now IMG-06) |
| 3 | **Closer to the mock-ups:** fact strip straddles the hero's foot (teal line icons); CTA benefits in a strip across its foot; two-tone icons; softer gradient tints and shadows; FAQ numbers pale mint; Virtual/Hybrid ticks dropped; taglines now §4, §7, §10 (§10 the mock-up's own) |

Saved by re-pasting the builder (no tweaks were on the page yet) with `kti.put` (sha b49cf1a006d94b51 → a71a9a803dc95990), then one
`kti.edit` (phones: hero and CTA bottom padding 0, so the strip straddles there too) → 423250f600c4fda7. `kti.report`: clean at
320 / 375 / 768 / 1440 / 1920 (no sideways scroll, nothing too wide, even rows, no heading over a photo, 10 FAQs closed,
form + reCAPTCHA). Section padding 48/48 except hero and CTA (48/0: the photo and strip run to the band's foot, on purpose).
Only small text: the shared footer's logo subtitle (known). Stage 4 now has **6 photo slots** (was 4).

## Tweaks 1, follow-up · 2026-11-26 (sha 423250f600c4fda7 → 447010f7908b0aba, live)
| # | The user's item | Change |
|---|---|---|
| 1 | Hero: no curvy lines; the fade shows a hard line | lines and dots removed (CTA too, same treatment); the fade is now a mask on the photo itself, so the band shows through with no seam; the photo starts 36px into the column gap for a longer fade |
| 2 | Hero: the tags above the buttons are unnecessary, find them a better home | the 3 benefits are white chips on the photo's lower right (hidden on phones with the photo) |
| 3 | Framework: remove the dotted circles between cards and the curvy decoration top right | both removed |
| 4 | Agenda: tagline further up | taglines in a heading block now sit at its top right (§4 and §10) |
| 5 | Workplace: cards forced to fit the image; image holder design | a wide rounded photo under the heading; the 6 cards (natural size) overlap its lower part; no wave cut |
| 6 | Delivery: no image on each card | heading, tagline and one rounded photo in the left column; the 3 cards stacked right, no photos; 2–3 ticks back on Virtual and Hybrid (checklist §7) |
| 7 | Related: tagline further up | as 4 |
| 8 | Get in touch: side card cramped | 1.3fr / 1fr columns, more padding and spacing, help list in a white panel |

Photo slots back to **4** (IMG-03 = the §7 photo, IMG-04 = CTA). Builder output was checked equal to the live page (423250f600c4fda7)
before the re-paste. `kti.report`: clean at 320 / 375 / 768 / 1440 / 1920.

## Tweaks 1, follow-up 2 · 2026-11-26 (sha 447010f7908b0aba → d29db49749757443, live)
| # | The user's item | Change |
|---|---|---|
| 1 | Hero: remove the benefit tags after all | removed (the checklist's "3 benefit phrases" in the hero: **differs on purpose**, user) |
| 2 | Delivery: redo it | heading and tagline left, one wide rounded photo right; the 3 modes as equal cards in a row below, 3 ticks each |
| 3 | Customise: remove the curvy line at the heading's top right | removed (no heading lines left on the page) |

The India course-page item in the same message went to its own session ("India course page: cards span the backdrop bands").

## Tweaks 2 · 2026-11-27 (sha d29db49749757443 → f370e8c90286294e → 8f2bf949b7bc8008, live)
| # | The user's item | Change |
|---|---|---|
| 1 | Workplace: card grid as wide as the card band, below the image, or drop the image | photo (IMG-02) dropped; the 3×2 cards span the band's width (no side padding), standard card shadow |
| 2 | Delivery: handwritten tagline out; redo the 3 cards and the photo, fix alignment | tagline out; standard heading; photo left (≈40%, full height of the stack), Onsite / Virtual / Hybrid stacked right as equal-height horizontal cards (icon, title, teal sub-line, text, 3 tick chips in a 2-column grid); the coloured bar dropped |
| 3 | Top 6 talks: cards too short, read like an info strip; taller, some design | cards 292–316px (were 185): tinted top with a corner circle, ring and dot patch, "Lunch Talk" tag, the icon disc on its edge; title + line; dashed footer "View this talk" + arrow |
| 4 | Get in touch: side cards as tall as the form, drop info if needed | the "We're here to help" list dropped; side stretched to the form (784 = 784 at 1440, 741 = 741 at 1920); the promises spread in the first card. ≤1060px column: stacked under the form as before |

- Photo slots now 3: IMG-02 = Delivery (was IMG-03), IMG-03 = CTA (was IMG-04); `section-map.md` updated.
- U21 now flags §4 → §10 (5 sections without a tagline): **differs on purpose** (user removed the §7 tagline).
- My mistake, fixed in the same round: the first save (f370e8…) had one extra `</div>` in §7, which closed the page
  wrapper, so §8–§13 lost their styles for a few minutes. The DOM trial swapped parsed sections in and hid it;
  `kti.report` passed. Fixed with one edit (8f2bf949…); 13/13 sections inside `.lt-page`; report clean at 5 widths.
  Tool idea 36.
- `build-page.py` not updated (the saved page is the only copy; the builder is first-paste only).

## Stage 4 · Photos · 2026-11-27 (sha 8f2bf949b7bc8008 → be8a5e07b58d5f34 → 2966beb169e705c8, live)
- Slots measured with `kti.slotsAt` (IMG-01 hero 0.85–2.17, IMG-02 delivery 0.45–2.29, IMG-03 CTA 0.79–2.25);
  `image-prompts.md` written; ChatGPT made 3 `.webp` (2400×1350, 1200×1600, 2400×1350; 126–168 KB); `check-photos.py` OK.
- The final save refused on U21 (§4 and §10 taglines, gaps 6: the user removed §7's in Tweaks 2). The page wrapper now
  carries `data-lint-allow="U21"` (one edit, be8a5e…), helpers 2026-11-27a read it; rule in `design-rules.md` U21.
- `kti.finalPhotos`: 3 swapped (media 84967 hero · 84968 delivery · 84969 CTA), Media Library alt text set, featured
  image = 84967, 0 stand-ins left (2966beb1…).
- `kti.report`: clean at 320 / 375 / 768 / 1440 / 1920; 10 FAQs closed, form 84934 with reCAPTCHA, og image = hero, no
  slideshow, title bar hidden, title = H1, meta 131, only contact@knowlesti.sg. Photos looked at 1440: fades clean.

## After Stage 4 · hero photo · 2026-11-27 (no website change)
| # | The user's item | Change |
|---|---|---|
| 1 | Hero image doesn't look like the template's; follow it | IMG-01 prompt rewritten from a 2× crop of the mock-up's photo: waist-up, 4 people filling the height, faces placed as in the mock-up inside the 18–82% band a 1440 px screen shows; new file name `…-hero-v2.webp` (no deletion needed); the old local file removed (git keeps it); Media 84967 stays in the library |
- My mistake: the first prompt named the people but not the shot size, and "keep the left 40% calm" pushed them small.
  Rule: `image-prompt-rules.md` → *Copy the mock-up photo's framing in numbers*.

## Tweaks 2, follow-up · 2026-11-27 (sha 2966beb169e705c8 → a48b11f4156025a9, live)
Saved on top of the Stage 4 photos (`Lunch Talk · 3 Photos`, rows 10–11), which had changed the page since 8f2bf949.
| # | The user's item | Change |
|---|---|---|
| 1 | Framework: less space between the cards | gap 30px → 16px (all widths; the room had been kept for the connectors removed in Tweaks 1) |
| 2 | Delivery: no gradient on the cards | flat tint of each card's colour |
| 3 | Top 6: remove the "LUNCH TALK" pill | removed from the 6 cards (and its CSS) |

## Tweaks 2, follow-up 2 · 2026-11-27 (sha a48b11f4156025a9 → 585b063462de7dba, live)
| # | The user's item | Change |
|---|---|---|
| 1 | Footer: include the Customized Training link | Quick Links: Home · Corporate Training Courses · Lunch Talks · **Customized Training** (`/customized-corporate-training-in-belize/`, new tab) · About Us · Contact Us, as on the course page. The Customized page (84936) is still a **draft**, so the link is a 404 until it is published |

## Tweaks 3 · 2026-11-30 (sha 585b063462de7dba, no website change)
| # | The user's item | Change |
|---|---|---|
| 1 | Regenerate the lt-hero image | IMG-01 **v3** prompt (`…-hero-v3.webp`). Measured with `kti.slotsAt`: the hero slot is 0.85–1.12:1 at 1024–1440 px, so a 1280 px laptop shows only 26–74% across of the 16:9 photo (left half fading). v2 (made 2026-11-27, never uploaded; on disk as `…-hero.webp`) put its left man at 11–43% and right woman at 62–90%: both cut in half. v3 keeps all four people inside 28–72% across, faces 28–56% down, and gives the hero its own people (the CTA's woman in the beige blazer is out: rule *Each photo has its own people*). Media 84967 (v1) is still in the slot |
- Nothing new to learn: the 2026-11-30 rule *Fit the whole group inside the window…* already covers it (this page had
  been prompted before it was written).

## Photos from scratch · 2026-11-30 (sha 585b063462de7dba, no website change)
User: image-prompts.md and every image deleted; "treat this as if we never had those images… generate the needed
images". A new `image-prompts.md` written without the old prompts, from the mock-ups and slots measured today
(`kti.slotsAt`, 8 widths). The agent cannot generate images: ChatGPT does (rule 11).
| Slot | File | Size | Window it must fit |
|---|---|---|---|
| IMG-01 hero | `…-belize-hero.webp` | 2400×1350 | slot 0.85–2.17:1, object-position 50% 30% → 1280 px shows 26–74% across; people in 29–71%, 3 people (the mock-up's 4 don't fit the window whole) |
| IMG-02 delivery | `…-belize-delivery.webp` | 1500×2000 | slot 0.45–2.29:1, 42% 40% → 1280 px 17–77% across, 768–920 px 27–60% down; people in 19–75%, faces 32–56% down |
| IMG-03 CTA | `…-belize-cta.webp` | 2400×1350 | slot 0.79–2.25:1, 60% 30% → 1280 px 33–78% across; people in 36–76%, nothing below 72% (benefit strip) |
- Each photo has its own people (the mock-ups' beige-blazer woman only in the hero); `DOMAIN.md` → Photo style updated.
- Same file names as the deleted uploads: if they land in `uploads/2026/11/` again, add `?v=2` (`PIPELINE.md`).
- Next: preview each generated photo cropped and faded as its slot does at 1280 and 1440 px (rule *Fit the whole group
  inside the window*) **before** the upload; then upload, then the photos swap (`kti.finalPhotos`, featured = IMG-01).

## Round · All pages · Tweaks 1 · 2026-11-30 · saved live (sha a0be05a2b2a244b3 → 5d8214a2406cbb4a → 0c8c0e5ccead75e5 after the map follow-up → 5d71cf356f8e2c9f after the CTA follow-up → f28cad79fd7cb688 after the strips follow-up)
**The list (user, `/all-pages Belize tweaks`):** change the map, a floating / transparent map, on all pages · the CTA must not be a copy of the hero with a facts strip at its foot; follow the course page CTA (a strip, but not facts) · no arrows in the hero and CTA buttons.
| # | Item | What changed |
|---|---|---|
| 1 | Map | the floating map; `.lt-mapcard` lost its pale-sea gradient (no card behind the map) |
| 2 | CTA | the foot strip now holds 4 points, not one-line benefits with solid colour circles: amber line icon, bold title, one short line (Conversation skills · Connected teams · More confidence · Inclusive culture); titles shortened after the first save so each sits on one line in the 1095 px column |
| 3 | Buttons | arrows removed from both hero buttons and both CTA buttons |
| 4 | Map, follow-up ("make the map look better") | three styles shown side by side in the page tab (A reef glow + lit green · B district colours · C teal relief); user picked **B**: each district its own pastel (Orange Walk sand · Corozal peach · Belize sea · Cayo sage · Stann Creek lilac · Toledo mint), white district lines 1.8, a faint turquoise reef glow round the coast and cayes, plus the shadow and raised edge. `map-config.json` → `reef`, `districts`, `style.dists`; new `kti_build` / `map_css` options. Map SVG sha 4bf35ba65715c863 |
| 5 | CTA trust points, follow-up ("find a different way… it looks similar to the facts strip in the Hero section") | three treatments shown side by side on the Customized CTA (A chips under the buttons · B white card over the photo · C one quiet line); user picked **C**: the bottom strip removed, the titles in one line under the buttons with a hairline above and amber dots between (no icons; the short lines dropped); a wrapped row never starts with a dot. U33 rewritten |
| 6 | CTA strips, follow-up ("vary the styles for each web page … not too radically different … keep the same structure as before but the strips at the bottom edge should be a different design") | a centred-layout / inset-card draft was shown and turned down; final: each CTA back to its band + photo + buttons + strip at the bottom edge, the trust line under the buttons removed, and each page its own strip: Lunch Talk ticked chips on the translucent strip · Customized a light band with one spaced-capitals line · course page outlined numbers 01–03 with title and line. U33 rewritten |

Map (all three pages): `map-config.json` → `page.float` (new in `kti_build`): a blurred shadow under the land (6, 18 px, 26% `#0A3442`) and a 5 px raised edge in `#7FA98A`; viewBox 440×496; the SVG on each page = the module output (sha c9f58df45e5e8b25). Learned → `shared/rules/design-rules.md` U32 (no arrows in hero / CTA buttons) and U33 (the CTA is not a copy of the hero; the course CTA is the model); the floating map is a Belize decision (`layout-rules.md` → maps; say "rule" to make every country's map float). Report: clean at 5 widths (known: footer logo tinyText 1, ogIsHero false from `?v=`).
