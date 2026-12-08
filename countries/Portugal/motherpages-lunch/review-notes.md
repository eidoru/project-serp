# Portugal · Lunch mother page · review notes

## Stage 2 · 2026-12-08 · draft 9255 (sha fc27994930501c37)
Built by `build-page.py` from the mock-ups' slices (no kti_mother); one Elementor HTML widget, no form, the site's own
footer. Checks: `check-page.py --no-form` OK · `kti.layoutAt` 320 / 375 / 768 / 1440 / 1920 clean (no sideways scroll,
spill, out-of-box, dead space, uneven rows or text starts) · one H1 · Yoast title, description (128 chars), keyphrase and
breadcrumb printed · all 235 page links answer 200 directly (one at a time; the report's parallel link check got 522s
from the site under load). By hand: an area tile (Productivity → its card with all 18 talks, scrolled to the library) ·
a search that finds a talk in another area ("storytelling" after a Productivity filter → Business Storytelling,
filter back to all) · the area filter (Finance) · "View all 25 topics" / "Show fewer" · the hero search ("feedback" →
the library) · the no-match message and its reset · talk links open in a new tab.

| Section | Mock-up | Verdict |
|---|---|---|
| Hero | T1 s01 | **matches**: pill, slab H1 on two lines, gold tagline, search with the orange button, two buttons, curved photo, azulejo tiles. *Differs on purpose:* no arrow in the hero buttons (design rule U32); "Request a Proposal" (no topic-list file) opens the Contact page; the intro says 60 to 90 minutes (the hub's), not 30–120 |
| Area strip | T1 s02 | **matches**: white icon tiles on a pale band, each area's colour. *Differs on purpose:* 16 tiles in 2 rows of 8 (no AI & Digital: no talk) |
| Library | T1 s03–s04 | **matches**: eyebrow, slab H2 with the count, search + filter, 3 columns of area cards with orange numbered circles, cream count pills, "View all n topics", the navy promo tile with the star and the Lisbon skyline. *Differs on purpose:* the promo tile is last and two columns wide (section map Q6); the talks are the hub's real ones, A–Z (the mock-up's are invented); cards with 6 or fewer talks (Customer Service, Finance) end with "Suggest another topic" (Contact page) instead of "View all"; the Filter is a drop-down of the 16 areas |
| Help cards | T2 s01 | **matches**: 3 white cards, big flat icons (gold people, teal gears, orange calendar), slab H3s, the centred navy button to the Customized page, the azulejo corner |
| Facts strip | T2 s02 | **matches**: 7 columns with rules, white icon circles, slab figures. *Differs on purpose:* published figures only (230+ topics, 60–90 mins, Onsite / Online / Blended, 500+ organisations, 10+ locations across Portugal: section map Q5) |
| Get in Touch | T2 s03 | **matches**: big slab heading, the 3 badges, the "We're Here to Help" panel (phone, email, the domain), the bar chart, the KTI mark and tagline, the skyline photo at its foot, the azulejo corner. *Differs on purpose:* **no form** (user, Build command): a card with three things to tell us and a **Send an Enquiry** button to `/contact-us/` (new tab) in the form's place; the panel's web line shows portugal.knowlesti.com (not www.knowlesti.sg) |

Not ours (seen on the page): the site footer's logo image is broken ("knowles logo"), and the Joinchat / Tawk.to chat
buttons sit over the page's lower right corner, as on every page of the site.

### Still open (each with its default)
1. **Contact link:** the buttons go to `/contact-us/`, because `/contact/` redirects to a lunch talk page on this site
   (default: `/contact-us/`; recorded in `DOMAIN.md` → Notes and the Lunch part).
2. **Promo tile photo:** its own slot IMG-03 with the same stand-in as IMG-02 (default: one Lisbon skyline image serves both at Stage 4).
3. **Cards with ≤ 6 talks** end with "Suggest another topic" → Contact page (default) · or no footer line.
4. **The site footer's broken logo** is the theme's, outside this page (default: left as it is; a site change needs your OK).
