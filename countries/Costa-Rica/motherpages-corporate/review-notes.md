# Costa Rica · Corporate mother page · review notes

Signed off: 2026-12-16 (user: *"Skip the photo session. Do the rest and then push to live, afterwards remove the draft and
send me the link."*) · draft 11326 sha **2414ec9df82d7ba7** (Tweaks 1) · pushed the same day (Push 1, below)
Settled at sign-off: look source `reference-7330.html` → kept · stand-ins 8200 / 8201 / 8224 → kept, **Stage 4 skipped by
the user** · card bands → everywhere (Tweaks 1) · at the push: Q10 as written.

## Stage 2 build, 2026-12-16 (session *MP Corporate Training · 2 Build*), draft 11326
No mock-ups: each section is compared with the leadership page 7330 (`reference-7330.html`), whose parts it reuses.

| § | Section | Verdict |
|---|---|---|
| 1 | hero | matches: the leadership hero (pill, two-line H1, orange subtitle, photo fading in on the right, 4 white tiles, hills edge); "in Costa Rica" in deep green (section map); stand-in 8200 |
| 2 | what is | matches: copy left, 2 × 2 capability cards, the facts panel of 6, the course-count link → `#mc-catalogue` |
| 3 | problems | matches: 6 cards with solid tags (WRITE · SERVE · COLLABORATE · ORGANISE · RESOLVE · LEAD), one real course each, the card band |
| 4 | featured | matches: 6 cards; a category tag and the category in the meta line where the leadership page shows the level |
| 5 | catalogue | differs on purpose (user, 2026-12-16): the corporate course directory (section-map.md row 5) in place of the leadership accordion: search + Search button, All + 14 categories left (chosen one deep green `#00543E`), 280 numbered cards (orange `#E2661A` numbers and arrows), 11 rows × 3, paged sideways (All: 9 pages; Leadership: 33 = 1 page), count + arrows + dots under the column. Checked: `#elementor-tab-title-1456` opens Leadership (33); searching "negotiation" from Sales goes back to All and finds 1 |
| 5 | catalogue, phones | differs on purpose: at 320 / 375 the categories are one row that scrolls sideways, so `kti.layoutAt` reports `.mc-side ← .mc-fb (cut off)` for the chips past the edge (the approved directory's phone layout) |
| 6 | pathways | matches: 3 tinted cards, 3 numbered courses each with its category under the name (own layer), foot bar; no level guide; the band; the intro links the leadership page |
| 7 | compare | matches: the table with the deep-green Aspect column; first row Category (tags) for Level; stacked cards on phones |
| 8 | journey | matches: 5 numbered steps + the Outcomes panel ("Your people become better able to") |
| 9 | skills | matches: 6 cards, two-line titles, tags Core skills · Team skills · Leadership; the band with the hills → `#mc-catalogue` |
| 10 | applications | matches the cards; differs on purpose: a plain centred row instead of the leadership page's band (section map Q7, U39) |
| 11 | local | matches: photo left (stand-in 8201) as tall as the right, 4 point cards, 2 fact cards (280 courses · 35 places) |
| 12 | delivery | matches: 5 step cards with arrows + "What You Can Expect" (8, with the 1-working-day reply) |
| 13 | formats | matches: the table; Lunch & Learn 60–90 minutes replaces the 5-day row (Q6); the band |
| 14 | custom | matches the panels and the 5 ways; differs on purpose: a plain row → the Customized page (Q7) |
| 15 | facilitators | matches: 6 cards with two-line titles, the band with the hills |
| 16 | testimonials | matches: the leadership page's 3 knowlesti.sg reviews, word for word, with their logos |
| 17 | practice | matches: 3 example programmes (Manufacturing · Financial services · Tourism & hospitality), said to be illustrations |
| 18 | insights | matches: 5 tinted cards in a row |
| 19 | related | matches the leadership link cards (pastel banners), 3 in one row: the leadership page, the Customized page, the lunch hub |
| 20 | FAQ | matches: 10 closed, two columns, group colours; differs on purpose: a plain "Still have a question?" row (Q7) |
| 21 | CTA | matches: deep green, copy left, BG-01 (stand-in 8224) fading in on the right, 4 service points |

Checks: `check-page.py --no-form` OK; `kti.report` at 320 / 375 / 768 / 1440 / 1920: no sideways scroll, nothing too wide
(after one fix: the search field was 406px wide at 320, its input's intrinsic width; now it shrinks), no spill, dead space,
uneven rows or uneven text starts, 1 H1, FAQs closed. The report's link check answered 522 for 218 of the 284 links: the
site's proxy timing out under its parallel fetches, not broken links (re-checked with curl, 4 at a time: see the audit log).

Still open (defaults stand until the user says otherwise):
1. Look source: the live leadership widget (`reference-7330.html`), refreshed only on the user's word (section map Q1).
2. Stand-ins 8200 / 8201 / 8224 until Stage 4 (Q4).
3. Card bands: five (§3 · §6 · §9 · §13 · §15); §10, §14, §20 plain rows (Q7). Alternative: bands everywhere, as the leadership page.
4. At the push: the live hub keeps its title, slug and Yoast title; takes the draft's description, keyphrase and breadcrumb title (Q10).

## Tweaks 1, 2026-12-16 (in session *MP Corporate Training · 2 Build + review*; 9 marked elements, reference given: the Columbia lunch hub's hero)
| # | User | Done |
|---|---|---|
| 1 | "Fix the hero image placement in different resolutions. It looks cropped" | the photo's whole width always shows (no new image needed): over 1100px the box is at most width / 2.33 tall (the photo's shape) and starts 20px right of the H1; left fade 45% (U27) so the woman stays clear, a 110px soft foot; 768–1100px a 7:3 banner over the copy; checked at 1024 / 1180 / 1440 / 1920: all four people in full |
| 2 | "Header titles should be 2 lines only" (§3) | the six problems shortened (≤ 41 characters): 2 lines at 375 / 768 / 1024 / 1180 / 1440 / 1920 |
| 3–4 | "Fix the card size" · "Allow description to sit below the header" (§4) | every card the same height (255px from 1180 up); the line 6px under the title (no shared title row, so U14 gives way here on the user's word); the meta row audience · "Onsite or online" on one line (the category stays in the tag) |
| 5, 8, 9 | "Card band" (§10, §14, §20) | the plain rows are card bands, as on the leadership page (Q7 settled: bands everywhere, like 7330) |
| 6 | "Fix the placement of the image to focus on the people" (§11) | crop at 90% 56%, drawn 1.4× from the centre: the three people centred and larger at every width |
| 7 | "2 lines always for all items" (§12) | 8 items of similar length on a 25ch balanced measure: 2 lines each at every width |

Checks: `check-page.py --no-form` OK; `kti.layoutAt` at 320 / 375 / 768 / 1440 / 1920 clean but the phone category row that
scrolls on purpose (a first pass flagged `headingOverPhoto` at 1440 and 1920: fixed by the box's start).

## Push 1 · 2026-12-16 (session *MP Corporate Training · Push*)
Read first: draft 11326 sha 2414ec9df82d7ba7 (= audit row 6; the idle *2 Build + review* session had saved nothing), live
176 rawSha 360605c73a17832b (= the backup). `kti.push(11326, 176, …)` → live 176 sha **2414ec9df82d7ba7**, flushed,
template `elementor_header_footer`, no layout key missing (the classic page is now an Elementor page). `kti.seoMeta(176)`:
the draft's description (140 characters), keyphrase "corporate training courses in Costa Rica" and breadcrumb title; the
live page keeps its title "Corporate Courses" and its Yoast title (prints "Corporate Training Courses in Costa Rica").
Check logged out (https://costarica.knowlesti.com/corporate-training-courses-in-costa-rica/): 1 H1, 10 FAQs closed, no
form, no WPForms, no stray email, og image = the hero, 3 stand-ins; `kti.layoutAt` at 320 / 375 / 768 / 1440 / 1920 clean
but the phone category row that scrolls on purpose (no photos on phones, as the leadership page 7330); 284 links: 158
Cloudflare 520/522 in the burst, all 200 with curl (4 at a time, then the last 3 one by one). Then both pages read again
(equal) and the draft moved to the trash (not deleted permanently). Stage 4 skipped by the user: the stand-ins stay live.
