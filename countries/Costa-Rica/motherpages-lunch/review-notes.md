# Costa Rica · Lunch mother page · review notes

Signed off: 2026-12-16 (user: *"Proceed with the next steps but skip photo session. Push when you can and remove the
draft after."*) · draft 11262 sha **54e0a09ada11dcc0** (Tweaks 1 + follow-ups) · pushed the same day (Push 1, below)
Settled at sign-off: stand-ins 8269 (hero) / 8271 (Get in Touch) / 8202 (facts backdrop) → kept, **Stage 4 skipped by the
user** · "Download Topic List" → dropped (returns if a PDF is supplied) · the side card foot → the 3px blue · teal ·
orange line.

## Stage 2 · Build (2026-12-16) · draft 11262, sha 1b0b5f9e22c29b8e
Layout **A** (section map question 1): Czech Republic live 86 (sha b9fb3f3140bb2f77, `shared/tools/.bridge/work/cz-lunch-86.html`)
converted by `from-czech.py` (Greece's converter as the model): Costa Rica's 232 talk links matched by name
(`talk-catalogue.md`), the Customized page and the site link, stand-ins 8211 (hero) / 8202 (facts backdrop), form
**11249**, the approved words (section map), Plus Jakarta Sans 800 headings, the mock-ups' palette (`DESIGN.md` → Build
values; Czech slots `red` = royal blue, the tagline and "in Costa Rica" light orange `#FFA54D`, a navy search button and
form submit), SVG Style D library icons per area (helm, chat, clock, briefcase, bulb, heart, org-chart, handshake),
Greece's Tweaks 1 follow-ups (flat hero icon squares, the light library search card with no count, no decoration on the
side card's top or under the library H2) and the forms.md Name + Email row (Czech Tweaks 4, saved there after live 86).
No Costa Rican layer (question 2): the Czech tricolour edges are gone; the side card's navy foot keeps a 3px line in the
mock-up's growth-bar colours.

Checks: `check-page.py` OK (form 11249, site footer, `data-faq="0"`, 2 stand-ins) · `kti.elCreate` then one re-paste
`kti.elPut` (no tweaks yet), both flushed, lint OK · Yoast title, description (132), keyphrase, breadcrumb
(`kti.seoMeta`) · `kti.report` signed in: 1 H1, no FAQ, only contact@knowlesti.sg, og image = the hero · `layoutAt`
clean at 320 / 375 / 768 / 1440 / 1920 (no sideways scroll, spill, out-of-box, dead space; form level with its side
card; library filter sizes even; no broken images on a calm run: a run during the link burst counted the backdrop
broken, it answers 200) · talk links: see the audit row.

### Each section against its mock-up slice
| Section | Mock-up | Verdict |
|---|---|---|
| Hero | T1 s01 | **matches**: pill, H1 with "in Costa Rica" on the second line in light orange, the orange tagline, intro, search, two buttons, photo right the full hero height. **Differs on purpose:** "Request a Proposal" for "Download Topic List" (question 5); the meta line (layout A) |
| Area tiles | T1 s02 | **differs on purpose**: 8 glass tiles inside the navy hero (layout A, the user's 8 areas) for the mock-up's 17 tiles on white |
| Library | T1 s03 | **differs on purpose**: the family catalogue (4 / 2 / 1 columns of fixed cards, chips, numbered pages) for the mock-up's area cards with 5 talks; the coloured card edges kept as each card's area colour |
| Help cards | T2 s01 | **matches**: 3 cards with the mock-up's lines, the centred royal-blue "Explore Customised Training" button. Layout A's per-card links kept ("Get a recommendation", "Plan a session") |
| Facts | T2 s02 | **differs on purpose**: layout A's navy band (Arenal backdrop BG-02) with the facts list and the 8 area rows for the mock-up's 7-item strip; figures only the published ones (60–90 minutes, 35 locations, reply within 1 working day for "500+ organisations trained") |
| Get in Touch | T2 s03 | **matches** in structure: form left (our form 11249: Name · Email · Contact Number · Message · Consent · reCAPTCHA, navy submit), side card right with phone / email / website and next steps. **Differs on purpose:** the signed-off side card for the mock-up's badges, KTI mark and growth chart |
| Footer | — | the site's own global KTI footer (`data-site-footer`) |

### Still open (each with its default)
1. Stand-ins until Stage 4: hero 8211, facts backdrop 8202 (section map → Photo slots).
2. "Download Topic List": dropped; returns if a PDF is supplied (section map question 5).
3. The side card's navy foot: a 3px blue · teal · orange line, not the mock-up's growth-bar chart (default: the line).

## Tweaks 1 · 2026-12-16 (session *MP Lunch Talks · Tweaks 1*; draft 11262 1b0b5f9e22c29b8e → 09cbe89ef03ce553)
User: *"Follow Columbia."* The page is rebuilt on Columbia's builder: `build-page.py` (new; Columbia's
`build-page.py` as committed in 99aa941, its draft 12875 sha d08f0edf4934e70a) with Costa Rica's facts, words
(section map), form 11249, stand-ins 8211 / 8202 and the Costa Rica mock-ups' colours (`DESIGN.md` → Build values in
Columbia's roles). The draft had no tweaks yet, so a whole re-paste (`kti.elPut`) was allowed; `from-czech.py` stays as
the record of the Stage 2 paste. What changed against the Stage 2 page:
1. **Hero:** light, as the mock-up (was the navy hero of Czech live 86): pale sky pill, navy H1 with "in Costa Rica" on its
   own line, the orange tagline, the intro, two buttons, the photo fading in on the right; **no hero search** and no meta
   line (Columbia Tweaks 1).
2. **Areas: all 17** (Columbia, from Qatar): `talk-catalogue.md` now 17 areas, AI & Digital = the same 6 talks as
   Columbia (3 from Technology, 3 from Sales). Section map question 8 ("AI & Digital: left out", 8 shown areas) is
   overridden by this instruction. The hero's 8 glass tiles → the mock-up's **17-tile strip** as a page-width white band
   (3px royal-blue-and-orange rule), Style D icons in the mock-up's colours (summit flag, chat, thumbs-up, network, gears,
   book, mindset, lotus, people, board, column chart, shield, bulb, monitor, robot, headset, coins).
