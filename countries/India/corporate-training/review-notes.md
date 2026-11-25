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
1. **Review logos:** the Global PSA and Mitsubishi files named in the section map are 404 on this site (and on knowlesti.sg). The two cards show a
   neutral icon for now (`data-placeholder`, so the final check fails until it is solved). Copies exist on southafrica.knowlesti.com, but that
   "Mitsubishi" file is the *Mitsubishi Electric* logo. Options: upload logos to the India Media Library, or swap the two reviews for ones whose logo works.
2. Map border against the Survey of India: still open.
3. Photos are stand-ins (most are 300×200 px, so blurry).

**Not set yet, on purpose:** template 100% Width, title bar Hide, footer widgets/copyright No, Show First Featured Image No, Yoast. A preview
save writes page options to the live page (`wordpress-rules.md`), so they are set at Stage 6 in the tab the user clicks Update in. The page CSS gives
the same look in the preview. The corrected title is in the preview only.
