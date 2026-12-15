# Review: supervisor's "Page Tweaking Checklist" (10 Oct 2026) vs the Qatar Fear of Networking page

Checked 2026-11-18 on the **preview** (the newest build; the live page holds an older build from 14:18),
measured at 320 / 375 / 768 / 1024 / 1280 / 1440 / 1920 px. Nothing was changed during this check.

## A. Passes
- No sideways scroll at any width; nothing runs past the page edge (one small span at 320px only).
- One H1, no duplicate IDs. 10 FAQs, all closed on load, one open at a time.
- Links to other pages open in a new tab; `#` links never do. Every Request button scrolls smoothly to the form.
- One hero button → form, the other → lunch talks hub ("Browse Lunch Talk Topics").
- All 4 photos are real `<img>` with alt text, lazy-loaded (hero eager), no photo used twice.
- No fees, no "60 minutes"/"2-4 hours", no "Lorem"/"undefined", no phone number, no language claims, no reviews.
- Heading → subtitle gap is 12px in every section.
- Neighbouring sections alternate backgrounds.
- Enquiry: the "Get in touch" label sits above the form card; the info card and form card are the same height (756px).
- Customized page linked from the customisation section; URL taken from the site; it opens (200).
- Map drawn from real boundary data and OSM coordinates; it sits before the related talks ("Top 6").
- Related talks are 6 cards (3×2 / 2×3 / 1×6). Workplace cards 6. Audience 5 + message tile = 6.
- Yoast: SEO title = H1 text, within width; keyphrase; 136-char meta description with it; FB/X + featured = hero.
- Old content backed up (`backups/backup-2026-11-18.html`). Theme footer hidden only with the user's OK.

## B. Fails I can fix (no conflict with the user's decisions)
1. **Broken links (404):** footer "Leadership Training" → `/leadership-skills-training-courses-workshops-in-Qatar/`,
   and the form's privacy link → `/privacy-policy/` (the site's own hub links there too, so it's a site-wide 404).
   Fix: point Leadership to the Corporate Courses page; privacy link → ask which page to use, or remove it.
2. **Text under 12px:** "Most popular" badge (11px) and the footer logo line "Training Institute Qatar" (11px).
3. **Titles beside icons wrap onto 2 lines** (e.g. "Industry Events & Conferences", related-talk titles,
   region names, "Commonly known as" chips) → put the icon above the title, or adjust columns/size.
4. **Lonely last-row cards:** framework steps 3+3+3+1 on tablet; durations, learning flow and customisation 3+2;
   facts strip 3+2 / 2+2+1; region cards 2+2+1. → choose column counts that fill rows (e.g. 5→5 or 2+3 centred, 10→2×5).
5. **Hero/CTA buttons stack on phones**; the checklist wants one line down to 320px → smaller text on small phones.
6. **reCAPTCHA** is 84% on phones; the checklist says 88% on phones and 80% at ≤360px.
7. **Subtitle → content gap** is ~49px; the checklist says 32px.
8. **Reduced motion:** hover cards still lift; the checklist says shadow only.
9. **Hero photo fade** uses a white gradient laid over the photo; the checklist says fade the photo itself (mask).
10. **WordPress page title** "10 Ways To Overcome A Fear Of Networking Lunch Talk" ≠ H1 "...Lunch Talk in Qatar"
    (it feeds the breadcrumb and the enquiry email) → change the title in the editor (saved on Update).
11. **Media Library alt text** is empty for the 4 new images (the page has alt text) → fill it in (a site data edit).

