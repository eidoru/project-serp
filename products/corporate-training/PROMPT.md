# Kickoff prompts — Corporate Training Courses (for the user)

Each prompt starts a **fresh session** at the project root. Put every answer in the prompt: the agent uses the defaults
(`COURSE-PAGE.md` → Defaults) for anything you leave out and asks nothing midway. A checkpoint's answer goes into the
**next** session's prompt. One template page per country: the *21st Century Skills in the Workplace* course page. Any
agent: write `Course page job: <Country> …` instead of `/course-page <Country> …`.

## 1 · Intake (Stage 0 if needed + the section map and course facts)
> **New country** (no `countries/<Country>/` folder yet): start **only this one session** for that country, even if
> you want several pages. Start the other pages' sessions when it says *"<Country> is set up: other <Country>
> sessions can start now."* (`shared/NEW-COUNTRY.md` → One session first)

```
/course-page <Country> — new job.
Mock-ups: countries/<Country>/corporate-training/templates/ (<8> images, template-1.png … in order).
Answers (leave a line out to use the default):
- Prices: as the site's course pages (default) | <currency + Lunch Talk · Half Day · Full Day · 2 Days>
- Section order: checklist 1–28 (default) | the mock-up's
- Spelling: the domain's (default) | UK | US
- Photos: the full library, landmark slots may share images (default) | fewer
- Agenda breaks: UAE times (default) | the mock-up's
- Notes: <anything different>
Map borders: as drawn (default) | wait for my check.
```
The form is always our course form (Taiwan 82783's layout, no Company field), localised. Ends with `section-map.md` (course facts and SEO included) and
its open questions, each with a default.

## 2 · Build (Stage 2)
```
/course-page <Country> — section map and course facts approved. <Changes …>
```
The agent backs up the live course page, builds the new page on a **draft page** and checks it at 5 widths through its
preview link. The live page is untouched until you say "push to live" (user, 2026-12-02).

## 3 · Tweaks (Stage 3; one numbered list per session, 3+ items)
```
/course-page <Country> tweaks — full check
1. Agenda — make the break rows lighter.
2. Pricing — highlight the 2-day card.
3. FAQ — shorten answer 2 to two sentences.
```
Say whether a tweak is for **this page only** or **every site's course pages** (fixed words, `fixed-content.json`).
The list's last line may be `layout signed off` and/or `push to live`.

## Push to live (on your word only)
```
/course-page <Country> push — push the draft to the live page.
```
The draft page's content replaces the live page's (the old one stays in `live-page.html` and the WordPress revisions);
the live slug, title and status stay. Later tweaks go on the draft and are pushed again, until you drop the draft.

## 4 · Photos (Stage 4, the last; once per domain)
```
/course-page <Country> — layout signed off; write the image prompts.
```
Give `image-prompts.md` to ChatGPT (it saves the `.webp` files into `countries/<Country>/corporate-training/images/`),
upload them, then:
```
/course-page <Country> — images uploaded.
```

## Other
- Status: `/course-page <Country> status` · audit (read-only): `/course-page <Country> audit`.
- SVG-style cards for a tedious section (e.g. a topic or course grid): `Apply SVG style <A wave banner | B scene tile |
  C course card | D icon scene> on <section>` (+ a reference image for a new style; `shared/rules/svg-style-guide.md`; D: icon library in `shared/icons/`, icons drawn per topic, the library only a guide).
- A rule mid-job: `New rule (all products | course pages | <Country> only): <rule>.`
- The enquiry form test is yours, outside the runs (`shared/FORM-TEST.md`).
- Token tips: `products/lunch-talks/PROMPT.md` → Tips that save tokens.
