# Qatar · Corporate mother page · review notes

## Stage 2 · 2026-12-16 (session *MP Corporate Training · 2 Build*) · draft 93301, sha 616d9dd7fe00e6f1
No mock-ups: each section is compared with the **Qatar leadership page 81405** (the look, section map Q8), read at build
time from `motherpages-leadership/reference-81405.html`.

| # | Section | Verdict | Note |
|---|---|---|---|
| 1 | Hero | matches | the arch photo (stand-in 93278) and the fact strip; eyebrow "Corporate training for Qatar organisations"; no arrows in the buttons (U32) |
| 2 | What is | matches | 2×2 cards, facts panel, centred link; "Work better together" → "Work together" so the four descriptions start level at 1440 (U14) |
| 3 | Problems | matches | 6 cards → a real course each; card band |
| 4 | Popular | matches | the featured cards' Style D icon header; the meta shows the category where the leadership page shows the level |
| 5 | Catalogue | differs on purpose | the product's directory, not the leadership accordion (`CORPORATE-PAGE.md` → About the categories): the leadership head, search field, tiles and cards, own layer for the category list, numbered cards (9 rows × 3, "Page n of 11") and pager; phones: a scrolling chip row (`kti.layoutAt` lists it as `.mc-dside ← .mc-dcat (cut off)`: the scroller, intended) |
| 6 | Pathways | differs on purpose | no photo and no level legend (2 photos only, no levels: section map §6); category chips for level chips; a link to the leadership page in the intro; card band |
| 7 | Compare | matches | category chips (they wrap in their cell at 1280) |
| 8–9 | Journey · Skills | matches | skills chips = Core skills · Team skills · Leadership; the navy band's dark card band |
| 10 | Applications | differs on purpose | no photo; a plain centred row (U39: §9 has a band) |
| 11 | In Qatar | matches | the same outline, 4 places and chips |
| 12–13 | Delivery · Formats | matches | formats: Lunch and learn 45–90 minutes kept (Q5); card band |
| 14–15 | Customised · Facilitators | matches | plain rows (U39) |
| 16 | Testimonials | matches | the leadership page's 3 reviews, word for word, with their logos |
| 17 | Practice | matches | 3 illustrations, no results; a card band (section map) |
| 18 | Insights | differs on purpose | no photo (section map §18): the head with a short lead left, the 5 cards right |
| 19 | More ways to train | matches | 3 cards with the leadership banners: Leadership · Customized · Lunch & Learn hubs |
| 20 | FAQ | matches | 10, closed, one open at a time, 4 group heads; a plain row |
| 21 | CTA | matches | maroon band over BG-01 (stand-in 93282), the pattern, 3 points + 4 services |
| — | Footer | matches | the leadership page's in-page footer (the home page's details) |

**Report (`kti.layoutAt`, signed in, 7 widths):** no sideways scroll, spill, broken image or heading over a photo; the
flags left are the leadership page's own (its review notes): footer columns at 768/1180/1280, the §14 cards 90px at 768,
`.mc-g3` 4px. The link check of `kti.report` met Cloudflare 522s on this server (276 links at once); the Intake's curl
found 276/276 course links 200 today.

**Still open** (each with its default; a sign-off accepts them):
1. Stand-in photos 93278 (hero) and 93282 (CTA) until Stage 4 → default: Stage 4 on your word (section map Q3).
2. Lunch & Learn kept (§13 format row, §19 card) → default: keep (Q5).
3. At the push the live hub keeps its title, slug and Yoast title, and takes the description, keyphrase and breadcrumb → default as written (Q7).
4. Nurturing Your Self-Esteem kept beside Self-Esteem (both open the same page) → default: keep, 276 courses (Q9).
