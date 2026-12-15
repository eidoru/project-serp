# Audit log · Qatar home page (page 13307, https://qatar.knowlesti.com/)

Not a product of this project: a one-off special run with no skill, edited on the user's word (2026-12-15: *"I only have
a few changes I need made. So edit it directly."*). The page is a published Gutenberg `wp:html` block (classes `kqh-`),
template 100% Width, not an Avada Code Block, so `kti.grep` / `kti.edit` refuse it: it was edited by REST
(`pages/13307` `content`) with a sha check before the save and a read-back after it.

| Date | Change | sha before → after | Where |
|---|---|---|---|
| 2026-12-15 | Backup before the first change → `live-page.html` (commit 11a361a) | f1f5f2416d70d5a1 | — |
| 2026-12-15 | Closing CTA banner (`.kqh-close`, "Looking for Corporate Training Courses in Qatar?"), user list: one CSS block added after the `.kqh .kqh-wrap,.kqh .kqh-close__in{…}` rule. Left-to-right scrim on `::after` (rgba(8,10,20) .88 → .8 at 30% → .55 at 52% → .2, plus a light top/bottom fade) with the photo at full height, skyline kept on the right · copy vertically centred, left-aligned, column 560px (subtext 540px), more top/bottom padding · heading #fff (now wraps, balanced), subtext rgba(255,255,255,.85) · buttons 46px high, 0 24px padding, transitions, hover (primary deeper shadow, ghost white fill .14), white focus-visible outline, ghost border solid white · ≤900px container: stronger scrim (.88 → .5) · ≤640px: uniform scrim .78–.86, photo full height · **rounded top corners removed** (user, mid-run). Subtext contrast, worst pixel behind it: 6.5:1 (1920) · 6.7:1 (1440) · 7.0:1 (768) · 9.9:1 (375); heading ≥ 4.1:1. Layout, fonts and other sections unchanged | f1f5f2416d70d5a1 → 4eb5d2877a6bfae0 | **live** |
