# Kickoff prompts — Corporate mother page (for the user)

Each prompt starts a **fresh session** at the project root. Put every answer in the prompt: the agent uses the defaults
(`guide.md` → Defaults) for anything you leave out and asks nothing midway. A checkpoint's answer goes into the
**next** session's prompt. Any agent: write `Corporate page job: <Country> …` instead of `/mp-corporate <Country> …`.
There are **no mock-ups**: the page takes the look of the domain's leadership mother page (build that one first).

## 1 · Intake (Stage 0 if needed + the backup + the catalogue + the section map)
> **Start this one after the leadership page.** It copies that page's look: wait until
> `/mp-leadership <Country>` is built (the agent stops while that page is still at intake). Never run the two
> intakes at the same time (`shared/new-country.md` → One session first).

```
/mp-corporate <Country> — new job.
Answers (leave a line out to use the default):
- Look: the domain's leadership page (default) | mock-ups in countries/<Country>/mp-corporate/templates/
- Categories: the hub's own (default) | <renames, merges>
- Popular six: as the starter picks (default) | <six course names>
- Enquiries: the buttons open the Contact page (default) | a form of its own
- Notes: <anything different>
```
Ends with the live hub backed up, `course-catalogue.md` checked and `section-map.md` (SEO included) with open questions.
Add `go through to the build` to approve the section map with the defaults and build in the same session.

## 2 · Build the draft (Stage 2)
```
/mp-corporate <Country> — section map approved. <Changes …>
```
The agent creates the **draft page**, saves it, sets SEO and page options, and checks it at 5 widths through the preview
link (the catalogue's filters and the old `#elementor-tab-title-…` links included). The live hub is not touched.

## 3 · Tweaks (Stage 3; one numbered list per session)
```
/mp-corporate <Country> tweaks — full check
1. Categories — …
2. Catalogue — …
```
Every tweak is saved on the draft. Add `push to live` as a last line when you are satisfied. A look change wanted on
**both** mother pages: `/mp-all <Country> tweaks`. A tweak on the leadership page alone never changes this page once it is saved.

## 4 · Push to live
```
/mp-corporate <Country> push — push the draft to the live page.
```
The draft's content replaces the live hub's content (the old one stays in `live-page.json` / `live-page.html` and in
WordPress revisions). The live slug and Yoast title stay unless you say otherwise.

## 5 · Photos (Stage 4, the last; optional)
```
/mp-corporate <Country> — layout signed off; write the image prompts.
/mp-corporate <Country> — images uploaded.
```

## Other
- Status: `/mp-corporate <Country> status` · audit (read-only): `/mp-corporate <Country> audit`.
- SVG-style cards for a tedious section (e.g. a topic or course grid): `Apply SVG style <A wave banner | B scene tile |
  C course card | D icon scene> on <section>` (+ a reference image for a new style; `shared/rules/core/icons.md`).
- If the page has a form of its own, its test is yours, outside the runs.
- Tips that save tokens: `README.md`.
