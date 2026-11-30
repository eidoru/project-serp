# Review notes · India · Lunch Talk (Fear of Networking)

**Signed off: 2026-11-25 (user)** · layout, sha `e709dec2fa0c05f2` (Tweaks 3); final images approved and live, sha `87fddc2b3b71324f`.

First build, 2026-11-25: sha `fc8ed85f250eee9d`, saved as a preview on 79787; three tweak rounds after it (below).

## Mock-up vs page (before the user's first review, 2026-11-25)
| § | Matches the mock-up | Differs on purpose |
|---|---|---|
| 1 Hero | text left, curve-cut photo with the rust line and coloured dots, peach "Lunch Talk" pill, skyline, white strip of 5 facts, handwritten tagline in the cream corner | full H1 ("Lunch Talk in India"); 3 benefit phrases; facts "Delivered Across India"; no wall words |
| 2 About | white card with 5 tinted pills, pale green "Why it matters" panel with 4 icons | two more cards (problems, participants leave able to); Gateway watercolour → line art |
| 3 Framework | 10 white cards 5×2, number discs on a rust line that loops on the right | the staging page's 10 objectives; lotus and palms dropped; skyline in line art |
| 4 Formats | 5 flow cards, overhanging circles on a dotted wave, white strip with 5 tinted duration tiles | Open … Commit; format names + "Most popular" badge; India Gate in line art |
| 5 Audience | 5 tinted cards, centred solid circle, short rule under each title | line-art dome instead of the watercolour |
| 6 Workplace | 2×3 white cards, curve-cut photo to the right edge, line with dots; photo = card grid height (465 = 465px at 1440, 402 = 402px at 1920) | lotus and skyline strip dropped; card band added |
| 7 Delivery | pink, green and amber cards with a white benefit panel and 3 icon rows | 1 photo beside the intro instead of 3; 3 short facts beside it |
| 8 Customise | 5 tinted cards, circle and text left, white band with a divider | industry card added, length + interaction joined; band button → `#lt-contact` (no Customized page yet) |
| 9 Locations | text + 5 white region cards left, map right, pins in the region colour | real borders and true pins; line-art in the cards dropped; 3 delivery ways and a card band added |
| 10 Related | 3×2 tinted cards, serif title, round arrow | photos → tinted icon panels; 1 line each; band |
| 11 CTA | cream band, photo right with a curved edge, solid + outlined button, tagline, skyline | before the FAQ (decision 3) |
| 12 FAQ | 2 columns, solid number circles in rotation, chevrons | 10 questions, all closed |
| 13 Contact | white form card with the line and dot, side panel with solid circles and a dotted rule | SOP form fields; KTI's real contact details; "We can advise on" list added |
| Footer | — | the KTI global footer, © 2026–2027 |

Nothing is marked "needs fix". No section numbers (D1): the line and dots before each label stay.

## Layout check (preview, signed in)
| Width | Column | Result |
|---|---|---|
| 320 · 375 | 320 · 375 | no sideways scroll, photos hidden, one column, reCAPTCHA inside the form card (320) |
| 768 | 753 | 3 + 2 card rows, 4 photos, hero photo under the text |
| 1440 | 1095 | form card = side panel (852px), button pairs on one row |
| 1920 | 1575 | same |
| 1280 (extra) | 935 | button pair clear of the hero photo (fixed: it touched the photo in the first paste) |

