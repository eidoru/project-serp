# Audit log · Taiwan · Lunch Talks

| # | Date | Stage | What | Website |
|---|---|---|---|---|
| 1 | 2026-12-01 | 0 | Lunch Talk part set up (special run: the live page 80126 was rebuilt 2026-11-30 outside this project); 80126 (sha 3de81f30887b1a10, raw 0d35c820c5273c6b) backed up to live-page.html; form 82708 kept (not our reference, question 7); site checks 0 errors; check exits 0 | nothing |
| 2 | 2026-12-01 | 1 | Mock-ups from ~/Downloads/Taiwan/lunch-talks (5 → 13 slices); DESIGN.md (course palette, Outfit + Inter + Caveat) + section-map.md (live words, new look, 9 open questions); SEO check; page sha 3de81f30887b1a10 unchanged | nothing |
| 3 | 2026-12-01 | 1 | Section map approved (user: defaults, but 7 "Use our forms"); our Lunch Talk form imported as 82724 (from Belize 84934 = Qatar 90291, localised to Taiwan; check-form OK; re-export sha 947491353185b145 = checked file); Qatar wp-admin not signed in, so Belize's copy was the source; formImport's popup opened after its 1.5 s wait, finished by hand; page sha 3de81f30887b1a10 unchanged | form 82724 added (not on any page yet) |
| 4 | 2026-12-01 | 2 | Built (build-page.py, live words + mock-up look); new draft test page 82726 by kti.create (sha f6536541392398c2), options + SEO in the editor (footer fields by hand), phone fix → sha 3637b64aa6b361bd; report clean at 5 widths; 80126 untouched (3de81f30887b1a10) | draft saved |
| 5 | 2026-12-01 | 3 | Tweaks 1: 14 items (hero photo full height + blur, chips and tag strip removed, facts strip deep teal, §2 §4–§9 redesigned, related art in the live palette, CTA trust strip, contact aside = form height with IMG-05); on draft 82726 → sha 1ca95d2917d59da1; report clean at 5 widths | draft saved |
| 6 | 2026-12-01 | 3 | Tweaks 2: 7 items (aka chip bar, popular card heads equal + pinned badge, reassurance card aligned with the rows, §8 line + note removed, map caption removed, onsite note into the planning panel, trust strip 165 → 83px) on draft 82726 → sha 49c8a95fdd79bbfa; report clean at 5 widths | draft saved |
| 7 | 2026-12-01 | 3 | Tweaks 3: 4 items (aka as a 2-column list, duration notes 2 lines + aligned, Session Length card with minute chips, map 440px) on draft 82726 → sha bcb136b714015308; report clean at 5 widths | draft saved |
| 8 | 2026-12-01 | 3 | Tweaks 4: 2 items (the worry chat replaced by the Commonly known as panel; Team Size select2 styled like the inputs) on draft 82726 → sha 0fc363d3444333a4; report clean at 5 widths; idea #42 | draft saved |
| 9 | 2026-12-01 | 3 | Signed off (user) and pushed live on request: draft 82726 HTML → 80126 by kti.put (expectRaw 0d35c820c5273c6b = live-page.html), sha 0fc363d3444333a4; options + SEO in the editor; logged-out report clean at 5 widths; old form 82708 now on no page | live |
| 10 | 2026-12-01 | 4 | Done without a photo stage (user: special run, the live photos approved as final); page 80126 unchanged (sha 0fc363d3444333a4); retro.md written | nothing |
| 11 | 2026-12-01 | 4 | Alt text on the 5 photos (user OK; old live page = Media Library alts), stand-ins marked final → sha 0e52c14739cc39da; Team Size chevron 16px from the right edge (user) → sha 4acbfec723e4948b; logged-out check clean | live |
| 12 | 2026-12-01 | — | Draft test page 82726 moved to Trash (user); live 80126 unchanged (sha 4acbfec723e4948b); mobile re-check on 80126 at 320/360/375/414/768/1024: clean | draft trashed |
| 13 | 2026-12-01 | — | SEO re-check on 80126 (logged out): checklist items pass; old JSON-LD (EducationEvent, FAQPage) not restored (user: leave it out) | nothing |
| 14 | 2026-12-01 | — | Audit check (read-only, session "All pages · Audit (resize)"): the side-menu column jump measured on 80126 at 10 widths; at a 1180 px window (850 px column) hero, workplace and delivery stack with 770×481 photo bands and the CTA photo is hidden; 1280 px (950 px column) stays side by side. 4 tweak items below; nothing saved | nothing |
| 15 | 2026-12-01 | — | All pages · Tweaks 1: form 82724 compared with India's 82394 (full export diff): same fields, order, options, condition, settings and email body; only the country, `tw`, subject, From name and email colours differ. Nothing to fix (sha 4acbfec723e4948b) | nothing |
| 16 | 2026-12-01 | 3 | All pages · forms (the user's reference images: "Yes, fix all 15"): form 82724 re-imported as **82786** with consent "…, in line with the privacy policy." linked to the site's privacy page (and email placeholder name@company.com); the converted export = the re-export; one `kti.edit` swaps the shortcode on 80126; sha 4acbfec723e4948b → `cb397dfb30d7138d`; live re-read: 82786 renders as the image. 82724 left alone | live |

## Audit check, 2026-12-01 · side-menu column jump (read-only)

Why: on taiwan.knowlesti.com the side menu appears from a ~1150 px window, so the page column is the window − 330 px
(1180 → 850, 1280 → 950) and narrower than at 1024–1100 px windows (no side menu, column 1024–1100). Every side-by-side
photo layout here sits in `@container lt (min-width:900px)` and the CTA photo is hidden by `@container lt
(max-width:899px)` (`build-page.py` line 452), so **windows of about 1150–1229 px** get the tablet layout
(`shared/rules/layout-rules.md` → Responsive, "Side-header sites"). Measured on live 80126, logged out, with
`kti.layoutAt`-style frames at 320 · 375 · 768 · 1024 · 1100 · 1180 · 1280 · 1366 · 1440 · 1920.

| Section | 1100 px window (col 1100) | 1180 px window (col 850) | 1280 px window (col 950) | 1440 (col 1110) |
|---|---|---|---|---|
| `lt-hero` IMG-01 | side by side, 572×582, section 582 tall | **stacked**: photo under the text 770×481, section **1075** | side by side, but photo 494×**714** (portrait), section 714 | 577×584, 584 |
| `lt-workplace` IMG-02 | side column 378×479, section 876 | **stacked** 770×481, section **1279** | side column 321×588, section 979 | 382×478, 875 |
| `lt-delivery` IMG-03 | side 412×232, section 759 | **stacked** 770×481, section **1293** | side 349×196, 797 | 416×234, 761 |
| `lt-cta` IMG-04 (`lt-cta__bg`) | side 550×487, section 487 | **photo hidden** (≤899 rule) | side 475×564, 564 | 555×488, 488 |
| `lt-contact` IMG-05 | aside 409×291, section 1182 | aside under/over the form, photo 770×200, section **1851** | aside 348×292, 1240 | 413×291, 1182 |

320 / 375: no photos shown (as designed). 768: everything stacked (tablet, as designed). 1366 (col 1036) and 1920: side by side, normal.

**Tweak items for the next Lunch Talk tweak session** (fix as the Customized page's Tweaks 7 did, 2026-12-01):
1. Hero: keep the side-by-side hero (`min-width:900px` block) down to a 768 px column; stack only ≤767px.
2. CTA: show the CTA photo and keep it side by side down to 768 px (move the `max-width:899px` hide to `max-width:767px`).
3. Workplace and delivery: side by side down to 768 px too, so 1150–1229 px windows don't get 770×481 photo bands.
4. Hero at 850–950 px columns: the photo column turns portrait (494×714 at 1280) and the section grows from ~584 to
   ~714–1075 px; cap the hero height (or the copy's width) so it stays near its 1440 px height. Re-run the report at
   1180 and 1280 after the fix.
