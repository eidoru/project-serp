# Review notes · New Zealand · Lunch Talk (Fear of Networking)

Signed off: 2026-11-24 (user), after round 4, sha `cd34c884869a7dc3`

Live 2026-11-24: sha `95d446a90f7a9366` (signed-off layout + final photos + 2 tweak rounds after go-live).
Final sign-off: 2026-11-24 (user). Form tested by the user (emails arrived).

## Mock-up vs page (before the user's first review, 2026-11-24; round 1 below changes §1, 2, 3, 6, 7, 8)
| § | Matches the mock-up | Differs on purpose |
|---|---|---|
| 1 Hero | wave-cut photo to the right edge, tinted pills, fact chips, wave lines, handwritten tagline | talk title is the H1; one tagline; 5 facts |
| 2 About | fern, chips, 3 check-list cards, narrow context card | context photo → line-drawn hills |
| 3 Framework | navy band, 5×2 white cards, number chip + icon, takeaway strip | no coast photo; no fern (as the mock-up) |
| 4 Formats | 5 tinted flow cards with a joining line, 5 duration cards, tagline | format names and "Most popular" badge added |
| 5 Audience | 5 white centred cards | — |
| 6 Workplace | wave-cut photo left, 2×3 cards, tagline; photo = card grid height (482 = 482px at 1440) | hills strip dropped; card band added |
| 7 Delivery | tinted cards with line drawings, white strip, photo top right behind the cards | ticks added |
| 8 Customise | 5 cards, green band with tagline | band button → Customised page (new tab) |
| 9 Locations | text left, map right, 5 region cards, tagline | real borders; 15 KTI places only; flat aqua; card band instead of a lone button |
| 10 Related | 3×2 cards with round arrow | icon panels instead of photos; label "Top 6 lunch talks for New Zealand" |
| 11 CTA | navy band, wave-cut photo, 2 buttons, feature row | before the FAQ |
| 12 FAQ | 2 columns, tinted number circles | 10 questions, all closed |
| 13 Contact | form card, promise cards, direct-contact card | SOP form fields; no city photo; help list added |
| Footer | navy with a wave top | KTI global footer content + © 2026–2027 |

## Layout check (preview, signed in, 320 / 375 / 768 / 1440 / 1920)
- No sideways scroll, 1 H1, 10 FAQs closed (one open at a time, tested), no uneven card rows, 24px padding everywhere, no text
  under 12px, no broken images; 4 photos from 768px up, none at 375 / 320.
- `tooWide` lists only the ground line of the delivery drawings (drawn past the SVG's edge and clipped by it): not visible.
- 21 page links on the site: all 200, no redirects. Form 87048 shows with phone +64 and reCAPTCHA. Form card = side cards (847px).
- The page's own text has no "Israel" (the word is only in the form's phone-country list).

## For the user
- Live since 2026-11-24 (sha `b305676bf5623f6a`); final photos in, page options and SEO set with the Update.
- SEO title = full H1 (user), 634 px: Google may cut the end.
- Between about 875 and 920 px the workplace photo is narrow and trims the backs of both heads.
- Form tested by the user: the enquiry emails arrived (2026-11-24).
- Media Library alt text added to 87049–87052 (user OK, 2026-11-24).

