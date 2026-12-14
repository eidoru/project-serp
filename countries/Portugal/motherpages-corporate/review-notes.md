# Portugal · Corporate mother page · review notes

Signed off: 2026-12-14 (user: *"start photo session"*, the layout as live, 59 sha cec87ff4368ebf7c). Settled at
sign-off: item 1 of Tweaks 1 at 1920 (the hero photo moving only ~10px there) → as it is, the final hero photo is
composed for it; the stand-ins → replaced at Stage 4.

## Stage 4 · photo prompts (2026-12-14, session *MP Corporate Training · 3 Photos*) · live 59, sha cec87ff4368ebf7c
`kti.slotsAt` 820–2560 on the live page: IMG-01 hero 0.52–2.20 (1.24 at 1440) → **3:2** 2400×1600 · IMG-02 §11 0.60–2.77
(0.98 from 1280) → **1:1** 1600×1600 · BG-01 CTA 1.23–2.40 (shown from ~1100 px) → **16:9** 2400×1350. Overlaps measured at
820 / 1024 / 1440 / 1920: hero fact tiles = the photo's bottom ~20%, §11 places panel = its bottom 40%, CTA chips = its
bottom 21%; both navy photos fade left (clear from ~58%), so the people sit in the right half. Scenes follow the
stand-ins (no mock-ups): a Lisbon terrace by the Tagus · Porto's Dom Luís I bridge and Ribeira · a Porto meeting room.
Image code `g9yeh4`; `DOMAIN.md` → Photo style written (Portugal's first Stage 4). Object positions kept (80% 40% ·
50% 55% · 65% 55%). Next: the user generates the images, uploads them, and says "images uploaded".

