# The pipeline: how every page job runs

One procedure for every product and every agent. A product's guide (`products/<product>/guide.md`) adds only what is special to
it. `C` = `countries/<Country>/`, `P` = `C/<product>/`, `core/` = `shared/rules/core/`. `shared/tools/job.py` names the parts of this file each session reads.

## The stages
| # | Stage | Ends with (the checkpoint) | Session |
|---|---|---|---|
| 0 | Set up country (`shared/new-country.md`) | `new-country.py check` exits 0 | 1 Intake |
| 1 | Read mock-ups | `section-map.md` with its SEO block; the user approves it | 1 Intake |
| 2 | Build and save | the draft page is on the site with stand-in photos, SEO and options, checked at 5 widths | 2 Build |
| 3 | Review and tweaks | the user signs off the layout | one per tweak list |
| 4 | Photos (last) | final photos in, final check passed, retro written | 3 Photos |

## Sessions and questions
- **A fresh session per stage group and per tweak list.** A long session re-sends its whole history with every call.
- **Answers come in the job command;** whatever is not given uses the guide's defaults. **Never stop midway to ask** what a
  default answers: list the question with its default under *Open questions* and go on.
- **A checkpoint's answer comes with the next session's command.** Record it (`Approved: <date> (user: …)`), apply it, go on.
  "Go through to the build" pre-approves the section map with the defaults: build in the same session.
- **Stop only for what needs the user:** a sign-in, a key, a fact no page shows, a deletion, a push. Ask everything in one message.
- **Every report ends with *Still open*:** each question, its default, where it is recorded. A **sign-off accepts every listed
  default**: record them in `review-notes.md` (`Settled at sign-off: …`) and where each belongs.
- **End of a session:** commit; one line saying what changed on the site (**live** / **draft saved** / nothing), the sha, and the
  next command, ready to copy.
- **Say when a new session is due:** after one list and about two follow-ups, a push, or about 40 tool calls, end with *"Good
  point to start a new session"* and the next command. Never split the session yourself.

## Every session starts the same
1. `python3 -I shared/tools/job.py <product> <Country>` (`--tweaks` for a tweak list) → stage, facts, files to read.
2. **Read everything it lists in one batch**, and nothing else unless the work needs it.
3. Tell the user in one line where the job stands, then work.
4. First browser step on a site: `eval(localStorage.ktiTools); kti.version`. Missing or older than the version `job.py` prints →
   install it (The bridge). A **400 · request header field exceeds** answer: delete only the `twk_uuid_*` cookies, never the
   sign-in ones, and reload.
5. Before the first change: `kti.page(<ID>)`. Its sha must be the last one in `P/audit-log.md`; if not, someone changed the
   page: say so and work from what is saved now.

## Saving to the website
- **Every change is saved straight to WordPress by the agent**, on the draft page while there is one, else on the live page.
  WordPress keeps a revision of every save. How a save works on this site: `shared/rules/avada/saving.md` or
  `shared/rules/elementor/saving.md`.
- `kti.edit(ID, [[find, replace], …], {expectSha, formId})` for changes (find strings from `kti.grep`, never from memory) ·
  `kti.settings(ID, {template, featured})` · `kti.undo(ID)` puts back the HTML before the last save.
- **Safety:** the ID comes from `DOMAIN.md`; `expectSha` is the sha saved now; `kti.lint` must pass; the saved sha is read back.
- **Backup once:** before the job's first change the live page's saved content goes into `P/` and is committed. It is never
  refreshed.
- **The saved page is the only copy.** A builder's output is only the first paste: never put it over a page that has tweaks.
- The user keeps their own editor tabs of the page closed while the agent works.
- **Only on the user's word:** a push, a publish, any deletion (each time). Never Schedule, change Visibility or a published slug, or
  set a published page to Draft.
- After every save: one row in `P/audit-log.md`.
- **Link sweeps** (`kti.report`, `kti.siteCheck`): never two at once on one site; a burst of 520s means the server is overloaded,
  don't re-run to clear it. A long sweep: read `kti.lastCheck` in the next call.

## Draft page and push
- **The draft:** a new page the agent creates at Stage 2 (slug `<live slug>-draft`, title `<H1> (Draft)`, never public). Every save
  of Stages 2–3 goes there. ID, edit URL and preview link → `DOMAIN.md`.
- **The live page** is backed up at Stage 1 and **not touched** until the push. If the site has no such page yet, the draft takes the
  final title and slug, and the push is `kti.settings(ID, {publish: true})`.
- **Push only on the user's word** ("push to live"; "push when built" in a job command counts):
  1. `kti.page` on both. The draft's sha = the last audit row. `expectLive` = the live page's `rawSha`, equal to the backup's or the
     last push's; if not, someone changed the live page: stop and say so.
  2. `kti.push(draft, live, {expectSha, expectLive, formId})`: content, template and featured image go to the live ID; title, slug,
     status and parent stay. It reads the result back.
  3. SEO and options on the live page: the site's saving file → After a push.
  4. `kti.report` on the live URL, logged out, 5 widths. Audit row `Push <n>: draft <sha> → live <ID> (rawSha …)`; Status `built
     <date> (live, pushed)` (after Stage 4 `done <date>`); `DOMAIN.md` → *Pushed to live*.
