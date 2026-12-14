# The About Us page job (any country, any agent)

**Start:** `About page job: <Country> [stage 0–4 | tweaks | push | status | audit] [answers]` (Claude Code:
`/about-page <Country> …`). Kickoff prompts with every answer up front: `products/about-us/PROMPT.md`.
Run every stage as `shared/PIPELINE.md` says; `python3 -I shared/tools/job.py about <Country>` finds the stage and lists
what to read. This file holds only what is special to the About Us page. `C` = `countries/<Country>/`,
`P` = `C/about-us/`. First written 2026-12-08 from the user's request:

> *"I will add two new task skills for you to create. The first one is for the About Us page and the second is Contact
> Us. … It is similar to other web page tasks, just that these tasks for those two pages. The URL for both are as
> follows: https://[COUNTRY_NAME].knowlesti.com/about/ · https://[COUNTRY_NAME].knowlesti.com/contact/"*

## About the About Us page
- **What it is:** the domain's company page, *About Us*, linked from the site menu and the global footer (Quick Links).
  One per domain, on every domain (old Avada sites and new Elementor sites alike).
- **Its address is not always `/about/`** (checked 2026-12-08): `/about/` is only WordPress guessing. Philippines and
  Nigeria answer `/about/` with a redirect to **`/about-us/`**, the real page. At Stage 0 take the page from the **site
  menu's "About Us" link**, follow any redirect, and record the final URL, slug and post ID in `C/DOMAIN.md`. A URL
  that lands on another page (a lunch talk, a course) is a guess, not the About page: look again (`kti.find('About')`).
- **Two pages, like every product since 2026-12-02** (`shared/PIPELINE.md` → Draft page and push):
  - the **draft page**: a new page the agent creates at Stage 2 (slug `<live slug>-draft`, e.g. `about-us-draft`,
    title *About Us (Draft)*). **Every change of the job is saved here.** It is not public: check it through its preview
    link, signed in.
  - the **live page**: the existing About page. **Backed up at Stage 1** and **not touched** until the user says **"push
    to live"**. The push keeps its title, slug, status, parent and its own Yoast title (SEO below).
- **The words:** the checklist (`rules/about-checklist.md`) decides what each section holds · the **mock-ups** give the
  look and any copy the checklist leaves open · the **live page** and KTI's published pages give the facts · new copy
  only to fill a gap, in the mock-up's voice.
- **Facts KTI publishes** (read 2026-12-08 on philippines.knowlesti.com/about-us/, a KTI page): headquarters Singapore ·
  1,500+ corporate training courses · training since 2010 (began as Pinnacle Minds with one course) · founder and CEO
  Sancy Suraj (World Memory Championship for Singapore, Guinness World Record for a 160-colour sequence, author of *My
  First Million Digits of Pi*; full profile on knowlesti.sg) · formats onsite, at a venue or virtual · standard and
  customised programmes. Use only these, the domain's own pages, or what the user gives (recorded in `C/DOMAIN.md` →
  *About Us Page* → *Company facts*). **Never invent proof** (`shared/rules/content-rules.md` → Honesty): a mock-up's
  "500+ organisations", "98% satisfaction", "10,000+ professionals trained", award badges, client logos and named team
  members are design examples, not facts, until a KTI page or the user confirms them.
- **Reference build:** Philippines' About page (`/about-us/`, wrapper `.ktc`, built outside the project on 2026-09-29:
  hero with a facts strip, who we are + company profile, our story timeline, what we believe, the six-step training
  method, what we teach, the founder, facilitators, industries, delivery, closing CTA). Use it for **which facts exist and
  how a section can be laid out**; never its palette or fonts, and never its look on another domain (each domain's own
  mock-ups give that). Read it with `kti.page` on that site in parts; don't save a copy in the repo.

