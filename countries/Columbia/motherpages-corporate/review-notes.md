# Columbia · Corporate mother page · review notes

## Tweaks 1 (2026-12-16, session *MP Corporate Training · 2 Build + review*; draft 12974)
User's list (on four marked elements):
1. §18 insights, the 5th card's line: "3 lines only." → every insight line shortened to 3 lines at most; clamped at 3 above 1180px (they wrap freely below, as the leadership page's lines).
2. §19 related cards: "Add SVG banner to each card." → a Style D banner ("waves", `kti_cardart.banner`) in each card's tone; the title (cut off on one line) now takes up to 2 lines.
3. §20 the "Still have a question?" row: "Card band" → the pale-yellow card band (the user's word wins over U39 "none in the FAQ" on this page).
4. §1 hero photo: "Fix the placement … looks weird or cropped in different resolutions. If it's not solvable, find an alternative." → measured: the group stands in the photo's right third, and centred it lost the man on the right at every width under 1920. Now anchored right (100% 75%): the whole group shows beside the green panel above 1180px; at 1180px and below (where the hero grows taller and the group slid under the panel) the photo stacks under the copy as a 2:1 banner, as the leadership hero does under 900px. Same stand-in 9870; no alternative needed.

## Tweaks 2 (2026-12-16, same session)
1. §10 "Projects planned, delivered and kept on track.": "2 lines please." → "Projects planned well, delivered on time and kept on track." (2 lines, as the other five).
2. §17 "Clearer Writing, Faster Decisions": "Wrap this to 2 lines so it is consistent with the other 2." → "Clearer Writing and Faster Decisions at Work".

Sign-off (user, 2026-12-16: *"skip the photo session and do the rest. Afterwards, push to live and remove the draft"*).
Settled at sign-off: every open question of the section map → its default (no form, no map, the 3 stand-ins, Columbia in the
H1 / Colombia in the text, the push keeps the live title "Corporate Courses", slug and Yoast title and adds the draft's
description, keyphrase and breadcrumb).

## Mobile sweep (2026-12-16, on live 58)
Asked: "Sweep the page in mobile and check for any issues or misaligned elements." Fixed: §10 tick lists right-aligned →
full width; three eyebrows shortened and every wrapped eyebrow's bar on its first line; §18 empty line under one-line
titles; §17 facts icons matched to their labels. Left as is: the hero eyebrow and a few others wrap at 320px (bar on the
first line now); the category chip row scrolls sideways by design.

## All mother pages · Tweaks 1 (2026-12-17, live 58 25bf350ffc989360 → 65b351095b5517a7)
User: Columbia → Colombia on every mother page, the slugs too, redirects from the old URLs, the footer's
columbia.knowlesti.com link kept (the leadership page's review-notes quote it in full).
- Text: every "Columbia" → "Colombia" (7: the H1, the related-row titles and the leadership link text, 3 CSS comments);
  the 3 links to the other two hubs → their new slugs. Host (327) and course slugs (309 links) unchanged.
- Slug `corporate-training-courses-in-colombia`; title "Corporate Courses" kept; Yoast title, breadcrumb, description and
  keyphrase with Colombia.
- Redirect: 301 `/corporate-training-courses-in-columbia/` → `/…-in-colombia/` (Redirection id 5, query passed on).
- Checked logged out as the leadership page (301 → 200, title, canonical, footer link).
