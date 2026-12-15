# The pipeline: how every page job runs (every product, every agent)

One procedure for Lunch Talks, Customized, course pages, the leadership (2026-12-02), corporate and lunch (2026-12-03) mother pages, and the About Us and Contact Us pages (2026-12-08). Each product's job guide (`products/<product>/<JOB>.md`)
adds only what is special to it. `C` = `countries/<Country>/`, `P` = `C/<product>/`. Written 2026-11-26 from the
pipeline audit (user): it replaces `shared/rules/stages.md`, `shared/rules/token-saving.md`, the three `WORKFLOW.md`
files and the shared half of the job guides. `shared/tools/job.py` names the parts of this file each session reads.

## The stages
| # | Stage | Ends with (the checkpoint) | Session |
|---|---|---|---|
| 0 | Set up country (`shared/NEW-COUNTRY.md`) | `new-country.py check` exits 0 | 1 Intake |
| 1 | Read mock-ups | `section-map.md` written (with its SEO block); the user approves it | 1 Intake |
| 2 | Build and save | the page is on the website with stand-in photos, SEO and page options set, checked at 5 widths | 2 Build |
| 3 | Review and tweaks | the user signs off the layout | tweak sessions |
| 4 | Photos (last) | final photos in, featured image and alt text set, final check passed, retro written | 3 Photos |

Every save goes straight to the website (user, 2026-11-26): there is no preview step and no local copy of the page.
The user's own enquiry-form test is **not part of any stage** (user, 2026-11-26): no stage, row or report mentions it.
Old logs use stages 0–8 (old 2–3 = 2, 4 = 3, 5–8 = 4): history, leave them.

## Sessions and questions
- **Three sessions per page**, each a fresh one: **1 Intake** (Stage 0 if needed + Stage 1) · **2 Build** (Stage 2) ·
  **3 Photos** (Stage 4). Every tweak list (Stage 3, or later on a finished page) is **its own session**. A long session
  re-sends its whole history with every message, so it costs far more than a fresh one.
- **Answers come in the job command** (user, 2026-11-26). The kickoff prompts (`products/<product>/PROMPT.md`) carry the
  decisions; anything not given uses the defaults in the job guide. **Never stop mid-session to ask** what a default
  answers: write the question with its default under *Open questions* (in `section-map.md` or the checkpoint report) and
  go on with the default.
- **A checkpoint answer comes with the next session's command**, e.g. `/lunch-talk Malaysia — section map approved; 3:
  use the mock-up's order`. The new session records it (`Approved: <date> (user: …)`), applies it and goes on. So a
  session ends at its checkpoint; it does not wait for the answer.
- **"Go through to the build"** in the kickoff (Customized: "…to the draft") pre-approves the section map with the
  defaults: the agent records `Approved: <date> (user: go through, defaults)` and builds in the same session (one longer
  session instead of two; the user reviews everything at once on the saved page).
- Stop and ask only when the job cannot go on without the user: a sign-in, a password or key, a fact no page shows (a
  price, a contact detail), a deletion, or publishing a draft. Ask everything open in **one** message.
