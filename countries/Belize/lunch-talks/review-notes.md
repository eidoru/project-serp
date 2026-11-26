# Review notes: Belize · Lunch Talks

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
