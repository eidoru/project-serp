# Lunch mother page: content checklist

The sections of `starter.py`, in its order, on every new page.

- `[N]` = the real number of talks · `[N+]` = `[N]` rounded down to a ten with "+" (232 → "230+").
- One H1 only. **Every talk named is a real, linked talk page.**
- **The 17 areas:** Leadership · Communication · Feedback · Networking · Productivity · Learning · Mindset · Well-being · HR & Workplace ·
  Project Management · Sales · Compliance · Creativity · Technology · AI & Digital · Customer Service · Finance.
- **No FAQ, no map, no testimonials.**

| # | id | Section | Must contain |
|---|---|---|---|
| 1 | `mlt-hero` | **Hero** | pill "Lunch & Learn Topic Directory" · **H1** (the job guide → H1) · tagline "Short. Relevant. Impactful." (highlight colour) · 2–3 line intro ([N] talks, the domain's real durations) · buttons **Explore All Topics** (→ `#mlt-topics`) · **Request a Proposal** (→ `#mlt-enquire`) · **IMG-01** to the right edge, fading into the page, with the domain's motif along its foot |
| 2 | `mlt-areas` | **Area strip** | a white band, one tile per area: icon (SVG Style D, the area's colour) + short name; each opens that area in the library; centred rows |
| 3 | `mlt-topics` | **The library** | eyebrow "Explore the library" · H2 "All Lunch & Learn Topics ([N])" · 1 line · one search · "Showing 1–12 of [N] topics" · area pills with counts · **one card per talk**, four columns: banner with the area pill and icon, name, 1 line (`talk-blurbs.json`), **View Talk** · numbered pages · a no-match message with a reset |
| 4 | `mlt-help` | **Help cards** | *Can't find the right topic?* (→ form) · *Need a customised topic?* (the wide middle card, button **Explore Customised Corporate Training** → the domain's Customized page) · *Ready to bring learning to your team?* (→ form); each icon + H3 + 1–2 lines |
| 5 | `mlt-facts` | **At a glance** | deep band, **IMG-02** fading in from the right · pill "At a Glance" · H2 "[N+] Topics. Countless Learning Possibilities." · "Short sessions. Practical ideas. Flexible delivery." · 6 facts (topics · session length · delivery · presented by industry experts · locations · reply time), all **published** · "How a lunch talk works": 4 numbered steps |
| — | `mlt-enquire` | **Get in Touch** | H2 + 1–2 lines · the domain's **lunch form** · the reply promise and use of details · beside it a panel, level with the form: **IMG-03**, eyebrow, H3, 1 line, phone (the number the hub shows), `contact@knowlesti.sg` |
| — | — | **Footer** | `shared/rules/core/footer.md` |

## Photos (3)
IMG-01 a team at a lunchtime talk, food on the table, a city view behind · IMG-02 a landscape or landmark of the country, no people ·
IMG-03 colleagues in conversation at work.
