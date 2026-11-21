# Corporate Training Courses — Claude Code entry point

Claude Code reads this file automatically at the start of every session in this folder.
The project's rules are agent-neutral and live in `AGENTS.md` (imported below), so every agent shares them.
Only Claude-specific notes go here.

@AGENTS.md

## Claude-specific notes
- **Browser:** use the **built-in browser** (the Claude app's browser pane, tools `mcp__Claude_Browser__*`).
  Not Claude in Chrome. "The browser" / "the pane" in the rules means this. If a login appears, the user signs in.
- **Running page JavaScript:** the built-in browser's `javascript_tool` (`javascript_exec`). The pane blocks pop-ups,
  so previews are saved with a fetch POST (`../Lunch Talks/tools/lt-browser-helpers.js` → `ltPreview` / `ltApply`).
- **Getting a backup out of the browser** (2026-11-20, Pakistan Step 1): copying a long `ctcBackup()` b64 by hand gets
  corrupted (a 8.9 KB copy went wrong after 4.4 KB). Copy it in **≤1100-character slices**, and check each slice's
  sha256 against the browser's before appending; then `tools/unpack.py` checks the whole sha.
- **Hidden pane:** if `innerWidth` reads 0, the pane is hidden; set a viewport with `resize_window` before measuring.
- **Start a job:** `/course-page <Country> <course-slug> [step]` runs `.claude/skills/course-page/SKILL.md`, which
  follows `COURSE-PAGE.md`.
- **Memory:** anything worth keeping goes into the project files (AGENTS.md rule 11), not only into Claude's
  auto-memory, so other agents and accounts get it too.

## Sessions started in a country or course folder
The user may start a session in `countries/<Country>/` or `countries/<Country>/<course-slug>/`. Then:
- **The country (and course) is the folder the session started in.** `/course-page` with no arguments means that one.
- **Every path in `AGENTS.md`, `COURSE-PAGE.md`, `WORKFLOW.md`, `PROMPT.md` and `rules/` is relative to this folder**
  (`Corporate Training Courses/`): `../..` from the country folder, `../../..` from a course folder.
- **Run tools from this folder**, in the same command: `cd ../.. && python3 -I tools/new-country.py check <Country>`.
- The country folder's `.claude/settings.json` gives the session access to the whole project folder by its absolute
  path. If reads outside the country folder still ask for permission, run `/add-dir` on the project folder and fix the
  path in that file.
