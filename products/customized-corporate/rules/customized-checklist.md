# Customized Corporate Training Page — Content Checklist

**Source: the user's checklist, 2026-11-19** (based on the UAE page, ae.knowlesti.com page 89428).
It **supersedes the template's copy and section contents**; the templates still set the look (`DESIGN.md`).
Content is required; design is flexible (layout, shapes, card styles and colours follow that country's templates,
within `shared/rules/design-rules.md`). First applied: Pakistan, 2026-11-19 (page 84403).

- Placeholders: `[Country]` = the domain's country · `[City]` = a main city there.
- Tags: **Fixed** = same text on every domain (only the country changes) · **Per country** = set per domain
  (locations, links, reviews, contact inbox, spelling).
- **Spelling:** one spelling throughout, title included (UK "customised / programme" or US "customized / program"),
  matching the rest of that domain. Pakistan: **US** (title + slug are "customized").
- **Images are described, not fixed:** every photo set in [Country] (local people, offices, landmarks), alt text, WebP.
- **Optional** (keep if the country's template has them, else remove): handwritten taglines · bottom bars and banners ·
  decorative illustrations (behind the content, no height of their own: U24) · the optional images below.
- Every section except the hero (U23): small uppercase eyebrow + H2 + intro, unless noted. No section numbers (D1). One H1 only.

| # | id | Section | Must contain |
|---|---|---|---|
| 1 | `ct-hero` | **Hero** | **No eyebrow** above the H1 (design rule U23; user, 2026-11-25) · **H1 "Customized Corporate Training in [Country]"** (only H1) · 1-line subtitle (e.g. "Tailored learning for high-performing [Country] organizations.") · short description: Knowles helps organizations run existing courses, customize proven programs or build bespoke learning (fixed) · hero image: a corporate team in a training workshop with a facilitator, recognisably [Country] · 2 buttons: **start your enquiry** (→ `#ct-enquire`) and **browse corporate courses** (→ course hub, new tab) |
| 2 | `ct-formats` | **Training formats strip** | 5 quick facts: in-house at your office · live online anywhere in [Country] · blended learning · 1,500+ courses · tailored to your team and goals |
| 3 | `ct-why` | **Start with what you see at work** | Heading "Start with what you see at work" + intro: you don't need to diagnose the training need yourself (fixed) · **4 example quotes**: problems a manager might describe in their own words (e.g. "Our new supervisors were promoted for technical skill, not for leading people."). They are examples, not testimonials: no names or companies · **3 promises**: no training brief needed · reply within one working day · ask before you commit · (optional) [Country] city/workplace image, up to half the section |
| 4 | `ct-enquire` | **Enquiry form** | Heading (e.g. "What would you like your team to achieve?") + intro · **form: the Nigeria Customized form** (`shared/rules/forms.md`; user, 2026-11-19: "keep the Nigeria form", this overrides the checklist's SG-form layout and "Training topic or course title" field) · privacy note: details used only to respond, with a link to the privacy policy · (optional) image of professionals in [Country], up to half the section, darkened/faded |
| 5 | `ct-approach` | **Three ways to build the right program** | Heading + intro · 3 options, each icon + name + 1–2 lines: **Run an existing course** (from 1,500+ courses) · **Customize a course** (sector, team and objectives) · **Develop a bespoke program** · (optional) card band with a button to the enquiry form |
| 6 | `ct-fit` | **What we can fit to your team** | Heading + intro · image: colleagues in [Country] planning a tailored program · 6 elements (icon + name + 1 line): objectives and content · examples and industry context ([Country] market) · activities and scenarios · roles and experience levels · duration and format · sequence and pathways |
| 7 | `ct-journey` | **A clear next step at every stage** | Heading + intro · 4 numbered steps (name + 1 line): Tell us your priorities · We clarify the requirement · We recommend an approach · You review the proposal (content, format, timeline and investment) |
| 8 | `ct-topics` | **What does your team need to strengthen?** | Heading + intro · ~7 topic tiles, each an SVG icon/illustration (not a photo; the icon itself fills the tile's art area, no pattern or drawn scenery behind it: user, 2026-11-25, India), a name and a link to a **real category page** on the domain (leadership, corporate communication, interpersonal communication, sales, customer service, soft skills, personal development) · "See all" link to the course hub |
| 9 | `ct-locations` | **Planning across teams and locations?** | Heading + intro: training across multiple sites, flexible delivery · 4 planning options: multi-site delivery across [Country] · multiple cohorts and phased rollouts · pilot sessions · in-person / virtual / blended · **map** of [Country] (main element of the panel), real borders, each location pinned at its true position and labelled (Lunch Talks layout-rules → maps) · location list in text with a count summary using the country's own regions (e.g. "7 Emirates, 11 Locations") |
| 10 | `ct-testimonials` | **What clients say** | Heading + intro · **3 real reviews, word for word** from [Country]'s reviews page, each with **company logo, quote and attribution name only: no course, no date** (user, 2026-11-26, every product: `shared/rules/content-rules.md` → Testimonial card format; the Pakistan and India pages keep their course lines (and Pakistan its dates) until the user says so) (logo matches the company). No reviews page → another KTI domain's (e.g. knowlesti.sg). Prefer reviews not used on the course template page |
| 11 | `ct-faq` | **FAQ** | Heading (e.g. "Questions we are asked most") + intro naming [Country] · **exactly 10**, all closed on load, one open at a time; topics: choosing the right course · where training is delivered in [Country] · live online and in-house · response time · several teams or locations at once · what can be customized · industry-specific examples · what affects the quote and lead time · how far ahead to book · certificate · the locations answer names the same cities as the map · answers based on KTI's published FAQ answers, not invented · closed rows all the same height (user, 2026-11-19), **two columns of 5** even when the mock-up shows one (user, 2026-11-25; one column on phones) · (optional) [Country] image as section background |
| 12 | `ct-cta` | **Shape the right program for your team** | Heading + intro · [Country] skyline/landmark image **as the background** · button to explore all corporate courses (hub) · 4 benefits: tailored to your goals · practical and relevant learning · support from [Country]-based experts · results that make a difference. **No promise cards over the photo** (user, 2026-11-19: "Remove the ct-promises inside the ct-cta section") |
| — | `ct-footer` | **Global footer** | Not part of the checklist: the **common KTI footer** used on Nigeria + Qatar (`shared/rules/footer.md`), built in-page and localised (user, 2026-11-19). Theme footer hidden |

## Styling rules from the Pakistan review (user, 2026-11-19; carry to every domain)
- **Blockquotes on tinted cards:** Avada gives every `blockquote` a grey (#f6f6f6) box. Reset it
  (`.ct-page blockquote{background:transparent!important;border:0!important;padding:0!important;margin:0!important}`).
- **Cards in a row line up:** cites (quote cards, testimonials) and card icons (approach cards) sit on the same
  line in every card of a row, whatever the text length. Use CSS `grid-template-rows: subgrid` (each card spans the
  shared rows), not fixed heights.
- **Enquiry section = Nigeria layout:** no big photo. A solid deep-colour panel (brand gradient) beside the form,
  its content **vertically centred** on the form's height, restyled for the space (larger heading, icon-bubble list,
  a contact line). The form side sits on a plain tint.
- **Closing CTA buttons = hero buttons** (same text, order and targets; user, 2026-11-19).
- **Enquiry panel copy comes from the domain's template** (eyebrow, intro, focus-area list), not from Nigeria (user, 2026-11-19).
- **FAQ rows:** every closed row the same height (summary `min-height` with room for two lines).
- **Theme `ul` padding:** `.ct-page ul{padding:0}` beats a bare class, so list padding/margins need `.ct-page .ct-…` (the enquiry list lost its padding this way).
- **Section H2 size:** Avada's `.post-content h2` (0,1,1) beats a bare `.ct-h2`; scope it as `.ct-page .ct-h2`.

## Photos (~4, `shared/rules/fidelity.md`)
Hero · Fit-to-your-team · CTA skyline background · (optional) one more. Topic tiles, map and footer are SVG/CSS.
- **Prompt ratios (2026-11-19, Pakistan):** these slots fill their layout (`aspect-ratio:auto`), so their shape changes with
  width. Measure each slot on the saved page (`kti.slotsAt`, 820–2560 px) and pick a ratio that crops well across the range
  (Pakistan: hero 0.87–1.33 → 1:1, fit 0.70–1.78 → 1:1, CTA background 1.9–2.9 → 12:5). Give each prompt a safe area
  that avoids the overlaps (hero panel diagonal, facts strip, CTA gradient).
- **Frame people close (user, 2026-11-19, Pakistan):** the hero and fit photos came back as wide room shots with small people,
  and had to be zoomed in CSS. Prompts for people photos ask for a **medium shot: the group fills about 70% of the frame
  width, faces large and clearly visible**, with little empty floor or ceiling. Don't ask for "generous space around the group".
- **No writing on boards** (user, 2026-11-25, India; replaces "Readable whiteboards", 2026-11-20, Pakistan): `image-prompt-rules.md` applies
  (no text, no exceptions for new countries). Leave whiteboards and flipcharts out of the prompt, or out of frame, even when
  the mock-up photo has one: a blurred or smudged board looks censored and makes visitors think the photo is AI-generated.
  Pakistan's hero is the only kept exception.

## SEO & final checks
Written in the section map (Stage 1), set at the first save (Stage 2), no separate yes (user, 2026-11-26): Yoast SEO
title = H1 · keyphrase "customized corporate training in [Country]" · meta description 120–140 chars with the keyphrase ·
breadcrumb = H1. At Stage 4: featured image = hero (Yoast's Facebook/X image follows it).

- **Media Library alt text (user, 2026-11-19, Pakistan; automatic since 2026-11-26):** when the final images are uploaded,
  each item's alt text is set in the Media Library too (the same text as the page `<img>`, from `image-prompts.md`;
  uploads arrive with it empty). `kti.finalPhotos` does it, without asking.
