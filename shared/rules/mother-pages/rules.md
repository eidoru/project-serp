# Mother pages: rules for the hubs of a country

A mother page is a domain's hub for one range. It lists and links **every** course or talk of that range.

## The page
- **The live hub gives the content:** its courses or talks, their number and its own facts. Mock-ups and the look never decide
  what is on offer. They come through the catalogue file (`P/course-catalogue.md` or `P/talk-catalogue.md`), the
  build's only source: fix a name there, never in the builder.
- **Every course or talk named on the page is a real page of the domain, linked.** Check every link for content
  (`kti.siteCheck`); dead links are listed in the report, not shown. Counts are the real counts.
- **No prices** and no invented figures, ratings, results or client names.
- **Reviews:** the domain's reviews page, else the domain's other KTI pages', else another KTI domain's.
- No handwritten lines. No phone line in the enquiry panel (the form's field carries the country code).
- **Footer:** the site's own where it is the global KTI footer, else ours in the page (`core/footer.md`).
- **The push** keeps the live page's title, slug and Yoast title; its description and keyphrase are set after it.

## Cards
- Descriptions at most 2 lines, fact lines one line, and **the same number of lines across a row**: shorten the words (U40).
- One set, one size, parts lined up (subgrid). A link to a course is a **slim footer** (label, name on one line, arrow).
- Every tick in a list on one line; a panel or text column beside cards is no taller than the cards.
- Photo-headed cards take **Style D icon headers** instead (`core/icons.md`).
- **The closing CTA is a full-width band, never a card.** A bottom row with text **and** a button is a card band, without a photo,
  its button on the right; a row with only one of them is plain.

## Lists with filters
- Every filter view keeps one item size and one start position. The section keeps its height whatever is chosen.
- Count pages by ceiling (`Math.ceil`), or the last page is lost. The pager keeps one width, its arrows never move.
- Every report checks them: `kti.report(<page>, widths, {filters: [{buttons: '<filter buttons>', items: '<list items>'}]})`.
  Check by hand once: a filter, a search that finds something in another category, the last page.

## The shared look
- **After the first save the page on the site is the master**, shared parts included; the builder is only its first paste. A new page
  that takes its look from a built one: where that page's builder and the site differ, the site wins (carry the difference over).
- `shared/mother/base.html` is the base design, `shared/mother/look.py` its parts, `shared/tools/kti_mother.py` draws them in the
  page's palette (`DESIGN.md` → *Build values* → `VARS`, one colour per role). Never copy its CSS into a builder.
- It gives the **finish** (type, buttons, card radius, table and FAQ mechanics). Unless the job guide sets the layout, a domain with mock-ups draws each section's
  **shapes** from them: before saving, redraw any section that is still the starter's component where the mock-up shows
  something else.

## All mother pages in one round
`shared/pipeline.md` → All pages of a group at once. An item is for one page only when it starts `ML:`, `MC:` or `MLT:`
(several: `MC+MLT:`). Class prefixes `ml-` / `mc-` / `mlt-`.
- **A part the pages share** changes on the site, with one `kti.edit` per page. No builder is updated or run again for it.
- **A colour item** changes each page's own matching role (deep, main, accent): a page with a theme of its own never takes
  another page's colour, unless the item names one for it.
- The list may end with `push to live` (all) or `ML: push to live`: push each named page that has a draft.
