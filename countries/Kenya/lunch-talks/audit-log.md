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

Open points (not changed, the page is as the draft had it): the enquiry form is **WPForms 87804** (project rule 8:
Forminator only); `kti.lint` also finds no `<prefix>-page` wrapper and no © 2026–2027 line inside the page (the theme
footer shows "© 2026 Knowles Training Institute Kenya"); Yoast keeps the live page's old settings (no focus keyphrase).
