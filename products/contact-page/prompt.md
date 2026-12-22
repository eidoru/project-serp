# Kickoff prompts — Contact Us page (for the user)

Each prompt starts a **fresh session** at the project root. Put every answer in the prompt: the agent uses the defaults
(`guide.md` → Defaults) for anything you leave out and asks nothing midway. A checkpoint's answer goes into the
**next** session's prompt. Any agent: write `Contact page job: <Country> …` instead of `/contact-page <Country> …`.

## 1 · Intake (Stage 0 if needed + the section map)
> **New country** (no `countries/<Country>/` folder yet): start **only this one session** for that country, even if
> you want several pages. Start the other pages' sessions when it says *"<Country> is set up: other <Country>
> sessions can start now."* (`shared/new-country.md` → One session first)

```
/contact-page <Country> — new job.
Mock-ups: countries/<Country>/contact-page/templates/ (<3> images, template-1.png … in order).
Answers (leave a line out to use the default):
- Phone / office / hours: as the live Contact page shows (default) | <the real ones> | none
- Form: a copy of the Customized form (default) | reuse the Customized form as it is
- Testimonials: none (default) | 3 real reviews
- Spelling: the domain's (default) | US | UK
- Push to live: I'll say (default) | after the sign-off | when built
- Notes: <anything different>
Map borders: as drawn (default) | wait for my check.
```
Stage 0 imports the contact form (the only change it makes on the site). Ends with `section-map.md` (SEO included) and
its open questions, each with a default. Add `go through to the build` to build in the same session.

## 2 · Build (Stage 2)
```
/contact-page <Country> — section map approved. <Changes …>
```
The agent creates a **draft page** (`<live slug>-draft`), saves it, sets SEO and page options, and checks it at 5 widths
through its preview link. The live Contact page and its old form keep working until you say "push to live".

## 3 · Tweaks (Stage 3; one numbered list per session)
```
/contact-page <Country> tweaks — full check
1. Hero — the contact facts as chips under the buttons.
2. Enquiry — the panel on the left on desktop.
3. FAQ — shorten answer 3 to 2 sentences.
```
Add `push to live` or `layout signed off` as a last line when you mean it.

## Push to live (on your word only)
```
/contact-page <Country> push — push the draft to the live page.
```
The draft's content (with our form) replaces the live Contact page's; the old form stays in its plugin, untouched.

## 4 · Photos (Stage 4, the last)
```
/contact-page <Country> — layout signed off; write the image prompts.
```
Give `image-prompts.md` to ChatGPT (it saves the `.webp` files into `countries/<Country>/contact-page/images/`), upload
them, then `/contact-page <Country> — images uploaded.`

## Other
- Status: `/contact-page <Country> status` · audit (read-only): `/contact-page <Country> audit`.
- A rule mid-job: `New rule (all products | Contact | <Country> only): <rule>.`
- The enquiry form test is yours, outside the runs.
- Tips that save tokens: `README.md`.