## What differs from the other products
| Topic | About Us page |
|---|---|
| Live page | the domain's *About Us* page (Stage 0 finds it from the menu, usual slug `about-us`) |
| Section order | the **mock-ups'** order (`shared/rules/fidelity.md` → Section order) |
| Hero | eyebrow "Knowles Training Institute · [Country]" · H1 "About Knowles Training Institute [Country]" · 2 buttons: explore corporate training courses (→ the hub) and discuss your training needs (→ the **Contact page**) · a short facts strip (checklist §1) |
| Form | **none by default** (*Enquiry form ID* = `none`): every enquiry button goes to the domain's Contact page. `check-page.py --no-form` |
| FAQ | exactly 10 (the house rule, `kti.lint`): questions about KTI as a provider (checklist §10) |
| Map | not required (a delivery section may show the country's one map, `C/map/`, when the mock-up has one) |
| Testimonials | optional (checklist §9): 3 real reviews word for word, `shared/rules/content-rules.md` → Testimonial card format |
| Footer | the global footer (`shared/rules/footer.md`): in-page on Avada sites (theme footer hidden); on Elementor sites the site's own footer is the global one (`data-site-footer` on the wrapper, no in-page footer) |
| Editor | Avada Code Block **or** Elementor, whichever the domain uses: Elementor sites save as the leadership mother page does (`products/motherpages-leadership/LEADERSHIP-PAGE.md` → Saving on an Elementor site; with no form, one HTML widget) |
| Wrapper · ids | `.au-page` · `au-…` |

## Defaults (no questions; the job command may change any of them)
| # | Decision | Default |
|---|---|---|
| 1 | Content | the checklist + the mock-up's copy for gaps; facts only from *Facts KTI publishes* above |
| 2 | Form | none; buttons → the Contact page (`C/DOMAIN.md` → URLs → Contact) |
| 3 | H1 · SEO | H1 "About Knowles Training Institute [Country]"; keyphrase "Knowles Training Institute [Country]"; meta description 120–140 characters with the keyphrase; the live page keeps its own Yoast title at the push unless the user says otherwise (the draft gets title = H1) |
| 4 | Founder section | kept (real facts above, link to the full profile on knowlesti.sg, new tab); a photo only from the Media Library or the user, never generated |
| 5 | Testimonials | 3 real reviews from this domain's reviews page if the mock-up has the section, else none |
| 6 | Footer | the global KTI footer (Avada: in-page, theme footer hidden; Elementor: the site's own) |
| 7 | Spelling | the domain's (as its other KTI pages) |
| 8 | Photos | ~4 (hero, who we are, delivery or facilitators, CTA), hidden on phones ≤767px where they only decorate |
| 9 | Icons and card art | SVG Style D (`shared/rules/svg-style-guide.md`, the library in `shared/icons/`), each icon drawn for its own topic |
| 10 | Push | only on the user's word ("push to live"; "push when built" / "push at sign-off" in a job command count) |

## Stage notes
### Stage 0
- Find the live About page from the site menu (above), record *Live page URL*, *Live post ID*, *Live page builder*
  (Avada Code Block / Elementor / classic text) and check the draft slug `<live slug>-draft` is free.
- Also record the Contact page's real URL in the country part (*URLs → Contact · About*): every button points there.
- No form to import (N6 is skipped: *Enquiry form ID* = `none (buttons → the Contact page)`).

### Stage 1
- Back up the live page first: Elementor sites → `P/live-page.json` (`content`, `meta` with `_elementor_data`,
  template, slug, status, as `products/motherpages-leadership/LEADERSHIP-PAGE.md` → Stage 1); Avada sites →
  `P/live-page.html` (`shared/PIPELINE.md` → Backup once). Read its words: anything real on it (the company's
  story, figures, the founder's facts) is a source; marketing filler is not.
- Transcribe each mock-up section into `section-map.md` and map it onto the checklist; every figure gets its source
  (*Facts KTI publishes*, the live page, or "the user"), and a figure with no source is an **open question** with the
  default "left out".
- SEO: keyphrase "Knowles Training Institute <Country>"; SEO title and breadcrumb = the H1.

### Stage 2
- New site: copy `products/about-us/tools/starter-build.py` to `P/build-page.py`; change the constants, the palette
  (`DESIGN.md` → *Build values*), fonts, breakpoints, then each section's layout from the mock-up slices and the words
  from the section map. Then `grep -i <other country> build-page.py` is empty.
- Check: `python3 -I shared/tools/check-page.py <built file> --no-form`.
- Save: Avada `kti.create({title: 'About Us (Draft)', slug: '<live slug>-draft', html: 'kti:page', like: <live ID>})`,
  then the editor once (options + SEO); Elementor `kti.elCreate({…, layoutFrom: <live ID>})` + `kti.elFlush` +
  `kti.seoMeta`. Draft ID, edit URL, preview link → `C/DOMAIN.md`.
- Push on the user's word: `kti.push(draft, live, {expectSha, expectLive})` (Draft page and push); then the live page's
  description and keyphrase (Avada: the editor once; Elementor: `kti.seoMeta(live, {…})`).

### Stage 4
- File names `about-knowles-training-institute-<country>-<section>-<code>.webp`. People photos in [Country] workplaces (medium
  shots, no writing on boards: `products/customized-corporate/rules/customized-checklist.md` → Photos); the founder's
  photo is never generated (a real one from the Media Library or the user, or the section has none).
