# Claude Code entry point

Claude Code reads this file at the start of every session. The project's rules are agent-neutral and live in
`AGENTS.md` (imported below) and `shared/PIPELINE.md`. Only Claude-specific notes go here.

@AGENTS.md

## Claude-specific notes
- **Sessions start at the project root.** Start a job with `/serp-lt`, `/serp-cc`, `/serp-ct`, `/mp-leadership`,
  `/mp-corporate`, `/mp-lunch`, `/about-page` or `/contact-page` (2026-12-08)
  `<Country> [stage | tweaks | push | status | audit] [answers]` (the skills in `.claude/skills/`). A change for all three pages of
  a country (the child pages: Lunch Talk, Customized, course page): `/serp-all <Country> [tweaks | status | audit]
  [list]`; for all three mother pages: `/mp-all <Country> [tweaks | status | audit] [list]` (2026-12-04).
  **Renamed 2026-12-17 (user):** `/lunch-talk` → `/serp-lt`, `/customized-page` → `/serp-cc`, `/course-page` →
  `/serp-ct`, `/all-childpages` (before 2026-12-08 `/all-pages`) → `/serp-all`, `/motherpages-*` → `/mp-*`
  (`/motherpages-leadership`, before 2026-12-03 `/leadership-page`), `/all-motherpages` → `/mp-all`. Older logs and
  quotes keep the old names; the product folders (`products/motherpages-…`, `countries/*/motherpages-…`) are unchanged.
- **Browser:** the **built-in browser** (tools `mcp__Claude_Browser__*`), not Claude in Chrome. If a login appears, the
  user signs in. Page JavaScript: `javascript_tool` (`javascript_exec`). A hidden pane: `innerWidth` reads 0 → set a
  viewport with `resize_window` before a screenshot (the `kti.layoutAt` checks don't need it). To screenshot a part
  further down, scroll with `scrollTo({top, behavior: 'instant'})`: the pages' smooth scroll leaves a plain `scrollTo` /
  `scrollIntoView` at the top (2026-12-03).
  `kti.layoutAt` / `kti.report` frames are capped at the pane's width (the desktop preset can leave it at ~1009px, so the
  1440 and 1920 frames silently run narrower): `resize_window` to 1920 × 1000 first, then the preset back (2026-12-04).
- **The bridge** (`shared/PIPELINE.md` → The bridge): `preview_start` with the name **`kti-bridge`** (`.claude/launch.json`),
  then `navigate` a tab to the `/send/<key>` URL that `bridge.py send` prints. The pane cannot fetch a local server from a
  site's page, but it can open one, and a site's page can open it back (tested 2026-11-24 and 2026-11-26). If `preview_start` refuses (5 dev servers per folder,
  held by other chats), check `curl -s http://127.0.0.1:8765/`: a bridge another chat started serves the same folder,
  so `navigate` straight to its `/send/<key>` URL (worked 2026-11-27).
- **Batch:** read the files `job.py` lists in one message of parallel `Read` calls; put browser steps that follow each
  other into one `browser_batch` or one `javascript_exec`.
- **Sessions in the Claude app** (user, 2026-11-21 and -24):
  - Three fresh sessions per page (**1 Intake** · **2 Build** · **3 Photos**) plus one per tweak list
    (`shared/PIPELINE.md` → Sessions). The job command alone is enough to start one: the files say where the job is.
  - **Sidebar:** one section per country (create it at Stage 0 with `create_section`, or reuse it); sessions that are
    not page jobs go in **Project & tools**. Leave the user's own sections (e.g. "Lunch Talks") alone.
  - **Name and file every job session first:** `<Prefix> · <part>` (e.g. "Lunch Talks Page · 2 Build") with
    `set_session_title("self", …)`, then `move_sessions(["self"])` into the country's section. The prefixes, spelled
    exactly like this (user, 2026-12-04; MP = mother page):

    | Job | Prefix | Old prefix (before 2026-12-04) |
    |---|---|---|
    | `/serp-lt` | `Lunch Talks Page` | `Lunch Talk` |
    | `/serp-cc` | `Customized Page` | `Customized` |
    | `/serp-ct` (Corporate Training Courses) | `Corporate Page` | `Course page`, `Course Page` |
    | `/mp-leadership` | `MP Leadership Training` | `Leadership` |
    | `/mp-corporate` | `MP Corporate Training` | `Corporate` |
    | `/mp-lunch` | `MP Lunch Talks` | `Lunch Mother` |
    | `/about-page` (2026-12-08) | `About Us Page` | – |
    | `/contact-page` (2026-12-08) | `Contact Us Page` | – |
    | `/serp-all` | `All child pages` | `All pages` |
    | `/mp-all` | `All mother pages` | – |

    The part after the dot is one of `1 Intake` · `2 Build` · `3 Photos` · `Tweaks <n>` · `Audit` · `Status`. A session
    that also does the next step adds ` + review` or ` + live` (e.g. `2 Build + review`); a second session for the same
    stage adds ` (2)`. Nothing else goes in the title: details go in the audit log (2026-12-04).
  - **Tweak sessions:** `list_sessions` (`include_archived: true`, `limit: 200`), take the country section's
    `<Prefix> · Tweaks <n>` titles **with the old prefix too**, and name this one `Tweaks <highest n + 1>` (none → 1); if
    the list can't be read, use the next number after the last `Tweaks <n>` row of `P/audit-log.md` and say so. Each
    tweak round's audit row starts `Tweaks <n>:`. At the end, suggest archiving the session.
  - **Next session:** when the user says "start the next session", `start_session` with `context: "fresh"` and a short
    brief (the job command, the stage, the user's answers or tweak list), then **`detach_session` on it straight away**
    (a nested session wakes this one on every turn), check it is in its country's section, and suggest archiving the old
    session. Never fork or hand off to continue a job: both copy the whole history.
  - **As a card** (`start_session` `own_initiative`): its brief says **first call `detach_session("self")`, then name
    and file yourself**; if that is refused, the new session says so in one line and carries on, and this session
    detaches it at its next turn (worked 2026-11-25). Tell the user this when proposing a card.
  - A build session's brief names `section-map.md`, `DESIGN.md` and the slices in `templates/sections/`, not the full
    mock-ups.
  - **Time for a new session** (`shared/PIPELINE.md` → Sessions, user 2026-12-02): when that checkpoint is reached, the
    `wrap_up` box asks *"Start a new session for the next list?"* with a **Start the next session** button (then *Next
    session* above), and the closing message gives the next command, ready to copy.
- **Git:** backed up to a **private** GitHub repository, remote `origin` (user, 2026-11-29). Commit at each checkpoint;
  push to `origin` only when the user asks. Country images (`countries/**` `.png`/`.webp`/`.jpg`) are not tracked
  (`.gitignore`): they stay on disk and on the sites, so never `git add -f` them.
- **Memory:** anything worth keeping goes into the project files (`AGENTS.md` rule 13), not only Claude's auto-memory.
