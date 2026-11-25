# Review notes: India · Customized Corporate Training

Signed off: 2026-11-25 (user: "Layout approved"). Layout only: the open questions below are not answered yet.

Draft 82397, Code Block sha 49868994cab68c3e = `page-copy.html`.

## Round 1 (2026-11-25): first build against the mock-ups
| Section | Result | Notes |
|---|---|---|
| 1 Hero | matches | navy panel, gold "in India", magenta + white buttons in one row. On purpose: mandala ring instead of the lotus, no monument drawing, no company logo; description line added (checklist) |
| 2 Strip | matches | navy, gold line icons, dividers; 5 facts |
| 3 Why | matches | 4 pastel speech bubbles with tails, white promise card. The India Gate line art is kept, simplified |
| 4 Enquiry | differs on purpose | solid navy panel (decision 7) with the Taj skyline at its base and a contact line; Nigeria form fields, not the mock-up's. Panel and form card are the same height |
| 5 Approach | matches | 3 tinted cards, big numbers, pills, icons bottom right. Added: band with a button. Eyebrow between two rules instead of an uppercase heading |
| 6 Fit | matches | photo as tall as the 2×3 cards; cards lightly tinted so they show on white (D3) |
| 7 Journey | matches | "STEP 0n" circles + arrows; gold circle darkened (`#9E6B06`) so white text is readable |
| 8 Topics | differs on purpose | tinted panel + ring pattern instead of photos (checklist); section on pale blue so the white tiles show |
| 9 Locations | matches | true pins; intro above, city list left, map centre, checks right |
| 10 Reviews | matches | no stars; section on pale blue (was "white" in DESIGN.md) so the white cards show (D3) |
| 11 FAQ | matches | one column, "+", 10 rows of one height |
| 12 CTA | matches | magenta wash, cream button; text left, photo shows right |
| Footer | differs on purpose | global KTI footer |

**Checks on the preview** (320 / 375 / 768 / 1024 / 1440 / 1920): no side scroll, nothing too wide, card rows even, section
padding 48px (36px phones), one H1, no duplicate ids, 0 broken images, photos hidden at 320/375, FAQ one open at a time,
hero button jumps to the form, all page links 200 (except this page's own link: still a draft), form 82395 + one reCAPTCHA
shown (not submitted). Smallest text: 11px, the footer logo line (as on the other sites).
**Photo slots** (w×h at 768 / 1024 / 1440 / 1920): IMG-01 753×424, 464×556, 504×508, 725×536 · IMG-02 717×403, 408×587,
446×516, 492×516 · IMG-03 753×407, 1009×435, 1095×489, 1575×494. Measure again at Stage 5.

## Open questions for the user
1. **Soft Skills** tile and footer link open the hub's *Career* tab (no Soft Skills tab, the category page is blank).
2. **"Support from India-based experts"** (checklist benefit, CTA): no India office is on file. Keep or reword?
3. **Map borders** come from geoBoundaries, not compared with a Survey of India map: please look. The Lakshadweep islands
   are too small for the map file and are not drawn; Andaman and Nicobar are.
4. The site's chat and WhatsApp widgets cover part of the page on phones (site-wide, not ours).

## For the retro
- 29 KB of packed HTML was typed into the editor in slices with a sha each: 13 of 17 slices of 1800 characters were right
  first time; 300-character slices were safer. `shared/tools/kti-browser.js` was already in the site's `localStorage`.
- A project file opened in the pane by `file://` becomes a `data:` snapshot that cannot navigate to the site, so it is no
  shortcut for getting a file into the editor.
- First page: shell shortcode (container + column + Code Block) set in `#content`, then the builder button, then `kti.save`.
- Repacking with `7z -tgzip -mx=9 -mfb=258 -mpass=15` and whole-number line art saved about 3 KB of base64.
