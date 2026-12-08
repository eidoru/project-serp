# Kickoff prompts — Leadership mother page (for the user)

Each prompt starts a **fresh session** at the project root. Put every answer in the prompt: the agent uses the defaults
(`LEADERSHIP-PAGE.md` → Defaults) for anything you leave out and asks nothing midway. A checkpoint's answer goes into
the **next** session's prompt. Any agent: write `Leadership page job: <Country> …` instead of `/motherpages-leadership <Country> …`.

## 1 · Intake (Stage 0 if needed + the backup + the section map)
> **New country** (no `countries/<Country>/` folder yet): start **only this one session** for that country, even if
> you want several pages. Start the other pages' sessions when it says *"<Country> is set up: other <Country>
> sessions can start now."* (`shared/NEW-COUNTRY.md` → One session first)

```
/motherpages-leadership <Country> — new job.
Mock-ups: countries/<Country>/motherpages-leadership/templates/ (or "use the Nigeria design").
Answers (leave a line out to use the default):
- Look: the Nigeria page in this domain's colours (default) | like <reference page URL> (structure / colours / both)
- Stats: none unless published (default) | <real figures and their source>
- Testimonials: 3 real reviews (default) | from <page>
- Course levels: as the catalogue sets them (default) | <changes>
- Notes: <anything different>
```
Ends with the live page backed up, `course-catalogue.md` and `section-map.md` (SEO included) with open questions.

## 2 · Build the draft (Stage 2)
```
/motherpages-leadership <Country> — section map approved. <Changes …>
```
The agent creates the **draft page**, saves it, sets SEO and page options, and checks it at 5 widths through the preview
link. The live page is not touched.

## 3 · Tweaks (Stage 3; one numbered list per session)
```
/motherpages-leadership <Country> tweaks — full check
1. Hero — …
2. Catalogue — …
```
Every tweak is saved on the draft. Add `push to live` as a last line when you are satisfied.

## 4 · Push to live
```
/motherpages-leadership <Country> push — push the draft to the live page.
```
The draft's content replaces the live page's content (the old one stays in `live-page.json` / `live-page.html` and in
WordPress revisions). The live slug and Yoast fields stay unless you say otherwise.

## 5 · Photos (Stage 4, the last)
```
/motherpages-leadership <Country> — layout signed off; write the image prompts.
/motherpages-leadership <Country> — images uploaded.
```

## Other
- Status: `/motherpages-leadership <Country> status` · audit (read-only): `/motherpages-leadership <Country> audit`.
- SVG-style cards for a tedious section (e.g. a topic or course grid): `Apply SVG style <A wave banner | B scene tile |
  C course card | D icon scene> on <section>` (+ a reference image for a new style; `shared/rules/svg-style-guide.md`; D: icon library in `shared/icons/`, icons drawn per topic, the library only a guide).
- The enquiry form test is yours, outside the runs (`shared/FORM-TEST.md`).
