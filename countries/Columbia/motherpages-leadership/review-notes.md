# Columbia · Leadership mother page · review notes

Signed off: 2026-12-16 (user: "Signed off") · draft 12713 sha 604cea1f33cceb01 (Tweaks 6) · live 8495 untouched, not
pushed (the push waits for the user's "push to live").
Settled at sign-off (the section map's open questions, each at its default or as the rounds changed it):
1 look → the mock-ups' layouts in the house finish, as reworked in Tweaks 1–6 (`DESIGN.md`) · 2 spelling → "Columbia" in
the H1, SEO title, keyphrase and breadcrumb only, "Colombia" in the text · 3 statistics → none shown · 4 testimonials →
the 3 knowlesti.sg reviews the Customized page quotes · 5 training in practice → example programmes, Style D icon headers
(Tweaks 2) · 6 formats → the checklist's KTI formats · 7 related topics → the 6 hub categories, each → the hub · 8 brochure
→ dropped · 9 footer → the site's own · 10 at the push → the live page keeps its title, slug and Yoast title, takes the
draft's description and keyphrase · 11 catalogue → the 5 areas (9 · 8 · 10 · 6 · 11), levels as `course-catalogue.md` ·
12 enquiry buttons → the Contact page, new tab · 13 draft → 12713 as created. Stand-ins → kept until Stage 4 (3 slots:
IMG-01 hero 9913, IMG-02 §11 9909, IMG-06 CTA 9906; IMG-03…05 and BG-01 were dropped in Tweaks 2 and 3).

Stage 4 instruction: 2026-12-16 (user: "Photos first but make sure ChatGPT is the one to describe the photos, just give it
the specs"): `image-prompts.md` gives ChatGPT the **specs only** for each slot (file name, slot, size and ratio, where it
sits on the page and what the section is about, the photo rules: medium shots, faces large, no writing on boards or
screens, a Colombian workplace, no logos), and asks ChatGPT to compose and describe the scene itself; the agent writes
no scene descriptions. One-off for this page unless the user says "rule". Push after the photos.
Stage 4 skipped: 2026-12-16 (user: "Let's skip the photo session for now as I ran out of tokens for ChatGPT. Let's
proceed with the next stages", session *MP Leadership Training · 3 Photos*): the stand-ins stay (9913 hero, 9909 §11,
9906 CTA; hero 9913 is the featured image, `ogIsHero` true). `image-prompts.md` (code `c4kj7e`) is kept for a later photo
round, which needs the user's word. Pre-push check of draft 12713 (sha 604cea1f33cceb01): one H1, 10 FAQs closed, no
placeholders, no bad words, meta 126 characters; all 47 links 200 (28 answered 522 to the parallel check, 200 one at a
time); layout flags as known (H1-over-photo box test, the purple span and dead space at 1024). Live 8495 rawSha
`e19f7bcd22074c56`, unchanged since the job began.
Pushed to live: 2026-12-16 (user: "Push to live") · draft 12713 sha 604cea1f33cceb01 → live 8495 (rawSha
e19f7bcd22074c56 → 604cea1f33cceb01), Elementor flushed, Yoast description + keyphrase set (title, slug, Yoast title
kept). Logged-out report at 375/768/1024/1440/1920: 47 links none bad, one H1, 10 FAQs closed, meta 126, `ogIsHero`; the
known layout flags only. Status done.
Draft trashed: 2026-12-16 (user: "When you're done, move the draft to trash."): 12713 matched live 8495
(604cea1f33cceb01) first; in the trash, not deleted permanently. Later rounds edit the live page 8495.

## Rounds (all in the session *MP Leadership Training · 2 Build + review*, 2026-12-16)
Details per round: `audit-log.md` rows 5–10.
- **Tweaks 1** (sha 331f11cd3da44063): hero edge as drawn, Qatar's fact strip, §2 in Qatar's layout.
- **Tweaks 2** (sha 7ba8f21f5569fc1b): 15 points: aligned cards, 2-line descriptions, featured and practice icon headers,
  pathways by level, delivery timeline, full-width formats, FAQ two columns of five, full-width CTA, bands.
- **Tweaks 3** (sha 100bbea5cbadeea2): journey redesigned (band without photo), hero layered edge and strip inside,
  shorter §2, course card footers, CTA buttons side by side ("Explore Corporate Training" · "Get a Recommendation").
- **Tweaks 4** (sha 298a6c27273bc85a): hero edge redrawn, Poppins section headings, centred chevrons, two-line outcomes,
  new applications and Colombia layouts, one-line lists, CTA without facts row; line limits relaxed below 1180 px.
- **Tweaks 5** (sha d98517acc5cb1f24): hero edge a straight line with rounded corners, §2 copy to the cards' height.
- **Tweaks 6** (sha 604cea1f33cceb01): course card banners and 2-line lines (44 catalogue lines shortened), taller area
  bars, hero bottom corner curving outwards, CTA strip closer.

## After the push (live 8495)
- **Tweaks 7** (2026-12-16, session *MP Leadership Training · Tweaks 7*; sha 604cea1f33cceb01 → **1ec8d696f3db5b53**, live),
  phones, the user's 5 points: 1. the ~38,000 px blank space under the CTA: the HTML widget was twice the page's height
  (`container-type` on `.ml-page` + Elementor's content-sized widget) → `.elementor-widget-html:has(.ml-page){width:100%}`
  (page 78,530 → 40,289 px at 375) · 2. CTA copy full width below 767 px (the 1100 px rule's `max-width:57%` → none),
  buttons wrap instead of clipping · 3. area bars at ≤480 px: a grid (icon · name + count pill under it · chevron), all
  5 bars hold their parts at 320 and 375 · 4. Workplace Applications ticks `align-self:start` · 5. "Available courses"
  link: inline, the last word and the arrow in one no-wrap span. One `kti.edit` (CSS appended to the style block + the
  link span), flushed; mirrored in `build-page.py`. Report logged out at 320–1920: no side-scroll or spill at 320/375;
  the 1024 flags are the known ones.

## Written down for later (AGENTS.md rule 13)
- Every leadership page: `products/motherpages-leadership/LEADERSHIP-PAGE.md` → *Card rules from the user* (Tweaks 2–3)
  and the checklist's §6, §20, §21 rows.
- This site's look: `DESIGN.md` (hero edge, Poppins H2s, every section's look; Tweaks 7: phone bars, ticks, CTA).
- Every Elementor page (Tweaks 7): the HTML widget's `width:100%` → `LEADERSHIP-PAGE.md` → Saving on an Elementor site, and `shared/tools/kti_starter.py`.
- Not done: refreshing the product starter from this builder (`LEADERSHIP-PAGE.md` → Stage 2: "after a later country's
  sign-off, refresh the starter from its builder if its tweaks should reach every country"); waits for the user's word.

## All mother pages · Tweaks 1 (2026-12-17, live 8495 1ec8d696f3db5b53 → c63ab757819e7cd2)
User: *"The entire project refers to Colombia as "Columbia" when it should be "Colombia" … replace any instances of
Columbia to Colombia … Replace the URL slug as well … redirect to our new URL slug the web pages that still use the old
URL slug … the website link under Contact Us is still "columbia.knowlesti.com"."*
- Text: every "Columbia" → "Colombia" (2: the H1, a CSS comment); the 7 links to the other two hubs → their new slugs.
  The `columbia.knowlesti.com` host (93) and the course pages' own `…-in-columbia/` slugs (78 links; those pages keep
  their slugs) are unchanged. `kti.edit` + `kti.elFlush`.
- Title "Leadership Training Courses in Colombia"; slug `leadership-training-courses-in-colombia` (REST; content sha
  unchanged); Yoast title "Leadership Training Courses in Colombia - Knowles Training Institute Colombia" (was the site
  default, which prints the site name "…Columbia"), description and keyphrase with Colombia (`kti.seoMeta`).
- Redirect: Redirection 301 `/leadership-training-courses-in-columbia/` → `/…-in-colombia/` (id 4, query passed on).
- Checked logged out: old URL (with and without slash or a query) → 301 → 200; `<title>` and canonical new; the site
  footer's Contact Us link still reads columbia.knowlesti.com. Left: the site name "Knowles Training Institute Columbia"
  (Settings → General) in the feed links and Yoast schema: the user's call.
