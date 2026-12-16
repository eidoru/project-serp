# Nigeria · Lunch mother page · review notes

Signed off: 2026-12-16 (user: "/motherpages-lunch Nigeria — signed off"; live 60, sha 4e907ebad3048168, already live: no push)
Settled at sign-off: 1 layout A as rebuilt in review (Tweaks 5–6: the lunch checklist's parts, Qatar's 17 areas in a section
of their own, Columbia's At a Glance with the 4 steps, Get in Touch with side card A) · 2 featured six: gone with layout A
(no featured section since Tweaks 5) · 3 form 11887, name kept · 4 download band dropped · 5 no starter copy:
`build-page.py` is the old leadership-based builder, kept for the record (the lunch starter stays layout A) · 6 drafts
11888 and 12243 stay in the trash (a permanent delete only on the user's word) · 7 every "say 'rule'" item of Tweaks 5–6
stays one-off (hero search, one-bar area control, 17 areas + 4 steps, vertical step cards) · 8 photos: hero IMG-01 =
final 11912; the facts band BG-02 = stand-in 8500 (skyline) until Stage 4 (optional) · 9 no prices · 10 Yoast description
"… 17 areas …", title and breadcrumb as the H1.

## Push 1 (2026-12-03) · draft 11888 → live 60, sha 17a657c97999b5f7

User: *"push the draft to the live page"* (`/motherpages-lunch Nigeria push`). Before: draft 17a657c97999b5f7 (= the last
audit row), live 60 content ffad01703aa4b5e7, modified 2026-11-13 (= the backup: nobody had changed it).
- `kti.push(11888, 60, …)`: live reads 17a657c97999b5f7; template `elementor_header_footer`, nothing missing in the
  layout; title "Lunch Talks in Nigeria", slug `lunch-talks-in-nigeria`, status and parent kept.
- **Fixed after the push:** the push's Elementor flush had filled live 60's empty Yoast title and breadcrumb with the
  draft's ("Lunch & Learn Talks in Nigeria"), against Q9. Put back to empty by `kti.seoMeta`; the meta description and
  keyphrase set the same way (Q9). Cause fixed in `kti-browser.js` (2026-12-03e, `shared/ideas.md` #56; the push guide
  says so).
- **Checks (logged out, the live URL):** `kti.report` at 320 / 375 / 768 and `kti.layoutAt` at 1440 / 1920 with the
  directory filters: no problems at any width. One H1, form 11887 with reCAPTCHA, no WPForms, no `<p>`/`<br>` added,
  10 FAQs closed, description 135 characters, og image = the hero stand-in, title "Lunch Talks in Nigeria - Knowles
  Training Institute Nigeria". Links: 235; the sweep met 117 × HTTP 520 (Cloudflare, many at once); fetched three at a
  time all 117 answer 200 with content.

**Still open** (default · where recorded): photos (stand-ins 8447 hero and 8446 CTA until Stage 4, on the user's word ·
`section-map.md` Q6) · the featured six, the form name, the "Top 33" band (as at Stage 2 · Q4, Q7, Q8) · the draft
11888: keep or drop (default: keep until the user says · `DOMAIN.md`) · after the sign-off: the starter builder.

## Tweaks 1 (2026-12-03) · draft 11888, sha bcfcc4e3e3c43462 → 17a657c97999b5f7

The list (user): *"1. Fix the look of the search field. 2. Can you propose an alternate look of mlt-dir? I'd like to see
a before and after preview image."*

1. **Search field fixed** (saved). The input carried only `mlt-q`, so the reference stylesheet's reset
   (`.kaf .kaf-sform input.kaf-q`: no border, transparent, full height) missed it and Astra's input style drew a grey
   2px-cornered box with its own border inside the rounded search bar. Now `class="kaf-q mlt-q"` (the leadership and
   corporate pages already use `kaf-q`); `build-page.py` too. One-off (a slip in this builder).
2. **Alternate directory look: proposed, not saved** (the user asked for a before/after image, so this round did it in
   the page tab, DOM only, instead of options on the draft). *"The lunch menu":* the chips, tiles and pager sit in one
   white panel (22px corners, soft shadow); the chips sit on a **midnight bar** (glass chips, the chosen one sunflower);
   the tiles become **talk lines** without boxes, dashed rules between them: a tinted rounded square with a talk-bubble
   icon in the area colour, area label, name, and a round arrow on the right that fills tangerine on hover; the pager
   becomes the panel's cream footer. Same JS, the same 12 a page at 3 columns; the panel is ~130px shorter at 1440.
   Not yet done: per-area icons (one bubble icon for all now), the last row's dashed rule, the phone and tablet widths.
   If picked, the CSS below goes into the builder's `OWN` layer and the draft by `kti.edit`:
   ```css
   .mlt-page .mlt-dir{margin-top:10px;background:#fff;border:1px solid #F1DFD2;border-radius:22px;overflow:hidden;box-shadow:0 28px 50px -40px rgba(27,36,64,.5)}
   .mlt-page .mlt-dir .mlt-chips{margin:0;padding:16px 22px;gap:8px;background:#1B2440 radial-gradient(circle at 100% 0,rgba(200,70,27,.38),transparent 42%)}
   .mlt-page .mlt-dir .mlt-chip{background:rgba(255,255,255,.07);border-color:rgba(255,255,255,.16);color:#fff}
   .mlt-page .mlt-dir .mlt-chip b{color:rgba(255,255,255,.7)}
   .mlt-page .mlt-dir .mlt-chip i{box-shadow:0 0 0 2px rgba(255,255,255,.85)}
   .mlt-page .mlt-dir .mlt-chip:hover{border-color:#FFC043}
   .mlt-page .mlt-dir .mlt-chip.is-on{background:#FFC043;border-color:#FFC043;color:#1B2440}
   .mlt-page .mlt-dir .mlt-chip.is-on b{color:#1B2440}
   .mlt-page .mlt-dir .mlt-chip.is-on i{box-shadow:0 0 0 2px #1B2440}
   .mlt-page .mlt-dir .mlt-tiles{--th:92px;gap:0 34px;padding:10px 28px 6px}
   .mlt-page .mlt-dir .mlt-tiles.is-full{min-height:calc(var(--rows)*var(--th) + 16px)}
   .mlt-page .mlt-dir .mlt-tile{justify-content:center;padding:10px 46px 10px 62px;border:0;border-bottom:1px dashed #EAD3C3;border-radius:0;background:transparent;overflow:visible}
   .mlt-page .mlt-dir .mlt-tile::before{left:0;top:50%;bottom:auto;width:46px;height:46px;margin-top:-23px;border-radius:14px;background:color-mix(in srgb,var(--c) 13%,#fff)}
   .mlt-page .mlt-dir .mlt-tile::after{content:"";position:absolute;left:12px;top:50%;width:22px;height:22px;margin-top:-11px;background:var(--c);-webkit-mask:ICON center/contain no-repeat;mask:ICON center/contain no-repeat}
   .mlt-page .mlt-dir .mlt-tile:hover{transform:none;box-shadow:none;border-color:#EAD3C3}
   .mlt-page .mlt-dir .mlt-tile:hover b{color:#B93E14}
   .mlt-page .mlt-dir .mlt-tile b{margin-top:3px;font-size:15.5px;transition:color .2s}
   .mlt-page .mlt-dir .mlt-tile em{position:absolute;right:0;top:50%;width:34px;height:34px;margin:-17px 0 0;padding:0;gap:0;justify-content:center;border-radius:50%;font-size:0;background:#FDEEE3;color:#B93E14;transition:background .2s,color .2s}
   .mlt-page .mlt-dir .mlt-tile:hover em{background:#C8461B;color:#fff}
   .mlt-page .mlt-dir .mlt-pg{margin:0;padding:14px 28px;background:#FFF8F2;border-top:1px solid #F1DFD2}
   .mlt-page .mlt-dir .mlt-empty{margin:14px 28px}
   ```
   `ICON` = `url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M21 11.5a8.4 8.4 0 0 1-9 8.4 8.5 8.5 0 0 1-3.8-.9L3 20l1.1-4.6A8.4 8.4 0 0 1 3 11.5 8.5 8.5 0 0 1 12 3a8.4 8.4 0 0 1 9 8.5z'/%3E%3Cpath d='M8 10h8M8 14h5'/%3E%3C/svg%3E")`

**Follow-up (same day):** the user did not like the lunch menu (*"I don't like it. Suggest more."*). Three more looks,
again DOM only in the page tab, shown in one comparison image (now · A · B · C at 1440); nothing saved:
- **A · Colour blocks:** tiles tinted in their area colour (no border, 18px corners), the area as a white pill, a round
  arrow in the area colour at the bottom right; the chips become one row of underlined tabs (12.5px to fit all 11 at
  1440: tight; on smaller widths the row scrolls sideways).
- **B · Lunch tickets:** each tile a ticket: a 58px stub in the area colour with a white talk-bubble icon, a dashed
  perforation with two notches, the text on white; chips tinted in their own area colour, the chosen one filled.
- **C · Midnight board:** the whole directory on a midnight panel (the hero's colour): glass tiles with a 3px area-colour
  top line, white names, sunflower "View talk", tangerine for the chosen chip; the pager in white.
Each is only CSS on top of the current layer (same markup, JS, 12 a page). Phone and tablet widths are not drawn yet.
```css
/* A */
.mlt-page .mlt-dir .mlt-chips{flex-wrap:nowrap;gap:0 10px;justify-content:space-between;margin:0 0 22px;padding:0;border-bottom:2px solid #F1DFD2;overflow-x:auto;scrollbar-width:none}
.mlt-page .mlt-dir .mlt-chips>li{flex:0 0 auto}
.mlt-page .mlt-dir .mlt-chip{padding:10px 0 12px;font-size:12.5px;margin-bottom:-2px;border:0;border-bottom:3px solid transparent;border-radius:0;background:none;color:#6B6470;white-space:nowrap}
.mlt-page .mlt-dir .mlt-chip i{display:none}
.mlt-page .mlt-dir .mlt-chip:hover{transform:none;color:#1B2440;border-bottom-color:#F1DFD2}
.mlt-page .mlt-dir .mlt-chip.is-on{background:none;color:#1B2440;border-bottom-color:#C8461B}
.mlt-page .mlt-dir .mlt-chip.is-on b{color:#B93E14}
.mlt-page .mlt-dir .mlt-tiles{gap:16px}
.mlt-page .mlt-dir .mlt-tile{padding:16px 20px;border:0;border-radius:18px;background:color-mix(in srgb,var(--c) 9%,#fff)}
.mlt-page .mlt-dir .mlt-tile::before{display:none}
.mlt-page .mlt-dir .mlt-tile__ar{align-self:flex-start;padding:4px 10px;border-radius:999px;background:#fff;box-shadow:0 1px 0 color-mix(in srgb,var(--c) 20%,#fff)}
.mlt-page .mlt-dir .mlt-tile b{margin-top:10px;padding-right:40px}
.mlt-page .mlt-dir .mlt-tile em{position:absolute;right:16px;bottom:16px;width:34px;height:34px;padding:0;gap:0;justify-content:center;border-radius:50%;font-size:0;background:var(--c);color:#fff}
.mlt-page .mlt-dir .mlt-tile:hover{border-color:transparent;box-shadow:0 18px 30px -22px color-mix(in srgb,var(--c) 75%,transparent)}
/* B (WICON = ICON above with stroke='white') */
.mlt-page .mlt-dir .mlt-chip{border-color:transparent;border-radius:10px;background:color-mix(in srgb,var(--c,#1B2440) 11%,#fff);color:#1B2440}
.mlt-page .mlt-dir .mlt-chip[data-area=all]{background:#F3ECE6}
.mlt-page .mlt-dir .mlt-chip i{display:none}
.mlt-page .mlt-dir .mlt-chip b{color:#1B2440;opacity:.6}
.mlt-page .mlt-dir .mlt-chip:hover{border-color:var(--c,#1B2440)}
.mlt-page .mlt-dir .mlt-chip.is-on{background:var(--c,#1B2440);border-color:var(--c,#1B2440);color:#fff}
.mlt-page .mlt-dir .mlt-chip.is-on b{color:#fff;opacity:.85}
.mlt-page .mlt-dir .mlt-chip[data-area=all].is-on{background:#1B2440}
.mlt-page .mlt-dir .mlt-tile{padding:14px 18px 14px 80px;border:1px solid #F1DFD2;border-radius:14px;-webkit-mask:radial-gradient(circle 9px at 58px 0,#0000 97%,#000) top/100% 51% no-repeat,radial-gradient(circle 9px at 58px 100%,#0000 97%,#000) bottom/100% 51% no-repeat;mask:radial-gradient(circle 9px at 58px 0,#0000 97%,#000) top/100% 51% no-repeat,radial-gradient(circle 9px at 58px 100%,#0000 97%,#000) bottom/100% 51% no-repeat}
.mlt-page .mlt-dir .mlt-tile::before{width:58px;background:WICON center/26px no-repeat,var(--c)}
.mlt-page .mlt-dir .mlt-tile::after{content:"";position:absolute;left:58px;top:12px;bottom:12px;border-left:2px dashed #EAD3C3}
.mlt-page .mlt-dir .mlt-tile:hover{transform:translateY(-3px) rotate(-.4deg)}
/* C */
.mlt-page .mlt-dir{padding:26px 28px 20px;border-radius:24px;background:#1B2440 radial-gradient(circle at 100% 0,rgba(200,70,27,.30),transparent 40%)}
.mlt-page .mlt-dir .mlt-chip{background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.18);color:#fff}
.mlt-page .mlt-dir .mlt-chip b{color:rgba(255,255,255,.7)}
.mlt-page .mlt-dir .mlt-chip i{box-shadow:0 0 0 2px rgba(255,255,255,.8)}
.mlt-page .mlt-dir .mlt-chip:hover{border-color:#FFC043}
.mlt-page .mlt-dir .mlt-chip.is-on{background:#C8461B;border-color:#C8461B;color:#fff}
.mlt-page .mlt-dir .mlt-chip.is-on b{color:#FFC043}
.mlt-page .mlt-dir .mlt-tile{border-color:rgba(255,255,255,.1);background:rgba(255,255,255,.05)}
.mlt-page .mlt-dir .mlt-tile::before{right:0;bottom:auto;width:auto;height:3px}
.mlt-page .mlt-dir .mlt-tile__ar{color:color-mix(in srgb,var(--c) 40%,#fff)}
.mlt-page .mlt-dir .mlt-tile b{color:#fff}
.mlt-page .mlt-dir .mlt-tile em{color:#FFC043}
.mlt-page .mlt-dir .mlt-tile:hover{background:rgba(255,255,255,.1);border-color:color-mix(in srgb,var(--c) 55%,#fff);box-shadow:none}
.mlt-page .mlt-dir .mlt-status{color:rgba(255,255,255,.75)} .mlt-page .mlt-dir .mlt-status b{color:#fff}
.mlt-page .mlt-dir .mlt-pgtxt{color:#fff}
.mlt-page .mlt-dir .mlt-pgprev,.mlt-page .mlt-dir .mlt-pgnext{background:transparent;border-color:rgba(255,255,255,.3);color:#fff}
.mlt-page .mlt-dir .mlt-empty{background:transparent;border-color:rgba(255,255,255,.3);color:#fff}
```

**Follow-up 2 (same day):** still no pick (user: *"I still don't have a choice. Can you suggest more? Perhaps a
different way of displaying mlt-chips so they don't look like chips?"*). Four ways to show the **area filter** that are
not chips, each with the current tiles (any of them goes with tiles A / B / C above), DOM only, one comparison image
(now · D · E · F · G at 1440); nothing saved. The leadership page's left-hand area list was ruled out (this page must not
share its layout).
- **D · Area cards:** a 6-column grid of small cards: a tinted square with an icon per area, the name, "40 talks";
  the chosen one midnight with a sunflower icon. Two rows at 1440 (one empty cell).
- **E · Colour bar:** one bar split by talk count (Communication widest), the name and count under each piece; a click
  thickens that piece and fades the rest. Doubles as "what we teach most". Narrow pieces wrap their names to 2 lines.
- **F · Word list:** "Browse by area", then the areas in large type with slashes between and the count raised; the
  chosen one gets a sunflower highlighter stroke.
- **G · Area dropdown:** the chips go; an "Area" menu sits beside a full-width search on a toolbar row under the
  heading. Most compact; the areas are no longer visible at a glance.
```css
/* D · area cards (+ one icon mask per chip: .mlt-chip[data-area=all|a1…a10]::after{mask:<svg>}; glyphs: all grid · a1 speech bubble · a2 flag · a3 clock · a4 heart · a5 bulb · a6 trend-up · a7 people · a8 bag · a9 shield · a10 briefcase) */
.mlt-page .mlt-dir .mlt-chips{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:10px;margin:0 0 22px}
.mlt-page .mlt-dir .mlt-chip{position:relative;width:100%;display:grid;grid-template-columns:40px minmax(0,1fr);grid-template-rows:auto auto;column-gap:12px;align-items:center;align-content:center;min-height:64px;padding:10px 12px;border:1px solid #F1DFD2;border-radius:14px;background:#fff;text-align:left;font-size:14px;line-height:1.2;white-space:normal}
.mlt-page .mlt-dir .mlt-chip i{display:none}
.mlt-page .mlt-dir .mlt-chip::before{content:"";grid-row:1/3;width:40px;height:40px;border-radius:12px;background:color-mix(in srgb,var(--c,#1B2440) 13%,#fff)}
.mlt-page .mlt-dir .mlt-chip::after{content:"";position:absolute;left:23px;top:50%;width:20px;height:20px;margin-top:-10px;background:var(--c,#1B2440)}
.mlt-page .mlt-dir .mlt-chip b{grid-column:2;font-size:12.5px;font-weight:600}
.mlt-page .mlt-dir .mlt-chip b::after{content:" talks"}
.mlt-page .mlt-dir .mlt-chip:hover{border-color:var(--c,#1B2440)}
.mlt-page .mlt-dir .mlt-chip.is-on{background:#1B2440;border-color:#1B2440;color:#fff}
.mlt-page .mlt-dir .mlt-chip.is-on::before{background:rgba(255,255,255,.12)}
.mlt-page .mlt-dir .mlt-chip.is-on::after{background:#FFC043}
.mlt-page .mlt-dir .mlt-chip.is-on b{color:#FFC043}
/* E · colour bar (each area li gets style="flex:<count> 1 0"; All is 92px) */
.mlt-page .mlt-dir .mlt-chips{flex-wrap:nowrap;gap:4px;align-items:stretch;margin:0 0 24px}
.mlt-page .mlt-dir .mlt-chips>li{display:flex;min-width:0}
.mlt-page .mlt-dir .mlt-chips>li:first-child{flex:0 0 92px}
.mlt-page .mlt-dir .mlt-chip{position:relative;width:100%;flex-direction:column;align-items:flex-start;gap:2px;padding:20px 4px 0 0;border:0;border-radius:0;background:none;color:#1B2440;font-size:12.5px;line-height:1.25;text-align:left;white-space:normal}
.mlt-page .mlt-dir .mlt-chip::before{content:"";position:absolute;left:0;right:0;top:2px;height:12px;background:var(--c,#1B2440);transition:height .2s,top .2s}
.mlt-page .mlt-dir .mlt-chips>li:first-child .mlt-chip::before{border-radius:7px 0 0 7px}
.mlt-page .mlt-dir .mlt-chips>li:last-child .mlt-chip::before{border-radius:0 7px 7px 0}
.mlt-page .mlt-dir .mlt-chip i{display:none}
.mlt-page .mlt-dir .mlt-chip b{font-size:12.5px;color:#6B6470}
.mlt-page .mlt-dir .mlt-chip:hover{transform:none;border:0}
.mlt-page .mlt-dir .mlt-chip:hover::before,.mlt-page .mlt-dir .mlt-chip.is-on::before{top:0;height:16px}
.mlt-page .mlt-dir .mlt-chip.is-on{background:none;color:#1B2440;text-decoration:underline 2px #C8461B;text-underline-offset:4px}
.mlt-page .mlt-dir .mlt-chip.is-on b{color:#B93E14}
.mlt-page .mlt-dir .mlt-chips:has(.is-on:not([data-area=all])) .mlt-chip:not(.is-on){opacity:.4}
/* F · word list */
.mlt-page .mlt-dir .mlt-chips{display:block;margin:0 0 22px;padding:16px 0 18px;border-top:1px solid #F1DFD2;border-bottom:1px solid #F1DFD2;line-height:1.75}
.mlt-page .mlt-dir .mlt-chips::before{content:"Browse by area";display:block;margin-bottom:4px;font:800 12px/1.4 Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#B93E14}
.mlt-page .mlt-dir .mlt-chips>li{display:inline}
.mlt-page .mlt-dir .mlt-chips>li+li::before{content:"/";margin:0 10px;color:#E2C9B8;font:400 22px/1 "Plus Jakarta Sans",sans-serif}
.mlt-page .mlt-dir .mlt-chip{display:inline;padding:0 3px;border:0;border-radius:0;background:none;font:800 21px/1.5 "Plus Jakarta Sans",Inter,sans-serif;color:#1B2440}
.mlt-page .mlt-dir .mlt-chip i{display:none}
.mlt-page .mlt-dir .mlt-chip b{margin-left:3px;font:700 13px Inter,sans-serif;color:#6B6470;vertical-align:super}
.mlt-page .mlt-dir .mlt-chip:hover{transform:none;color:#B93E14}
.mlt-page .mlt-dir .mlt-chip.is-on{color:#1B2440;background:linear-gradient(transparent 56%,#FFC043 56%,#FFC043 90%,transparent 90%)}
.mlt-page .mlt-dir .mlt-chip.is-on b{color:#B93E14}
/* G · area dropdown (new markup: <label class="alt-sel"><span>Area</span><select> one option per area "Name (n)" </select></label> first in .kaf-search; change → the chip's filter; the chips hidden) */
.mlt-page .mlt-dir .mlt-chips{display:none}
.mlt-page .kaf-headrow--search{flex-wrap:wrap}
.mlt-page .kaf-search.kaf-search{display:flex;gap:10px;align-items:center;flex:1 1 100%;width:100%;max-width:none;margin-top:4px}
.mlt-page .kaf-search .kaf-sform{flex:1 1 auto;width:auto}
.mlt-page .alt-sel{position:relative;flex:0 0 280px}
.mlt-page .alt-sel span{position:absolute;left:16px;top:9px;font:800 11px/1 Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#B93E14;pointer-events:none}
.mlt-page .alt-sel select{width:100%;height:56px;margin:0;padding:20px 40px 6px 15px;border:1px solid #E7DDD6;border-radius:12px;background:#fff CHEVRON right 14px center/18px no-repeat;box-shadow:0 10px 24px -18px rgba(29,39,78,.45);font:700 15px Inter,sans-serif;color:#1B2440;appearance:none;-webkit-appearance:none;cursor:pointer}
.mlt-page .alt-sel select:focus{outline:0;border-color:#B1370B;box-shadow:0 0 0 3px rgba(177,55,11,.18)}
```

**Follow-up 3 (same day): a redesign, not a re-skin.** User: *"None satisfy me. Can you suggest a redesign of the
directory look?"* So D–G and A–C (all skins of one idea: a filter row over a paged grid of tiles) are set aside.
Three new **structures**, built in the page tab from the real 231 talks and 10 areas (DOM only, nothing saved), in one
comparison image (now · 1 · 2 · 3 at 1440). The heading and search stay as they are in all three.
1. **Area mosaic:** 10 area cards, 5 × 2 (5px area-colour top line, tinted icon square, "40 TALKS", the area name, its
   first 3 talks in small grey lines, "See all 40 →"). A click marks the card and opens a **midnight panel** under the
   grid: icon, area name, "15 lunch talks, A to Z", Close, then every talk of the area as a link with a sunflower arrow
   in 3 columns. Areas first, talks second; no pager. Search would open a results panel the same way.
2. **A–Z index:** one white box: a midnight **jump bar** (#, A–Z; letters with no talk greyed, the current one
   sunflower), a cream **colour key** (dot + area name, a click shows only that area), then every talk as a plain link
   with an area-colour dot, grouped under big tangerine letters, 3 columns, scrolling inside the box (540px high). All
   231 talks are one scroll away; no cards, no pager.
3. **Area shelves:** one row per area: a tinted header block on the left (icon, name, "40 talks", "See all →") and a
   **sideways track** of that area's talks (cream cards, name + "View talk"), a fade and a midnight arrow on the right.
   4 areas show, then "Show all 10 areas". Browsing feels like a menu by course.
Each needs new markup and JS in `build-page.py` (the area and talk data are already in the builder), so a pick is
built properly there and saved with `kti.elPut` (never re-pasted over tweaks: only the directory part changes, by
`kti.edit`). Phone and tablet layouts are not drawn yet: 1 → cards 2 a row, the panel 1 column; 2 → one column,
the jump bar scrolls; 3 → the header above its track.

**Checks:** `kti.layoutAt` (signed in) at 375 / 768 / 1440 with the directory filters: no problems; the search input has
no border or fill of its own at every width.

**Still open** (default · where recorded): 1–6 as in Stage 2 below, plus 7. the directory look: keep the current one
settled: **keep the current directory** (user, 2026-12-03: *"None satisfy me still. Let's just keep the
current one."*). The lunch menu, skins A–G and redesigns 1–3 were all declined; their CSS and notes above stay for the
record only.

## Stage 2 · build (2026-12-03) · draft 11888, sha bcfcc4e3e3c43462

No mock-ups (user, 2026-12-03): the structure is the Nigeria leadership mother page, read at build time (`kti_mother.py`)
and recoloured to palette A (`recolour=theme`); the card layouts are this page's own layer; the sections and words are
`section-map.md` (approved 2026-12-03, every default). So there is no slice-by-slice comparison: the page was checked by
the report, by hand and side by side with the leadership page.

**Checks** (draft preview, signed in): `kti.report` / `kti.layoutAt` at 320 / 375 / 768 / 1440 / 1920 with the directory
filters (`.mlt-chip` → `.mlt-tiles > li`): one H1 "Lunch & Learn Talks in Nigeria", form 11887 with reCAPTCHA, no
`<p>`/`<br>` added, Yoast title + description printed (135 chars), og image = the hero stand-in, 10 FAQs all closed, no
sideways scroll, nothing too wide, no spill / dead space / formSide / textStarts / uneven rows / filterSizes, no text
under 12px. By hand (1440): the Well-being chip shows its 18 talks on 2 pages; a search for "negotiation" with
Well-being chosen goes back to All and finds Negotiation Skills and Win-Win Negotiation (Communication); All's last page
reads "Page 20 of 20" with 3 tiles (Writing Meeting Agendas · Writing Proposals · Writing Reports); a nonsense search
shows the empty message, its reset brings back all 231; the first featured card opens Presentation Skills in a new tab.
Every tile keeps 124px in every view. Links: 235/235 page links answer 200 with content, fetched three at a time.

**Side by side with the leadership page (1440):** the same structure (photo hero with the H1 on two lines, four fact
chips, section heads, featured row of six, FAQ in two columns, enquiry card beside a deep panel, the same map), no shared
colour: midnight `#1B2440` / tangerine `#C8461B` / sunflower `#FFC043` on warm cream against the leadership deep green and
amber on pale green (the build refuses if `#034836`, `#065c40`, `#0b5640`, `#e3a21a` or `#f9fbfa` reach the CSS). Own
card layouts: featured cards with the strip on top (the leadership cards have it on the left), the chip + tile directory
(the leadership page has an area list and a numbered list), round-icon benefit and tailored cards, the CTA chip row.

**Fixed during the build** (one save, audit row 2):
- The enquiry panel's "What happens next" list (`ol.mlt-next`, from the leadership layer) was drawn as 42px circles: the
  directory pager's button used the same class → pager buttons renamed `.mlt-pgprev` / `.mlt-pgnext` (`DESIGN.md`).
- 768: a benefit title on two lines started its line 22px lower (textStarts) → titles keep two lines' height on tablets.
- Area labels and the "Standard" mark were 11.5px → 12px. FAQs carry `mlt-faq` too, so the report counts them.

**Not a page fault:**
- The report's link sweep met 153 × HTTP 522 and one 520 (Cloudflare timeouts from fetching 236 links at once on this
  server); fetched three at a time, all 235 page links are fine. The 236th is Forminator's "edit form" link, shown only
  to a signed-in admin. `curl` from the shell gets HTTP 406 with the full page (the server's bot rule), so it proves
  nothing either way.

**Still open** (default · where recorded):
1. Push to live: only on the user's word; live hub 60 keeps its WordPress title "Lunch Talks in Nigeria", its slug and
   its (empty) Yoast title, and takes the draft's meta description and keyphrase (default · `section-map.md` Q9, Q12).
2. Photos: stand-ins 8447 (hero) and 8446 (CTA) stay until Stage 4, on the user's word (default · `section-map.md` Q6).
3. Featured six: Presentation Skills · Change Management · Time Management · Stress Management · Emotional Intelligence ·
   Customer Service (default · `section-map.md` Q4).
4. Form name "Lunch Talk Enquiry (Nigeria)", the same as the old form 8530 (default: keep · `section-map.md` Q7).
5. The "Top 33" download band: dropped until the user supplies the PDF (default · `section-map.md` Q8).
6. After the sign-off: copy `build-page.py` to `products/motherpages-lunch/tools/starter-build.py` (job guide → Stage 2).

## Stage 4 · Photos, part 1 (2026-12-03, session "Lunch Mother · 3 Photos")
Started on the user's word ("Let's start a photo session"), before a layout sign-off: no sign-off recorded. Draft 11888
and live 60 both at sha 17a657c97999b5f7 (pushed earlier the same day). Slots measured on live 60 logged out
(`kti.slotsAt`, same saved page): IMG-01 hero 0.51–1.96 (1440: 662×601), object-position 55% 40%; IMG-02 CTA 0.71–2.40
(1440: 662×490), 50% 40%; both masked from the left (clear from 60% of the slot) and hidden ≤767 px. Prompts: hero 3:2
2400×1600, CTA 16:9 2400×1350, faces kept in the clear part (`image-prompts.md`). `DOMAIN.md` → Photo style written.

**Still open** (default · where recorded):
1. Where the photos go: default **draft 11888 by `kti.finalPhotos`, then a second push to live 60 only on the user's
   "push to live"** (`shared/PIPELINE.md` → Stage 4: the draft while it exists). Say "put them on the live page" to save
   them on 60 instead.
2. Featured six (default · `section-map.md` Q4). 3. Form name, keep (Q7). 4. Download band, dropped (Q8).
5. After the sign-off: copy `build-page.py` to `products/motherpages-lunch/tools/starter-build.py`.

## Tweaks 2 (2026-12-03, session "Lunch Mother · Tweaks 2") · draft 11888, sha 17a657c97999b5f7 → 46e53475e46a0f73
1. *"In mobile, the directory list items when the header title wraps to 2 lines, the 2nd line barely displays."* Cause:
   phone tiles were a fixed 104px, but area label (16) + 5 + two name lines (40) + "View talk" (28) + padding/border (26)
   = 115px; the flex column shrank the name to 30px, so line 2 was half cut (13 of 231 names at 375, 47 at 320; tablets
   and desktop fine). Fix: phone tiles (`@container klw` ≤767) 118px, the name `flex-shrink:0`. Measured on the saved
   draft at 320 / 375 / 414 / 768 (one column, 118px, 0 names cut) and 1009 (2 columns, 124px, unchanged); the 8-tile
   phone page grows from 902 to 1014px. Builder changed the same way. **Draft only: live 60 still shows the cut names
   until "push to live".**
   Written: `DESIGN.md` (tile heights), `shared/ideas.md` #57 (`kti.layoutAt` should catch clipped text). One-off
   otherwise (say "rule" to make "fixed-height cards are sized from their content at every width" a rule).

## Push 2 (2026-12-03, user: "push to live") · draft 11888 sha 46e53475e46a0f73 → live 60
`kti.push` (live was 17a657c97999b5f7, the Push 1 sha): live reads 46e53475e46a0f73, template and Astra meta kept,
Elementor flushed, Yoast untouched (title still "Lunch Talks in Nigeria - Knowles Training Institute Nigeria",
description 135). `kti.report` logged out: 1 H1, form 11887, reCAPTCHA, contact@knowlesti.sg, layout clean at 320 / 375 /
768; the pane was hidden, so 1440 / 1920 ran at 1009 (`.mlt-reqf li` dead space 42px and `.klw-g3` text start 22px
flagged there, parts this push did not change). 98 talk links answered 522 (Cloudflare timeout under the burst); re-checked one by
one: all 98 answer 200, so 235/235.

## Stage 4 · Photos, part 2 (2026-12-03, session "Lunch Mother · 3 Photos (part 2)") · draft 11888, sha 46e53475e46a0f73 → 1277122e2b4aa45c
User: "images are uploaded". `check-photos.py`: both files named, `.webp`, exact sizes (one unrelated error: a stray
`countries/Taiwan/map/taiwan-map-preview.png` from 2026-12-01, left alone). Uploads found once each: hero **11912**
(2400×1600), CTA **11913** (2400×1350). One `kti.finalPhotos` call on the draft (key
`nigeria-motherpages-lunch-images`): IMG-01 and IMG-02 swapped, Media Library alt text set, featured image 11912,
0 stand-ins left, Elementor flushed. **Draft only: live 60 still shows stand-ins 8447 / 8446 until "push to live".**
Final check, `kti.report` on the preview (signed in), 320 / 375 / 768 / 1440 / 1920 (the pane was visible: real wide
widths): 1 H1, SEO title = H1, 10 FAQs all closed, form 11887 with reCAPTCHA, contact@knowlesti.sg only, meta 135,
`ogIsHero` (og:image = the hero webp), 0 stand-ins / placeholders / bad words, layout clean at every width, both photos
load (hidden ≤767 as designed; 1440 slots 662×601 and 662×490). Looked at both bands at 1440: the faces sit in the clear
right part, the fade covers only blurred office. Links: the sweep met 200 × Cloudflare 522 again;
re-checked from the shell 3 at a time (every link of the hub page, both webp files): all 200 with content, 0 dead
(`shared/ideas.md` #58). The extra 236th link on the preview is the admin bar's, signed in only.

**Still open** (default · where recorded):
1. Push to live: draft 11888 sha 1277122e2b4aa45c → live 60 (`expectLive` 46e53475e46a0f73) only on the user's "push to
   live"; the push carries the featured image; then Status `done` (default · `shared/PIPELINE.md` → Stage 4).
2. Layout sign-off: none recorded yet; a sign-off settles 3–5 below (default · `PIPELINE.md` → Sessions).
3. Featured six (default · `section-map.md` Q4). 4. Form name, keep (Q7). 5. Download band, dropped (Q8).
6. After the sign-off: copy `build-page.py` to `products/motherpages-lunch/tools/starter-build.py`.

## Push 3 (2026-12-03, user: "Push to live") · draft 11888 sha 1277122e2b4aa45c → live 60
`kti.push` (`expectLive` 46e53475e46a0f73, the Push 2 sha): live reads 1277122e2b4aa45c, featured image 11912, template
`elementor_header_footer`, title "Lunch Talks in Nigeria" and slug kept, Elementor flushed, Yoast untouched. `kti.report`
logged out at 320 / 375 / 768 / 1440 / 1920: 1 H1, 10 FAQs closed, form 11887 with reCAPTCHA, contact@knowlesti.sg,
meta 135, `ogIsHero`, 0 stand-ins, layout clean at every width, both photos load. The sweep met 216 × 522; every link of
the public page re-checked from the shell, 3 at a time: all 200 with content. Status **done 2026-12-03**.

**Still open** (default · where recorded):
1. Layout sign-off: none recorded; a sign-off settles 2–4 below (default · `PIPELINE.md` → Sessions).
2. Featured six (default · `section-map.md` Q4). 3. Form name, keep (Q7). 4. Download band, dropped (Q8).
5. After the sign-off: copy `build-page.py` to `products/motherpages-lunch/tools/starter-build.py`.
6. Draft 11888 stays the working copy for later tweaks; trash it only on the user's word.

## Yoast check and draft dropped (2026-12-03, after Push 3)
- User: "Can you check the Yoast SEO?" Live 60, logged out: keyphrase, meta description (135), canonical, index/follow,
  og/X image = the hero (2400×1600) and the sitemap entry were right; the title and breadcrumb printed the WordPress title
  "Lunch Talks in Nigeria" (Q9 default: Yoast fields kept empty at the push). User: "Yes, match the H1" →
  `kti.seoMeta(60)`: title `Lunch & Learn Talks in Nigeria %%sep%% %%sitename%%`, breadcrumb "Lunch & Learn Talks in
  Nigeria"; read back from the public page (title, og:title, schema WebPage and BreadcrumbList). Content sha unchanged.
  Q9 is settled: the H1 wins. The Yoast scores in wp-admin stay 0 / 30 (Yoast scores only in the editor; not public).
- User: "delete the draft page" → draft 11888 moved to the **trash** (restorable; a permanent delete only on the user's
  word). Later tweak rounds edit live 60 (`job.py` follows the *Draft post ID* row).

**Still open** (default · where recorded):
1. Layout sign-off: none recorded; a sign-off settles 2–4 below (default · `PIPELINE.md` → Sessions).
2. Featured six (default · `section-map.md` Q4). 3. Form name, keep (Q7). 4. Download band, dropped (Q8).
5. After the sign-off: copy `build-page.py` to `products/motherpages-lunch/tools/starter-build.py`.
6. Draft 11888 in the trash: empty it only on the user's word.

## All mother pages · Tweaks 1 (2026-12-04) · live 60, sha 77f4b34ceedb6f8f

User (`/all-motherpages Nigeria tweaks`): *"Remove the breadcrumbs on all mother pages."*
| # | Section | The user | Done |
|---|---|---|---|
| 1 | hero | Remove the breadcrumbs on all mother pages | the in-hero breadcrumb (`nav.kaf-bc`, Home › … › the H1) and its CSS block removed; the copy's top padding 22 → 50px (22 + the 28px crumb), so the hero keeps its height and the H1 its place (tried in the page first: hero 628 = 628px, H1 110 → 111px at 1440). The theme prints no other breadcrumb; Yoast's BreadcrumbList schema (not shown) stays |

- **Saved** by one `kti.edit` on the live page (1277122e2b4aa45c → 77f4b34ceedb6f8f), flushed (`kti.elFlush`); the three builders changed the same way
  (the markup in each builder, the 50px rule once in the leadership builder's `NG` layer, read by the other two).
- **Report** (logged out, 320 / 375 / 768 / 1440 / 1920): clean at all 5 widths. Form 11887, reCAPTCHA, no WPForms, one H1, links 0 bad.
- **Where the lesson went:** this site's three mother pages → the builders and `DESIGN.md`. Not a rule: the product
  checklists still list a hero breadcrumb for new domains (say "rule" to drop it there and in the starters).

### All mother pages · Tweaks 1 · follow-up (2026-12-04, same session) · sha e0e538ac1a539b56
User: *"can you reduce the padding above the heading block in all Nigeria pages? I think it's too big of a padding."*
- The copy's top padding 50 → **16px**: the eyebrow sits 40px from the hero top (was 74), close to the 30px under the fact
  chips; the hero 34px shorter at 1440 (602 → 568px). Tried in the page first, then one `kti.edit`
  (77f4b34ceedb6f8f → e0e538ac1a539b56), flushed. Leadership builder rule changed to match.
- User, same message: *"Don't include hero breadcrumbs for new countries. Leave Yoast's hidden breadcrumb listing … alone.
  Add them as a rule."* → `shared/rules/design-rules.md` U36; the mother page checklists and both starters.
- **Layout check** (`kti.layoutAt`, logged out, 320 / 375 / 768 / 1440 / 1920): clean at all 5 widths.

## All mother pages · Tweaks 2 (2026-12-04) · live 60, sha 919690e3441388a9

User (`/all-motherpages Nigeria tweaks`): *"Can you restructure the mother pages? It seems we did not follow the template's order of sections. If there are missing sections we did not include in the templates, please include them for all the web pages. If you have any questions about major changes, let me know."*
Asked up front (the user invited questions on major changes), answered: **mock-up order 01–21** on all three pages · the enquiry form **after the CTA band** (FAQ → CTA → enquiry → footer) · **add all 11 missing sections** (corporate 4, lunch 7) · **remove** the sections the mock-ups do not have (the logo strip "Organisations we have trained" on all three, the corporate category cards, the lunch benefit cards).

| # | Section | The user | Done |
|---|---|---|---|
| 1 | order | follow the mock-up's order | the leadership mock-up numbers: topics = 05, how a talk runs = 12 (delivery), tailored = 14 (standard vs customised); tailored now on white, testimonials on cream, so the backgrounds alternate as the leadership page |
| 2 | missing sections | add them | **07 Compare popular talks** (Active Listening · Building Resilience · Critical Thinking · Change Management, four areas; rows Area · When to choose · Main purpose · Best for) · **08 Lunch talk journey** (Start · Discuss · Try · Repeat · Embed + 6 outcomes) · **09 Skills & capabilities** (6 cards tagged with their talk area, + the band → the directory) · **10 Workplace applications** (6 functions × 4 lines + "Discuss your use cases") · **15 Expert facilitators** (6 criteria + band) · **17 Lunch talks in practice** (3 example programmes naming real talks, said to be illustrations, no results) · **18 Insights** (5 idea cards). Leadership parts in this page's theme (palette A) |
| 3 | benefit cards, logo strip | (answer: remove) | "Why organisations run lunch talks" removed (`ben()` kept: the tailored cards use it); the logo strip removed |

- **Before the change:** each builder's output diffed against the live page (`kti.html`, pulled through the bridge): the same page but for the Tweaks 1 breadcrumb CSS (the live page has the block cut, the builder an override: same rendering) and, on the lunch page, the final photos (11912, 11913), which its builder did not have yet: added to `PHOTOS` with their alt text. So a whole rebuild lost no tweak.
- **Saved** by `kti.elPut` of the rebuilt page on live 60 (e0e538ac1a539b56 → 60a01030b4e0920c), flushed; then a second `kti.elPut` (60a01030b4e0920c → 919690e3441388a9) after the visual check: two practice card titles shortened to one line ("A monthly well-being series", "Shorter, sharper meetings"). Template, Astra meta and the html · shortcode · html widgets checked (`layoutMissing` none).
- **Report** (`kti.layoutAt`, logged out, 5 widths): clean at all 5. New sections checked at 1440: practice rows equal (101px), insight titles all 2 lines, facilitator cards equal.
- **Check** (`kti.check`, logged out): one H1, FAQs closed, form 11887 with reCAPTCHA, no WPForms, no duplicate ids, 234 links, 0 bad.
- **Where the lesson went:** this site's three mother pages → the builders (`ORDER`, sections) and `DESIGN.md`. Not a rule yet: the product checklists and the starters keep the Afghanistan order and their own section sets (say "rule" to make the mock-up order and the 21 sections the default of every mother page, checklists and starters).
- **Made a rule** (user, same day: *"The mock-up order and 21 sections are based on the templates. So for new countries, always follow their respective mock-up's section order."*): `shared/rules/fidelity.md` → Section order (every product); `shared/PIPELINE.md` Stage 1 (section map in the mock-ups' order); the three mother page checklists (rows in mock-up order, the new sections, no logo strip / category / benefit cards); `LEADERSHIP-PAGE.md`, `CORPORATE-PAGE.md`, `LUNCH-MOTHER-PAGE.md`; the leadership and corporate starters (both build Nigeria's pages; the lunch product has no starter yet: a new domain copies Nigeria's builder).

## All mother pages · Tweaks 3 (2026-12-04) · live 60, sha 786def7284ba9db2

User (`/all-motherpages Nigeria tweaks`): *"Can you see the "Available course: ..." at the bottom of the section? I want you to add that back to our Nigeria mother pages."* (with a screenshot of the line under the what-is fact strip: book icon, bold italic, underlined, centred)
| # | Section | The user | Done |
|---|---|---|---|
| 1 | what | add the "Available courses: …" line back | **"Available talks: 231 lunch talks across 10 topic areas"** under the six-fact strip, centred, linking to the topic directory (`#mlt-topics`): the leadership book icon, Plus Jakarta Sans 700 italic, navy text, a 2px green underline (the lunch page: midnight + teal, by its theme); 17px, 15.5px and left-aligned on phones. The count is computed by the builder. |

- **Saved** by one `kti.edit` on live 60 (919690e3441388a9 → 786def7284ba9db2; the line + its CSS after the hero copy rule), flushed (`kti.elFlush`: content, template, `site-post-title` put back). The saved page = this builder's output byte for byte (same sha).
- **Report** (`kti.layoutAt`, logged out, 320 / 375 / 768 / 1440 / 1920): clean at all 5. Looked at 1280 (leadership, as the screenshot) and 375 (corporate: two lines, no sideways scroll).
- **Check** (`kti.check`, logged out): one H1, FAQs closed, form 11887 with reCAPTCHA, no WPForms, no duplicate ids, 234 links, 0 bad.
- **Where the lesson went:** the line's CSS once in the leadership builder's `NG` layer (`.ml-page .klw-avail`, read by the other two), the markup in each builder; `DESIGN.md`. Not a rule: the starters and checklists don't have the line (say "rule" to add it there for new domains).

## Lunch Mother · Tweaks 3 (2026-12-04) · live 60, sha 4146fc3378cb245d

User (`/motherpages-lunch Nigeria tweaks`): *"Fix the pagination in the topic directory because it is inconsistent. The All topics use a Page 1 of N while other categories use the pagination dots. Also, the pagination dots seem to have no margin. Make sure all topics use dots instead."*

| # | The user | Done |
|---|---|---|
| 1 | All: "Page 1 of N", the areas: dots → dots everywhere | dots on every view: at most 9 at a time, a window that slides with the page (the current dot in the middle), the end dots smaller (6px, .7) when more pages lie beyond; each dot labelled "Page n of N". All = 20 pages at 1440, 29 on phones |
| 2 | the dots have no margin | the leadership layer's `.mlt-dots{gap:0!important}` (its dots are spaced by padding) beat this page's 6px gap → `.mlt-pg .mlt-dots{gap:6px!important}` |

- The page's sha was **786def7284ba9db2**, not the last logged 919690e3441388a9: the *All mother pages · Tweaks 3* session (running at the same time) had saved since. Worked from that.
- Tried in the page tab, then one `kti.edit` on live 60 (786def7284ba9db2 → 4146fc3378cb245d), flushed.
- **Check** (logged in, 1440 and 375): All shows 9 dots (pages 1–9 → slides to 12–20 at the end, next disabled on the last), Communication 4 dots, back to All 9; gap 6px; at 375 the pager fits (dots 146px, no sideways scroll).
- **Where the lesson went:** a product default (the guide said "Page n of N" beyond 9 pages) → `LUNCH-MOTHER-PAGE.md` § talks, the checklist row 5, the starter (`tools/starter-build.py`), this builder, `DESIGN.md`.


## All mother pages · Tweaks 4 (2026-12-04) · live 60, sha 7b33df75cbee900b

User (`/all-motherpages Nigeria tweaks`): *"Remove all enquiry sections. Change the button labels in the hero sections: Browse All Courses, Help Me Choose a Course/Talk"*
| # | Section | The user | Done |
|---|---|---|---|
| 1 | enquiry | remove all enquiry sections | the enquiry section (form 11887 with its panel: facts, “What happens next”, contacts) is gone: the page ends FAQ → CTA band → site footer. The page is now **one HTML widget** (no shortcode widget, no markers); the form's CSS and the “+234” dial-code script went with it. Every link that pointed at it now opens the site's **Contact page** (`/contact/`, new tab): the CTA band “Request a proposal”, the 5 recommendation / series / format / use-case / facilitator bands. FAQ “How do we book a lunch talk?”: “with the form on this page” → “through our Contact page”. Form 11887 stays in Forminator (not deleted) |
| 2 | hero | buttons “Browse All Courses”, “Help Me Choose a Course/Talk” | **“Browse All Talks”** (was “Browse all 231 topics”, same target) · **“Help Me Choose a Talk”** (was “Request a proposal”) → the Contact page |

- **Also corrected by the rebuild:** the live page's hero and CTA photo fades started on the leadership greens (`rgb(4,66,47)`, `rgb(7,98,71)`); the builder's midnight stops (`rgb(19,26,51)`, `rgb(29,38,76)`) are now on the page. Nothing else differed between the builder and the live page.
- **Saved** by `kti.elPut` of the rebuilt page on live 60 (4146fc3378cb245d → 7b33df75cbee900b), flushed; template `elementor_header_footer`, Astra meta in step (`layoutMissing` none).
- **Report** (`kti.layoutAt`, logged out, 320 / 375 / 768 / 1440 / 1920): clean at all 5 widths (topic filter check on).
- **Check** (`kti.check`, logged out): one H1, 10 FAQs closed, no form, no reCAPTCHA, no WPForms, no duplicate ids, 235 links, 0 bad.
- **Where the lesson went:** this site's three mother pages → the builders (the enquiry CSS left the leadership `NG` layer once) and `DESIGN.md`; `DOMAIN.md` → *Enquiry form ID* = none; `shared/tools/job.py` reads a “none” form row as no form. Not a rule: new domains still get the enquiry section (say "rule" to drop it from the checklists and starters).

## Tweaks 4 (2026-12-04) · live 60, sha 821d83168c2eac07

User (`/motherpages-lunch Nigeria tweaks`): *"Make sure the check list in the Outcomes card in Lunch talk journey fills the whitespace."*
| # | Section | The user | Done |
|---|---|---|---|
| 1 | journey | the Outcomes checklist fills the card's white space | At ≥ 1101px the card stretches to the 5 steps' height (450px at 1920) but the list stopped ~50px short. Now the card is a flex column, the list takes the rest of its height, and each row gets an equal share of the extra space with its tick and text centred (rows 49 / 72px, was 42 / 65), so the last row ends at the card's padding. Stacked (≤ 1100px) nothing changes: the card is as tall as its list |

- **Saved** by one `kti.edit` on live 60 (7b33df75cbee900b → 821d83168c2eac07), flushed; template and Astra meta put back (`layoutMissing` none).
- **Report** (`kti.report`, logged out, 320 / 375 / 768 / 1440 / 1920): layout clean at all 5 widths (topic filter check on); one H1, 10 FAQs closed, no form, no duplicate ids.
- **Where the lesson went:** the rule is in this page's builder (`OWN` layer) and in the lunch starter (`products/motherpages-lunch/tools/starter-build.py`), so new lunch mother pages get it. Not added to the leadership pages (their Outcomes card has the same gap; say so if you want it there too).
- **Follow-up (user: "Yes, leadership too"):** the same rule on the Nigeria leadership hub (live 5739, sha 0f513441b4507c33), its builder and the leadership starter; logged in that page's files.

## Tweaks 5 (2026-12-16) · new draft 12243, sha 82f625869e9d4a39 · live 60 unchanged (821d83168c2eac07)

User (`/motherpages-lunch Nigeria`): *"The webpage still follows the outdated sectionings. Apply the new one."*
| # | Section | The user | Done |
|---|---|---|---|
| 1 | whole page | the new sectioning, not the outdated one | The page leaves the leadership-based structure (21 sections, `rules/lunch-mother-checklist-v1.md`) for the lunch mock-ups' parts (`rules/lunch-mother-checklist.md`) in the signed-off **layout A** (Mauritius → Czech Republic → Greece): **hero** (pill, H1, tagline, intro, search with suggestions, two buttons, three fact chips, photo) with the **8 area cards** under it · **the library** (search card, area filters, four-column talk cards, numbered pages) · **help cards** (3) · **facts band** ("At a Glance": 6 facts + the 8 areas) · the site footer. Nigeria has no lunch mock-ups, so the layout is Czech Republic live 86 as saved (b9fb3f31, the same talk set), converted by `from-czech.py` into **this page's theme A** (midnight, tangerine, sunflower, warm cream; Plus Jakarta Sans + Inter) |

- **Kept from Nigeria's own decisions:** no enquiry section (user, 2026-12-04): *Get in Touch* and its form are left out, the help cards, the hero's second button and the search's "Ask us about this topic" open `/contact/` in a new tab; hero buttons **Browse All Talks** · **Help Me Choose a Talk**. One HTML widget, no form (`check-page.py --no-form` OK).
- **Talks:** all 231 of Nigeria's hub, linked by name (5 UK spellings: Centre ×2, Behaviour, Organisational, "but"); Czech's *Managing Workplace Anxiety* is not on Nigeria's hub and is left out. **Areas:** the layout's 8 (Czech Republic's grouping of the same talks; Mindset & Well-being 37). Nigeria's 10 areas stay in `talk-catalogue.md`.
- **Figures:** only Nigeria's published ones: 231 talks · 60 minutes, longer on request · onsite or live online · 34 cities across Nigeria (the hub's list) · "Tailoring: examples from your workplace" in place of Czech's "500+ organisations" (Nigeria publishes no such figure).
- **Photos:** hero = the page's final hero 11912 (crop 50% 35%) · facts band = skyline stand-in 8500. Area colours: indigo, tangerine, gold, ocean, plum, teal, cocoa, berry (white text ≥ 4.7:1).
- **Saved** on a **new draft 12243** (`kti.elCreate` like live 60; slug `lunch-talks-in-nigeria-draft`, title "Lunch & Learn Talks in Nigeria (Draft)"): a whole new structure goes on a draft first, live 60 changes only on "push to live". Yoast on the draft by `kti.seoMeta` (meta description now "… in 8 areas …").

## Push 4 (2026-12-16) · draft 12243 → live 60, sha 82f625869e9d4a39 · draft trashed

User: *"Push to live and trash the draft"*. Live 60 was still 821d83168c2eac07 (= the last live row).
- `kti.push(12243, 60, …)`: live reads 82f625869e9d4a39; template `elementor_header_footer`, nothing missing in the layout;
  title "Lunch Talks in Nigeria", slug, status and featured image 11912 kept; flushed.
- Live Yoast: meta description now "… 231 practical topics in 8 areas …" (134 characters); title, breadcrumb and keyphrase
  as before (`kti.seoMeta`).
- **Report** (logged out, 320 / 375 / 768 / 1440 / 1920): layout clean, one H1, no form, no reCAPTCHA, no duplicate ids,
  `ogIsHero`; 233 links: 95 answered 522 in the burst (idea 58), all 200 when rechecked 3 at a time.
- Draft 12243 moved to the trash (restorable; slug now `lunch-talks-in-nigeria-draft__trashed-2`). Later tweaks go on live 60.

## Tweaks 5 follow-up (2026-12-16) · live 60, 82f625869e9d4a39 → 8dcfaed1726f6a6c

User: *"Remove the search bar on the hero, since the adjacent section already has a search bar. Include the enquiry
section. You may steal from Qatar for inspiration."*
| # | Section | The user | Done |
|---|---|---|---|
| 1 | hero | the search bar out (the library has one) | Search field and suggestions removed (the script's hero-search block returns when the field is absent). The buttons move up; Qatar's Option A (Qatar Tweaks 2) fills the space: a thin rule, then **4 facts in 2 × 2** with sunflower line icons and figures: 231 talks in 8 areas · 60-minute talks, longer on request · Onsite or live online · 34 cities across Nigeria (one column ≤ 560px) |
| 2 | Get in Touch | include the enquiry section | Back after the facts band, as Qatar's: eyebrow "Plan your lunch talk", H2 "Get in Touch", 3 badges (Fast Response · No Obligation · Tailored Solutions), lead, **form 11887** ("Lunch Talk Enquiry (Nigeria)", reCAPTCHA, "Submit enquiry"), note · side card as tall as the form: midnight head (chat tile, "We’re Here to Help", text, "We reply within 1 working day"), tiles Email us · Visit our website (no phone: Nigeria publishes none), "What happens next" as 3 tangerine circles on a dashed line, trust line "231 lunch talks · 8 topic areas" (no clients figure: Honesty), the motto on a tangerine tint strip. Hero "Help Me Choose a Talk", help cards 1 and 3 and the search's "Ask us" go to `#mlt-enquire` again (were `/contact/`) |

- **Saved** by `kti.elPut` (formId 11887) on live 60, three Elementor widgets again (HTML · shortcode · HTML with the script); flushed, layout meta in step. Script: `t5-enquiry.py` (a record of this paste).
- **Check** (`kti.layoutAt`, signed in, 320 / 375 / 768 / 1440 / 1920): clean, one H1. Seen at 1440: hero (buttons, facts row), the form with reCAPTCHA, card 888px = side card 888px.
- **Decision recorded:** the 2026-12-04 "Remove all enquiry sections" no longer holds for this page (`DOMAIN.md` → Enquiry form ID 11887); the Nigeria leadership and corporate hubs still have none.
- **Where the lessons went:** this page's look → `DESIGN.md`. One-off otherwise. Qatar and now Nigeria both dropped the hero search for the library's: say "rule" to drop it from the checklist (§1) for every lunch hub.
- **Second follow-up (user: "Can you remove mlt-hfacts?"):** the hero's 2 × 2 facts row and its CSS are gone; the hero
  copy now ends with the two buttons. One `kti.edit` (find strings read from the saved page), 8dcfaed1726f6a6c →
  **3091fa7350e9693a**, flushed.
- **Third follow-up (user, screenshot of the pill row: "there are too many pills. find an alternative"):** a redesign
  item with no replacement named, and no draft, so options in the browser pane's tab (DOM only, `PIPELINE.md` → A redesign
  item), three rounds: A one bar with an area menu · B a "Filter by area" button · C no filter (the hero cards) → *"I'm
  leaning to Option A but I don't like the look of the area menu"* → A1 quiet list · A2 tinted chip + icon panel · A3 text
  tabs → *"I like A1 but I still don't like the look"* → Look 1 editorial underline · Look 2 midnight bar · Look 3 soft
  pill → **picked: *"Go for Look 3 but the drop down menu should look like Look 2"*.** Now the search card and the 9 pills
  are **one rounded white bar**: the search on the left (tangerine magnifier, tangerine edge on focus), on the right a
  cream capsule with a grid icon, the area's name and a count badge; it opens a **white list** (a colour bar per area, the
  count on the right, the chosen area filled midnight with its count in sunflower). Phones (≤ 700px): the bar becomes a
  rounded card, search above the capsule, the list full width. The script's chips stay hidden as the filter state; the
  hero cards and the facts rows still filter, and the capsule follows them; a search goes back to All areas. Keyboard:
  ↓ opens, ↑/↓ move, Escape closes.
  Saved by one `kti.edit` (bar markup, CSS, script; `t5-area-menu.py`), 3091fa7350e9693a → **0ab0d58539182d98**,
  flushed. `kti.layoutAt` (signed in, 320 / 375 / 768 / 1440 / 1920): clean. Hand checks: list pick (Workplace, HR &
  Compliance → its cards), hero card (Productivity → the capsule follows), search "time management" → 1 card; seen at
  1440 and 375 with the list open, no sideways scroll.
- **Where the lessons went:** this page's look → `DESIGN.md`. One-off: say "rule" to make the one-bar area control the
  library default for the lunch hubs (checklist §3 and the layout A pages).
- **Fourth follow-up (user, screenshot of the library: "Fix the search bar and the cards padding. Also, find me a
  different pager. It must have a fixed width when moving."):** (1) the bar sat on the cards: the hidden pill row had
  carried the gap → `.mlt-lvM__bar{margin:0 0 28px}` (20px ≤ 700px), one `kti.edit` 0ab0d58539182d98 →
  **ba9c20886fcb718c**, flushed; gap measured 28px at 1440. (2) The pager ("‹ Prev 1 2 … 20 Next ›" + "Page 1 of 20")
  changes width as the numbers change: three fixed-width pagers mocked up in the pane, each driving the real pager (not
  saved): **1** arrows + always 7 equal number slots · **2** arrows + 9 dot slots, the dots sliding under a fixed window ·
  **3** arrows + a fixed track with a tangerine position bar, "Talks 109–120 of 231" under it. Widths measured on pages
  1, 2, 5, 10, 16, 19, 20: 420 / 266 / 364px every time. Waiting for the pick.
- **Picked: "Pager 2"** (2026-12-16): in the library's own script (`renderM`), the pager is now two midnight arrow circles
  (tangerine on hover, pale when disabled) around a window of at most 9 dot slots (18px each): the dots slide under it with
  the page (the current one tangerine with a soft ring), the end dots shrink when more pages lie beyond, dots out of the
  window are skipped by Tab; no "Page n of N" line. The script's click handler (`data-p`) is unchanged. One `kti.edit`
  (`t5-pager.py`: the script block + CSS), ba9c20886fcb718c → **25683dcea907a814**, flushed. `kti.layoutAt` (signed in,
  320 / 375 / 768 / 1440 / 1920): clean. Hand checks: All = 20 pages, width 270px on pages 1, 7 and 20 (Prev disabled on
  1, Next on 20, page 20 = 3 cards); Leadership = 2 pages, 144px; no page line.

## Tweaks 6 (2026-12-16) · live 60, 25683dcea907a814 → 3e809bce319f46c7

User: *"Follow Qatar's categories and adjust accordingly. And in the At a Glance, follow how Columbia implements it"*.
| # | Section | The user | Done |
|---|---|---|---|
| 1 | areas (hero, library, talks) | Qatar's categories | The 8 merged areas → **Qatar's 17** in its order and words (Leadership · Communication · Feedback · Networking · Productivity · Learning · Mindset · Well-being · HR & Workplace · Project Management · Sales · Compliance · Creativity · Technology · AI & Digital · Customer Service · Finance), each talk placed by name from Qatar's catalogue (the same talk set: 5 UK spellings and "Building Rapport (Part II)" mapped; Well-being 18, Qatar's Managing Workplace Anxiety is not on Nigeria's hub). Hero: 17 compact glass tiles (line icon on a solid tone tile, label, the count in the aria-label only), rows of 9 + 8 (6 · 4 · 3 on smaller pages). Library: the area menu lists All + 17 with counts; card heads, search words and the talk order (grouped by area, A–Z) follow. Tones: theme A's 8 area colours spread over the 17, no two neighbours alike (`DESIGN.md` → Areas); 11 new line glyphs |
| 2 | At a Glance | as Columbia's | H2 "230+ Topics. Countless Learning Possibilities." and the line "Short sessions. Practical ideas. Flexible delivery." (Columbia's), the 6 facts kept (Nigeria's published ones), the area list replaced by **How a lunch talk works**: 4 numbered glass steps (Pick a topic · Tell us about your team · We tailor the talk · Your team meets: "A 60-minute session, onsite or live online, anywhere in Nigeria."), sunflower circles |
| – | counts | (follows) | Get in Touch trust line "8 topic areas" → 17; the library's stale "Show all 232 topics" → 231; live Yoast description "… 17 areas …" (`kti.seoMeta`) |

- **Saved** by one `kti.elPut` (formId 11887; `t6-areas.py`, a record of this paste) on live 60, flushed, layout meta in step.
- **Check** (`kti.layoutAt`, signed in, 320 / 375 / 768 / 1440 / 1920): no side scroll, spill or dead space, one H1 (the
  library filter check finds no chip buttons: they are hidden behind the area menu since Tweaks 5). Hand checks at 1920:
  17 tiles in rows of 9 + 8, one height; tile AI & Digital → the menu shows "AI & Digital 6" and its 6 talks; seen at
  1440 (hero tiles, At a Glance with the steps).
- **Where the lessons went:** this page's look → `DESIGN.md`; site facts → `DOMAIN.md`; the catalogue note →
  `talk-catalogue.md`. Qatar, Columbia and now Nigeria show the kit's 17 areas, and Columbia and Nigeria the 4 steps in
  At a Glance: say "rule" to make both the lunch hub default (`LUNCH-MOTHER-PAGE.md` 3a and the checklist).
- **Follow-up (user: "Put the category cards in its own section, not the hero, and center align them"):** the 17 tiles
  leave the midnight hero for `section#mlt-areas` (aria-label "Browse by area") under it, as Qatar's and Columbia's
  strips: a page-width white band with a 3px tangerine-and-sunflower rule on top and a line under it; white tiles (solid
  tone icon tile, navy label, 3px tone foot; the chosen one tinted with a tone border); **centred** rows (flex-wrap,
  9 · 6 · 4 · 3 a row), so the short last row sits in the middle. The hero now ends 64px under its buttons (40px on
  phones). The library script took the icons from `.mlt-hero .mlt-atile`: now `.mlt-areas .mlt-atile`. Tried in the
  page tab first: "Communication" broke mid-word at 1440, so the labels are kept whole (13.5px, 4px side padding; 13 /
  12 / 11px on smaller pages). One `kti.edit` (`t6-areas-section.py`), 3e809bce319f46c7 → **4c9277685c7d533f**, flushed.
  `kti.layoutAt` (signed in, 5 widths): clean. Hand checks: rows 9 + 8 at 1440 (66px either side of the 8), 3 × 5 + 2 at
  375 (58px either side); tile Feedback → the menu "Feedback 8", card icons shown; no tile left in the hero.
- **Fifth follow-up (user: "Redesign the side card in the enquiry section. I don't like that there's a lot of whitespace
  on it."):** at 1440 the card is stretched to the form's 888px while its content needs ~620px, leaving two 124px gaps
  (above "What happens next" and above the trust line). A redesign item with no replacement named and no draft, so three
  options in the browser pane's page tab (DOM only, a "Side card" switch above the section; `t6-es-options.js`), measured
  at 1440: **A · Timeline** (the light card; "What happens next" down the card, each step a cream card with a line on what
  happens; gaps 22 / 24 / 24px) · **B · Midnight** (the whole card midnight: glass contact rows, the steps down the card
  with sunflower numbers, four real talks as chips "Talks to start with", trust line, sunflower motto; gaps 20px, as tall
  as the form) · **C · Compact** (today's content at its own height, 647px, even 20px gaps, sticking beside the form as
  it scrolls; the space left goes under it). Step lines use only published facts (reply within 1 working day, examples
  from your workplace). Waiting for the pick; nothing saved (live 60 still 4c9277685c7d533f).
- **Picked: "Option A but center align the numbers"** (2026-12-16): the side card keeps its light look; "What happens next"
  runs down the card as three cream step cards (1px line, 12px corners), the tangerine number **centred on each card's
  height**, the step's name (Plus Jakarta 700) and one line in muted text; the card's blocks spread evenly to the form's
  height (22 / 33 / 33px at 1440, were 20 / 124 / 124). One `kti.edit` (`t6-es-a.py`: the aside's class, the steps, the
  CSS), 4c9277685c7d533f → **4e907ebad3048168**, flushed. `kti.layoutAt` (signed in, 5 widths): clean. Hand checks: card
  888 = form 888 at 1440; each number 0px off its card's centre at 1440 and 375. Options B and C were never saved.
- **Where the lessons went:** this page's look → `DESIGN.md`. One-off otherwise; say "rule" to make the vertical step
  cards the side-card default for the lunch hubs.

## After the sign-off (2026-12-16) · live 60, 4e907ebad3048168 → 0407a83f2a094af9
User: *"Can you beautify the category icons real quick? Thanks"* ("real quick": one design, no options round).
- The 17 area tiles' thin line glyphs (white on a solid tone gradient) → **Style D** icons (`kti_cardart` ICONS, Qatar's
  strip set and names), filled and two-tone in each area's tone with white details, 34px on a 56px soft tile (12% tint,
  a 24% hairline, a soft tone glow; hover 18% and the icon lifts; chosen 20%); 46 / 28px on phones. Only the tiles: the
  card heads draw their own marks. Tried in the page tab first (1440). One `kti.edit` (`t6-icons.py`), flushed.
  `kti.layoutAt` (signed in, 5 widths): clean; 17 icons at 375 (28px). Sign-off stands.
- **Where the lesson went:** `DESIGN.md`. One-off.
