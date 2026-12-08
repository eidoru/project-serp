# Kickoff prompts — About Us page (for the user)

Each prompt starts a **fresh session** at the project root. Put every answer in the prompt: the agent uses the defaults
(`ABOUT-PAGE.md` → Defaults) for anything you leave out and asks nothing midway. A checkpoint's answer goes into the
**next** session's prompt. Any agent: write `About page job: <Country> …` instead of `/about-page <Country> …`.

## 1 · Intake (Stage 0 if needed + the section map)
> **New country** (no `countries/<Country>/` folder yet): start **only this one session** for that country, even if
> you want several pages. Start the other pages' sessions when it says *"<Country> is set up: other <Country>
> sessions can start now."* (`shared/NEW-COUNTRY.md` → One session first)

```
/about-page <Country> — new job.
Mock-ups: countries/<Country>/about-us/templates/ (<4> images, template-1.png … in order).
Answers (leave a line out to use the default):
- Company facts: the published ones (default) | also: <a figure, with where it is published>
- Founder section: keep (default) | leave out
- Testimonials: as the mock-up (default: 3 real reviews if it has the section) | none
- Spelling: the domain's (default) | US | UK
- Push to live: I'll say (default) | after the sign-off | when built
- Notes: <anything different>
```
There is no form on this page: its buttons go to the Contact page. Ends with `section-map.md` (SEO included) and its open
questions, each with a default. Add `go through to the build` to build in the same session.

## 2 · Build (Stage 2)
```
/about-page <Country> — section map approved. <Changes …>
```
The agent creates a **draft page** (`about-us-draft`), saves it, sets SEO and page options, and checks it at 5 widths
through its preview link. The live About page is untouched until you say "push to live". Keep your own editor tabs of the
page closed while the agent works.

## 3 · Tweaks (Stage 3; one numbered list per session)
```
/about-page <Country> tweaks — full check
1. Hero — the facts strip on one line from 1024 px.
2. Story — the timeline across instead of down.
3. Founder — shorter intro, 2 sentences.
```
Add `push to live` or `layout signed off` as a last line when you mean it.

## Push to live (on your word only)
```
/about-page <Country> push — push the draft to the live page.
```
The draft's content replaces the live About page's (the old one stays in `live-page.html` and the WordPress
revisions); the live slug, title, status and Yoast title stay.

## 4 · Photos (Stage 4, the last)
```
/about-page <Country> — layout signed off; write the image prompts.
```
Give `image-prompts.md` to ChatGPT (it saves the `.webp` files into `countries/<Country>/about-us/images/`), upload them,
then `/about-page <Country> — images uploaded.`

## Other
- Status: `/about-page <Country> status` · audit (read-only): `/about-page <Country> audit`.
- A rule mid-job: `New rule (all products | About | <Country> only): <rule>.`
- Token tips: `products/lunch-talks/PROMPT.md` → Tips that save tokens.
