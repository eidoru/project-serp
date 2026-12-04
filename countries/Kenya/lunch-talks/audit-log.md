# Audit log: Kenya · Lunch Talks

Kenya has not been through Stage 0 (`shared/NEW-COUNTRY.md`): no `DOMAIN.md`, section map or design files yet. The draft
pushed below was **not built by this project's pipeline**: page 87727 "10 Ways To Overcome A Fear Of Networking Lunch
Talk in Kenya ( Cloned )", 13 Code Blocks (one per section), 65 revisions by WordPress user 4, 2026-11-26 → 2026-12-01,
with no record in this repository. `kti.push` refuses such a page (it expects one Code Block), so the push was a plain
REST update with the same guards (both shas checked before, read back after).

| # | Date | Stage | What | Website |
|---|---|---|---|---|
| 1 | 2026-12-04 | push | Backup `live-page.html` (live **79955**, sha 6d68400168a10297; old 2024 page with `[wpforms id="87265"]`), committed b1736b7 | nothing |
| 2 | 2026-12-04 | push | Push 1 (user: "Publish it to the live page"): draft 87727 content (raw sha 4e8aebdca4462746) → live 79955 by REST (content + template `default`); title, slug, status, parent and Yoast kept; read back raw sha 4e8aebdca4462746. Undo copy in the site's localStorage `kti:undo-push:79955` and the revisions | **live** 79955, raw sha 4e8aebdca4462746 |
| 3 | 2026-12-04 | push | Avada page options copied from the draft: the only difference was `_fusion[_page_title_bar]` default → **no** (the theme title bar made a 2nd H1); saved in the editor (Update), content sha unchanged. Logged out: 200, `avada-has-titlebar-hide`, 1 H1, 13 sections, WPForms form shows; screenshot at 1440 OK | **live** |
| 4 | 2026-12-04 | push | Draft 87727 moved to the **trash** (user: "move the draft to the trash"); restorable from Pages → Trash. Later changes go on live 79955 | draft trashed |
| 5 | 2026-12-04 | tweaks | **Forminator form 87829** "Lunch Talk Enquiry (Kenya)" (user: "Port our existing WPForm to Forminator"): from Taiwan's Lunch Talks export (`form-tw-lunch.json`) with WPForms 87804's Kenya wording: Name · Email · Phone (international, default `ke`, placeholder 712 345 678) · Team Size (1-9 · 10-25 · 26-50 · Others) · Team size (please specify), shown only for Others · Message · Consent ("I agree that Knowles Training Institute Kenya may contact me about this enquiry.") · reCAPTCHA v2 (site keys already set) · Send Enquiry; one field per row as the WPForm card; subject `Lunch Talk Enquiry (Kenya): {name-1}`, to contact@knowlesti.sg, from Knowles Training Institute Kenya &lt;clyde@ssgc.group&gt; (the site's WP Mail SMTP sender; the WPForm said it@ssgc.group), reply-to the visitor, the WPForm's thank-you line; email colours from the page palette. check-form OK; re-export sha 9bf651e8b478736a matches. WPForms 87804 left as it is | form imported (live) |
| 6 | 2026-12-04 | tweaks | Live 79955: `[wpforms id="87804"]` → `[forminator_form id="87829"]` (block 12); the page script's two WPForms-only parts (team-size toggle, +254 overlay) removed; Forminator CSS added to block 0, styled as the WPForms card (white card, ink labels, purple asterisks and button, 44px fields); raw sha e85e4b1d7de07942, then phone padding 92px so the number clears the flag and +254: **raw sha 9e6e65333e82d5a6**. Checked at 1440 and 375: form 87829, Kenya flag, Others toggle, CAPTCHA, no overflow | **live** |
| 7 | 2026-12-04 | tweaks | Yoast check (user): was empty (no SEO title, description or keyphrase; SEO score 0). Set in the editor (Update): SEO title and breadcrumb = the H1 "10 Ways to Overcome a Fear of Networking Lunch Talk in Kenya"; keyphrase "10 ways to overcome a fear of networking lunch talk in Kenya"; meta "Book the 10 Ways to Overcome a Fear of Networking lunch talk in Kenya: calm nerves, start conversations and build lasting work connections." (139). check-seo OK (title ~554 px). Yoast: **SEO 81 (Good)**, readability 90; logged out: title, description and og:title as set, 1 H1; content sha unchanged | **live** |

Open points: `kti.lint` finds no `<prefix>-page` wrapper and no © 2026–2027 line inside the page (the theme footer shows
"© 2026 Knowles Training Institute Kenya"). Yoast's orange items (content changes, not done): no outbound link; keyphrase
not in the first paragraph; keyphrase found once (Yoast wants 11 for 4,662 words); 7 content words in the keyphrase
(Yoast's maximum is 4; the house keyphrase rule is the full talk title); keyphrase not in an H2/H3. Featured image: none
(Yoast has no social image; rule: the hero photo). Phone dial code drawn as an input (forms.md, 2026-12-03): not done.
