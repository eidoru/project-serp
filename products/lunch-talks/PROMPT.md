# Kickoff prompts — Lunch Talks (for the user)

Each prompt starts a **fresh session** at the project root. Put every answer in the prompt: the agent uses the defaults
(`LUNCH-TALK.md` → Defaults) for anything you leave out and asks nothing midway. A checkpoint's answer goes into the
**next** session's prompt. Any agent: write `Lunch Talk job: <Country> …` instead of `/lunch-talk <Country> …`.

## 1 · Intake (new country or new product: Stage 0 + the section map)
> **New country** (no `countries/<Country>/` folder yet): start **only this one session** for that country, even if
> you want several pages. Start the other pages' sessions when it says *"<Country> is set up: other <Country>
> sessions can start now."* (`shared/NEW-COUNTRY.md` → One session first)

```
/lunch-talk <Country> — new job.
Mock-ups: countries/<Country>/lunch-talks/templates/ (<5> images, template-1.png … in order).
Answers (leave a line out to use the default):
- Look: follow the mock-ups | like <URL or screenshot> for <section>
- Section order: CTA → FAQ (default) | FAQ → CTA
- Get in touch: full heading + 3 promises (default) | label only
- §10 talks: the mock-up's six (default) | top 6 from the hub | <list>
- Section padding: 48px / 36px on phones (default) | 24px
- Photos on phones: hidden (default) | shown
- Notes: <anything different, e.g. "skip the framework strip", "red CTA buttons">
Map borders: as drawn (default) | wait for my check.
```
Ends with `section-map.md` (SEO included) and its open questions, each with a default.

## 2 · Build (Stage 2)
```
/lunch-talk <Country> — section map approved. <Changes: 3: keep the mock-up's order. …>
```
Ends with a new **draft page** on the site (stand-in photos, checked at 5 widths through its preview link); the live
staging post is untouched until you say "push to live" (user, 2026-12-02). Close your own editor tabs of the page while
the agent works.

## 3 · Tweaks (Stage 3; one numbered list per session, 3+ items)
```
/lunch-talk <Country> tweaks — full check
1. Hero — put the two buttons side by side.
2. Related topics — SVG style A cards (reference attached).
3. FAQ — answer 4 in two sentences.
```
Say **quick check** (one width) or **full check** (five widths). Add "always" / "only here" to a tweak to decide at once
whether it becomes a rule. The list's last line may be `layout signed off` and/or `push to live`.

## Push to live (on your word only)
```
/lunch-talk <Country> push — push the draft to the live page.
```
The draft page's content replaces the live page's (the old one stays in `live-page.html` and the WordPress revisions);
the live slug, title and status stay. Later tweaks go on the draft and are pushed again, until you drop the draft.

## 4 · Photos (Stage 4, the last)
```
/lunch-talk <Country> — layout signed off; write the image prompts.
```
Then give `image-prompts.md` to ChatGPT (it saves the `.webp` files into `countries/<Country>/lunch-talks/images/`
itself), upload them to the Media Library, and start:
```
/lunch-talk <Country> — images uploaded.
```
The agent puts them in, sets the featured image and the alt text, runs the final check and writes the retro.

## Other
- Status: `/lunch-talk <Country> status` · audit (read-only): `/lunch-talk <Country> audit`.
- SVG-style cards for a tedious section (e.g. a topic or course grid): `Apply SVG style <A wave banner | B scene tile |
  C course card | D icon scene> on <section>` (+ a reference image for a new style; `shared/rules/svg-style-guide.md`; D: icon library in `shared/icons/`, icons drawn per topic, the library only a guide).
- A rule mid-job: `New rule (all products | Lunch Talks | <Country> only): <rule>.`
- The enquiry form test is yours, outside the runs (`shared/FORM-TEST.md`).

## Tips that save tokens
- **Fresh sessions**, one per stage group and one per tweak list: a long session re-sends its whole history every turn.
- **Decide the look up front** (hero, CTA, buttons, padding): a reference ("make it like this URL") beats rounds of
  "not quite".
- **Batch tweaks** into one numbered list: every round costs the same fixed overhead, one line or ten.
- **Point, don't paste:** name the section ("related cards: smooth hover") or select **one** element; selecting many
  pastes their full HTML into the message.
- **Audits: report only** first; approve the list, then ask for the fixes.
