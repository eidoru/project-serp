# Review notes: Belize · Corporate Training Course page (84390)

## Round 1 · 2026-11-26 · first build, saved live (sha 5a565c4a9c991f17)

**Saved:** `kti.put` over the old Avada content (backup `live-page.html`, sha `bad9fc237c0890e7`), one encoded Code Block,
template 100% Width; editor: title bar, footer widgets, copyright, first featured image off; Yoast title, meta (133),
keyphrase and breadcrumb title set. Two fixes after the first check (`kti.edit`): CTA copy narrower than the photo, and
the challenges columns renamed `ctc-ccol` (they shared `ctc-fcol` with the global footer, so each picked up the other's CSS).

**Check** (`kti.report`, logged out, 320 / 375 / 768 / 1440 / 1920; page column 1009px at a 1024px window): no sideways
scroll, nothing too wide, even card rows, section padding 56px (36px on phones), one H1, 10 FAQs closed, no heading over a
photo, no broken images, no slideshow or title bar, photos not shown on phones. 28 sections + footer, 10 modules all in the
agenda, 14 sessions, 6 breaks, 4 SGD prices, 3 reviews, 9 map pins, form 84935 with reCAPTCHA, no WPForms, only
contact@knowlesti.sg. `tinyText 1` = the global footer's "Training Institute Belize" logo line (11px, shared module,
the same on every page).

| # | Section | Mock-up (slice) vs page | Verdict |
|---|---|---|---|
| 1 | Hero | T1: white panel, photo fading in from the right, coral + outlined buttons, deep-teal facts strip; 5 facts → 4 fixed; hand line | matches |
| 2 | Glance | T1 §02: one white card with icon facts and dividers; 8 facts → 3; sea photo band → pale-sea band | matches |
| 3 | Why | added (T1 §03 tiles → 4 tinted cards, Horizon 2030) | differs on purpose |
| 4 | Challenges | T2 §05: white table, coloured column heads, arrows; 6 rows → 5 / 6 / 5 lists (not row-aligned) | matches |
| 5 | Outcomes | T2 §06: solid and pale tiles 3×2, checkered; 8 → 6; hand line | matches |
| 6 | Apply | T4 §10: 8 short labels beside the photo | matches |
| 7 | Framework | T3 §07: 5 icon circles on an amber line | matches |
| 8 | Curriculum | T3 §08: numbered white cards, 8 → 10, agenda band; hand line | matches |
| 9 | Scenarios | added: photo + 2×2 city cards (illustrations, Q8) | differs on purpose |
| 10 | Choose | T6 §18: 6 white icon cards (the fixed reasons) beside IMG-04 | matches |
| 11 | Audience | T4 §11 + T2 §04: two tinted panels + photo, card band; "Consider another programme" dropped; hand line | differs on purpose (checklist) |
| 12 | Prerequisites | T4 §12: 3 cards + strip | matches |
| 13, 14, 21 | Assess, Local, Evidence | added, the page's card styles; §14 hand line | differs on purpose |
| 15 | Customisation | T5 §14 lower row: white panel, 6 items with dividers; banner → the form (Q3) | matches |
| 16 | Formats | T5 §14 upper row: 4 white cards beside IMG-08 | matches |
| 17 | Learn | T3 §09 tiles: 5 fixed steps, solid / pale; band → the form | matches |
| 18 | Agenda | T5 §13: deep-teal and green day chips, sky heads, tinted break rows; fixed break times; hand line | matches |
| 19 | Resources | T5 §15: 5 solid tiles (9 → 5) beside IMG-09 | matches |
| 20 | Pricing | T6 §16: 4 white cards with coloured foot bands, SGD prices from DOMAIN.md, sky discount band | matches |
| 22 | Reviews | T6 §17: white quote cards, coloured marks, real logos, no stars; hand line | matches |
| 23 | FAQ | T7 §19: two columns of 5 white rows, number chips; 20 → 10 | matches |
| 24 | Top 6 | T7 §20: icon cards instead of course photos + band | differs on purpose (simplified) |
| 25 | Locations | T7 §21: the country's one map (9 cities, its fixed palette) + district list | matches |
| 26 | CTA | T8 §23: deep-teal panel, photo fading in, coral button + "View all courses", 3 points strip; hand line | matches |
| 27 | Process | T8 §22: 5 numbered white cards with arrows | matches |
| 28 | Enquire | T8 §24: Forminator 84935 in a white card; pale-sea panel with 3 promises + email and website (Q4) | matches |
| — | Footer | global KTI footer, teal accent, © 2026–2027 | matches |

**For the user's review (not fixed, defaults kept):**
- §8's hand line "From learning to action" repeats §7's heading (both are the mock-ups' words; the section map kept them).
- Stand-ins: 84401 (2000px) and the 300×200 images 83583 / 82458 look soft in the large slots until the Stage 4 photos.
- The WordPress post title still reads *21'st Century Skills In The Workplace…* (the H1, SEO title and breadcrumb are
  corrected). Say "rename the page title" to change it; the slug never changes.
- Form layout: Name | Email, Phone | Participants, Company full width, then Training needs (the reference course form's order).