3. **Library:** Qatar's family catalogue as Columbia (one search field with "Showing n–m of N", area pills in one
   scrolling row with arrows, fixed 216px cards, Pager B); the H2 count "(232)".
4. **Help cards:** Columbia's (middle card wider, no "Tailored to your team" pill), Costa Rica's words.
5. **Facts:** the six published facts (60 to 90 minutes, 35 across Costa Rica, reply within 1 working day), then **How a
   lunch talk works** (four numbered steps) for the 8 area rows (Columbia Tweaks 1, option A).
6. **Get in Touch:** Columbia's navy side card (contact rows, what happens next, four talk chips); its green hills are
   not taken (a Colombian touch; Costa Rica has no country layer, question 2): a 3px blue · teal · orange foot line
   instead. Name + Email in one row kept (forms.md; Columbia's page lacks it: the Mauritius reference predates the rule).
7. **SEO:** meta description "… in **17** areas …" (`kti.seoMeta`, 133 characters).

Check (signed in, the draft): `check-page.py` OK; `kti.report` 5 widths (320 / 375 / 768 / 1440 / 1920) clean with the
pill filter, 1 H1, form 11249 + reCAPTCHA, only contact@knowlesti.sg, og image = the hero; the link pass drew 116
Cloudflare 520/522s in the burst → all 116 rechecked one at a time: 200 (the 1 other: the admin bar's
`/wp-admin/admin.php`); by hand: the AI & Digital tile → 6 talks, pressed; the All pill; facts steps; side card foot line;
no hills, no hero search; no console errors. Live hub 340 untouched.
**Not followed (in progress on Columbia):** Columbia's Tweaks 2, the side card redesign (options A / B / C, unpicked
and uncommitted when this round ran).
Written down: `DESIGN.md` (Build values, sections, Changed in review) · `talk-catalogue.md` (17 areas) · `build-page.py`.
One-off (this page's look); unsure, kept one-off: that a "follow <country>" round on a draft without tweaks rebuilds
from that country's builder (say "rule" to make it one).

### Still open (each with its default)
1. Stand-ins until Stage 4: hero 8211, facts backdrop 8202.
2. "Download Topic List": dropped; returns if a PDF is supplied.
3. The side card's foot: a 3px blue · teal · orange line (default), not Columbia's hills or the mock-up's growth chart.
4. ~~Columbia's side card redesign~~ → taken (below).

**Follow-up (user, 2026-12-16: "Yes, after Columbia picks"; 09cbe89ef03ce553 → 6d0b8bcb1f3de4ef):** Columbia had
already picked option C of its Tweaks 2 and been signed off (63065b9, eb24d3f), so it is taken now: the side card is
a **photo** (new slot **IMG-03**, stand-in **8271**, the About page's "who we are" photo, as Columbia's 9908) that takes
the rest of the form's height, then a **navy foot**: "Lunch & Learn in Costa Rica", "Talks that fit into your team's
day", "A 60 to 90 minute session over lunch, onsite or online.", the phone and the email. The contact rows, what
happens next and the talk chips are gone, as on Columbia. Costa Rica keeps its 3px blue · teal · orange foot line (no
hills). Check (signed in): `check-page.py` OK (3 stand-ins); `kti.layoutAt` 5 widths clean (no side scroll, spill,
out-of-box or dead space; form level with the card); IMG-03 512 × 625 at 1440 / 1920, 704 × 240 at 768, 339 × 240 at
375, 284 × 240 at 320 (as Columbia); the hidden pane flagged the two lazy photos as broken, an eager load shows all
three photos loaded. Live 340 untouched. One-off. The stand-in crops the presenter at the card's left edge: Stage 4's
photo needs its subject near the centre (section map → Photo slots).
**Follow-up (user, 2026-12-16: *"Fix the hero image. Replace it with another one if possible."*; 6d0b8bcb1f3de4ef →
e21f3d84aedbddcf):** the stand-in 8211 was square: in the hero's wide slot (720 × 474 at 1440, 960 × 474 at 1920) it
showed mostly sky and hills, and its three people sat at its foot under the hero's foot fade, cut at the chest. Now
**8269** (`about-us-costa-rica-hero.webp`, 1344×896, the About page's hero): a team round a table with the volcano and
green hills through the window, the mock-up's own scene, 3:2, so the 1440 slot shows it nearly whole; position 60% 55%.
Compared side by side with 8200, 8201, 8213, 8224, 8270, 8278 and 8280 (the other wide photos of the site). Check
(signed in): `check-page.py` OK; `kti.layoutAt` 5 widths clean (the hidden pane's lazy photos counted as broken, as
before); the hero by eye at 1440 and 1920 (faces and the volcano clear); og:image = 8269. One-off.
**Follow-up (user, 2026-12-16: *"Fix the placement of the hero image in lower resolutions. It cuts some of the people
in the image when viewed in different resolutions."*; e21f3d84aedbddcf → 58131e826c8ba2a0 → 6a595372bd6400db):** the
photo box was half the hero (42% under 1100px) at the hero's full height, so as the copy wrapped it turned square or
tall (633 × 458 at 1280, 424 × 436 at 1024, 338 × 458 at 820) and cropped the people at its sides. Now: **over 1100px**
the box keeps its width but is never taller than the photo's 3:2 (`height:min(100%,33.333cqi)`: 640 × 427 at 1280,
580 × 387 at 1160, 720 × 474 at 1440, 960 × 474 at 1920); the long left fade stays (U27; a shorter fade was tried and
dropped for that rule) · **768–1100px** the photo is a 5:2 banner under the copy inside the page column (704 × 282 at
768, 960 × 384 at 1024), rounded, no side fade · phones still hide it (D11) · `sizes` gives the banner 100vw, position
60% 50%. The first save (58131e82) left the banner edge to edge: Elementor's `.elementor .elementor-widget:not(…):not(…)
figure{margin:0}` outranks `.mlt-page .mlt-hero__img`, so the banner margin is `!important` (6a595372; noted in
LUNCH-MOTHER-PAGE.md). Check (signed in): `check-page.py` OK; `kti.layoutAt` clean at 320 / 375 / 768 / 820 / 1024 /
1160 / 1280 / 1366 / 1440 / 1920; by eye at 820, 1024, 1160, 1280, 1440, 1920: all five people whole. Live 340
untouched. One-off (this page's hero; say "rule" to make the 3:2 cap and the mid-width banner the default for layout A
heroes).
**Follow-up (user, 2026-12-16: *"I noticed a rounded corner at the top right corner of the hero image. Remove it."*;
6a595372bd6400db → 54e0a09ada11dcc0):** the starter's `.mlt-page .mlt-img{border-radius:14px}` rounded every corner of
the hero photo; the left and foot fades hid three, the top-right showed. Over 1100px the side photo is now square
(`border-radius:0`); the 768–1100px banner keeps its rounded corners (a card inside the page column). Check: radius 0
at 1440 and 1920, 16px on the banner at 1024. Live 340 untouched. One-off. Columbia's hero (same builder, no override)
very likely has the same corner.
**Still open:** 1 stand-ins 8269 (hero) / 8202 / 8271 · 2 no topic list download · 3 the 3px foot line.

## Push 1 · 2026-12-16 (session *MP Lunch Talks · Push*)
User: *"Proceed with the next steps but skip photo session. Push when you can and remove the draft after. Send me the
link as well."* Read first: draft 11262 sha 54e0a09ada11dcc0 (= audit row 11; the idle *Tweaks 2* session had saved
nothing), live 340 rawSha b4ea74b2866b4359 (= the backup). `kti.push(11262, 340, …)` → live 340 sha **54e0a09ada11dcc0**,
flushed, template `elementor_header_footer`, no layout key missing. `kti.seoMeta(340)`: the draft's description (17 areas,
133 characters) and keyphrase "lunch talks in Costa Rica"; the live page keeps its title "Lunch Talks" and its own (empty)
Yoast title (prints "Lunch Talks - Knowles Training Institute Costa Rica"). Check logged out
(https://costarica.knowlesti.com/lunch-talks-in-costa-rica/): 1 H1, form 11249 + reCAPTCHA, no WPForms, only
contact@knowlesti.sg, og image = the hero, 3 stand-ins; `kti.layoutAt` clean at 320 / 375 / 768 / 1440 / 1920; 233 links:
114 Cloudflare 520/522 in the burst, all 200 one at a time. Then both pages read again (equal) and the draft moved to the
trash (not deleted permanently). Stage 4 skipped by the user: the stand-ins stay live.