## Round 1 (user, 2026-11-24)
| # | Request | Done | Status |
|---|---|---|---|
| 1 | Remove the palm leaf on headers | the silver fern is gone from every section header; headings now line up with the cards | signed off |
| 2 | Perhaps more margin between sections | 24px → 48px top and bottom (36px on phones) | signed off |
| 3 | Hero: facts strip instead of `lt-chips` | full-width white strip, 5 facts with colour icons and dividers (3 + 2 on tablets, a list on phones) | signed off |
| 4 | About: a more creative `lt-known` | 5 tilted networking name badges ("HELLO, I'm also called …") in handwriting; 2 per row on phones | signed off |
| 5 | Framework: `lt-take` as wide as the grid | 1039 = 1039px at 1440, 1144 = 1144px at 1920 | signed off |
| 6 | Workplace: label left, off the image | moved to the section's left edge and the photo's lower curve opened a little; 0 of 441 test points on the photo at 1440 and 1920 | signed off |
| 7 | Delivery: `lt-strip` as wide as the grid | 1039 = 1039px, 1144 = 1144px | signed off |
| 8 | Customise: remove "Tailored Relevant Real change" | removed | signed off |
| + | Found while checking | the hero's handwritten label also touched its photo: label moved right, curve opened (0 of 294 points) | fixed |

Checked 320 / 375 / 768 / 1440 / 1920: no sideways scroll, even rows, 1 H1, FAQs closed, form card = side cards (847px). Live page unchanged.

## Round 2 (user, 2026-11-24)
| # | Request | Done | Status |
|---|---|---|---|
| 1 | Hero: facts strip closer to the buttons, may overlap the image | 24px under the buttons (was 50px); the strip covers the photo's lower edge; handwritten label smaller and clear of the photo (0 of 294 points) | signed off |
| 2 | About: replace the name badges with something that fits the theme | white "Commonly known as" card beside the intro, 5 rows with colour icons (option A); B tinted tiles and C wave line shown as alternatives | signed off |
| 3 | Workplace: standard image frame like the cards | 16px corners, thin border, same shadow; as tall as the card grid (465 = 465px at 1440, 402 = 402px at 1920); its handwritten label went with the old shape | signed off |
| 4 | CTA: "Tailored" overlaps the image | photo ends above the feature row (26px gap at 1440 and 1920) | signed off |
| 5 | Top 6: equal card sizes | all 6 cards 197px at 1440 / 1920 / 768 / 375 (242px at 320); the framework and workplace grids also have equal rows now | signed off |

Checked 320 / 375 / 768 / 1440 / 1920: no sideways scroll, even rows, 1 H1, FAQs closed. Live page unchanged.

## Round 3 (user, 2026-11-24)
| # | Request | Done | Status |
|---|---|---|---|
| 1 | About: no icon on the "Commonly known as" label | removed (the 5 row icons stay) | signed off |
| 2 | Agenda: the curved line goes behind a hovered card | earlier cards now stack above later ones, so the line stays on top; it also ignores the mouse. Tested by hovering cards 1 and 2 | signed off |
| 3 | Locations: alternative to the region cards (whitespace) | one white panel of 5 region rows beside the map (572 = 572px at 1440); the three ways to deliver became a strip below; the handwritten label came out | signed off |
| 4 | Top 6: cards too high | 197px → 121px at 1440 / 1920 / 768 / 375 (164px at 320); arrow beside the title, two texts shortened | signed off |

Checked 320 / 375 / 768 / 1440 / 1920: no sideways scroll, even rows, 1 H1, FAQs closed. Live page unchanged.

## Round 4 (user, 2026-11-24)
| # | Request | Done | Status |
|---|---|---|---|
| 1 | CTA: the photo cuts off instead of following the wavy top | the photo now reaches up into the wave and is masked with the same curve; the buttons stay clickable. Stacked below the wave on tablets, hidden on phones, as before | signed off |
| 2 | Global footer: © 2026–2027, and make it a global rule | page changed; the rule was already in `shared/rules/footer.md` (other session, same day), its template line now says it too; `check-page.py` fails any page without it | signed off |

Checked 320 / 375 / 768 / 1440 / 1920: no sideways scroll, even rows, 1 H1, FAQs closed. Live page unchanged.

## Tweak after go-live (user, 2026-11-24)
| # | Request | Done | Status |
|---|---|---|---|
| 1 | Global footer: the line above the © bar should span the whole width | bar moved out of the footer's inner wrap: 1095 = 1095px at 1440, 1575 = 1575px at 1920, 753 / 375 / 320 at the smaller widths; text still centred; now a rule in `shared/rules/footer.md` | live (Update 13:42), checked |

