<div align="center">

# project-serp

**Knowles Training Institute page building**<br>
Design mock-ups → live pages on each country's WordPress site

![Products](https://img.shields.io/badge/products-8-1f6feb)
![Stages](https://img.shields.io/badge/stages-0%E2%80%934-8250df)
![WordPress](https://img.shields.io/badge/WordPress-Avada%20%7C%20Elementor-21759b?logo=wordpress&logoColor=white)
![Agent](https://img.shields.io/badge/agent-Claude%20Code-d97757)
![Python](https://img.shields.io/badge/tools-Python%203-3776ab?logo=python&logoColor=white)

</div>

This project turns template images (full-page design mock-ups) of a Knowles Training Institute page into a working page
on that country's WordPress site (`https://<country>.knowlesti.com/`). There are eight products, one page each per
country: Lunch Talks, Customized Corporate Training, Corporate Training Courses, the three mother pages (the Leadership
Training Courses, Corporate Training Courses and Lunch Talks hubs), About Us and Contact Us. An AI agent builds each
page on a draft, the user reviews it and says when it goes live, and ChatGPT makes the final photos.

> [!IMPORTANT]
> **Disclaimer.** This is my own workflow: the way I think the page building should be done. It is a personal setup,
> not an official Knowles Training Institute process, and it is not endorsed by or binding on anyone else. The stages,
> rules and tools here reflect my own choices and keep changing as I learn; use them as one way of working, not as the
> standard.

> [!NOTE]
> The rules live in [AGENTS.md](AGENTS.md) (the entry point for any agent) and [shared/pipeline.md](shared/pipeline.md)
> (how every job runs). Claude-specific notes: [CLAUDE.md](CLAUDE.md). This README is the user's guide to them.

<a id="contents"></a>
<table><tr><td>

**Contents**

1&nbsp;&nbsp;[Products and job commands](#products-and-job-commands)<br>
2&nbsp;&nbsp;[How to run a job](#how-to-run-a-job)<br>
&emsp;2.1&nbsp;&nbsp;[The life of a page](#the-life-of-a-page)<br>
&emsp;2.2&nbsp;&nbsp;[Step by step](#step-by-step)<br>
&emsp;2.3&nbsp;&nbsp;[What is different per job](#what-is-different-per-job)<br>
3&nbsp;&nbsp;[Sessions: when to start a new one](#sessions-when-to-start-a-new-one)<br>
4&nbsp;&nbsp;[Where to make the tweaks](#where-to-make-the-tweaks)<br>
&emsp;4.1&nbsp;&nbsp;[Which command](#which-command)<br>
&emsp;4.2&nbsp;&nbsp;[Writing the list](#writing-the-list)<br>
&emsp;4.3&nbsp;&nbsp;[Making it a rule](#making-it-a-rule)<br>
5&nbsp;&nbsp;[Token costs](#token-costs)<br>
&emsp;5.1&nbsp;&nbsp;[Per session](#per-session)<br>
&emsp;5.2&nbsp;&nbsp;[Per page and per country](#per-page-and-per-country)<br>
&emsp;5.3&nbsp;&nbsp;[Where the tokens go](#where-the-tokens-go)<br>
6&nbsp;&nbsp;[Tips that save tokens](#tips-that-save-tokens)<br>
7&nbsp;&nbsp;[Backups: what is not in this repository](#backups-what-is-not-in-this-repository)<br>
8&nbsp;&nbsp;[Setting up on a new PC](#setting-up-on-a-new-pc)<br>
&emsp;8.1&nbsp;&nbsp;[Arch Linux](#arch-linux)<br>
&emsp;8.2&nbsp;&nbsp;[Windows](#windows)<br>
9&nbsp;&nbsp;[Day-to-day Git](#day-to-day-git)

</td></tr></table>

## Products and job commands

Start a job in Claude Code, opened at this folder: the command, then
`<Country> [stage | tweaks | push | status | audit] [answers]`. `/serp-*` are the
child pages, `/mp-*` the mother pages; older logs keep older names.

| | Product | Command | Page it builds |
|---|---|---|---|
| 🍽️ | Lunch Talks | `/serp-lunch` | a lunch talk page |
| 🛠️ | Customized Corporate Training | `/serp-customized` | *Customized Corporate Training in &lt;Country&gt;* |
| 🎓 | Corporate Training Courses | `/serp-corporate` | a course page (*21st Century Skills in the Workplace*) |
| 🧭 | Leadership mother page | `/mp-leadership` | *Leadership Training Courses in &lt;Country&gt;* |
| 🏢 | Corporate mother page | `/mp-corporate` | *Corporate Training Courses in &lt;Country&gt;* (the courses hub) |
| 🥪 | Lunch mother page | `/mp-lunch` | *Lunch Talks in &lt;Country&gt;* (the lunch talks hub) |
| ℹ️ | About Us page | `/about-page` | the domain's *About Us* page |
| ✉️ | Contact Us page | `/contact-page` | the domain's *Contact Us* page |
| 📦 | All three child pages at once | `/serp-all` | one change list on the child pages: the Lunch Talk, Customized and course pages |
| 📦 | All three mother pages at once | `/mp-all` | one change list on the three mother pages |

Other agents use the trigger lines in [AGENTS.md](AGENTS.md) → Start a job.

<p align="right"><sub><a href="#contents">↑ Back to contents</a></sub></p>

## How to run a job

Every product runs the same way ([shared/pipeline.md](shared/pipeline.md)). Below, `/<job>` stands for the product's
command from the table above, e.g. `/serp-lunch <Country> …`. Each product's `products/<product>/prompt.md` has its
ready-to-fill kickoff prompts with every answer and its default: copy from there.

### The life of a page

<p align="center"><img src=".github/readme/life-of-a-page.svg" alt="The life of a page: 1 Intake, 2 Build, Tweaks (one list per session), Push on your word, 3 Photos" width="100%"></p>

| Session | You type | It ends with (the checkpoint) |
|---|---|---|
| **1 Intake** (Stage 0 if the country or product is new, then Stage 1) | `/<job> <Country> — new job.` + your answers | `section-map.md` (with SEO) and its open questions, each with a default |
| **2 Build** (Stage 2) | `/<job> <Country> — section map approved. <changes>` | a new draft page on the site, stand-in photos, checked at 5 widths |
| **Tweaks** (Stage 3), one session per list | `/<job> <Country> tweaks — full check` + a numbered list | the list saved on the draft, logged in `review-notes.md` |
| **Push** (your word only) | `/<job> <Country> push — push the draft to the live page.` | the draft's content on the live page (title, slug, status and Yoast kept) |
| **3 Photos** (Stage 4, last) | `/<job> <Country> — layout signed off; write the image prompts.` | `image-prompts.md` for ChatGPT |
| (photos, part 2) | `/<job> <Country> — images uploaded.` | final photos in, featured image and alt text set, final check, retro |

The agent never stops midway to ask what a default answers: it goes on with the default and lists the question under
**Still open** in its report. Your answer to a checkpoint goes into the next session's command. Anything you
don't answer is settled with its default when you sign off.

### Step by step

> [!IMPORTANT]
> **New country:** start **one** session for it and wait. Its first line says *"New country: start no other
> <Country> session until I say Stage 0 is done"*; start the other pages' sessions only when it says *"<Country> is
> set up: other <Country> sessions can start now."* Two sessions setting up one country overwrite each other's files
> (e.g. `/mp-leadership` and `/mp-corporate` started together). The corporate mother page waits
> longer: until the leadership page is built, since it copies its look.

1. **Before the first session:** put the mock-ups in `countries/<Country>/<product>/templates/` as `template-1.png`,
   `template-2.png` … in page order. Two exceptions: the corporate mother page has **no mock-ups** (it copies the
   domain's leadership page), and for the lunch mother page you can just say where they are
   (`Templates in ~/Downloads/<Country>/.`).
2. **Intake:** open a new session in the Claude app's Code tab at this folder and type the intake prompt from
   `prompt.md`, leaving out any line where the default is fine. Sign in to the site's wp-admin in Claude's built-in
   browser when it asks. Then read `section-map.md`. To skip the separate approval, add `go through to the build`: the
   section map is approved with the defaults and the page is built in the same session.
3. **Build:** a new session with `section map approved` plus any changes (e.g. `3: keep the mock-up's order`). The
   agent creates the draft page and gives you its preview link (also in `countries/<Country>/DOMAIN.md`). Close your own
   wp-admin editor tabs of that page while it works.
4. **Review:** look at the draft (signed in, through the preview link) and write the next tweak list (see
   [Where to make the tweaks](#where-to-make-the-tweaks)). Repeat, one session per list, until you're happy. End a list
   with `layout signed off` to sign off.
5. **Push to live** when you're satisfied, in a tweak list's last line or as its own `push` command. Until then the live
   page is untouched (it was backed up into `live-page.html` at intake). After a push, later tweaks still go on the
   draft and are pushed again. If you have the draft trashed after the push, later tweaks edit the live page directly.
6. **Photos:** ask for the image prompts and give `image-prompts.md` to ChatGPT. It saves each `.webp` into
   `countries/<Country>/<product>/images/` under the given names (no other folder, no other file). Upload them to the
   site's Media Library, then start the last session with `images uploaded`. Photos are optional: say `skip the photos`
   to keep the stand-ins.
7. **Any time:** `/<job> <Country> status` (where the job stands) or `/<job> <Country> audit` (a read-only check,
   nothing saved). The enquiry-form test is yours, outside the runs.

### What is different per job

| Job | Have ready | Notes |
|---|---|---|
| `/serp-lunch` | mock-ups | builds on the staging post *10 Ways To Overcome A Fear Of Networking Lunch Talk* |
| `/serp-customized` | mock-ups | a site with no Customized page: the draft is published instead of pushed; `push when built` works in the build command |
| `/serp-corporate` | mock-ups | the *21st Century Skills in the Workplace* page; intake also checks the course facts; the photos are one library per domain |
| `/mp-leadership` | mock-ups | intake backs up the live hub and reads its real course list |
| `/mp-corporate` | nothing | the look is the domain's leadership page; intake writes `course-catalogue.md` |
| `/mp-lunch` | mock-ups (any folder) | intake writes `talk-catalogue.md`; the layout is the starter's, the mock-ups give the colours |
| `/about-page` | mock-ups | no form: its buttons go to the Contact page; only published company facts |
| `/contact-page` | mock-ups | Stage 0 imports the contact form; the old Contact page keeps working until the push |

<p align="right"><sub><a href="#contents">↑ Back to contents</a></sub></p>

## Sessions: when to start a new one

Claude re-reads the whole conversation so far with every message and every tool call. So each step of a long
session carries everything before it, and the total grows much faster than the work done: twice the length costs
about four times the tokens. A fresh session starts light, with only the job command and the files `job.py` lists.

<p align="center"><img src=".github/readme/token-cost.svg" alt="Animation: eight messages cost 36 units in one long session, because each message re-sends all the earlier ones, and 20 units in four fresh sessions of two messages each. At 40 messages the gap is 820 versus 140." width="100%"></p>

- **One fresh session per stage group:** 1 Intake · 2 Build · 3 Photos, and one per tweak list.
- **The agent tells you when:** after about one numbered list plus two follow-ups, a push, or roughly 40 tool calls,
  it ends with *"Good point to start a new session"* and the next command, ready to copy. Click **Start the next
  session** in its next-step box, or open a new session yourself and paste the command. The agent never splits a
  session on its own.
- **Quick follow-ups stay** in the session that made the change ("a bit more space there"). A new list goes in a
  new session.
- **Naming and filing are automatic:** each session names itself `<Prefix> · <part>` (e.g. *Lunch Talks Page · 2
  Build*, *MP Lunch Talks · Tweaks 3*) and moves into its country's section in the sidebar. Archive a session once
  it's done.

> [!CAUTION]
> Never fork or hand off a session to carry on a job: both copy the whole history. The command alone is enough, since
> the files say where the job is.

<p align="right"><sub><a href="#contents">↑ Back to contents</a></sub></p>

## Where to make the tweaks

Tweaks land on the draft page while it exists, else on the live page. You never
edit in WordPress yourself during a job: the agent saves, checks and logs each change.

### Which command

| The change is for… | Command | Limit an item to some pages |
|---|---|---|
| one page | that product's job, e.g. `/mp-lunch <Country> tweaks — full check` | – |
| the child pages (Lunch Talk, Customized, course page) | `/serp-all <Country> tweaks` | start it with `LT:`, `CT:` or `CTC:` |
| the three mother pages | `/mp-all <Country> tweaks` | start it with `ML:`, `MC:`, `MLT:` (or e.g. `MC+MLT:`); end the list with `push to live` to push them all |

### Writing the list

Numbered, one item per section:

```
/serp-lunch <Country> tweaks — full check
1. Hero — put the two buttons side by side.
2. FAQ — answer 4 in two sentences.
3. Related topics — I don't like these cards; redesign them.
```

- `quick check` checks one screen width, `full check` five (the default when the layout changes).
- If you only know what you dislike, say so (item 3). The agent saves 2–3 labelled options (*Option A / B / C*) on the
  draft for you to look at, and the next list says which to keep.
- The list's last line may be `layout signed off` and/or `push to live`.

### Making it a rule

Add `always` or `only here` to an item. Without it, a lesson stays with the page or the site; it becomes a rule for every
country when a second country needs it. The agent lists what it wrote and where; reply `rule` or `no, one-off` to change
its choice. A rule outside a list:
`New rule (all products | <product> | <Country> only): <rule>.`

<p align="right"><sub><a href="#contents">↑ Back to contents</a></sub></p>

## Token costs

What it costs to run project-serp as the main way of building the Knowles pages. Every figure is **measured**: the 92
Claude Code sessions logged for this project from 2026-11-29 to 2026-12-08, all on Claude Opus 5.5, priced at the Claude
API rates for Opus 5.5 (November 2026).

| Token type | $ per million | What it is |
|---|---|---|
| Cache read | $0.20 | the session so far, re-read on every tool call |
| Cache write | $8.00 | new material entering the session (files, page data, screenshots); Claude Code caches for 1 hour, which bills at 2× input |
| Output | $20.00 | what Claude writes: thinking, code, messages |
| Input (uncached) | $4.00 | almost none: under 0.1% of the tokens |

> [!NOTE]
> On a Claude plan (Pro, Max, Team) the app doesn't bill per token: the same tokens count against the plan's usage
> limits instead. Read the dollars as the relative weight of each kind of session. Through the API, they are the bill.

### Per session

| Session | Sessions measured | Typical (median) | Range | Typical tool calls |
|---|---|---|---|---|
| **1 Intake** | 11 | $6.65 | $4.30 – $10.31 | 88 |
| **2 Build** | 10 | $9.90 | $3.63 – $33.09 | 90 |
| **Tweaks** (one list) | 37 | $3.80 | $1.41 – $60.86 | 57 |
| **3 Photos** | 5 | $2.28 | $1.83 – $3.65 | 31 |
| Audit | 1 | $1.25 | – | 18 |
| Other (rules, tools, setup, sessions from before the naming scheme) | 28 | $2.54 | $0.29 – $14.06 | 46 |

The wide ranges are session length, not page difficulty: the five dearest sessions (a *Corporate Page · Tweaks 5* at
$61 over 318 tool calls, then $36, $33, $26 and $25) are all ones that ran past 200 tool calls.

### Per page and per country

| Unit | Estimate | How |
|---|---|---|
| **One page**, start to finish | **about $25 – $35** | Intake + Build + 2–4 tweak lists + Photos, at the medians above |
| **One country**, all eight pages | **about $200 – $280** | eight pages, plus the shared `/serp-all` and `/mp-all` lists ($2 – $12 each) |
| **A busy working day** | **about $85 – $160** | the five full days logged (all 92 sessions together: 1.65 billion tokens, about $610) |

These hold while sessions stay short. One tweak session left to grow past 200 tool calls costs as much as a whole page.

### Where the tokens go

- **98% of the tokens are cache reads**: the whole session re-read with every tool call (see the animation in
  [Sessions](#sessions-when-to-start-a-new-one)). They are cheap per token but still **53% of the bill**. Cache writes
  are 27%, Claude's output 20%.
- **Each call costs more the longer the session runs**, because there is more history to re-read:

  | Tool calls in the session | Tokens per call | $ per call |
  |---|---|---|
  | under 40 | 119k | $0.07 |
  | 40 – 79 | 167k | $0.07 |
  | 80 – 149 | 226k | $0.09 |
  | 150 or more | 440k | $0.13 |

  That is why the agent suggests a new session after about 40 tool calls, and why the [tips](#tips-that-save-tokens)
  below matter more than anything else.
- **Another model:** the same tokens on Claude Sonnet 5.5 ($2 / $10 per million, $0.10 cache read) would cost about half
  (≈ $305 instead of ≈ $610). It has not been tried on this project, so whether the pages hold up, or need more rounds,
  is unknown.

Refresh these figures any time (reads this PC's Claude Code session logs; `--sessions` lists each one, `--since
2026-12-01` limits the dates; the prices are at the top of the script):

```bash
python3 -I shared/tools/token-costs.py
```

<p align="right"><sub><a href="#contents">↑ Back to contents</a></sub></p>

## Tips that save tokens

> [!TIP]
> Every message re-sends the whole session so far (see the animation in
> [Sessions](#sessions-when-to-start-a-new-one)). Fewer, bigger messages in shorter sessions cost the least.

| Do | Why |
|---|---|
| **Fresh sessions** for each stage and each tweak list | a long history is re-sent every turn |
| **Answer up front:** fill the kickoff prompt's lines; add `go through to the build` when the defaults are fine | a question asked midway costs a full turn |
| **Decide the look early:** a reference (*"make the hero like this URL"*) | it beats rounds of "not quite" |
| **Batch** the changes into one numbered list; use `/serp-all` or `/mp-all` for several pages | one list costs about the same as one item |
| **Point, don't paste:** name the section (*"related cards: smooth hover"*) or select one element | selecting many pastes all their HTML into the message |
| **Look at the draft yourself** instead of asking for screenshots | pictures cost far more than text |
| **`quick check`** when only words or one width changed | one width instead of five |
| **Audits:** the report first, then the fixes in a tweak list | no fixes you didn't want |
| **Skip the photos** where the stand-ins are good enough | a whole session saved |

<p align="right"><sub><a href="#contents">↑ Back to contents</a></sub></p>

## Backups: what is not in this repository

> [!WARNING]
> GitHub has the text, code and records. The items below live only on this PC, so back them up separately before a
> reset.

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

<p align="right"><sub><a href="#contents">↑ Back to contents</a></sub></p>

## Setting up on a new PC

Two ways: [Arch Linux](#arch-linux) or [Windows](#windows). Either way, restore the images from your
[backup](#backups-what-is-not-in-this-repository).

### Arch Linux

1. **Install the tools:**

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

   That is the engine: enough for a new country. For the existing countries, clone their repository into it:

   ```bash
   git clone https://github.com/eidoru/project-serp-countries.git ~/Projects/project-serp/countries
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
   cd ~/Projects/project-serp && python3 -I shared/tools/job.py serp-lunch Testland
   ```

### Windows

Windows 10 or 11. Run the commands in PowerShell. Claude Code on Windows runs its commands in Git Bash, so the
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

   That is the engine: enough for a new country. For the existing countries, clone their repository into it:

   ```powershell
   git clone https://github.com/eidoru/project-serp-countries.git $HOME\Projects\project-serp\countries
   ```

4. **Run the setup script** (safe to run again):

   ```powershell
   cd $HOME\Projects\project-serp; powershell -ExecutionPolicy Bypass -File shared\tools\setup-windows.ps1
   ```

   It installs Python 3.15, Node.js and Pillow, makes `python3` work, and ends by running `job.py`. Then **quit the
   Claude app completely and close PowerShell**, so both pick up the new `PATH`.

5. **Put the images back** from your backup (`tar` comes with Windows 10 and 11):

   ```powershell
   tar -xzf $HOME\project-serp-images.tar.gz -C $HOME\Projects\project-serp
   ```

   To make that backup *on* Windows, run the Linux backup command above in Git Bash (it has `find` and `tar`).

6. **Open the folder in Claude Code** (desktop app: choose `C:\Users\<you>\Projects\project-serp` as the project
   folder). The skills and the `kti-bridge` server (port 8765) come with the repository. Claude's auto-memory folder
   from the Linux PC does not carry over (its name comes from the folder path); that's fine, as the rules are in the
   project files.

7. **Sign in to each country's wp-admin** in Claude's built-in browser when a job asks for it.

<details>
<summary><b>Why the setup script does what it does</b></summary>

- **Python 3.15, not older:** 3.15 reads and writes files as UTF-8 by default. Older Pythons on Windows use the cp1252
  encoding, which breaks the tools on `—`, `·` and the like, and the project's `python3 -I` commands ignore the
  `PYTHONUTF8` setting that would otherwise fix it.
- **`python3`:** every project file and `.claude/launch.json` call `python3`, but the Python installer only makes
  `python.exe` (and Windows' own `python3` just opens the Microsoft Store). The script copies `python.exe` to
  `python3.exe` and puts that Python first on your user `PATH`.
- **Line endings need nothing:** `.gitattributes` keeps every file exactly as committed.
- **Not needed, as on Linux:** `cwebp` (Pillow converts the photos instead) and `rsvg-convert` (only for a PNG of the
  map preview; the SVG is always written).

</details>

<p align="right"><sub><a href="#contents">↑ Back to contents</a></sub></p>

## Day-to-day Git

### Two repositories

| Repository | Folder | Holds |
|---|---|---|
| `project-serp` | the project folder | the engine: rules, guides, tools, starters, form masters |
| `project-serp-countries` | `countries/` | every country's files, without its images |

The engine ignores `countries/`, so each has its own commits. Without the second one, make it before the first country's
first commit: `git init -b main countries`.

- Commit at each checkpoint (`AGENTS.md`). Push to GitHub only when you want a backup, one line per repository:

  ```bash
  git push
  ```

  ```bash
  git -C countries push
  ```

- Before a commit that changes rules or tools, check them (layers, dates, country names, sizes, links):

  ```bash
  python3 -I shared/tools/check-engine.py
  python3 -I shared/tools/self-test.py
  ```

  To have Git do it on every commit, once per clone:

  ```bash
  git config core.hooksPath .githooks
  ```

- Branch: `main`. Remote: `origin`. Both repositories are private on GitHub.

<p align="right"><sub><a href="#contents">↑ Back to contents</a></sub></p>