- **Commit only your own files** (2026-12-14, Mauritius: three photo sessions of one country ran at once in one folder,
  and a `git add -A countries/Mauritius` in one session committed another's half-written prompts, then the reverse):
  `git add` your `P/` files by path, never a whole country folder or `-A`; a shared file (`C/DOMAIN.md`) is staged with
  only your own lines (`git diff <file>` first: other sessions' edits stay unstaged).
- **End of every session:** commit; then one line: what changed on the website (**live** / **draft saved** / nothing),
  the sha saved now, and the next command for the user to type, ready to copy.
- **Say when it is time for a new session** (user, 2026-12-02: *"I would prefer to opt to start a new session once the
  conversation is too long. Just let me know when that checkpoint is"*). After a list or follow-up is saved and committed,
  when this session has done **one numbered list and about two follow-ups**, or a push, or roughly **40 tool calls**,
  end the reply with one line: *"Good point to start a new session"* and the next command, ready to copy. The user starts
  it; the agent never splits the session on its own. (Nigeria leadership: one session ran three lists, the push and the
  live tweaks, about 3 hours.)
- **Open questions are listed, then settled by the sign-off** (user, 2026-12-02). Every checkpoint and round report ends
  with a short **Still open** list: each question, its default, and where it is recorded. The list repeats in every report
  until each item is answered. A **sign-off accepts every listed default** at once unless the user says otherwise: record
  them in `review-notes.md` under the sign-off line (`Settled at sign-off: <item> → <default>; …`) and where each belongs
  (`DOMAIN.md`, the section map). (Nigeria: the CAPTCHA, the map borders and the phone line stayed open from the first
  round and took a message each.)

## Every session starts the same
1. `python3 -I shared/tools/job.py <product> <Country>` → the stage, the site facts, the last audit rows, and the files
   (and parts of files) to read. A tweak session: add `--tweaks`.
2. **Read everything it lists in one batch of parallel reads**, never one file per turn. Read nothing else unless the
   work needs it (a full mock-up only when its slice is not enough).
3. Tell the user in one line, e.g. *"Malaysia · Lunch Talk: Stage 2 (build). Section map approved 2026-11-27."*, then work.
4. First browser step on a site: `eval(localStorage.ktiTools); kti.version`. Missing, or older than the
   `kti.version` line in `shared/tools/kti-browser.js` → install it with the bridge (below).
   A site that answers **400 · Size of a request header field exceeds server limit** has too many cookies in the browser:
   delete only the Tawk chat ids (`twk_uuid_*`, one per knowlesti.com site, ~260 bytes each) from that page's
   `document.cookie` (no domain, `.knowlesti.com`, the host), never the sign-in cookies, and reload (2026-12-03).
5. Before the first change of a session: `kti.page(<ID>)`. Its `sha` must be the last sha in `P/audit-log.md`; if not,
   someone changed the page: say so in one line and work from what is saved now.

## Saving to the website
- **Every change is saved straight to WordPress** (user, 2026-11-26: "instead of doing previews, any changes from now on
  to the web page is a direct update. And you will perform the updates for me."). A published page is **Updated**: the
  change is live at once. A draft is saved as a draft. The agent does it; the user clicks nothing.
- **How:** the REST helpers in `shared/tools/kti-browser.js`, in any signed-in tab of the site:
  `kti.edit(ID, [[find, replace], …], {expectSha, formId})` for changes (find strings copied from `kti.grep` snippets,
  never from memory) · `kti.create({title, slug, html, like: <live ID>})` for the job's **draft page** (below) ·
  `kti.push(draft, live, {expectSha, expectLive, formId})` for the push · `kti.put(ID, 'kti:page', {wrap: true,
  expectRaw})` for a first paste over old content (pages built before 2026-12-02) · `kti.settings(ID, {template, featured})` ·
  `kti.finalPhotos(…)` at Stage 4 · `kti.undo(ID)` puts back the HTML of the last save. **Elementor sites** (Nigeria):
  `kti.elCreate` / `kti.elPut` and the same `kti.edit` and `kti.push`, each ending with `kti.elFlush` (Elementor's element
  cache; it also puts back the template and Astra meta, from the house values when a failed save blanked them), Yoast by
  `kti.seoMeta` (`products/motherpages-leadership/LEADERSHIP-PAGE.md` → Saving on an Elementor site, 2026-12-02).
- **Safety, built into every save:** the page ID comes from `C/DOMAIN.md`; `expectSha` must be the sha saved now (else
  someone changed the page: read it again); `kti.lint` (the `check-page.py` checks) must pass; the saved sha is read back.
  **WordPress keeps a revision of every save**, so any earlier version can be restored (wp-admin → Revisions).
- **Backup once:** before the job's first change, the page's saved content goes to `P/live-page.html` and is committed:
  `await kti.backup(ID)` (prints its sha) → `await kti.toDisk('live-page', window._kti[ID].raw)` →
  `python3 -I shared/tools/bridge.py take live-page P/live-page.html --sha <sha>` → commit. It is the page as it was
  before the job, never refreshed: the revisions hold everything after it. A new Customized page has nothing to back up.
- **No local copy of the page** (user, 2026-11-26): there is no `page-copy.html`. The builder's output is only the first
  paste (it goes to the bridge folder, never into the repo); after that, the saved page is the only copy. Never re-paste a
  builder's output over a page that has had tweaks.
- **The editor, once per page** (Stage 2), for what REST cannot set: the Avada page options and Yoast. Open
  `post.php?post=<ID>&action=edit` **after** the last REST save (the editor form posts its own copy of the content),
  then `kti.options()` + `kti.seo({…})` + `kti.editorSave({expectId})` in one call. It refuses when its copy is old.
  Close or reload that tab afterwards.
- **One editor at a time.** WordPress may save an open editor's old copy over newer work. The user keeps their own editor
  tabs of the page closed while the agent works (the kickoff hint says so); `kti.editorSave` refuses when another editor
  holds the page.
- **Pushing or publishing a draft** happens only when the user says so in chat ("push to live", "publish", or "push when
  built" in the job command): Draft page and push, below. Never Schedule, never change Visibility or a published page's
  slug, never set a published page to Draft (that unpublishes it). Deleting anything needs the user's OK each time.
- After every save: one row in `P/audit-log.md` with the new sha and **live** / **draft saved**.

## Draft page and push (every product, every new country)
User, 2026-12-02: *"for all products, when initializing a new country, we will now follow creating a new page as the
draft, and when the user is satisfied, push to the live web page."* (The leadership mother page worked so from its start;
Taiwan's three pages did it as a special run on 2026-12-01.)
- **The draft page:** every job on a new country saves every change of Stages 2–3 on a **new draft page** the agent
  creates, never on the live page. Slug `<the live page's slug>-draft`, title `<H1> (Draft)`, status Draft (not public:
  checked through its preview link, signed in). Created at Stage 2: Avada `kti.create({title, slug, html: 'kti:page',
  like: <live ID>, formId})` (same type and template as the live page) then the editor once on the draft (options + SEO);
  Elementor `kti.elCreate({…, layoutFrom: <live ID>})` then `kti.seoMeta`. ID, edit URL and preview link → `C/DOMAIN.md`
  (*Draft post ID*, *Draft preview URL*).
- **The live page** is backed up at Stage 1 (Saving → Backup once) and **not touched** until the push. A product with no
  live page on the site (a Customized page on a new site): the draft takes the final title and slug instead, and the push
  is publishing it (`kti.settings(ID, {publish: true})`).
- **Push, on the user's word only** ("push to live"; "push when built" / "push at sign-off" in a job command count):
  1. `kti.page` on both: the draft's sha = the last audit row; `expectLive` = the live page's `rawSha` now, which must be
     the backup's sha (first push) or the last push's `rawSha` (else someone changed the live page: stop and say so).
     On Avada, the editor save after a push (step 3) re-saves the content and changes `rawSha` (Avada adds its default
     shortcode attributes) while the page sha stays: take `rawSha` after that save as the next `expectLive`, or check the
     latest revision is that save before going on (2026-12-15, Qatar leadership Push 2).
  2. `kti.push(draft, live, {expectSha, expectLive, formId})`: the draft's content (Avada Code Block container, or the
     Elementor widgets + content), template, theme meta and featured image go onto the live ID; its title, slug, status,
     parent and Yoast stay. It reads the result back (live sha = draft sha).
  3. SEO and options on the live page: Avada: a fresh editor tab of the live page → `kti.options()` + `kti.seo({…})`
     (the section map's SEO) + `kti.editorSave({expectId: live})`, as `next` says; Elementor: `kti.seoMeta(live, {…})`.
     A product may keep the live page's own Yoast title (its job guide says so).
     **A later push that brings the first featured image** (the Stage 4 push of a page whose live copy had none) needs
     this editor save again: the REST push sets the featured image but Yoast keeps its old indexable, so og:image stays
     empty logged out until an editor save (2026-12-15, Qatar leadership Push 3).
     **Yoast's score needs the wait:** on a Code Block page the editor's first analysis reads the base64 blob (~3 min on
     480 KB) and an early `kti.editorSave` stores SEO score 0 (grey dot). Wait for it, `YoastSEO.app.refresh()`, check
     `#yoast_wpseo_linkdex` > 0, then save (`shared/ideas.md` → 72, 2026-12-15).
  4. `kti.report` on the live URL **logged out** at 5 widths; audit row `Push <n>: draft <sha> → live <ID> (rawSha …)`;
     Status `built <date> (live, pushed)` (or `done <date>` after Stage 4); `C/DOMAIN.md` → *Pushed to live* (date, shas).
- **After a push** the draft stays the working copy: later tweaks and the photos go on the draft, then push again
  (`expectLive` = the last push's `rawSha`). When the user drops the draft (trash; a permanent delete only on the user's
  word, each time) the *Draft post ID* row says so, and later rounds edit the live page. `job.py` follows the row.
- **Pages built before 2026-12-02** (existing countries) keep working on their live page, as they do now.

## The bridge
Moves files between disk and the browser without passing through the agent (`shared/tools/bridge.py`): a whole page,
a backup or a form costs two or three tool calls instead of dozens of copied slices.
- **Start it** once per session: Claude: `preview_start` with the name `kti-bridge` (`.claude/launch.json`). Other
  agents: run `python3 -I shared/tools/bridge.py serve` in the background and open `http://127.0.0.1:8765/`.
- **Disk → browser:** `python3 -I shared/tools/bridge.py send <file> --site https://<host> --key <key>`, open the
  `/send/<key>` URL it prints in a browser tab (the tab lands on the site), then in that tab
  `eval(localStorage.ktiTools); await kti.receive()` → the text is in `localStorage['kti:<key>']`.
- **Install or update the browser helpers** on a site (key `ktiTools`): send `shared/tools/kti-browser.js` with
  `--key ktiTools`, open the URL, then run this line in that tab (it works before the helpers exist):
  `const [k,s,b]=location.hash.slice(5).split('.');const t=await new Response(new Blob([Uint8Array.from(atob(b),c=>c.charCodeAt(0))]).stream().pipeThrough(new DecompressionStream('gzip'))).text();const h=[...new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(t)))].slice(0,8).map(x=>x.toString(16).padStart(2,'0')).join('');if(h!==s)throw new Error('sha '+h);localStorage.setItem(k,t);history.replaceState(null,'',location.pathname);eval(t);kti.version`
- **Browser → disk:** `await kti.toDisk('<key>', text)` (the tab moves to the bridge), then
  `python3 -I shared/tools/bridge.py take <key> <dest> --sha <sha>`. It writes only inside the project, and replaces an
  existing file only when it is `live-page.html` and git has it.
- Tested 2026-11-26 on india.knowlesti.com: 171 KB there and back, sha intact, 4 tool calls. **Fallback** if it ever
  fails: `pack.py` + checked ≤1100-character slices + `unpack.py` (slow and costly: say so in the audit row).

## Stage 0 · Set up country
`shared/NEW-COUNTRY.md`. The country part once per country (one session, before any product session of that country
starts: two sessions doing it together overwrite each other; tell the user so in the first line and say when the other
sessions can start: `NEW-COUNTRY.md` → One session first, 2026-12-08), the product part once per country × product. Read the open
items in `shared/ideas.md` first. Ends when `new-country.py check "<Country>"` exits 0. Commit.

## Stage 1 · Read mock-ups
- Mock-ups in `P/templates/` as `template-1.png`, `template-2.png`… in page order (no spaces).
- The live page (any product that has one): back it up now (Saving → Backup once) and read its words. Check that the
  draft slug `<live slug>-draft` is free (Draft page and push).
- `python3 -I shared/tools/slice-mockups.py P` once (index in `P/templates/sections/index.md`; a missed cut:
  `--cuts 544,1010`). Look at the slices; later stages look at a slice, never the whole mock-up again.
- **`P/section-map.md`**, the same layout in every product, kept short (aim for under ~12 KB; a course page's *Course
  facts* block comes on top):
  - top line `Approved: <date> (user)` once approved (the next session's command carries the approval);
  - **SEO** (user, 2026-11-26: SEO as early as possible, no separate yes): SEO title = the H1 · focus keyphrase (the
    product's formula) · meta description 120–140 characters containing the keyphrase · breadcrumb title = the H1.
    Check it with `python3 -I shared/tools/check-seo.py P/section-map.md --early`. A title wider than 600 px keeps the
    full H1 (user, New Zealand 2026-11-24): the checker reports it, nobody shortens the H1;
  - one row (or short block) per **checklist section**, in the **mock-ups' order** (`shared/rules/fidelity.md` → Section order): mock-up section(s) · words and their source ·
    **fixed** (`fixed-content.json`) or **country** words · corrections (`shared/rules/content-rules.md`) · Keep /
    Simplify / Add (`shared/rules/fidelity.md`) · layout · parts · photo slots `IMG-xx` (ratio + one line) · icons;
  - **Open questions**, each with the default the build will use.
- First page of this product on the site: `P/DESIGN.md` (fonts, motifs, one row per section; the palette from
  `python3 -I shared/tools/pick-colours.py P/templates/*.png --md`, never by eye, into *Build values*). It holds the
  current look only.
- The map: the country's one map (`C/map/`, Stage 0) — never a page's own (rule 9 in `AGENTS.md`).
- Checkpoint: commit; the report lists the open questions with their defaults and the next command
  (`/<job> <Country> — section map approved`).

## Stage 2 · Build and save
1. **Build:** `P/build-page.py` writes the page (one `<style>` + the markup in the product's wrapper) to the bridge
   folder (`shared/tools/.bridge/out/`, its default). New site: start from `products/<product>/tools/starter-build.py`
   (base CSS, theme fixes, global footer and the country map built in: `shared/tools/kti_starter.py`); take techniques
   (never the look) from the closest finished builder, reading it in parts. Site facts come from `C/DOMAIN.md`, the
   palette from `P/DESIGN.md` → *Build values*: change those files, not the builder. Stand-in Media Library photos in
   every slot (`data-standin`).
2. **Check before saving:** `python3 -I shared/tools/check-page.py <the built file>` exits 0 (one H1, 10 closed FAQs, the
   form ID from `DOMAIN.md`, only `contact@knowlesti.sg`, © 2026–2027, no `url(data:…)` in `style=""`, no duplicate ids,
   handwritten-line spacing U21) and `grep -i <other country>` on the builder returns nothing. Optionally render it
   locally first (headless Firefox, `firefox --headless --screenshot --window-size <column width>,9000 file://…`).
3. **Save** (Saving to the website): `bridge.py send <built file> --key page --site …` → `kti.receive()` → **create the
   draft page** (Draft page and push): `kti.create({title: '<H1> (Draft)', slug: '<live slug>-draft', html: 'kti:page',
   like: <live ID>, formId})` (Elementor: `kti.elCreate`); post ID, edit URL, preview link → `C/DOMAIN.md`. Then
   `kti.settings(ID, {template: '100-width.php'})` (the name in `DOMAIN.md`). Pages built before 2026-12-02: their live
   page as before (`kti.put(ID, 'kti:page', {wrap: true, expectRaw: <sha of live-page.html>, formId})`).
4. **Page options + SEO in the editor, once** (on the draft): a fresh editor tab: `kti.options()` (title bar, footer widgets, copyright,
   Show First Featured Image: all off; template 100% Width) + `kti.seo({title, description, keyphrase, breadcrumbs})`
   from the section map + `kti.editorSave({expectId})`. Any `NOT FOUND` option: set it by hand once and note its field
   name in `DOMAIN.md`.
5. **Check, in one call each:** `kti.report('<page path>')` = the live check (logged out) + the layout at 320 / 375 / 768
   / 1440 / 1920 (`kti.layoutAt`): no sideways scroll, nothing too wide, even card rows, the same section padding, one
   H1, FAQs closed, no broken images, no heading over a photo, no slideshow or title bar, and (idea 49, 2026-12-02: what
   the user caught by eye on Nigeria leadership while the report said clean) **`spill`** (content running out of its
   section into the next) · **`outOfBox`** (text or an icon outside, or cut off by, its card, legend or chip) ·
   **`deadSpace`** (empty space at the foot of a card, over ~40px) · **`formSide`** (the form card and its side column not
   ending level) · **`textStarts`** (descriptions in a row of cards starting at different heights, U14) · with
   `{filters: [{buttons, items}]}` **`filterSizes`** (a filtered list's items changing size or position between states).
   Fix and save again until clean; a finding that is intended is listed in `review-notes.md` as *differs on purpose*
   (the user decides), never silently left.
   The **draft** page is not public: `kti.report(<preview link>, widths, {loggedOut: false})` (signed in).
6. **Compare each section with its mock-up slice** → `P/review-notes.md` (*matches* / *differs on purpose* / *needs
   fix*), once. Screenshots only where the look itself is the question (small scale).
7. Status row → `built <date> (draft)`; one audit row; commit. The checkpoint: the user looks at the page
   and sends a tweak list (a tweak session) or the sign-off.

## Stage 3 · Review and tweaks
- **One numbered list = one session = one round** (user, 2026-11-24). Name and file the session as `CLAUDE.md` says.
  No list in the command → ask for it (the only question). Quick follow-ups on what this round just changed ("a bit more")
  stay in the session; a new list goes in a new session.
- **A round:** `kti.page` (sha = the last audit row) → for each item, `kti.grep` the part to change → try a design change
  in the open page tab first (DOM only, nothing saved) → **one** `kti.edit` with every change of the list (or a few, if
  the list is long) → `kti.report` at the widths the user asked for (quick = one width, full = five; full is the default
  when the list changed layout) → `review-notes.md`: the list, what changed, the new sha → one audit row → commit.
- **A redesign item: 2–3 labelled options on the draft, the user picks by looking** (user, 2026-12-02: *"sometimes I know
  my dislikes but I'm not quite sure what to replace for them … I don't like the design of these set of cards, and you
  redesign it. After the redesign, I might dislike the redesign, and again it goes"*). When an item says what is disliked
  but not what should replace it (a card set, a panel, icons, a photo blend), save **2–3 different options** of that part
  on the draft page, one under the other, each headed *Option A / B / C* (no ids in the copies: lint), and report them in
  one line each. The user looks at the page and picks; the next round keeps the pick and removes the others. No
  screenshots: looking at the page costs the user less (user, same day). A page without a draft (built before 2026-12-02):
  the options in the page tab of the browser pane (DOM only), and say which tab to look at.
- **Learn before you commit** (user, 2026-11-24): sort each item, and write each lasting one down with the date where
  `AGENTS.md` rule 13 says: **one-off** (this page's words, or a fix of your own mistake) → `review-notes.md` only ·
  **this product's look on this site** → `P/DESIGN.md` · **would come up again** (the user said "always" / "never", or it
  corrects what a rule or the starter does by default) → the product's `rules/` or `shared/rules/`, and the starter
  default. **Unsure** → treat it as one-off and list it at the end ("say 'rule' to make it a rule"): no question.
  End by listing what you wrote and where, so the user can say "no, one-off".
- A sign-off (any message or command that says so): `Signed off: <date> (user)` at the top of `review-notes.md`,
  Status row `signed off <date>`. A tweak session never starts Stage 4.
- **Push to live** (Draft page and push): only on the user's word, at the sign-off or any time after; a tweak session may
  push when its command or the user says so. Until then every round saves on the draft.

## All three child pages at once
One list of changes for the three **child pages** of a country, the Lunch Talk, Customized and course pages
(`/all-childpages <Country>`, was `/all-pages` until 2026-12-08; any agent: `All child pages job: <Country> …`;
user, 2026-11-30: "There should be a skill that does changes to all three products"). Read-only modes: `status`, `audit`.
- **Start:** `python3 -I shared/tools/job.py all <Country> --tweaks`: each product's stage, page ID, last sha and last
  audit row, and one merged read list. A product that is not built yet (below Stage 3) is **left out**: say so in one line
  with its own job command. Name the session `All child pages · Tweaks <n>` (`CLAUDE.md`; the number counts the old `All pages · Tweaks <n>` titles too), filed in the country's section.
- **Scope of an item:** all three pages unless it starts `LT:` / `CT:` / `CTC:`. An item that does not fit a page (the
  section does not exist there) is skipped on that page and listed at the end, never invented.
- **The round** is Stage 3's, per page, in one site tab: `kti.page` on each ID (each sha = its last audit row) →
  `kti.grep` the part on each page (the three pages use different class prefixes, e.g. `lt-` / `ct-` / `ctc-`: never reuse
  one page's find strings on another) → try it in the DOM of one page first → **one `kti.edit` per page** with every item
  for that page (its own `expectSha` and `formId`) → `kti.report` per page (quick or full as Stage 3 says).
- **Logs, per product:** each `P/review-notes.md` gets its own next `## Round <n>` (its own numbering) with the items that
  touched it; each `P/audit-log.md` one row starting `All child pages · Tweaks <n>:` with its new sha. One commit for all.
- **Learn:** the same item on all three pages is usually *every product* → `shared/rules/` (and each starter default),
  but only when the user said "always" / "never" or it corrects a rule; otherwise one-off per page, as Stage 3 says.
  A look change that is right for one site's three pages → each `P/DESIGN.md`.
- **Never** a stage other than tweaks here: building, publishing or pushing a draft and photos stay in each product's own job.
- **End:** commit; one line per page: live / draft saved / nothing, and its sha; the next command.

## All three mother pages at once
One list of changes for the leadership, corporate and lunch mother pages of a country (`/all-motherpages <Country>`, any
agent: `All mother pages job: <Country> …`; user, 2026-12-04). Read-only modes: `status`, `audit`. Everything in *All
three child pages at once* above holds, with these differences:
- **Start:** `python3 -I shared/tools/job.py all-mothers <Country> --tweaks`. Session name `All mother pages · Tweaks <n>`
  (its number counts the country section's `All mother pages · Tweaks <n>` titles).
- **Scope of an item:** all three mother pages unless it starts `ML:` / `MC:` / `MLT:` (leadership, corporate, lunch;
  several allowed, e.g. `MC+MLT:`). Class prefixes `ml-` / `mc-` / `mlt-`.
- **One structure, three pages** (the lunch page only where it was built before 2026-12-08; since then a new domain's
  lunch page follows its own mock-ups and shares no builder parts): the corporate and lunch pages take the leadership builder's parts at build time
  (`shared/tools/kti_mother.py`). So, for a part the three share: change it **once** in
  `C/motherpages-leadership/build-page.py` (never copy its CSS into the other two builders); a part in a builder's own
  layer (`OWN`: the categories, the catalogue, the lunch cards) changes in that builder. Each page on the site still gets
  its **own `kti.edit`** with its own prefix and find strings: a builder change reaches the site only through an edit or a
  rebuild.
- **Colour items and the lunch theme:** the lunch page has a palette of its own (`P/DESIGN.md` → Theme). A colour item
  for all three changes the leadership and corporate colour and, on the lunch page, the **lunch theme's matching role**
  (deep, primary, highlight…), never the leadership colour itself, unless the item names a colour for `MLT`. Keep every
  text colour ≥ 4.5:1 (`shared/rules/design-rules.md`).
- **Draft or live:** each page goes where `job.py` → page id says (the draft while one exists, else the live page).
- **Push:** a list may end with `push to live` (all three) or `ML: push to live` etc.: after the round, `kti.push` each
  named page that has a draft (*Draft page and push*); a page without a draft is already live, say so. Without those
  words nothing is pushed.
- **Learn:** the same item on all three mother pages is usually *every mother page* → the leadership builder (and, when
  the user said "always" / "never", `products/motherpages-*/rules/` or the starters); a look right for one site → each
  `P/DESIGN.md`.
- **Never** a stage other than tweaks (and the push the list asks for): building, photos and a new country stay in each
  product's own job.

## Stage 4 · Photos (last)
- **Skipping the photos is the user's call, page by page, in any product** (user, 2026-12-02: *"from time to time … skip
  the photo session for some of the tasks"*; Nigeria leadership was the first). Never offer it as a default. When the user
  says so: the stand-ins stay (they are the site's own Media Library photos), `Stage 4 skipped: <date> (user)` in
  `review-notes.md`, an audit row, Status `done <date> (Stage 4 skipped: stand-ins kept, user)`.
- The photos go on the page the work is on (`job.py` → page id): the draft while it exists, then push again.
- **Special run, live photos approved as final** (user, Taiwan 2026-12-01: "No need to write the image prompts … I approve all
  the photos in the live web"): no slots measured, no `image-prompts.md`. Mark the page's photos final in one call:
  `kti.finalPhotos(ID, [{slot, file, alt}], {expectSha, formId})` with each photo's own Media Library alt text (it keeps the
  same file, sets `data-media` and the alt), a `kti.edit` `data-standin` → `data-media` for backdrops (`BG-xx`, alt stays
  empty), then step 4 (final check), 5 and 6 as usual. No `data-standin` may be left.
1. **Measure the slots** in one call: `kti.slotsAt('<page path>')` (820 / 880 / 920 / 1024 / 1280 / 1440 / 1920 / 2560
   px: a side-header site's column is narrowest between the round widths, and a 1280 px laptop gets the stacked layout).
   Ratios and safe areas come from these numbers. A **draft** (Customized) returns `{}` logged out: use the preview link
   with `{loggedOut: false}`. The 8 widths take about 2 minutes, longer than one script call: start it as
   `kti.slotsAt(…).then(r => window._slots = r)` and read `window._slots` in a later call (Belize, 2026-11-27).
2. **`P/image-prompts.md`**, one file, one block per slot in page order (`shared/rules/image-prompt-rules.md`); every
   file name ends in this round's image code from `python3 -I shared/tools/image-code.py` (2026-12-14). Its top
   block is the **saving instruction** for ChatGPT, word for word from that file. Commit. Checkpoint: the user generates
   the images (ChatGPT saves them as `.webp` straight into `P/images/`), uploads them to the Media Library, and starts the
   next session with "images uploaded".
3. **When the images are in:** `python3 -I shared/tools/check-photos.py P --map shared/tools/.bridge/out/<k>.json`
   (names, `.webp`, exact sizes, weight; it also fails while a stray image folder exists; `--map` writes the slot list) →
   `bridge.py send shared/tools/.bridge/out/<k>.json --key <k> --site …` → `kti.receive()` → **one call:**
   `kti.finalPhotos(ID, 'kti:<k>', {expectSha, formId})` finds
   (**`<k>` = `<country>-<product>-images`**, e.g. `belize-customized-corporate-images`, never plain `images`: two photo
   sessions on one site share the file and the browser's storage, and Belize Customized saved the course page's photos
   that way, 2026-11-27; check the received list's file names before the save)
   each upload by file name, swaps it into its slot (src, `srcset` from the upload's own sizes (kti 2026-12-14a: before, a
   stand-in's `srcset` stayed and kept showing the stand-in), size, alt; `data-standin` → `data-media`), sets the **Media
   Library alt text** (user, 2026-11-26: automatic, no question) and the **featured image** = IMG-01 (Yoast uses it as the
   Facebook / X image). Slots it lists as `todo` (backdrops drawn in CSS) → one `kti.edit`.
   It keeps each `<img>`'s inline `object-position` (the stand-in's): when the final photos' shapes differ, set their
   positions from the `kti.slotsAt` numbers in one `kti.edit` straight after (2026-12-15, Qatar leadership: a 2.8:1 hero
   in a 0.5–1.2 arch). **Even when the shapes match**, check the people against every width's slot: a slot that changes
   shape with the width crops a square photo hard, and the position may sit in the page's stylesheet, not inline
   (2026-12-15, Qatar lunch hub: a 1:1 hero in a 718×338 slot at 768 and 444×640 at 1440; `50% 50%` cut off the standing
   presenter's head at 768 → `50% 28%`). No `data-standin` or
   `data-placeholder` may be left: the save then runs the final lint.
4. **Final check:** `kti.report('<page path>')` (logged out, 5 widths): no 404 links, all images load, `ogIsHero`,
   10 FAQs closed with one open at a time, the form shows with its CAPTCHA, SEO title / meta / breadcrumb = the H1,
   no "Lorem", "undefined", stand-ins, placeholders, wrong durations or contact details. One report to the user.
5. **Learn:** new rules where `AGENTS.md` rule 13 says · `P/retro.md`, at most about 6 lines under **Slow · Broke ·
   Learned · Next time** (a longer session audit only on request) · every *Next time* item becomes a rule now or a row in
   `shared/ideas.md` · `P/DESIGN.md` still the current look only.
6. Status row → `done <date>`; one audit row; commit.
- New photos never reuse a file name: each round's names end in a fresh image code (`shared/rules/image-prompt-rules.md`
  → File names, 2026-12-14). A file already uploaded under an old name and uploaded again: add `?v=2` to its URL
  (browsers keep the old file for months).

## Audit (read-only, on request)
`/<job> <Country> audit`: nothing is saved. `kti.page` (sha = the last audit row?), `kti.report` on the live page, the
files against `DOMAIN.md` and the git history. Append an *Audit check* section with the open items to `P/audit-log.md`.

## The audit log and the Status row
`P/audit-log.md`, one row per action, written as you go, **one line each** (about 200 characters; the detail goes in
`review-notes.md`):
```
| # | Date | Stage | What | Website |
|---|---|---|---|---|
| 1 | 2026-11-27 | 2 | First paste on 79787 (sha 1efc95c88497a89d), options + SEO set, report clean at 5 widths | live |
```
The product's **Status** row in `C/DOMAIN.md` holds exactly one of: `not started` · `section map approved <date>` ·
`built <date> (draft)` · `built <date> (live, pushed)` · `signed off <date>` · `done <date>` (older pages: *Live, checked <date>* = done). `job.py`
reads it, with the files, to find the stage.

## Token rules
Every tool call re-sends the whole session so far, so the number of calls and the size of what is read early cost the
most (2026-11-26).
- **Fewer, bigger calls:** batch reads in parallel; one `kti.edit` per tweak list; `kti.report` / `kti.layoutAt` /
  `kti.slotsAt` check every width in one call; `job.py` replaces working out the stage by hand.
- **Never pass bulk text through the conversation:** pages, backups, forms and helpers go through the bridge. Never paste
  a file into a JavaScript call, never print a whole page.
- **Read less, read late:** only what `job.py` lists; files in parts (a builder by its sections, the last round of
  `review-notes.md`); `DOMAIN.md` + `DESIGN.md` replace re-reading mock-ups after Stage 1.
- **Numbers, not pictures:** compact JSON from the page; screenshots only when the look itself is the question, at
  small scale (in a hidden pane, set `img.loading='eager'; img.decoding='sync'` first, or photos look blank).
- **Write short:** one-line audit rows, a short section map, no restating of rules in logs.
- **No questions mid-session** (they cost a full turn): defaults, then the checkpoint report.
- Start new countries from the starters and the shared modules, never by rewriting a builder from scratch.
- **Measured costs** per stage, page and country: `README.md` → Token costs; refresh them with
  `python3 -I shared/tools/token-costs.py` (2026-12-08).

## Products at a glance
| | Lunch Talks | Customized | Corporate Training Courses | Leadership mother page | Corporate mother page | Lunch mother page | About Us page | Contact Us page |
|---|---|---|---|---|---|---|---|---|
| Page (new countries: a **draft page**, pushed onto the live page on the user's word) | live page: the staging post *10 Ways To Overcome A Fear Of Networking Lunch Talk* | live page: the domain's Customized page, if any (none: the draft is published) | live page: the *21st Century Skills in the Workplace* course page | live page: *Leadership Training Courses in [Country]* | live page: *Corporate Training Courses in [Country]* (the courses hub) | live page: *Lunch Talks in [Country]* (the lunch talks hub) | live page: the domain's *About Us* page (from the site menu, usually `/about-us/`) | live page: the domain's *Contact Us* page (from the site menu: `/contact/` or `/contact-us/`) |
| Words | the staging post (mock-ups = design only) | the checklist + mock-up copy for gaps | the checklist + the old page's course facts + mock-up copy | the checklist + the live page's real course list + mock-up copy | the live hub's courses and categories + the leadership page's wording; **no mock-ups** (the domain's leadership page is the design) | the live hub's talks (in the mock-ups' areas) and its facts + the mock-ups' copy; **mock-ups of its own since 2026-12-08** (before: the leadership page's structure, a theme of its own) | the checklist + the published company facts + mock-up copy | the checklist + the real contact details (`DOMAIN.md`) + mock-up copy |
| Checklist | `lunch-talk-checklist.md` (13) | `customized-checklist.md` (12) | `course-checklist.md` (28 + footer) | `leadership-checklist.md` (20 + enquiry + footer) | `corporate-checklist.md` (19 + enquiry + footer) | `lunch-mother-checklist.md` (5 + enquiry + footer, own mock-ups; `-v1` 16 for pages before 2026-12-08) | `about-checklist.md` (12) | `contact-checklist.md` (9) |
| Wrapper · ids | `.lt-page` · `lt-…` | `.ct-page` · `ct-…` | `.ctc-page` · `ctc-…` | `.ml-page` · `ml-…` | `.mc-page` · `mc-…` | `.mlt-page` · `mlt-…` | `.au-page` · `au-…` | `.cu-page` · `cu-…` |
| H1 | "[Topic] Lunch Talk in [Country]" | "Customized Corporate Training in [Country]" | "[Course] Training Course in [Country]" | "Leadership Training Courses in [Country]" | "Corporate Training Courses in [Country]" | "Lunch Talks in [Country]" | "About Knowles Training Institute [Country]" | "Contact Knowles Training Institute [Country]" |
| Hero eyebrow (U23) | "Lunch Talk" | none | "Corporate Training Course" | "Leadership development for [Country] organisations" | "Corporate training for [demonym] organisations" | "Corporate lunch & learn talks" | "Knowles Training Institute · [Country]" | "Knowles Training Institute · [Country]" |
| Keyphrase | the talk title + "lunch talk in [Country]" | "customized corporate training in [Country]" | the course facts' `seo.keyphrase` | "leadership training courses in [Country]" | "corporate training courses in [Country]" | "lunch talks in [Country]" | "Knowles Training Institute [Country]" | "contact Knowles Training Institute [Country]" |
| Form | the Lunch Talk form | the Nigeria Customized form | the course form (Taiwan 82783, no Company) | the domain's Customized form, reused | a copy of the leadership form with its own subject | a copy of the leadership form with its own name and subject | none (buttons → the Contact page) | a copy of the domain's Customized form, own name and subject |
| Image files | `<topic>-lunch-talk-<country>-<section>-<code>.webp` | `customized-corporate-training-<country>-<section>-<code>.webp` | `course-<country>-<slot>-<code>.webp` | `leadership-training-<country>-<section>-<code>.webp` | `corporate-training-<country>-<section>-<code>.webp` | `lunch-talks-<country>-<section>-<code>.webp` | `about-knowles-training-institute-<country>-<section>-<code>.webp` | `contact-knowles-training-institute-<country>-<section>-<code>.webp` |
| Photos | ~4 per page | ~3–4 per page | one library per domain (IMG-01…11, +2 optional) | ~6 per page | 2 (hero, CTA) | 2 (hero, CTA) | ~4 per page | ~2–3 per page |
| Saving | draft saves; `kti.push` on "push to live" (pages built before 2026-12-02: Update the live page) | draft saves; push (or publish) on the user's word | as Lunch Talks | as Lunch Talks | as the leadership page | as the leadership page | as the leadership page (Avada or Elementor) | as the leadership page (Avada or Elementor) |
