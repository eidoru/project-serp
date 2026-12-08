# project-serp

Knowles Training Institute page building: turning design mock-ups into live pages on each country's WordPress site
(`https://<country>.knowlesti.com/`). Eight products, one page each per country: Lunch Talks, Customized Corporate
Training, Corporate Training Courses, the three mother pages (Leadership Training Courses, Corporate Training Courses
and Lunch Talks hubs), About Us and Contact Us.

- **How the project works:** [AGENTS.md](AGENTS.md), then [shared/PIPELINE.md](shared/PIPELINE.md).
- **Claude Code notes:** [CLAUDE.md](CLAUDE.md).
- **Start a job** in Claude Code, opened at this folder, with `<Country> [stage | tweaks | push | status | audit] [answers]`:

  | Product | Command |
  |---|---|
  | Lunch Talks | `/lunch-talk` |
  | Customized Corporate Training | `/customized-page` |
  | Corporate Training Courses | `/course-page` |
  | Leadership mother page | `/motherpages-leadership` |
  | Corporate mother page | `/motherpages-corporate` |
  | Lunch mother page | `/motherpages-lunch` |
  | About Us page | `/about-page` |
  | Contact Us page | `/contact-page` |
  | One change list on the Lunch Talk, Customized and course pages | `/all-pages` |
  | One change list on all three mother pages | `/all-motherpages` |

  Other agents use the trigger lines in [AGENTS.md](AGENTS.md) → Start a job.

## How to run a job (tutorial)

Every product runs the same way ([shared/PIPELINE.md](shared/PIPELINE.md)). Below, `/<job>` stands for the product's
command from the table above, e.g. `/lunch-talk Malaysia …`. Each product's `products/<product>/PROMPT.md` has its
ready-to-fill kickoff prompts with every answer and its default: copy from there.

### The life of a page

| Session | You type | It ends with (the checkpoint) |
|---|---|---|
| **1 Intake** (Stage 0 if the country or product is new, then Stage 1) | `/<job> <Country> — new job.` + your answers | `section-map.md` (with SEO) and its open questions, each with a default |
| **2 Build** (Stage 2) | `/<job> <Country> — section map approved. <changes>` | a new **draft page** on the site, stand-in photos, checked at 5 widths |
| **Tweaks** (Stage 3), one session per list | `/<job> <Country> tweaks — full check` + a numbered list | the list saved on the draft, logged in `review-notes.md` |
| **Push** (your word only) | `/<job> <Country> push — push the draft to the live page.` | the draft's content on the live page (title, slug, status and Yoast kept) |
| **3 Photos** (Stage 4, last) | `/<job> <Country> — layout signed off; write the image prompts.` | `image-prompts.md` for ChatGPT |
| (photos, part 2) | `/<job> <Country> — images uploaded.` | final photos in, featured image and alt text set, final check, retro |

The agent never stops midway to ask what a default answers: it goes on with the default and lists the question under
**Still open** in its report. Your answer to a checkpoint goes into the **next** session's command. Anything you
don't answer is settled with its default when you sign off.

### Step by step

