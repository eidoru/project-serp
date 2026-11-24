# Review notes · New Zealand · Lunch Talk (Fear of Networking)

Preview only. Editor and `page-copy.html`: sha `5f3c5b80dffe51b2` (2026-11-24).

## Mock-up vs page (before the user's first review, 2026-11-24)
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
| Footer | navy with a wave top | KTI global footer content + © 2026 |

## Layout check (preview, signed in, 320 / 375 / 768 / 1440 / 1920)
- No sideways scroll, 1 H1, 10 FAQs closed (one open at a time, tested), no uneven card rows, 24px padding everywhere, no text
  under 12px, no broken images; 4 photos from 768px up, none at 375 / 320.
- `tooWide` lists only the ground line of the delivery drawings (drawn past the SVG's edge and clipped by it): not visible.
- 21 page links on the site: all 200, no redirects. Form 87048 shows with phone +64 and reCAPTCHA. Form card = side cards (847px).
- The page's own text has no "Israel" (the word is only in the form's phone-country list).

## For the user
- IMG-02's stand-in (a walker at a lake) doesn't match the topic; the Stage 5 photo replaces it.
- **Page options not set yet, on purpose:** a preview save writes Avada page options to the live page at once, so title bar Hide,
  footer No and Show First Featured Image No would change the old live page. CSS hides the title bar and theme footer in our page
  meanwhile. Set them, and the 100% Width template, in Stage 6 in the tab the user clicks Update in.
- Not tested: the form (the user sends the test enquiry).
