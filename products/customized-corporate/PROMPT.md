# Kickoff prompts — Customized Corporate Training (for the user)

Each prompt starts a **fresh session** at the project root. Put every answer in the prompt: the agent uses the defaults
(`CUSTOMIZED-PAGE.md` → Defaults) for anything you leave out and asks nothing midway. A checkpoint's answer goes into
the **next** session's prompt. Any agent: write `Customized page job: <Country> …` instead of `/customized-page <Country> …`.

## 1 · Intake (Stage 0 if needed + the section map)
```
/customized-page <Country> — new job.
Mock-ups: countries/<Country>/customized-corporate/templates/ (<4> images, template-1.png … in order).
Answers (leave a line out to use the default):
- Testimonials: 3 real reviews from this domain's reviews page (default) | from knowlesti.sg | remove the section
- Spelling: the domain's (default) | US | UK
- Photos: ~4, hidden on phones (default) | <other>
- Publish: when built (the agent publishes the draft after the first build) | after the sign-off | I'll say
- Notes: <anything different, e.g. "skip the testimonials section", "green buttons">
Map borders: as drawn (default) | wait for my check.
```
The form is always our Customized form (the mock-up's fields never change it). Ends with `section-map.md` (SEO
included) and its open questions, each with a default.

## 2 · Build (Stage 2)
```
/customized-page <Country> — section map approved. <Changes …> <publish when built>
```
The agent creates the page as a draft, saves it, sets SEO and page options, and checks it at 5 widths.

## 3 · Tweaks (Stage 3; one numbered list per session, 3+ items)
```
/customized-page <Country> tweaks — full check
1. Hero — make the green panel narrower.
2. Topics — use the mock-up's photos instead of icons.
3. FAQ — shorten answer 4 to 2 sentences.
```
Add `publish` or `layout signed off` as a last line when you mean it.

## 4 · Photos (Stage 4, the last)
```
/customized-page <Country> — layout signed off; write the image prompts.
```
Give `image-prompts.md` to ChatGPT (it saves the `.webp` files into `countries/<Country>/customized-corporate/images/`),
upload them, then:
```
/customized-page <Country> — images uploaded.
```

## Other
- Status: `/customized-page <Country> status` · audit (read-only): `/customized-page <Country> audit`.
- A rule mid-job: `New rule (all products | Customized | <Country> only): <rule>.`
- The enquiry form test is yours, outside the runs (`shared/FORM-TEST.md`).
- Token tips: `products/lunch-talks/PROMPT.md` → Tips that save tokens.
