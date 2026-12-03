# Nigeria · Lunch mother page · review notes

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

**Checks:** `kti.layoutAt` (signed in) at 375 / 768 / 1440 with the directory filters: no problems; the search input has
no border or fill of its own at every width.

**Still open** (default · where recorded): 1–6 as in Stage 2 below, plus 7. the directory look: keep the current one
until the user picks the proposal (default: keep · here).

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
