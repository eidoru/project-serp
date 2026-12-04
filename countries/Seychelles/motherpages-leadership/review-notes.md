# Review notes · Seychelles · Leadership mother page

Signed off: 2026-12-04 (user: "proceed with the other stages", after Push 3)
Stage 4 skipped: 2026-12-04 (user: "No need to write the photo session"): the page keeps its photos (hero 12302, context
15046, CTA backdrop 15047, 3 client logos); no image prompts. Settled at sign-off: the other 18 eyebrows' lines → kept.
Draft 15039 in the trash: 2026-12-04 (user); later tweaks go straight on live 10624.

## Tweaks 2 (2026-12-04, session *MP Leadership Training · Tweaks 2*), live 10624
1. *"Shorten the description in Customized to You in the facts strip in the hero so it doesn't wrap to two lines."* →
   the fourth hero fact's line "Contextualised to your organisation" (209px) wrapped to 2 lines at 320, 1440 and 1920; now
   **"Tailored to your organisation"** (175px, as wide as "From first-time managers up"). One line at all 5 widths.

Saved straight on live 10624 (draft 15039 is in the trash) with `force` after checking the sha by hand and that the edit adds
no lint error (the 2 old ones stay). Public page at 320 / 375 / 768 / 1440 / 1920: all four facts on one line, no sideways
overflow. sha c75db732c3441725 → **ac0df434118d4c9b**.
**Follow-up (same session):** *"Can you remove the horizontal teal lines in all section eyebrows?"* → the 18 other
eyebrows' lines (`<span class="rule">` in each `.head`) removed, as the hero's was; the `.rule` CSS stays, unused. This
reverses the sign-off default "the other 18 eyebrows' lines → kept". Public page at 5 widths: 0 lines, all 19 eyebrows
flush with their heading, no overflow. sha ac0df434118d4c9b → **cd7ddb053f74e16c**.
**Written down:** this file, `audit-log.md`, `DESIGN.md` (no eyebrow lines), `DOMAIN.md` (live sha). One-off for this
page: nothing made a rule (say "rule" to drop eyebrow lines on every mother page).
**Still open:** nothing.

## Tweaks 1 (2026-12-04, session *MP Leadership Training · Tweaks 1*), draft 15039
1. *"Change the content width to motherpages-lunch."* → the lunch mother page (draft 15053) keeps `.klw-wrap` at 1240px
   with 24px sides (16px on phones). This page's `.sc2 .w` was 1180px with the same sides: now **1240px**. At 1440 and
   1920 the wrap is 1240px with the same left edge as the lunch draft (93 / 333px).
2. *"Remove the empty whitespace above the hero."* (sent mid-round) → a 10px white strip between the site header and the
   hero: Elementor's default padding of the page's one container. Container 5e1c0a1 now has padding-top 0 (right, bottom
   and left kept at 10px). A push copies the draft's Elementor data, so this goes live with it.

Saved with `force`: `kti.lint` stops on two errors this page already had (it was not built here: no `<prefix>-page`
wrapper, footer © line); the edit added none. `kti.layoutAt` does not know this page's wrapper (`.sc2`), so the check was
by hand at 320 / 375 / 768 / 1440 / 1920: hero top = header bottom, no sideways overflow. New sha **acb754e9e48e7c8f**.
Live 10624 untouched (b1d8521f6809ba1e) until "push to live".

**Written down:** this file and `audit-log.md` (new); `DOMAIN.md` → Notes (draft 15039 takes the leadership tweaks);
`motherpages-lunch/DESIGN.md` (the leadership draft is now 1240px too). One-off: nothing made a rule.
**Still open:** nothing (the corporate draft 15057 took 1240px in its own session the same day).

**Push 1 (2026-12-04, user: "Push to live"):** live 10624 backed up to `live-page.json`, then draft 15039 pushed onto it
(rawSha b1d8521f6809ba1e → acb754e9e48e7c8f). The public page shows 1240px and no gap above the hero at 5 widths. Draft
15039 stays the working copy: later tweaks go there, then push again (`expectLive` acb754e9e48e7c8f).