## Tweak round after go-live 2 (user, 2026-11-24)
| # | Request | Done | Status |
|---|---|---|---|
| 1 | Hero: remove `lt-pills`, move the buttons and facts strip up, even over the photo | pills gone; buttons 99px higher at 1440 (80 at 1920, 117 at 1024); the photo is now anchored to the whole hero, so it keeps its size (526px tall at 1440, 557 at 1920) and the facts strip lies over its lower part. The handwritten "Real people / Real conversations" label came out: there was no free spot left that doesn't touch the photo | live (Update 14:18), checked |
| 2 | Locations: remove `lt-band` | removed ("Ask About Delivery in Your Location"); the 3 other bands on the page stay | live (Update 14:18), checked |

Checked 320 / 375 / 768 / 920 / 1024 / 1440 / 1920: no sideways scroll, even rows, 1 H1, no broken images, 4 photos from 768px up. Live page unchanged.

## Tweaks 1 (user, 2026-11-24)
| # | Request | Done | Status |
|---|---|---|---|
| 1 | Regenerate `image-prompts.md`: the ChatGPT photos have issues | All 4 prompts rewritten; slots measured again on the live page at 820 / 880 / 920 / 1024 / 1440 / 1920 (the hero changed after the first set) | replaced by item 2 (user: the new images were unsatisfactory) |
| 2 | Wipe `image-prompts.md`, go back to the mock-ups and prompt the photos the live page uses (4 slots); no self-check steps, the user checks | Written from scratch from the mock-up photos: hero ← template-1, workplace ← template-2, delivery ← template-3, CTA ← template-4 (over-the-shoulder conversations; the same woman in hero, delivery and CTA, as in the mock-ups). Only the sizes, safe areas and `-2` names carried over | prompts ready; waiting for 4 new images |

Faults the agent saw in the first set (the user did not list any):
- **Hero:** two look-alike women, eye-lines that miss each other, window posts that stop in mid-air and open sky above a wall, a smeared empty table over the bottom quarter.
- **Workplace:** unclear fingers under the handshake, a sharp crowd behind the pair, an event instead of a workplace (checklist §6).
- **Delivery:** trainer looks at nobody, six people squeezed on one side, two shake hands while he talks, everybody laughs, empty table over the bottom third, blue-suit man's face outside the safe area.
- **CTA:** man in green looks past the man he greets; foreground table and plant; nearly the same scene as the hero. Handshakes in 3 of the 4 photos.

**87049–87052 deleted from the Media Library (user, 2026-11-24)**: the live page shows broken photos until Stage 6 and the Update. When the new images are in (a fresh session, Stage 6): swap `PHOTOS` + focal points in `build-page.py`, set the Media Library alt text, and move the featured image and the Facebook / X image off 87051. New file names end in `-2` so the old uploads stay untouched until the user decides. All 4 alt texts changed with the new scenes. `images/` is empty (the user cleared it); the first set is still in the Media Library (87049–87052) and in git.

## Stage 6, second photo set (2026-11-24)
| Slot | Media ID | Focal point | Seen in its slot at 820 / 880 / 920 / 1024 / 1440 / 1920 |
|---|---|---|---|
| Hero | 87079 | 60% 12% | face and hand clear at every width; the man's hands are partly under the facts strip at 880 / 920 |
| Workplace | 87078 | 40% 40% | face and both hands in frame; the two colleagues drop out of the narrow crop at 880 / 920 |
| Delivery | 87080 | 62% 12% | face and hands above the cards; the badge is hidden by them |
| CTA | 87081 | 62% 8% | face and both hands in frame, top of the head not cut |

Live (b797966288e93a7c, Update 16:45 on 2026-11-24), checked; waiting for the user's sign-off on the photos.
