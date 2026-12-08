# Kickoff prompts — Lunch mother page (for the user)

Each prompt starts a **fresh session** at the project root. Put every answer in the prompt: the agent uses the defaults
(`LUNCH-MOTHER-PAGE.md` → Defaults) for anything you leave out and asks nothing midway. A checkpoint's answer goes into the
**next** session's prompt. Any agent: write `Lunch mother page job: <Country> …` instead of `/motherpages-lunch <Country> …`.
**Since 2026-12-08 every new domain has mock-ups of its own** (template images for the lunch mother page only): put them
in a folder (e.g. `~/Downloads/<Country>/`) and say where in the Intake prompt; they give the structure and the look.
(Nigeria and Seychelles, built before, keep the leadership page's structure in a theme of their own.)

## 1 · Intake (Stage 0 if needed + the backup + the talk catalogue + the theme + the section map)
> **New country** (no `countries/<Country>/` folder yet): start **only this one session** for that country, even if
> you want several pages. Start the other pages' sessions when it says *"<Country> is set up: other <Country>
> sessions can start now."* (`shared/NEW-COUNTRY.md` → One session first)

```
/motherpages-lunch <Country> — new job. Templates in ~/Downloads/<Country>/.
Answers (leave a line out to use the default):
- H1: "Lunch & Learn Talks in <Country>" (default, user 2026-12-04) | "Lunch Talks in <Country>" | <another>
- Areas: the mock-ups' 17, every talk checked (default) | <moves, renames>
- Prices: none on the page (default) | show the hub's prices
- Notes: <anything different>
```
Ends with the live hub backed up, `talk-catalogue.md` checked, `DESIGN.md` from the mock-ups and `section-map.md`
(SEO included) with open questions. Add `go through to the build` to approve the section map with the defaults and build
in the same session.

## 2 · Build the draft (Stage 2)
```
/motherpages-lunch <Country> — section map approved. <Changes …>
```
The agent creates the **draft page**, saves it, sets SEO and page options, and checks it at 5 widths through the preview
link (the area chips, search and pager of the topic directory included). The live hub is not touched.

## 3 · Tweaks (Stage 3; one numbered list per session)
```
/motherpages-lunch <Country> tweaks — full check
1. Theme — …
2. Topics — …
```
Every tweak is saved on the draft. Add `push to live` as a last line when you are satisfied. A structure change wanted on
**every** mother page goes in a leadership tweak list: this page picks it up at its next build (its colours stay its own).

## 4 · Push to live
```
/motherpages-lunch <Country> push — push the draft to the live page.
```
The draft's content replaces the live hub's content (the old one stays in `live-page.json` / `live-page.html` and in
WordPress revisions). The live slug and Yoast title stay unless you say otherwise.

## 5 · Photos (Stage 4, the last; optional)
```
/motherpages-lunch <Country> — layout signed off; write the image prompts.
/motherpages-lunch <Country> — images uploaded.
```

## Other
- Status: `/motherpages-lunch <Country> status` · audit (read-only): `/motherpages-lunch <Country> audit`.
- SVG-style cards for a tedious section (e.g. a topic or course grid): `Apply SVG style <A wave banner | B scene tile |
  C course card | D icon scene> on <section>` (+ a reference image for a new style; `shared/rules/svg-style-guide.md`; D: icon library in `shared/icons/`, icons drawn per topic, the library only a guide).
- The enquiry form test is yours, outside the runs (`shared/FORM-TEST.md`).