## C. Conflicts with the user's own instructions or the SOP: user's decision
| Checklist says | This build (because) |
|---|---|
| Section padding 64px (48px phones) | 24px (SOP design rule D2) |
| Hero photo + its text hide ≤1279px; big photo panels hide ≤1024px | Photos show on all capable devices; hidden only on small low-res phones (SOP D11) |
| No "hybrid"; delivery = onsite, virtual or arranged venue | "Hybrid" in facts, delivery cards, FAQ, help panel (SOP Lunch Talk checklist requires Onsite/Virtual/Hybrid) |
| Group size 1–25 | Form offers 1-9 / 10-25 / 26-50 / Others; FAQ says "small teams and large groups" (forminator-form.md, from the Seychelles form) |
| Enquiry form = WPForms; fields Name, Email, Contact No., Additional Message (optional), tickbox | Forminator (user: "Forminator, never WPForms"); SOP field set incl. Team Size and required Message |
| No footer inside the page | In-page KTI footer, theme footer hidden (user's footer rule, 2026-11-18) |
| Customisation ends with a **green** band "Need a programme built around your team?" + "Explore Customized Training" + a linked phrase in the intro | Maroon band "We'll Customise It for Your Team." + "Explore Customisation Options" (now linking to the Customized page) |
| Map section = the Customized page's map section copied as-is ("Planning for several teams or sites?") | Own accurate Qatar map + 5 region cards (user asked for an accurate template-style map) |
| Hero photo generic for the country (`lunch-talk-qatar-hero.webp`, 1800×1200, no topic) | Topic-specific networking-lunch hero, 1600×1600 |
| Image prompts: spell out any words in scenes; no "no text/logo" lines; prompts saved as `<file>.prompt.txt` | One `image-prompts.md` with "no text/logos" (image-prompt-rules) |
| Publish every update right away | Never Update/Publish; the user clicks Update (user, 2026-11-18) |
| Page template Elementor Full Width | Not applicable: this site uses Avada → 100% Width |
| Closing CTA ≥ (implied) same spacing as others | CTA has extra inner padding by the user's request |

## Status (2026-11-18, later)
- The user decided on C: keep Forminator, keep the in-page footer, don't publish, keep our map, no green band, ignore the
  generic-hero rule; hide hero ≤1279px and big photos ≤1024px; try 64px padding; "hybrid" still open.
- These, plus all 11 B fixes, were applied, then **undone at the user's request ("Everything from this round")**.
  The page block is back to the pre-checklist version (sha 8380cc30…, verified), the WordPress title is back to
  "10 Ways To Overcome A Fear Of Networking Lunch Talk", and the 4 Media Library alt texts are empty again.
  A copy of the generator with the fixes is in the session scratchpad (`build-page.round-backup.py`), if needed later.
- Unchanged: Yoast fields, featured image, 100% Width template, hidden title bar, footer options (Step 5).
- Site issue seen during this round: qatar.knowlesti.com returned HTTP 500 on about half of all requests
  (homepage, hub, REST API). Not caused by page edits; worth reporting to whoever manages the server.
- Footer link check (2026-11-18): 19 of 20 links work. "Leadership Training" →
  /leadership-skills-training-courses-workshops-in-Qatar/ returns 404. **User chose to leave it as is.**

## Footer details from the home page · 2026-12-15 · live 79666 (sha c033f078a330d18f → f16ab5411ae2a3b1)
User (from the leadership session, Tweaks 6): *"Yes, update the footer on all Qatar pages"*, the in-page footer's details
to follow the home page's footer (`DOMAIN.md` → Footer details). This replaces the 2026-11-18 "leave the Leadership link
as is". One `kti.edit` (5 changes), Updated live: Quick Links + Download Course Brochure · the home page's 8 Course
Categories, each to its own page (Leadership Training → `/leadership-training-courses-in-qatar/`, was a 404) · phone
+65 6714 6663 first under Contact Us (a line phone icon in the page's own icon style) · a © bar, which the page lacked:
Copyright © 2026–2027 | Knowles Training Institute Qatar | All Rights Reserved | Privacy Policy | Terms and Conditions |
Cookies (the knowlesti.sg pages), full width under the columns. Builder too.
- Saved sha before the change was `c033f078a330d18f` (modified 2026-12-07), not the last logged `99c8515ba7b5847d`: the
  page had changed since the last log; worked from what was saved.
- The unsaved preview version of 2026-11-19 (autosave 90299, the mobile alignment tweak) was left as it is. It holds the
  old footer, so restoring it in the editor would undo this change. Still open.
- Checks: `kti.report` at 320–1920: no footer flags (the body flags `.lt-steps`, `.lt-grid`, `.lt-wp__cards`,
  `.lt-regions` were there before); the © bar one line at 1920. The link check's one bad link, `/privacy-policy/` 404,
  is the line under the form ("See our privacy policy"), not the footer: unchanged.
- Seen: the page now answers at `/10-ways-to-overcome-a-fear-of-networking-lunch-talk-in-qatar/` (the logged URL redirects there).