- **After a push** the draft stays the working copy: tweak it, push again. When the user drops it, first check its sha equals the live
  page's (another session may have saved on it), trash it, note it in the *Draft post ID* row; later rounds edit the live page.

## The bridge
Moves files between disk and browser without passing through the conversation (`shared/tools/bridge.py`).
- **Start:** `python3 -I shared/tools/bridge.py serve` in the background (Claude: `CLAUDE.md`), at `http://127.0.0.1:8765/`.
- **Disk → browser:** `python3 -I shared/tools/bridge.py send <file> --site https://<host> --key <key>`, open the printed URL, then
  in that tab `eval(localStorage.ktiTools); await kti.receive()` → `localStorage['kti:<key>']`.
- **Install the helpers:** send `shared/tools/kti-browser.js` with `--key ktiTools`, open the URL, then run there:
  `const [k,s,b]=location.hash.slice(5).split('.');const t=await new Response(new Blob([Uint8Array.from(atob(b),c=>c.charCodeAt(0))]).stream().pipeThrough(new DecompressionStream('gzip'))).text();const h=[...new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(t)))].slice(0,8).map(x=>x.toString(16).padStart(2,'0')).join('');if(h!==s)throw new Error('sha '+h);localStorage.setItem(k,t);history.replaceState(null,'',location.pathname);eval(t);kti.version`
- **Browser → disk:** `await kti.toDisk('<key>', text)`, then `python3 -I shared/tools/bridge.py take <key> <dest> --sha <sha>`.
- **If it fails:** `pack.py` + checked slices + `unpack.py` (slow: say so in the audit row).

## Stage 0 · Set up country
`shared/new-country.md`: the country part once per country, in one session alone; the product part once per product. Commit.

## Stage 1 · Read mock-ups
1. Back up the live page and read its words; check that the draft slug is free.
2. Mock-ups in `P/templates/` as `template-1.png`… in page order. `python3 -I shared/tools/slice-mockups.py P` once (a missed cut:
   `--cuts 544,1010`). Later stages look at a slice, never the whole mock-up.
