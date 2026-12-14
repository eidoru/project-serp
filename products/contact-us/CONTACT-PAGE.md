# Contact Us page job (any country, any agent)

**Start:** `Contact page job: <Country> [stage 0–4 | tweaks | push | status | audit] [answers]` (Claude Code:
`/contact-page <Country> …`). Kickoff prompts with every answer up front: `products/contact-us/PROMPT.md`.
Run every stage as `shared/PIPELINE.md` says; `python3 -I shared/tools/job.py contact <Country>` finds the stage and
lists what to read. This file holds only what is special to the Contact Us page. `C` = `countries/<Country>/`,
`P` = `C/contact-us/`. First written 2026-12-08 from the user's request (the same as the About Us page:
`products/about-us/ABOUT-PAGE.md`), URL given as `https://<country>.knowlesti.com/contact/`.

## About the Contact Us page
- **What it is:** the domain's *Contact Us* page: where every "Send an Enquiry", "Discuss your training needs" and
  footer contact link of the domain lands (`shared/rules/footer.md` → "Send an Enquiry →" target). One per domain, on
  every domain (old Avada sites and new Elementor sites alike).
- **Its address differs per domain** (checked 2026-12-08): Nigeria `/contact/`, Philippines **`/contact-us/`**. On
  Philippines, `/contact/` is a WordPress guess that redirects to a *Contact Center Training* lunch talk: **never trust a
  redirect.** At Stage 0 take the page from the **site menu's "Contact Us" link**, record its final URL, slug and post
  ID in `C/DOMAIN.md`, and check that the page found really is the contact page (its title and form).
- **Two pages, like every product since 2026-12-02** (`shared/PIPELINE.md` → Draft page and push): a **draft page** the
  agent creates at Stage 2 (slug `<live slug>-draft`, e.g. `contact-draft`, title *Contact Us (Draft)*), where every
  change is saved; the **live page**, backed up at Stage 1 and changed only by the push on the user's word ("push to
  live"). The push keeps the live title, slug, status, parent and its own Yoast title. **Until the push, the live page's
  old form keeps taking enquiries:** never edit or remove it.
- **The words:** the checklist (`rules/contact-checklist.md`) · the **mock-ups** for the look and the copy the checklist
  leaves open · the **live page** for the real contact facts · new copy only to fill a gap.
- **Contact facts are never invented** (`shared/rules/content-rules.md` → Wrong emails, phones, addresses): email always
  `contact@knowlesti.sg`; a phone number, office address or business hours only from `C/DOMAIN.md` → *Country content →
  Contact details* (Stage 0, from the live Contact page or the user). None → no phone line and no address (the form's
  phone field carries the country code). A mock-up's phone, address, map pin or "24/7" line is a design example.
  Seen 2026-12-08: Philippines' rebuilt Contact page shows **+65 6714 6663** (KTI Singapore); use it on another domain
  only when that domain's own pages show it or the user says so, and record it.
- **Reference build:** Philippines' Contact page (`/contact-us/`, wrapper `.ktc`, built outside the project on
  2026-09-29, WPForms 91577: hero with contact facts, form + "We're here to help" panel, what you can ask us about, what to
  include in your enquiry, from enquiry to delivery, available across the country, FAQ, CTA). Its figures "10,000+
  professionals trained", "500+ organisations", "4.8 / 5" are **not** confirmed facts: never copy them. Use it for the
  sections and their layout, never its palette or fonts.

## What differs from the other products
| Topic | Contact Us page |
|---|---|
| Live page | the domain's *Contact Us* page (Stage 0 finds it from the menu: `/contact/` or `/contact-us/`) |
| Section order | the **mock-ups'** order; the form sits high (in the hero or straight after it) |
| Hero | eyebrow "Knowles Training Institute · [Country]" · H1 "Contact Knowles Training Institute [Country]" · 1–2 lines (reply within one working day) · buttons: **send an enquiry** (→ `#cu-enquire`) and **browse corporate courses** (→ the hub, new tab) · contact facts (email · response time · delivery · coverage; phone only from `DOMAIN.md`) |
| Form | **our** contact form: a copy of the domain's Customized form with its own name and subject (`shared/rules/forms.md` → Contact page). Never the live page's WPForms; a mock-up's fields never change it |
| Map | the country's one map (`C/map/`) in *Available across [Country]* (checklist §6) |
| FAQ | exactly 10 (the house rule): questions about getting in touch, quotes, dates and delivery |
| Testimonials | none by default (a mock-up section of reviews: 3 real ones, word for word) |
| Footer | the global footer (`shared/rules/footer.md`): in-page on Avada sites (theme footer hidden); on Elementor sites the site's own footer (`data-site-footer`) |
| Editor | Avada Code Block **or** Elementor: Elementor sites save as the leadership mother page does (`products/motherpages-leadership/LEADERSHIP-PAGE.md` → Saving on an Elementor site: HTML widget · shortcode widget with the form · HTML widget) |
| Wrapper · ids | `.cu-page` · `cu-…` |

