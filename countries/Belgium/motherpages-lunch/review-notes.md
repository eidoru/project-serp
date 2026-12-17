# Belgium · Lunch mother page · review notes

## Stage 2 · 2026-12-17 · draft 14697 (sha 12b7a6fe6ec8b7f5)
Each section against its mock-up slice (`templates/sections/`) and the user's five rules (`DESIGN.md`).

| Section | Verdict | Note |
|---|---|---|
| Hero (T1 s01) | matches | pill, H1 with "in Belgium" on its own line, gold tagline, intro, two buttons, photo to the right edge with a thin gold curve on its left; the "100+" H1 and "30–120 minute" line → the product's H1 and the hub's 60 minutes (questions 2, 3) |
| Category icons (T1 s02) | differs on purpose | user rule 1: a section of its own, Qatar's 17 Style D glyphs as Columbia's polished squircles (the mock-up draws flat icons inside the hero's foot) |
| Library (T1 s03–s04) | differs on purpose | user rule 2: Columbia's library (search, area pills, fixed talk cards with icon banners, Pager B) for the mock-up's area cards and promo tile |
| Help cards (T2 s01) | matches | three white cards, large icon on top, centred title and two lines, the centred navy button under them |
| At a Glance (T2 s02) | differs on purpose | user rule 3: Columbia's At a Glance for the facts strip; only Belgium's published figures (question 3) |
| Get in Touch (T2 s03) | differs on purpose | user rule 4: Columbia's form card (form 14696, our fields) + Qatar's side card in navy and gold; no badges (question 5) |
| Footer | matches | the site's own footer (`data-site-footer`) |

Checks: `check-page.py` OK; `kti.report` (signed in): 1 H1, form 14696 with reCAPTCHA, no FAQ (data-faq 0), 2 stand-ins,
og image = the hero; layout clean at 320 / 375 / 768 / 1440 / 1920 (no spill, outOfBox, deadSpace, formSide, textStarts,
filterSizes). The bulk link check got Cloudflare 520 / 522 on 137 talk pages and curl later 406 (the site throttles
bulk requests); all 232 answered 200 one at a time at Stage 1 (2026-12-17), and the unthrottled sample answered 200.

Still open (defaults in use): none of the 9 section-map questions is open (all defaults approved 2026-12-17). Photos:
stand-ins 13742 (hero) and 13743 (At a Glance) until Stage 4.