1. **Before the first session:**
   - Put the mock-ups in `countries/<Country>/<product>/templates/` as `template-1.png`, `template-2.png` … in page
     order. Two exceptions: the corporate mother page has **no mock-ups** (it copies the domain's leadership page), and
     for the lunch mother page you can just say where they are (`Templates in ~/Downloads/<Country>/.`).
   - **New country:** run its **first** session on its own and let Stage 0 finish (`new-country.py check` passes)
     before you start any other session for that country. Two sessions setting up one country overwrite each other.
2. **Intake:** open a new session in the Claude app's Code tab at this folder and type the intake prompt from
   `PROMPT.md`, leaving out any line where the default is fine. Sign in to the site's wp-admin in Claude's built-in
   browser when it asks. Then read `section-map.md`. To skip the separate approval, add `go through to the build`: the
   section map is approved with the defaults and the page is built in the same session.
3. **Build:** a new session with `section map approved` plus any changes (e.g. `3: keep the mock-up's order`). The
   agent creates the draft page and gives you its preview link (also in `countries/<Country>/DOMAIN.md`). Close your own
   wp-admin editor tabs of that page while it works.
4. **Review:** look at the draft (signed in, through the preview link) and write the next tweak list (see *Where to make
   the tweaks* below). Repeat, one session per list, until you're happy. End a list with `layout signed off` to sign
   off.
5. **Push to live** when you're satisfied, in a tweak list's last line or as its own `push` command. Until then the live
   page is untouched (it was backed up into `live-page.html` at intake). After a push, later tweaks still go on the
   draft and are pushed again.
6. **Photos:** ask for the image prompts and give `image-prompts.md` to ChatGPT. It saves each `.webp` into
   `countries/<Country>/<product>/images/` under the given names (no other folder, no other file). Upload them to the
   site's Media Library, then start the last session with `images uploaded`. Photos are optional: say `skip the photos`
   to keep the stand-ins.
7. **Any time:** `/<job> <Country> status` (where the job stands) or `/<job> <Country> audit` (a read-only check,
   nothing saved). The enquiry-form test is yours, outside the runs.

### What is different per job

| Job | Have ready | Notes |
|---|---|---|
| `/lunch-talk` | mock-ups | builds on the staging post *10 Ways To Overcome A Fear Of Networking Lunch Talk* |
| `/customized-page` | mock-ups | a site with no Customized page: the draft is **published** instead of pushed; `push when built` works in the build command |
| `/course-page` | mock-ups | the *21st Century Skills in the Workplace* page; intake also checks the **course facts**; the photos are one library per domain |
| `/motherpages-leadership` | mock-ups | intake backs up the live hub and reads its real course list |
| `/motherpages-corporate` | nothing | the look is the domain's leadership page; intake writes `course-catalogue.md` |
| `/motherpages-lunch` | mock-ups (any folder) | intake writes `talk-catalogue.md` and a theme of its own |
| `/about-page` | mock-ups | no form: its buttons go to the Contact page; only published company facts |
| `/contact-page` | mock-ups | Stage 0 imports the contact form; the old Contact page keeps working until the push |

### Sessions: when to start a new one

A session re-sends its whole history with every message, so a long one costs far more than a fresh one.

- **One fresh session per stage group:** 1 Intake · 2 Build · 3 Photos, and **one per tweak list**.
- **The agent tells you when:** after about one numbered list plus two follow-ups, a push, or roughly 40 tool calls,
  it ends with *"Good point to start a new session"* and the next command, ready to copy. Click **Start the next
  session** in its next-step box, or open a new session yourself and paste the command. The agent never splits a
  session on its own.
- **Quick follow-ups stay** in the session that made the change ("a bit more space there"). A **new list** goes in a
  new session.
- Never fork or hand off a session to carry on a job: both copy the whole history. The command alone is enough: the
  files say where the job is.
- **Naming and filing are automatic:** each session names itself `<Prefix> · <part>` (e.g. *Lunch Talks Page · 2
  Build*, *MP Lunch Talks · Tweaks 3*) and moves into its country's section in the sidebar. Archive a session once
  it's done.

### Where to make the tweaks

- **Which command:**
  - One page: that product's job, e.g. `/motherpages-lunch Portugal tweaks — full check`.
  - The same change on the Lunch Talk, Customized and course pages: `/all-pages <Country> tweaks`. Start an item with
    `LT:`, `CT:` or `CTC:` to limit it to one page.
  - The same change on the three mother pages: `/all-motherpages <Country> tweaks`. Start an item with `ML:`, `MC:` or
    `MLT:` (or e.g. `MC+MLT:`) to limit it; end the list with `push to live` to push them all.
- **Which page they land on:** the draft page while it exists (pages built from 2026-12-02 on), else the live page.
  You never edit in WordPress yourself during a job: the agent saves, checks and logs each change.
- **How to write the list:** numbered, one item per section, e.g.

  ```
  /lunch-talk Malaysia tweaks — full check
  1. Hero — put the two buttons side by side.
  2. FAQ — answer 4 in two sentences.
  3. Related topics — I don't like these cards; redesign them.
  ```

  - `quick check` checks one screen width, `full check` five (the default when the layout changes).
  - If you only know what you dislike, say so (item 3). The agent saves 2–3 labelled options (*Option A / B / C*) on
    the draft for you to look at, and the next list says which to keep.
- **Making it a rule:** add `always` or `only here` to an item. The agent records each lasting lesson in the project
  files and lists where; reply `rule` or `no, one-off` to change its choice. A rule outside a list: `New rule (all
  products | <product> | <Country> only): <rule>.`

### Tips that save tokens

- **Fresh sessions** for each stage and each tweak list (above).
- **Answer up front:** fill the kickoff prompt's lines, and add `go through to the build` when the defaults are fine.
  A question asked midway costs a full turn.
- **Decide the look early:** a reference (*"make the hero like this URL"*) beats rounds of "not quite".
- **Batch:** one numbered list costs about the same as one item, so gather the changes before you send them. Use
  `/all-pages` or `/all-motherpages` for a change that applies to several pages.
- **Point, don't paste:** name the section (*"related cards: smooth hover"*) or select **one** element in the browser.
  Selecting many pastes all their HTML into the message.
- **Look at the draft yourself** instead of asking for screenshots: pictures cost far more than text.
- **`quick check`** when only words or one width changed.
- **Audits:** ask for the report first, then approve the fixes in a tweak list.
- **Skip the photos** for a page whose stand-ins are good enough.

## What is NOT in this repository

GitHub has the text, code and records. These live only on this PC, so **back them up separately** before a reset:

| What | Where | Why it matters |
|---|---|---|
| Country images: mock-ups (`templates/*.png`) and final photos (`images/*.webp`) | `countries/<Country>/<product>/` (about 425 MB, December 2026) | Ignored by `.gitignore`. Final photos are also in each site's Media Library; the mock-ups are not anywhere else |
| Mock-up slices | `countries/**/templates/sections/` | Remade any time: `python3 -I shared/tools/slice-mockups.py` |
| WordPress Application Password (fallback only) | `shared/secrets/` | Never committed. Make a new one in wp-admin if needed |
| Claude's auto-memory for the project | `~/.claude/projects/-home-eidoru-Projects-project-serp/memory/` | Optional: history notes. The rules that matter are in the project files |
| Claude app sessions and sidebar sections | the Claude desktop app | Not restorable; start fresh sessions from the job commands |

Simplest image backup (copies only the images, keeping their folders):

```bash
cd ~/Projects/project-serp && find countries -type f \( -name '*.png' -o -name '*.webp' -o -name '*.jpg' \) -print0 | tar --null -czf ~/project-serp-images.tar.gz -T -
```

## Setting up again on a fresh PC

Arch Linux below; Windows in [Setting up on Windows](#setting-up-on-windows).

1. **Install the tools** (Arch Linux):

   ```bash
   sudo pacman -S git github-cli python python-pillow nodejs
   ```

   Python 3 runs every tool in `shared/tools/` (standard library plus Pillow for images); Node.js is only for
   `node --check` on `shared/tools/kti-browser.js`.

2. **Sign in to GitHub** (choose GitHub.com → HTTPS → authenticate Git: Yes):

   ```bash
   gh auth login
   ```

3. **Clone the repository** into the same place, so paths and Claude's memory folder match:

   ```bash
   git clone https://github.com/eidoru/project-serp.git ~/Projects/project-serp
   ```

4. **Put the images back** from your backup:

   ```bash
   tar -xzf ~/project-serp-images.tar.gz -C ~/Projects/project-serp
   ```

5. **Open the folder in Claude Code** (desktop app: choose `~/Projects/project-serp` as the project folder). The
   skills in `.claude/skills/` and the bridge server in `.claude/launch.json` (`kti-bridge`, port 8765) come with
   the repository.

6. **Sign in to each country's wp-admin** in Claude's built-in browser when a job asks for it.

7. **Check it works:**

   ```bash
   cd ~/Projects/project-serp && python3 -I shared/tools/job.py lunch-talks Belize
   ```

## Setting up on Windows

Windows 10 or 11. Run the commands in **PowerShell**. Claude Code on Windows runs its commands in **Git Bash**, so the
`python3 …` commands in the project files work there unchanged once the setup script has run.

1. **Install Git and the GitHub CLI:**

   ```powershell
   winget install --id Git.Git -e
   ```

   ```powershell
   winget install --id GitHub.cli -e
   ```

   Close and reopen PowerShell so both are on the `PATH`.

2. **Sign in to GitHub** (choose GitHub.com → HTTPS → authenticate Git: Yes):

   ```powershell
   gh auth login
   ```

3. **Clone the repository:**

   ```powershell
   git clone https://github.com/eidoru/project-serp.git $HOME\Projects\project-serp
   ```

4. **Run the setup script** (safe to run again):

   ```powershell
   cd $HOME\Projects\project-serp; powershell -ExecutionPolicy Bypass -File shared\tools\setup-windows.ps1
   ```

   It installs Python 3.15, Node.js and Pillow, makes `python3` work, and ends by running `job.py`. Then **quit the
   Claude app completely and close PowerShell**, so both pick up the new `PATH`. Why it does each thing:
   - **Python 3.15, not older:** 3.15 reads and writes files as UTF-8 by default. Older Pythons on Windows use the
     cp1252 encoding, which breaks the tools on `—`, `·` and the like, and the project's `python3 -I` commands
     ignore the `PYTHONUTF8` setting that would otherwise fix it.
   - **`python3`:** every project file and `.claude/launch.json` call `python3`, but the Python installer only makes
     `python.exe` (and Windows' own `python3` just opens the Microsoft Store). The script copies `python.exe` to
     `python3.exe` and puts that Python first on your user `PATH`.
   - Line endings need nothing: `.gitattributes` keeps every file exactly as committed.

5. **Put the images back** from your backup (`tar` comes with Windows 10 and 11):

   ```powershell
   tar -xzf $HOME\project-serp-images.tar.gz -C $HOME\Projects\project-serp
   ```

   To make that backup *on* Windows, run the Linux backup command above in **Git Bash** (it has `find` and `tar`).

6. **Open the folder in Claude Code** (desktop app: choose `C:\Users\<you>\Projects\project-serp` as the project
   folder). The skills and the `kti-bridge` server (port 8765) come with the repository. Claude's auto-memory folder
   from the Linux PC does not carry over (its name comes from the folder path); that's fine, as the rules are in the
   project files.

7. **Sign in to each country's wp-admin** in Claude's built-in browser when a job asks for it.

Not needed, as on Linux: `cwebp` (Pillow converts the photos instead) and `rsvg-convert` (only for a PNG of the map
preview; the SVG is always written).

## Day-to-day Git

- Commit at each checkpoint (`AGENTS.md` rule 16). Push to GitHub only when you want a backup:

  ```bash
  git push
  ```

- Branch: `main`. Remote: `origin` (private repository on GitHub).
