# Kickoff prompts — Corporate mother page (for the user)

Each prompt starts a **fresh session** at the project root. Put every answer in the prompt: the agent uses the defaults
(`CORPORATE-PAGE.md` → Defaults) for anything you leave out and asks nothing midway. A checkpoint's answer goes into the
**next** session's prompt. Any agent: write `Corporate page job: <Country> …` instead of `/motherpages-corporate <Country> …`.
There are **no mock-ups**: the page takes the look of the domain's leadership mother page (build that one first).

## 1 · Intake (Stage 0 if needed + the backup + the catalogue + the section map)
> **Start this one after the leadership page.** It copies that page's enquiry form and look: wait until
> `/motherpages-leadership <Country>` is built (the agent stops while that page is still at intake). Never run the two
> intakes at the same time (`shared/NEW-COUNTRY.md` → One session first).

```
/motherpages-corporate <Country> — new job.
Answers (leave a line out to use the default):
- Look: the domain's leadership page (default) | mock-ups in countries/<Country>/motherpages-corporate/templates/
- Categories: the hub's own (default) | <renames, merges>
- Popular six: as the starter picks (default) | <six course names>
- Notes: <anything different>
```
Ends with the live hub backed up, `course-catalogue.md` checked and `section-map.md` (SEO included) with open questions.
Add `go through to the build` to approve the section map with the defaults and build in the same session.

## 2 · Build the draft (Stage 2)
```
/motherpages-corporate <Country> — section map approved. <Changes …>
```
The agent creates the **draft page**, saves it, sets SEO and page options, and checks it at 5 widths through the preview
link (the catalogue's filters and the old `#elementor-tab-title-…` links included). The live hub is not touched.

## 3 · Tweaks (Stage 3; one numbered list per session)
```
/motherpages-corporate <Country> tweaks — full check
1. Categories — …
2. Catalogue — …
```
Every tweak is saved on the draft. Add `push to live` as a last line when you are satisfied. A look change wanted on
**both** mother pages goes in a leadership tweak list: the corporate page picks it up at its next build.

## 4 · Push to live
```
/motherpages-corporate <Country> push — push the draft to the live page.
```
The draft's content replaces the live hub's content (the old one stays in `live-page.json` / `live-page.html` and in
WordPress revisions). The live slug and Yoast title stay unless you say otherwise.

## 5 · Photos (Stage 4, the last; optional)
```
/motherpages-corporate <Country> — layout signed off; write the image prompts.
/motherpages-corporate <Country> — images uploaded.
```

## Other
- Status: `/motherpages-corporate <Country> status` · audit (read-only): `/motherpages-corporate <Country> audit`.
- SVG-style cards for a tedious section (e.g. a topic or course grid): `Apply SVG style <A wave banner | B scene tile |
  C course card | D icon scene> on <section>` (+ a reference image for a new style; `shared/rules/svg-style-guide.md`; D: icon library in `shared/icons/`, icons drawn per topic, the library only a guide).
- The enquiry form test is yours, outside the runs (`shared/FORM-TEST.md`).