## Defaults (no questions; the job command may change any of them)
| # | Decision | Default |
|---|---|---|
| 1 | Content | the checklist + the mock-up's copy for gaps |
| 2 | Form | a copy of the domain's Customized form (Pakistan **84464** when the domain has none yet), own name `Contact Us (<Country>)` and subject `Contact Enquiry (<Country>)` (`shared/rules/forms.md`) |
| 3 | Phone · address · hours | only from `C/DOMAIN.md` → Contact details; none → left out |
| 4 | H1 · SEO | H1 "Contact Knowles Training Institute [Country]"; keyphrase "contact Knowles Training Institute [Country]"; meta description 120–140 characters with the keyphrase; the live page keeps its own Yoast title at the push unless the user says otherwise |
| 5 | Enquiry panel | the Nigeria-style solid panel beside the form (`products/customized-corporate/rules/customized-checklist.md` → Styling rules), the mock-up's copy |
| 6 | Map | the country's one map with its cities |
| 7 | Footer | the global KTI footer (Avada: in-page, theme footer hidden; Elementor: the site's own) |
| 8 | Spelling | the domain's |
| 9 | Photos | ~2–3 (hero, the enquiry panel or "we're here to help", CTA background), hidden on phones ≤767px where they only decorate |
| 10 | Icons and card art | SVG Style D (`shared/rules/svg-style-guide.md`, the library in `shared/icons/`) |
| 11 | Push | only on the user's word |

## Stage notes
### Stage 0
- Find the live Contact page from the site menu (above): *Live page URL*, *Live post ID*, *Live page builder*, the form
  it has now (plugin and ID: it keeps working until the push); the draft slug `<live slug>-draft` free.
- *Contact details* (country part): what the live Contact page and the domain's other pages show (phone, office,
  hours, time zone). Nothing shown → `none published (<date>)`; the user may give one in a job command.
- Form (N6): copy the domain's Customized form (its export → own name and subject → import → check the re-export),
  or import Pakistan 84464 localised when the domain has none. Record *Contact form ID*. The user adds the reCAPTCHA
  keys if the site has none.

### Stage 1
- Back up the live page first (Elementor → `P/live-page.json`, Avada → `P/live-page.html`, as the About page:
  `products/about-us/ABOUT-PAGE.md` → Stage 1) and read its words (the real contact facts, the response-time promise).
- Transcribe each mock-up section into `section-map.md` and map it onto the checklist; every contact fact gets its
  source. "What you can ask us about" links only to real pages (checked for content).
- SEO: keyphrase "contact Knowles Training Institute <Country>"; SEO title and breadcrumb = the H1.

### Stage 2
- New site: copy `products/contact-us/tools/starter-build.py` to `P/build-page.py`; change the constants, the palette
  (`DESIGN.md` → *Build values*), fonts, breakpoints, each section's layout from the mock-up slices and the words from
  the section map. Then `grep -i <other country> build-page.py` is empty.
- Save: Avada `kti.create({title: 'Contact Us (Draft)', slug: '<live slug>-draft', html: 'kti:page', like: <live ID>,
  formId})` then the editor once (options + SEO); Elementor `kti.elCreate({…, layoutFrom: <live ID>, formId})` +
  `kti.elFlush` + `kti.seoMeta`. Check at the first save that the form renders with its CAPTCHA (preview, signed in).
- Push on the user's word: `kti.push(draft, live, {expectSha, expectLive, formId})`; from then on the live page uses
  our form. Tell the user in the push report that the old form (named, with its ID) no longer shows; it stays in its
  plugin, untouched (`shared/rules/forms.md` → Replaced forms are left alone).

### Stage 4
- File names `contact-knowles-training-institute-<country>-<section>-<code>.webp`. Photos: a consultant on a call or at a desk,
  a team meeting, a [Country] city view for the CTA; no writing on screens or boards.