## Push 1 (2026-12-08) · same session · user: *"Push to live"*, then *"After pushing to live, move the draft to trash"*
Draft 9469 sha 24ffc102b538d81e → **live 59** (`kti.push`; the live content was the backup's, 9e7406b34cc4bc06), Elementor
flushed; the live page keeps its title, slug and Yoast title; Yoast description (138) + keyphrase set by `kti.seoMeta`.
**Check** (`kti.report` on `/corporate-training-courses-in-portugal/`, logged out): HTTP 200, one H1, 10 FAQs closed, no
form, no WPForms, only contact@knowlesti.sg, og:image = the hero, index/follow; layout at 320 / 375 / 768 / 1440 / 1920
as before (only the shared footer's 768 dead space). Links: the burst got 129 × 522/520 again; 5 sampled one at a time
(2 courses, `/contact-us/`, the leadership and Customized pages) all 200, so the 522s are the burst, not the links.
**Then:** draft 9469 moved to the trash (not deleted permanently). Later rounds edit the live page 59.
Still open: item 1 of Tweaks 1 at 1920 (the hero photo moves only ~10px there); the stand-ins wait for Stage 4.

## Tweaks 1 (2026-12-08) · session *MP Corporate Training · Tweaks 1* · draft 9469, sha 97597bdd41aee707 → **24ffc102b538d81e**

The list (user): *"Move the hero image a bit further to the left so the people are in focus · Increase the headers to two
lines in the Popular corporate training courses · Lessen the first card description to two lines in Who it's for and
where to start section · Make sure the card bands are not adjacent to each other and have a spacing between 2-3 sections.
But don't add a card band in the FAQ section. · The CTA image must be moved a bit further down."*

| # | Item | Done |
|---|---|---|
| 1 | Hero photo left | focus `55% 40%` → `80% 40%`: the two people move ~95px left at 1440 (the man no longer cut at the edge). At 1920 the photo box is nearly as wide as the scaled photo, so it moves ~10px only: say if it should go further there (it would need the photo scaled up) |
| 2 | Popular titles on two lines | 19 → 22px, every title on two lines by a set break (Business / Writing · Delivering Service / Excellence · Time / Management · Project Management / Skills · Team / Building · Sales / Skills); the rows stay even (subgrid) |
| 3 | Pathways card 1 on two lines | "Strong foundations: the everyday skills…" → "The everyday skills that make work clearer, faster and more professional." (two lines, as cards 2 and 3) |
| 4 | Card bands 2–3 sections apart, none in the FAQ | was §3 · §9 · §10 · §13 · §15 (9/10 adjacent, 13/15 one apart) → **§3 · §6 · §9 · §13 · §17**: §10's band "Training for every team." moved to §6 Pathways; §15 Facilitators keeps its words and button as a plain centred row (U39; navy outline button); §17 Practice got a band "Plan a programme like these." → `/contact-us/` (new copy, no claims). FAQ none |
| 5 | CTA photo lower | the photo starts 56px below the band's top, its top edge fading into the navy over 72px (the CTA photo shows only above 1100px, as before) |

**Saved:** builder → `kti.elPut` (the old build = the saved sha 97597bdd41aee707, so a rebuild = an edit) → **24ffc102b538d81e**,
`kti.elFlush` done (content, template, post-title put back). Live hub 59 untouched.
**Check** (`kti.report` on the preview, signed in, 1920 × 1000): HTTP 200, one H1, 10 FAQs closed, only
contact@knowlesti.sg, no form, no WPForms, 3 stand-ins, og:image = the hero. Layout at 320 / 375 / 768 / 1440 / 1920: as
Stage 2 (only the shared footer's 768 dead space). Looked at: hero, §4, §6 + band, §15 row, §17 band, CTA (1440 / 1920).
**Links:** 122 of 287 answered Cloudflare 522/520 in the burst, `/` and `/about-us/` too: the site, not the page (as at
Stage 2); the links are the same as Stage 2's apart from none added.

**Written down:** `products/motherpages-corporate/rules/corporate-checklist.md` (bands 2–3 sections apart, none in the
FAQ: the checklist's per-section bands are candidates) · `DESIGN.md` (bands, hero/CTA photo, §4 titles) ·
`section-map.md` (bands). One-off: items 1, 2, 3, 5 (this page's photos and words; say "rule" to make one a rule).

**Still open:** the link re-check when the site answers (the push will do it); item 1 at 1920 (above).

## Stage 2 · 2026-12-08 (session *MP Corporate Training · 2 Build*)
Draft **9469** (https://portugal.knowlesti.com/?page_id=9469&preview=true), sha **97597bdd41aee707**, stand-ins 6642 /
6644 / 6643; live hub 59 untouched. No mock-ups: each section is compared with the Portugal leadership draft 9267's part
(`section-map.md` → Sections).

**Check** (`kti.report`, signed in, 320 / 375 / 768 / 1440 / 1920): HTTP 200, one H1, 10 FAQs closed, no form, no
WPForms, only contact@knowlesti.sg, meta description 138, og image = the hero, no duplicate ids, no `<p>` added; layout:
no sideways scroll, no spill, out-of-box, dead space or uneven text starts, `filterSizes` clean over the 15 category
buttons. Left as on the leadership draft: the shared footer's 2 × 2 dead space at 768 (settled at the leadership
sign-off) and its 11px brand line (`tinyText` 1). The link check met Cloudflare **522**s (load, DOMAIN.md → Notes); all 280
course links were checked one at a time at Intake (200).
**By hand:** `#elementor-tab-title-1911`…`19114` (and `-content-`) each open their category and scroll to the directory;
search covers every course (typing goes back to All); 16 courses a page at 2 columns, "Page n of 18"; empty search →
"Show all 280 courses" resets.

| # | Section | Against the leadership draft's part |
|---|---|---|
| 1 | Hero | **matches** (navy, photo right fading in, glass tiles, coral + glass buttons); gold eyebrow "Corporate training for Portuguese organisations" (Q9) |
| 2 | What is | **matches** (copy left, 2 × 2 compact cards, 3 × 2 facts, course-count link) · *differs on purpose*: card 2 "Work together" (the section map's "Work better together" took two lines in the 178px card, so the four lines started unevenly) |
| 3 | Problems | **matches** + card band |
| 4 | Popular | **matches** · the category where the leadership card shows the level |
| 5 | Catalogue | **matches** the directory part · *own layer*: 15 category buttons set the list's height, 8 rows a page (9 in one column), numbers per view in a 46px column (3 digits), category on the top line (the chosen one when filtered), "Page n of N" past 9 pages, phones: the categories as one scrolling row |
| 6 | Pathways | **matches** · category chips instead of level chips, no level scale (the hub has no levels); intro links the leadership page |
| 7 | Compare | **matches** (navy head row, phones: stacked cards) · row 1 "Category" with short chips |
| 8 | Journey | **matches** |
| 9 | Skills | **matches** + card band · chips Core skills / Team skills / Leadership |
| 10 | Applications | **matches** (option A cards, 4 uses of two lines) + card band |
| 11 | Portugal context | **matches** (option B: photo with the places, 4 cards + 2 tiles: 280 courses · 42 places) · no map |
| 12 | Delivery | **matches** (option A timeline + navy "What you can expect") |
| 13 | Formats | **matches** + card band; no prices |
| 14 | Standard vs customised | **matches** (2 panels + the stepper, button → Customized page) |
| 15 | Facilitators | **matches** + card band |
| 16 | Testimonials | **matches** (the same 3 real reviews and logos) |
| 17 | Practice | **matches** (Style D banners, rows lined up) · 3 example programmes, no results claimed |
| 18 | Insights | **matches** |
| 19 | Related | **matches** the part · 3 cards → leadership page, Customized page, Lunch Talks hub |
| 20 | FAQ | **matches** (two columns of five, no band) |
| 21 | CTA | **matches** (left-aligned, photo right, 4 service chips) |

Still open: none beyond the section map's settled defaults; the stand-ins wait for Stage 4 (on the user's word).

## Tweaks 2 · 2026-12-14 (session *MP Corporate Training · Tweaks 2*), on live 59
List (user): *"Remove the gradient overlay/fade at the top of the hero image section — I want the photo to start clean at
the top edge, no dark navy gradient blending into it."*
- The top hero (§1) has no top fade (its photo starts at the section's top; only the left edge blends into the navy, as
  the leadership page). The one navy fade at a photo's top was the **§21 CTA band** (the hero-style navy section at the
  foot; Tweaks 1: photo 56px lower, 72px top fade). Removed: the photo starts at the band's top edge, no mask; focus
  `65% 55%` kept (faces clear at 1440). User confirmed the CTA band was meant (2026-12-14: "CTA was right").
- `kti.edit` on 59 (expectSha 24ffc102b538d81e) → **cec87ff4368ebf7c**, flushed; served page checked at 1440 (photo top 0,
  mask none); `kti.layoutAt` 375 / 768 / 1440: clean but the known 768 footer dead space.
- Written: `DESIGN.md` (CTA photo line), builder `OWN` (§21 rule). Sorted as this page's look (one-off); say "rule" to make it one.
- Follow-up (user, 2026-12-14: *"I uploaded a new CTA image. corporate-training-portugal-cta-g9yeh4.webp. Use it."*): the
  final BG-01 photo (media **9507**, 2400 × 1350) replaces stand-in 6643 in §21 by `kti.finalPhotos` (that slot only; alt
  from `image-prompts.md`, also set on the media item; focus `65% 55%` kept) → **d2b5d73d99ec2de5**, flushed. Served page:
  the new file at 2400 × 1350, the facilitator clear at 1440; `kti.layoutAt` 375 / 768 / 1440 clean but the known 768
  footer. Still stand-ins: IMG-01 (6642), IMG-02 (6644) until Stage 4; featured image not set (it takes IMG-01).
