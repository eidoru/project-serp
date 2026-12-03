# Nigeria · Lunch mother page · review notes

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
