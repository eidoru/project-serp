# Czech Republic · Lunch mother page · review notes

## Stage 2 · build (2026-12-14), draft 9302, sha 6955a7fbc553f6c0
How it was made: the section map's layout A (approved 2026-12-14) is the signed-off Mauritius / Portugal lunch layout,
so the first paste is **Mauritius live 49 as saved** (sha 731fe20b7fd8877a, every review tweak in it) put into the Czech
family look by `from-mauritius.py` (a record of the first paste, not a builder to re-run): Merriweather headings, navy
hero, red primary buttons, gold highlight, cream library band, sky Get in Touch band, the 8 areas in `DESIGN.md` →
`AREA`, Czech links (232 talks matched by name), form 9301, stand-ins 59 / 6639, the site's own footer.

Checks: `check-page.py` OK · `kti.report` signed in: 1 H1, form 9301 with reCAPTCHA, no FAQ (none on purpose), 235
links all 200 (24 timed out with 522 under the parallel check, all 200 one by one), og image = the hero · `layoutAt`
clean at 320 / 375 / 768 / 1440 / 1920 (no sideways scroll, spill, outOfBox, deadSpace, formSide, textStarts or
filterSizes findings) · by hand: an area filters the list (Business, Projects & Technology: 28), "negotiat" finds 2
talks across areas and resets the area to All, the pager reaches 217–232 of 232 with 9 dots, talk links open in a new
tab.

| Section · mock-up slice | Verdict | Note |
|---|---|---|
| Hero · T1 s01 | matches | pill, 2-line H1 with "in Czech Republic" in gold, tagline, intro, search with suggestions and a "Try:" row, two buttons, photo to the right edge |
| Hero · T1 s01 | differs on purpose | navy band (question 4, the family look) instead of the mock-up's light hero; "Request a Proposal" for "Download Topic List" (question 5); the photo fades long into the navy (U27) instead of a hard edge |
| Hero chips | differs on purpose | 3 chips (232 topics · 30–120 minutes · onsite, virtual or blended); "Tailored to your team" left out: four chips took two lines at 1440 (676px in a 556px column); the help cards say it |
| Motifs | differs on purpose | no Prague skyline line art (`DESIGN.md` → Motifs): U22 bans drawn skylines and landmarks; the tricolour rule under the library H2 is drawn |
| Area cards · T1 s02 | differs on purpose | 8 areas, not the mock-up's 17 (layout A); "Business, Projects & Technology" and "Learning, Thinking & Creativity" take 3 lines at 1440, as on Mauritius |
| Library · T1 s03–s04 | matches | every talk, A–Z, numbered, linked; areas left with counts; search; pager; the "230+ Topics" promo band |
| Help cards · T2 s01 | matches | the mock-up's three lines; middle card wider (B2) |
| Help button | differs on purpose | "Explore Customised Training" (the signed-off label), not the section map's "Explore Customised Corporate Training": the longer label would wrap in the middle card at 320 (C7) |
| Facts · T2 s02 | differs on purpose | band E (layout A): 6 profile rows (topics, session length, delivery, locations, presented by, organisations trained) + the 8 areas; the mock-up's "Practical & Relevant" is not a row of the signed-off grid |
| Facts photo | needs fix at Stage 4 | stand-in 6639 is 1600px wide, under the 1920px a full-bleed band wants (`layout-rules.md`); the final BG-02 replaces it |
| Get in Touch · T2 s03 | matches | form 9301 left, navy card right (phone, email, website, next steps, four real talks), level with the form |
| Footer | matches | the site's own global KTI footer (`.kcz-foot`), as 5823 and 41 |

### Still open
- None from the section map (all 11 settled by "Approve the defaults", 2026-12-14).
- Stage 4 (photos): IMG-01 hero and BG-02 facts backdrop, on your word.