**Follow-up (same session, on the draft only):** *"Can you find a better wide hero image?"* → the Media Library's wide
photos (≥1600px, ratio ≥ 1.6) looked at; three options saved one under the other on draft 15039, each under a navy
*Option A/B/C* bar (the copies' H1 is a styled `<p>`, so the page keeps one H1):
- **A · 12302** `21st-century-skills-seychelles-hero-v2-scaled.webp` (2560×918, the widest): a leader standing over a team at a
  long table; plain wall on the left behind the text, people on the right. Recommended.
- **B · 12290** `21st-century-skills-seychelles-who-bg.webp` (1915×821): a manager and colleagues at a standing table, sea view.
- **C · 12292** `21st-century-skills-seychelles-apply-bg.webp` (1913×822): a team at a round table, shutters open on the sea; the
  left-hand person sits partly under the text fade.
Was 15045 `sc-lead-hero.webp` (2400×1000). All three are also used on the 21st Century Skills course draft 12180. New sha
**39122b8680ab5445**; live 10624 untouched (acb754e9e48e7c8f).
**Picked (user: "Keep A and push"):** option A, photo 12302; B, C and the bars removed (draft 1aa596a015bd954f).

**Push 2 (2026-12-04):** draft 1aa596a015bd954f → live 10624 (rawSha acb754e9e48e7c8f → 1aa596a015bd954f). Public page: photo
12302 at 1440/1920 (hidden at 768 and under, as before), no gap above the hero, 1240px, no overflow.
**Still open:** nothing.

**Follow-up (same session):** *"Change the eyebrow to fit the contents and remove the horizontal line."* → the hero's eyebrow
was the only one of the page's 19 that did not describe its section ("Knowles Training Institute"): now **"Leadership
training for every level"** (the hero copy: new managers through to senior leaders), and its teal line is gone, so the
eyebrow starts flush with the H1. The other 18 eyebrows keep their line. Wraps to 2 lines at 320/375 (wide letter spacing).
Draft sha **c75db732c3441725**; live 10624 untouched (1aa596a015bd954f) until "push to live".
**Push 3 (2026-12-04, user: "Push to live"):** live 10624 rawSha 1aa596a015bd954f → c75db732c3441725; the public page shows
the new eyebrow without its line at 5 widths.
**Still open:** the other 18 eyebrows' lines → default: kept (say so to remove them everywhere).

## All mother pages · Tweaks 1 (2026-12-04, session *All mother pages · Tweaks 1*), live 10624
List (user): *"Move the contents of the Knowles navigation bar to the content width."*
- The site header (Astra: logo left, menu right) ran edge to edge (20px sides; at 1920 the logo sat at 20px, the content at 357px). Page CSS now puts its row on the content width: desktop header (`#ast-desktop-header`, ≥922px) row max 1192px centred = the 1240px wrap less its 24px sides; mobile header (`#ast-mobile-header`) sides 24px, 16px on phones, as the content. Only these three pages change: the theme header of the rest of the site is untouched (`DOMAIN.md` → Notes).
- `.sc2` is 100vw wide and centred on the window, so its text sits half a scrollbar left of the header's box: the sides are `calc(24px - (100vw - 100%)/2)` (16px on phones, ≤600 as `.sc2 .w`).
- Checked (signed in, iframes at 320 / 375 / 768 / 1440 / 1920): logo left = text left, last menu item (or the phone toggle) right = text right, at every width (1920: 349 / 1541). Saved with `force` (sha cd7ddb053f74e16c checked first; the 2 old lint errors, none new). New sha **e42d2d192c673478**.
**Still open:** nothing.
**Follow-up (same session):** *"If the site-wide navbar already fits the contents to the content width, then there's no reason to do the change. Can you check?"* → it does not: the theme header is full width on every page (only the home page 9130 narrows it, by its own page CSS, `DOMAIN.md` → Notes). Then *"Then let's use the site-wide navbar"* → the header CSS removed again; the saved content is the pre-round one (sha **cd7ddb053f74e16c**), and the header measures as /about/'s (1920: logo 20px, menu to 1870px; 375: logo 20px). Builder and `DESIGN.md` changes of this round undone too. Nothing kept from the round but the finding.
**Still open:** nothing.