At every width: 1 visible H1 (the theme's title bar is hidden by our CSS), 10 FAQs closed, even card rows, no text under 12px outside the map,
no broken images. FAQ opens one at a time (tested). 20 links on the site: all 200. No text runs over a photo (the hero tagline sits in the cut corner).
Map labels are about 12 to 15px, except 11px at a 320px screen.

## For the user
- **Stand-ins:** 81946 (hero, no words in it) and three 300×200 photos, so workplace, delivery and CTA look soft. Final photos come in Stages 5–6.
- **Delhi, Gurugram, Noida:** true dots almost touch (about 30 km apart), so the labels are on leader lines. Map borders as the user approved (question 6).
- **Footer "Soft Skills"** goes to the filled Interpersonal Communication page (79607): the soft skills page is blank.
- **Not set yet:** template 100% Width, title bar, theme footer, Show First Featured Image. A preview save would write the Avada options to the live page,
  so they are set at Stage 6 in the tab the user clicks Update in (`stages.md`). The preview already looks right through the page's own CSS.
- **Site problem, not ours:** on phones the theme's mobile logo is missing (`2016/04/agency_logo_mobile2x.png` does not load).
- The enquiry form has not been test-submitted (the user's test, Stage 7).

## Tweaks 1 (user, 2026-11-25) · preview only, sha `2f03b0a237c07fa5`
| # | Asked | Done |
|---|---|---|
| 1 | Label text on the heading's left edge, decoration spacing unchanged | all 12 labels: 0px off the heading at every width; line and dots hang in the margin, still 14px from the text. Side margins widened (28 → 74px, 40px at 1280 and below) so they show; at 1280 and 768 the first dot runs off the edge, on phones a smaller dot 6px from the text |
| 2 | Hero: remove pill and benefit phrases | removed; photo dots moved so none sits behind the facts strip. Both are in the checklist (§1): user override for this page |
| 3 | Framework: no connector lines, loop or small circles | removed; badges and cards unchanged |
| 4 | Workplace: regular image card, no wavy edge or decorations | rounded rectangle in line with the cards (402 = 402px at 1440, 338 = 338 at 1920, 465 = 465 at 1280); the small wavy line with dots beside the heading went too |
| 5 | Locations: another layout | map card left, one region list right, 3 delivery tiles under it, level (557 = 557 at 1440, 626 = 626 at 1920, 541 = 541 at 1280) |
| 6 | Get in touch: use the card whitespace better | both cards 852 → 763px, level at 1440 and 1920; button beside the reCAPTCHA; side panel in filled zones; 3 columns at 768 and 1280 |

Checked on the preview at 320 / 375 / 768 / 1280 / 1440 / 1920: no sideways scroll, no text outside its card, FAQ closed, hero buttons clear of the photo (21px at 1280).
Same words everywhere, except capital letters at the start of the three "We can advise on" lines. Stage 5 slot change: IMG-02 is now about 313×402 at 1440 and 378×338 at 1920.

**Incident:** opening the editor put the OLD page over the saved preview (WordPress's own autosave at 11:54:07, from this session's tab, checked: same text and
"Draft saved at 11:54:07" in that editor). Nothing lost: rebuilt from the open preview tab (sha fc8ed85f250eee9d), then tweaked. Live page unchanged throughout.

## Tweaks 2 (user, 2026-11-25) · preview only, sha `be80352a66a5d4f0`
| # | Asked | Done |
|---|---|---|
| 1 | Images for the backdrop of some sections, as the mock-ups | 5 image slots behind the headings of About, Formats, Customise, Related, Get in touch (U19: no two neighbours), right edge, tucked behind the cards. Media Library has no India illustration → drawn stand-ins (Gateway, India Gate, Taj, fort, palms, water); ChatGPT prompts at Stage 5. Audience's line art → connector line |
| 2 | Hero eyebrow back, as other countries, not a pill | "Lunch Talk · Networking Confidence" (New Zealand's words) in the section-label style, 0px off the H1's edge, 12px above it |
| 3 | Buttons and facts strip closer, as other countries | 103 → **24px** (New Zealand 24, Qatar 24, Pakistan 60, measured live at 1440); phones 24 too. Hero skyline strip gone (no room); one faint Taj beside the label, from the mock-up |
| 4 | Locations: remove the card band | removed (the checklist's §9 has none) |

Checked on the preview at 320 / 375 / 768 / 1280 / 1440 / 1920: no sideways scroll, no uneven rows, no text under 12px, no broken images; text ends
before the scenes become visible (2px at worst, 1280); map = list (557 = 557 at 1440); FAQ one at a time. At 768 the hero photo sits between buttons and strip, as before.
Slots at 1440 (1920): IMG-01 548×449 (788×451) · IMG-02 394×353 (567×283) · IMG-03, 07, 09 394×228 (567×230) · IMG-04 315×402 · IMG-05 411×231 ·
IMG-06 394×275 (567×230) · IMG-08 471×498. Backdrops for Stage 5: cream paper `#FCF8F0` (§13 sits on the deeper cream) or transparent, subject bottom right, left 40% empty.

**Found:** the user's Update at 14:46 made Tweaks 1 live (content = `page-copy.html` then). Logged out: 200, 10 FAQs closed, form 82394 + 1 reCAPTCHA, no slideshow,
no WPForms. Not set yet: template 100% Width, title bar, featured image, Yoast meta (Stage 6). The live page still has the 4 stand-in photos.

## Tweaks 3 (user, 2026-11-25, same session as Tweaks 2) · preview only, sha `e709dec2fa0c05f2`
| # | Asked | Done |
|---|---|---|
| 1 | Handwritten lines 2–3 sections apart, as a design rule ("ctc-hands": here `lt-hand`) | §1 hero, 5 audience, 9 locations, 12 FAQ: 3, 3 and 2 sections without one in between. Framework and CTA lost theirs. Same reading as the India course session. Rule U21 |
| 2 | No vector images or skylines; ChatGPT images instead; prompts in `image-prompts.md`; maybe a design rule | all monuments, palms, skylines and the audience curve removed; 8 image slots (BG-01…08) with a faint wash until the images come; 8 prompts written; rule U22. Kept: the map, icons, label lines, photo edges, number badges, the wave on the related cards |
| 3 | Shorter message box, side panel to match | box 256 → 140px; panel tightened; both cards 763 → 716px, level at 1440 and 1920 (716 = 716) |
| 4 | reCAPTCHA above the Send button | stacked, button full width and 54px high, as Qatar, Pakistan, New Zealand |

Checked on the preview at 320 / 375 / 768 / 1280 / 1440 / 1920 (the last save at 375 / 1280 / 1440 / 1920; 320 and 768 on the save before it): no sideways scroll, no uneven rows, nothing cut off in the side panel, hero gap 24px.
Slots at 1440 (1920): BG-01 701×120 (1008×150) · BG-02 394×353 (567×283) · BG-03 1095×181 (1575×260) · BG-04, 06, 08 394×228 (567×230) · BG-05 394×275 (567×230) · BG-07 701×114 (1008×120).
**Stage 5 still to do:** the 4 photo prompts (IMG-01…04) are not in `image-prompts.md` yet (layout not signed off).
**Found:** the user's Update at 15:19 made Tweaks 2 live (sha be80352a66a5d4f0); logged out: 200, 10 FAQs closed, form 82394 + 1 reCAPTCHA, no slideshow, no bad links.

**After Tweaks 3 (user, 2026-11-25):** related-talk cards keep their icons, no photos. The preview is unchanged (sha `e709dec2fa0c05f2`).

## Stage 5: photo slots measured (2026-11-25, saved preview e709dec2fa0c05f2)
| Slot | 820–920 | 1024 | 1280 | 1440 | 1920 | Image |
|---|---|---|---|---|---|---|
| IMG-01 | 1.78 (725–825 wide) | 464×437 | 430×427 | 548×449 | 788×452 | 1800×1200 (3:2) |
| IMG-02 | 1.78 | 309×402 | 284×465 | 315×402 | 382×338 | 1500×1200 (5:4) |
| IMG-03 | 1.78 | 403×227 | 370×208 | 411×231 | 500×281 | 1600×900 (16:9, the same ratio everywhere) |
| IMG-04 | 1.78 | 434×462 | 402×462 | 471×462 | 677×462 | 1600×1200 (4:3) |

Backdrops as in Tweaks 3, all inside their prompts' safe areas up to 1920. **Stage 6:** the stand-ins' `object-position` values (42% 30%, 50% 30%, 50% 60%,
30% 20%) were set for the stand-ins: set them again for the final photos. At 2560 the strips BG-01 (ratio 9.5) and BG-07 (11.8) would cut the
tops of the towers: cap their width or use a taller strip there.

## Stage 6: final images (2026-11-25) · preview only, sha `87fddc2b3b71324f`
| What | Done |
|---|---|
| Photos | 82430 hero · 82429 workplace · 82426 delivery · 82427 CTA, each with its alt text; crops set per slot (hero: 78% across in a column ≤1060px so the cup at the left edge is out, 22% down in a column ≥1800px so no head is cut) |
| Backdrops | 82428 · 82425 · 82422 · 82423 · 82424 · 82421 · 82419 · 82420 (BG-01…08). The three strips' paintings fill only part of their 5:1 files (hero and CTA the left half, framework the middle 60%): scaled by height (hero, CTA) or 1.67× wide (framework), so no tower is cut, up to 2560 |
| U24 (user rule, 2026-11-25, after the sign-off) | scenes 34% (22% in a column ≤1060px), strips 28% fading upwards; **62–66px extra under framework and CTA removed**, headings no longer narrowed for a scene. Hiding every `.lt-bd` changes no section height at any of the 7 widths |
| U23 | hero label "Lunch Talk" (was "Lunch Talk · Networking Confidence") |
| Customized page | live since 15:20: §8 button (new tab) and the footer's "Customized Training" link go there (decision 10, section-map question 5) |
| Hero tagline | 19px in a column ≤1060px: it touched the photo's edge line at 1280 |

Checked on the preview: no sideways scroll, no uneven rows, 0 broken images, no text under 12px, FAQ closed, hero gap 24px (768: the photo sits between, as before), both contact
cards 716px. `tooWide: img` is the framework strip inside its `overflow:hidden` figure. Page at 1440: 9949px. Photos hidden at 375 and 320.
**Approved (user, 2026-11-25): preview and SEO values**, the Customized link included. SEO title + breadcrumb "10 Ways to Overcome a Fear of Networking Lunch Talk in India" ·
keyphrase "fear of networking lunch talk in India" · meta "A fear of networking lunch talk in India that helps your people start conversations, manage nerves and build real work relationships." ·
featured, Facebook and X image 82430. **Set unsaved in the editor tab; if that tab is reloaded before the Update, set them again** (`kti.seo`, then template and the 4 Avada options).
**Live since 2026-11-25 17:36** (Update clicked by Claude, user: "Update for me"); live check passed (audit row 21). Media Library alt text set on 82426 · 82427 · 82429 · 82430 (user, 2026-11-25). **Final sign-off 2026-11-25** (user: proceed with Stage 8; the form test is the user's, independent of the stages).

## Tweaks 4 (2026-11-26) · live, sha `d046e53101116b7f`
| # | User's item | What changed |
|---|---|---|
| 1 | lt-hero: skyline backdrop to the section's bottom edge, full width | BG-01 moved out of the top block to the section itself: full width, on the section's base, behind the fact strip and the photo; painting scaled to the full width (img 192% wide: the painting fills the file's left half), height by its ratio (max 62% of the section), fading upwards; now also shown in a column ≤920px (phones still hide it). 28% as U24 |
| 2 | lt-cta: add a facts strip so the section is a bit taller | white 5-fact strip under the text, overlapping the photo's base like the hero: Reply Within 1 Business Day · No-Obligation Enquiry · Tailored to Your Team · Onsite / Virtual / Hybrid · Delivered Across India (words from the page's own promises and facts; icons reused). CTA 397 → 475px at 1440. BG-07 stays behind the buttons |
| 3 | lt-contact: lt-side too crowded | column ≥1061px only: grid 1.62 : 1 → 1.5 : 1 (side 355 → 372px), promises as plain rows with dashed rules (no tinted boxes), "We can advise on" as 3 white chips (titles; the sub-lines are hidden there, still shown in one column), more padding and gaps. Both cards still 716px |

First save 9aebae991c01f2c3 used `font-size:0` for the hidden sub-lines (3 tiny-text hits); fixed with an `<em>` hidden by CSS → d046e53101116b7f. `kti.report` logged out: 200, 1 H1, 10 FAQs closed, form 82394 + reCAPTCHA, 0 bad links/images, ogIsHero; layout clean at 320 / 375 / 768 / 1440 / 1920 (and 1060 / 1061).

## Tweaks 5 (2026-11-26) · live, sha `d38e5ec89780ce29`
User: "Can you add some decorations to some sections? Some of them are bland." Looked at every section at 1440 (and 1920):
the plainest were the four with no backdrop, and two of them had no handwritten line either. CSS only (pseudo-elements, no
markup), one `kti.edit` d046e53101116b7f → **d38e5ec89780ce29**; no drawn scenery, handwritten lines unchanged (U21).
| Section | Why | What changed |
|---|---|---|
| §5 Audience | cards on flat cream, nothing behind | rust connector rail with coloured dots threading the 5 cards at icon height (column ≥1061px) · peach tint bottom-left, green tint top-right · rust dot patch top-right |
| §6 Workplace | no backdrop, no tagline | peach offset frame behind the photo (16px down-right) · amber tint right, lilac tint left · rust dot patch top-right. No connector (DESIGN rule) |
| §7 Delivery | no backdrop, no tagline | rust connector rail with dots through the 3 mode cards (≥1061px) · blue tint behind the photo, peach tint bottom-left · rust dot patch behind the photo's top-right corner |
| §12 FAQ | flat grid of 10 rows | lilac tint bottom-left, amber tint top-right · large faint coral "?" (Newsreader, 20%) top-right (hidden ≤1060px so it never touches the tagline) |

Left alone: Locations (the map fills it), the sections with backdrops. Dot patches and the "?" hidden ≤720px; tints stay.
Coral `var(--c)` is not defined inside `.lt-wrap` (it made a whole gradient invalid), so the rail dots use the hex values.
`kti.report` logged out: 200, 1 H1, 10 FAQs closed, form 82394 + reCAPTCHA, 0 bad links/images, ogIsHero; layout clean at
320 / 375 / 768 / 1440 / 1920. Section heights unchanged (576 / 780 / 774 / 667 at 1440).
Written down: `DESIGN.md` (signature motifs, look line). One-off otherwise; say "rule" to make "decorate plain sections
with tints, dot patches and the rail" a Lunch Talk default.

**Tweaks 5 follow-up (2026-11-26) · live, sha `e75de88d0264000f`.** User: "Can you discard the tints. It's ugly, and the
question mark too." Removed the corner tints from §5, §6, §7 and §12, and the §12 "?". Kept: the dot patches (§5, §6,
§7), the connector rails (§5, §7) and the §6 photo frame. §12 FAQ is plain again. d38e5ec89780ce29 → e75de88d0264000f;
`kti.report` clean at 320 / 375 / 768 / 1440 / 1920.

**Tweaks 5 follow-up 2 (2026-11-26) · live, sha `12f89998d571cca8`.** User: "I don't like the little grid patches too."
Removed the rust dot patches from §5, §6 and §7. What remains of Tweaks 5: the connector rails (§5, §7) and the §6 photo
frame. e75de88d0264000f → 12f89998d571cca8; `kti.report` clean at 5 widths.

**Tweaks 5 follow-up 3 (2026-11-26) · live, sha `ae117517ea555367`.** User: "Move the handwritten tagline in the FAQ
section further up. The same too in the map section." §12 FAQ and §9 Locations: the tagline now sits at the top of the
heading block, level with the H2 (`align-self:start` + 20px), not at its base: FAQ 81 → 12px from the label line, map
54 → 8px (1440). Two-column headings only (column ≥921px); below that the heading is one column as before. Hero and
Audience taglines unchanged. 12f89998d571cca8 → ae117517ea555367 (the save call timed out in the hidden pane; sha read
back, one copy of the rule); `kti.report` clean at 5 widths.

## Tweaks 6 (2026-11-30) · website unchanged, sha `ae117517ea555367`
User: "Can you regenerate new images? I noticed that the images used for the live webpage is the same woman. Please
follow the template's images as your inspiration." Cause: the mock-up itself shows one woman (printed kurta) in all four
photo slots, and the Stage 4 prompts copied her into every photo; hero and workplace were also near-identical shots of
the same three people. Rewrote IMG-01 to IMG-04 in `image-prompts.md`: each photo keeps its mock-up scene, framing, face
positions and light, but has its own people and nobody repeats (hero: woman in a teal kurta, older man in a charcoal
blazer · workplace: a different event, woman in a rust kurta and a Sikh man in a grey jacket · delivery: speaker in her
forties in a green handloom sari · CTA: young man in a sky-blue shirt and beige blazer). New file names end `-2` so the
old uploads stay until the swap. Backdrops BG-01 to BG-08 unchanged (no people). Nothing saved to the website: the user
generates the photos in ChatGPT, uploads them, then the swap is `kti.finalPhotos` (`check-photos.py --map`).
Written down: `shared/rules/image-prompt-rules.md` (each photo its own people). Say "one-off" to keep it to India.
