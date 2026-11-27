# Design Rules (all pages)

Source: **Team Claude SOP** → tab *Step 2: Page Checklist → Design Rules (All Pages)*
(https://docs.google.com/document/d/1RIN_QgO4bSVYdOU2YMimmK69DHTc0Q9fjqzuZxkLYuc, read 2026-11-18).
These apply to every section unless the domain's own template says otherwise.
**Where a rule conflicts with a template image, the rule wins.** (Templates decide layout and look.
Rules decide behaviour and must-haves.)

| # | Rule | How to apply |
|---|---|---|
| D1 | **No section numbers.** No big "01, 02…" markers on sections. Numbers inside a section's own list (steps, habits, FAQs) are fine. | Templates show "01 —— LUNCH TALK". Keep only the small label (eyebrow) and drop the number. |
| D2 | **Section spacing: 24px** top and bottom of every section (or the domain's own section padding). | `.lt-section{padding:24px 0}` in the SOP. Lunch Talks default since New Zealand (user, 2026-11-24): **48px, 36px on phones**. |
| D3 | **Boxes/cards contrast with their section background.** No pale card on a same-colour pale section. | Check each card against its section background in review. |
| D4a | **Hover must animate smoothly on every card, including cards that are links.** A general `.lt-page a{transition:…}` rule silently overrides `.lt-hover`'s transition, so the lift jumps. Scope it as `.lt-page .lt-hover{transition:transform .35s cubic-bezier(.2,.7,.2,1), box-shadow .35s …}` (user, 2026-11-18). | |
| D4 | **Card hover:** a quiet lift with a shadow, about 3px, nothing else changes. Cards with an icon get a shadow in the **icon's colour**. | `transform:translateY(-3px)` + `box-shadow` using a `--lt-icon-color` var per card. |
| D5 | **Links and cards that go to other pages open in a new tab.** | `target="_blank" rel="noopener"`. Same-page anchors do not. |
| D6 | **Same-page buttons scroll smoothly in every browser.** | CSS `scroll-behavior:smooth` plus a tiny JS `scrollIntoView({behavior:'smooth'})` fallback. |
| D7 | **FAQs: exactly 10**, all closed on load, **one open at a time**. | Templates show 20 → cut to the 10 in the Lunch Talk checklist. `<details name="lt-faq">` (exclusive) + JS fallback. |
| D8 | **Buttons outside the Hero and closing CTA sit in a card band**, never alone. Card band = full-width card with icon + short heading + one line + button(s), matching its section. The form's submit button is exempt. | e.g. Template 3 §09 "Ask About Delivery in Your Location" needs a card band. |
| D9 | **At least one section between the closing CTA and the enquiry form** (CTA ≥ 2 sections from the form). | The Qatar template has FAQ → CTA → form, which breaks this. Use the SOP order: CTA → FAQ → form. |
| D10 | **Hero spans full width**, and the hero photo shows without key parts cut off. | Full-width page template. Set `object-position` so faces stay in frame. |
| D11 | **Photos hidden and not downloaded on low-end, low-resolution devices.** More capable phones still show them. | Use `<picture>` with a media-query `<source>` whose `srcset` is a 1×1 transparent GIF data URI (as on the Seychelles hero: `<source media="(max-width:1279px)" srcset="data:image/gif;base64,…">`), or a CSS `background-image` only inside a capability media query. Never `display:none` on a plain `<img>`, because it still downloads. Hero `fetchpriority="high"`, others `loading="lazy"`. |
| D12 | **Global footer** must be the standard KTI footer, localised to the country. | Spec: `footer.md`. **Built inside each Lunch Talk page** (user, 2026-11-18). The site-wide theme footer is changed only with the user's OK. |

## Added by the user directly (all domains: the *essence* that carries over)
Domain-specific looks (colours, the CTA treatment, hero layout…) live in `countries/<Country>/<product>/DESIGN.md`.
These rules are behaviour and structure, and apply everywhere unless the user says otherwise for a domain.

| # | Rule | Added |
|---|---|---|
| U1 | Never build the logo / menu top bar from templates. | 2026-11-18 |
| U2 | Pages span full width (page template *100% Width*, or the domain's equivalent). | 2026-11-18 |
| U3 | **Every section spans the entire content width**, edge to edge: neutralise the theme's content padding, row max-width and builder column spacing with page-scoped CSS (`body:has(.lt-page)…`). | 2026-11-18 |
| U6 | Maps: accurate (real boundary data + geocoded places), and **no sea or neighbouring-country labels**. **One map per country, the same on every product** (same borders, cities and labels; each page colours it with its palette): `C/map/map-config.json` → `page`, drawn by `kti_build.country_map` (user, 2026-11-26). | 2026-11-18, -26 |
| U8 | Lunch Talk section order: … Related → **closing CTA → FAQ → Get in touch** (the SOP order; Pakistan 2026-11-23, New Zealand, India). Qatar keeps FAQ → CTA (user, 2026-11-18). A default, not a question (2026-11-26). | 2026-11-18, -26 |
| U9 | Lunch Talk Get in touch: the full heading + intro + 3 promises above the info panel + form (Pakistan, New Zealand, India). Qatar keeps only the small "GET IN TOUCH" label. A default, not a question (2026-11-26). | 2026-11-18, -26 |
| U10 | **Button pairs (hero, CTA) sit side by side in one row**; size the text column so they fit. They stack only on phones. | 2026-11-18 |
| U11 | Both "Browse" buttons say **"Browse Lunch Talk Topics"** and open the lunch-talks hub in a new tab. | 2026-11-18 |
| U12 | Hero: no extra space under its content on wide screens (no min-height growth). | 2026-11-18 |
| U13 | A photo beside a card grid is **exactly as tall as the grid** at every desktop width. | 2026-11-18 |
| U14 | Cards with a control under the title (e.g. sliders): give every title the same 2-line box so the controls line up. | 2026-11-18 |
| U15 | Fill whitespace beside large visuals with copy, not air. | 2026-11-18 |
| U16 | Photos over/behind text: **no colour overlays or hazes**; keep text readable with a soft text-shadow instead, and keep the photo recognisable (light blur at most). | 2026-11-18 |
| U17 | Hover lifts must be **smooth on every card, including link cards** (see D4a). | 2026-11-18 |
| U18 | §8 customisation band → the domain's **Customized corporate training page**, new tab. | 2026-11-18 |
| U19 | **No two consecutive sections with a background image.** Alternate, or leave plain sections between them. In a card section the cards lead: the image only shows faintly behind them, never as extra empty height (U24, every section). (New Zealand course page) **Spaced out means apart on the screen too** (user, India Customized 2026-11-26: "spaced out between sections so it does not look odd"): a strip at a section's foot and an image at the top of the next section touch across the border, so put the next one lower or to the side, or skip that section. Count from what shows: a strip hidden behind cards hardly counts. | 2026-11-24 |
| U20 | **Lunch Talk hero: the facts strip sits close under the buttons, about 24px, at every width** where no photo is between them (New Zealand and Qatar 24px, measured). A mock-up's skyline between the two is dropped or moved, not given extra height. (India) | 2026-11-25 |
| U21 | **Handwritten lines** (`lt-hand`, `ctc-hand`, …), where a page has them: **always 2 or 3 sections without one between two that have one**, from the hero down, so the page looks consistent. Never over a photo or backdrop image. The builder stops if this breaks: `_at = [i for i, x in enumerate(H) if "lt-hand" in x]; assert all(b - a in (3, 4) …)`. (India) | 2026-11-25 |
| U22 | **No drawn (SVG) landmarks, skylines or scenery, not even as stand-ins.** Where a mock-up's scenery backdrop is kept, it is a ChatGPT image: its own slot (`BG-01…`, `data-standin="empty"`, a faint colour wash until it arrives), a prompt in `image-prompts.md`, painted on plain white and multiplied into the section, placed as U24 says. Not meant: the map (U6), icons, thin label lines, photo edges, or a cut the user asked for. U19 holds for a new page; on the India Lunch Talk the user replaced every existing one, neighbours included. (India, user: "change and remove all vectorized images, depictions, or skylines") | 2026-11-25 |
| U23 | **Hero eyebrow (the small label above the H1):** Corporate Training Courses: it must say **Corporate Training Course** · Customized Corporate Training: **no hero eyebrow** · Lunch Talks: it must say **Lunch Talk** (nothing added, e.g. no "· Networking Confidence"). Wins over the mock-up and over other countries' pages. (India, user) | 2026-11-25 |
| U24 | **Content leads, decoration sits behind it.** In every section the primary content (heading, text, cards, form, map, photos that show something) is the main visual focus, never a decorative background. **No vertical space just to show decoration:** no strip in the flow, no extra padding, no row or column kept free for a skyline, landmark or pattern, and text is not narrowed for one. An illustration is anchored **behind the content**, absolute, at the section's foot (or behind the heading row when the foot is solid cards), and faint: about 20–30% strength, up to about 35% where no text crosses it, about 12% for a pattern behind an H1. It fades out upwards (`mask-image`), so no tops show in the gaps between cards. Check: hide every decoration, and **no section height changes**. Reference: India Customized (`.ct-bd`). (India, user: "make the primary content the main visual focus, not the decorative backgrounds … Make this into a shared design rule as well") | 2026-11-25 |
| U25 | **One style per card set.** Every card in a set (a grid, a row of steps, a list of resources) has the same background, shape and parts; only the accent colour (icon tile, bar, tint) changes. Never one dark or solid card among white ones, unless the whole set is a deliberate checkered solid / pale pattern. (Belize course page, user: "one card has a black background while the others are white. Please maintain consistency") | 2026-11-26 |
| U27 | **A photo that fades into a background fades long:** an eased mask over about 40–50% of the photo's width (several stops, e.g. 0 · .06 · .22 · .5 · .8 · 1), never a short 10–20% ramp, which leaves a visible seam; a soft colour glow behind the copy helps it blend. (Belize course hero, user: "I can still discern a separation between the image and the solid color") | 2026-11-26 |
| U26 | **Step rows breathe.** Arrows or connectors between steps sit in the gap on their own rail (e.g. numbered stops on a line above the cards), never on or against a card; at least ~24px between cards. Too narrow for 5 across (cards under ~170px) → a vertical timeline. (Belize course page, user: "the arrows sort of overlap with the cards and there's barely any space to breathe") | 2026-11-26 |
| U28 | **An enquiry form's side column is exactly as tall as the form card** wherever they sit side by side (stretch the row; the first side card fills and spreads its items). Too much side content → drop the least needed part first (e.g. the "We're here to help" list), never leave the form taller or shorter than its side. Stacked under the form on narrow columns. (Belize course page and Lunch Talk, user, 2026-11-27: "redo the side cards such that its height is equal to the height of the form") | 2026-11-27 |
| U29 | **A card never stands out by its shadow alone.** A white card on a white or near-white background (cream `#F8F8F7` counts) needs a second cue: a hairline border **and** colour, i.e. a tinted header strip (with its icon), a tinted tray around a set of white cards, or a section background with clear contrast (pale sea). Belize course page, Tweaks 4: the customisation panel → a pale-sea tray of white option cards; the Top 6 course cards → tinted header with a dot block and a solid icon tile on a white ring (as the Belize Lunch Talk's Top 6) | 2026-11-27 |
| U30 | **A facts strip lines up when text wraps:** each fact is top-aligned (icon tile and title on one shared top line, the text nudged ~4px down to sit level with a one-line neighbour), never vertically centred per fact, so a fact whose text wraps does not drop below the others (Belize course hero, Tweaks 4) | 2026-11-27 |

### Supervisor's "Page Tweaking Checklist" (10 Oct 2026): status
Audited on Qatar (`countries/Qatar/lunch-talks/review-notes.md`). **User decisions:** Forminator, not WPForms · in-page
footer stays · Claude doesn't publish unless asked · keep our accurate map (don't copy the Customized page's map) ·
no green "Need a programme…" band · ignore the generic-hero rule · **photos hidden on phones (≤767px viewport, any pixel density; 2026-11-19, Qatar DESIGN.md)**. **Undecided** (applied, then undone): hide hero
≤1279px and big photos ≤1024px, 64px section padding, and the 11 fixes (no text <12px, icon titles on one line,
complete card rows, buttons in one row at 320px, reCAPTCHA 88%/80%, 32px subtitle→content, reduced-motion = no lift,
mask fade instead of overlay, page title = H1, Media alt text). "Hybrid" (SOP requires it, the checklist bans it): the
default is **yes** (every domain so far). **Default since 2026-11-26: none of the undecided items is applied** (the user's
answer on every domain); the job command may ask for any of them. Media alt text is now always set (Stage 4).