3. **`P/section-map.md`**, short (under ~12 KB):
   - **SEO** (`core/wordpress.md` → Yoast and the featured image), with the guide's keyphrase; check: `python3 -I shared/tools/check-seo.py
     P/section-map.md --early`. A title over 600 px keeps the full H1;
   - one block per section, in page order (`core/fidelity.md` → Section order): mock-up section · words and source · *fixed* or
     *country* · corrections · Keep / Simplify / Add · layout · photo slots `IMG-xx` (ratio + one line) · icons;
   - **Open questions**, each with the default the build will use.
4. `P/DESIGN.md`: fonts, motifs, one row per section, and the palette from `python3 -I shared/tools/pick-colours.py
   P/templates/*.png --md`, never by eye, into *Build values*. It holds the current look only.
5. Commit. The report lists the open questions and the next command.

## Stage 2 · Build and save
1. **Build:** copy `products/<product>/starter.py` to `P/build-page.py`; never open another country's builder. Site facts come from
   `DOMAIN.md`, the palette from `DESIGN.md`. A stand-in in every photo slot.
2. **Check:** `python3 -I shared/tools/check-page.py <built file>` exits 0, and no other country's name is in the builder.
3. **Save:** `bridge.py send <built file> --key page …` → `kti.receive()` → create the draft, then options and SEO, as the site's
   saving file says.
4. **Report:** `kti.report(<preview link>, widths, {loggedOut: false})` at 320 / 375 / 768 / 1440 / 1920. Fix until clean: no
   sideways scroll, even card rows, one H1, FAQs closed, no broken images, and none of `spill` (content running out of its section) ·
   `outOfBox` · `deadSpace` · `formSide` · `textStarts` · `filterSizes`. An intended finding goes into `review-notes.md` as *differs on
   purpose*.
5. **Compare** each section with its slice → `P/review-notes.md` (*matches* / *differs on purpose* / *needs fix*).
6. Status `built <date> (draft)`, audit row, commit. The user looks at the page and sends a list or the sign-off.

## Stage 3 · Review and tweaks
- **One numbered list = one session = one round.** No list in the command → ask for it. Quick follow-ups stay in the session.
- **A round:** `kti.page` → `kti.grep` each part → try a design change in the open tab (DOM only) → **one** `kti.edit` with the whole
  list → `kti.report` (quick = one width, full = five; full when the layout changed) → `review-notes.md`: the list, what changed, the
  sha → audit row `Tweaks <n>: …` → commit.
- **An item that says what is disliked but not what should replace it:** save 2–3 different options of that part on the draft, one
  under the other, headed *Option A / B / C* (no ids in the copies). The user picks by looking; the next round removes the others.
  A page without a draft: the options in the browser tab only.
- **Learn:** sort each item by `AGENTS.md` → Lessons, and end by listing what you wrote and where.
- **Sign-off:** `Signed off: <date> (user)` at the top of `review-notes.md`, Status `signed off <date>`. A tweak session never starts
  Stage 4.

## All pages of a group at once
One list for the sibling pages of a country (`products/groups.json`; `status` and `audit` are read-only).
- `python3 -I shared/tools/job.py <group> <Country> --tweaks`: each page's stage, ID, sha and one read list. A page that is not built yet
  is left out: say so, with its own job command.
- An item is for all pages unless it starts with a page's letters (the group's rules). An item that does not fit a page is skipped there
  and listed at the end.
- The round is Stage 3's, per page, in one site tab, with **one `kti.edit` per page**. Class prefixes differ: never reuse one page's
  find strings on another.
- **Logs per page:** its own `## Round <n>` in `review-notes.md` and its own audit row, starting with the group's session name. One commit.
- Building, photos and new countries stay in each page's own job.

## Stage 4 · Photos (last)
Photos go on the page the work is on (`job.py` → page id); a draft is then pushed again.
1. **Measure:** `kti.slotsAt('<page>')` (820–2560 px; a draft with `{loggedOut: false}`). It takes about 2 minutes: start it as
   `kti.slotsAt(…).then(r => window._slots = r)` and read `window._slots` later.
2. **`P/image-prompts.md`** (`core/image-prompts.md`). Commit. The user generates and uploads the images, then says "images uploaded".
3. **Put them in:** `python3 -I shared/tools/check-photos.py P --map shared/tools/.bridge/out/<k>.json` (`<k>` =
   `<country>-<product>-images`, never plain `images`) → `bridge.py send … --key <k>` → `kti.receive()` → check the file names →
   `kti.finalPhotos(ID, 'kti:<k>', {expectSha, formId})`: swaps each upload into its slot, sets alt texts and the featured image.
   Slots it lists as `todo` → one `kti.edit`. Then check the people against **every** width's crop and set `object-position`.
4. **Final check:** `kti.report('<page>')`: links and images load, `ogIsHero`, FAQs, form and CAPTCHA show, SEO = the H1, no
   stand-ins, placeholders, "Lorem" or wrong contact details.
5. **Learn:** `P/retro.md`, about 6 lines (**Slow · Broke · Learned · Next time**); each *Next time* becomes a rule now or a row in
   `countries/ideas.md`.
6. Status `done <date>`, audit row, commit.
- **Skipping is the user's call**, never offered as a default: `Stage 4 skipped: <date> (user)` in `review-notes.md`, Status `done
  <date> (Stage 4 skipped: stand-ins kept, user)`.
- **"The live photos are final":** no prompts; `kti.finalPhotos(ID, [{slot, file, alt}], …)` with each photo's own alt text, backdrops
  `data-standin` → `data-media`, then steps 4–6.

## Audit (read-only, on request)
Nothing is saved. `kti.page` (sha = the last audit row?), `kti.report` on the live page, the files against `DOMAIN.md` and Git. Append
an *Audit check* section with the open items to `P/audit-log.md`.

## The audit log and the Status row
`P/audit-log.md`: one line per action, about 200 characters; detail goes in `review-notes.md`.
```
| # | Date | Stage | What | Website |
|---|---|---|---|---|
| 1 | <date> | 2 | Draft 79787 created (sha 1efc95c88497a89d), options + SEO set, report clean at 5 widths | draft |
```
**Status** in `DOMAIN.md` is exactly one of: `not started` · `section map approved <date>` · `built <date> (draft)` · `built <date>
(live, pushed)` · `signed off <date>` · `done <date>`. `job.py` reads it to find the stage.

## Commits
- Country work is committed in the countries repository when it is one (`git -C countries …`), rules and tools in this one.
- **Commit only your own files, by path**, adding and committing in **one** command; never `-A` or a whole country folder. In a shared
  file stage only your own lines, and change a shared data file line by line on a fresh read.
- Before an engine commit: `python3 -I shared/tools/check-engine.py`, and `shared/tools/self-test.py` after a change to a tool, starter or form.

## Token rules
- **Fewer, bigger calls:** parallel reads; one `kti.edit` per list; `kti.report` checks every width at once.
- **No bulk text in the conversation:** pages, backups and forms go through the bridge. Never print a whole page.
- **Read less, read late:** files in parts; `DOMAIN.md` and `DESIGN.md` instead of the mock-ups after Stage 1.
- **Numbers, not pictures:** screenshots only when the look itself is the question, at small scale.
- **Write short:** one-line audit rows, no restating of rules in logs.
