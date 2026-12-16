# Columbia · Lunch mother page · review notes

## Stage 2 · Build (2026-12-16, session *MP Lunch Talks · 2 Build*)
Draft **12875** `lunch-talks-in-columbia-draft` (sha a2a6cfba584056e3), layout A (section map question 1): the signed-off
Mauritius layout in the Colombian mock-ups' colours, written on Greece's builder. Live hub 595 untouched (rawSha
3dbcec4d91596b6b = the backup).

**Checks:** `check-page.py` OK · `kti.layoutAt` clean at 320 / 375 / 768 / 1440 / 1905 (signed in, the area filter
included) · one H1, no FAQ (`data-faq="0"`), form 12858 with its reCAPTCHA, only contact@knowlesti.sg, Yoast title /
description (132) / keyphrase / breadcrumb printed, og:image = the hero stand-in · all 235 page links 200 (one at a time
in the browser; `kti.report`'s parallel pass drew Cloudflare 522s on 217, as at Stage 1) · by hand: an area button
(Mindset & Well-being 38), a hero area card (→ Productivity & Time 18), a search that finds talks in another area
("negotiat" → 2 Sales talks, the filter back to All), the no-match line and its reset, the pager's last page (217–232),
every page link opens in a new tab.

**Fixed at the check:** the navy contact card's hill swoosh first sat in 72px of padding (`formSide`: the card's
content ended 72px above its foot) → now in the flow at the card's foot, tucked 28px under the last chip row (below the
hill's crest), brighter greens (hill `#4E9C72` / `#83BA9C`).

**Against the mock-up slices** (once):
| Section | Slice | Verdict |
|---|---|---|
| Hero | T1 s01 | **matches:** green pill, heavy navy H1 with "in Columbia" on its own line, amber tagline, search with the square green button, Explore All Topics (navy) · **differs on purpose:** the H1 is the product's, not the mock-up's "100+ … Topics for Your Team in Columbia" (question 3); "Request a Proposal" for "Download Topic List" (question 4); the intro's "30–120 minute" → the hub's 60 minutes; the photo fades into the page on its left (U27) where the mock-up has an amber-lined curve, a faint green hill across its foot; the "Try:" chips are layout A's |
| Area cards | T1 s02 | **differs on purpose:** 8 merged areas as white cards over the hero's foot (question 5, user Mauritius 2026-12-08), not the 17-tile strip |
| Library | T1 s03 | **differs on purpose:** the signed-off directory list (areas left, numbered rows, 24 a page, pager) for the area cards with 5 talks and "View all"; H2 without "(100+)", with the amber rule; the promo tile's line moves to the facts head |
| Help cards | T2 s01 | **matches:** 3 cards, green magnifier, amber (gears for the sliders), purple people; the centred navy button to the Customized page · layout A's wider middle card (B2) |
| Facts | T2 s02 | **differs on purpose:** the navy band with the Cocora Valley stand-in (layout A "E") for the white strip of 7; published figures only (question 6): 232 talks, 60 minutes longer on request, onsite or online, industry experts, 38 cities, reply within 1 working day; "Practical & Relevant" joins the topics row so the grid keeps six even cells (as Greece) |
| Get in Touch | T2 s03 | **matches:** form card left with "Get in Touch", the amber rule, a full-width navy submit; the help card right with phone, email, website and a green hill at its foot · **differs on purpose:** our form 12858 (Name · Email · Contact Number · Message · Consent · reCAPTCHA) for the mock-up's fields; the navy card (layout A) for the white panel with the bar chart and KTI mark; the 3 badges dropped (as Mauritius); the website row says columbia.knowlesti.com, not www.knowlesti.sg |

**Still open** (each with its default, from the section map; a sign-off accepts them): 1 layout A · 2 no country layer ·
3 H1 "… in Columbia" · 4 no download, Request a Proposal · 5 eight areas · 6 published facts · 7 navy-led with amber ·
8 form 12858 · 9 no FAQ · 10 stand-ins 9865 / 9915 · 11 no prices · 12 no map.
