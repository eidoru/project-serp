# Customized Training Courses — Claude Code entry point

Claude Code reads this file automatically at the start of every session in this folder.
The project's rules are agent-neutral and live in `AGENTS.md` (imported below), so every agent shares them.
Only Claude-specific notes go here.

@AGENTS.md

## Claude-specific notes
- **Browser:** use the **built-in browser** (the Claude app's browser pane, tools `mcp__Claude_Browser__*`).
  Not Claude in Chrome. "The browser" / "the pane" in the rules means this. If a login appears, the user signs in.
- **Running page JavaScript:** the built-in browser's `javascript_tool` (`javascript_exec`). The pane blocks pop-ups,
  so previews and drafts are saved with a fetch POST (`tools/ct-browser-helpers.js` → `ctSaveDraft`,
  `../Lunch Talks/tools/lt-browser-helpers.js` → `ltPreview`).
- **Hidden pane:** if `innerWidth` reads 0, the pane is hidden; set a viewport with `resize_window` before measuring.
- **Start a job:** `/customized-page <Country> [step]` runs `.claude/skills/customized-page/SKILL.md`, which follows
  `CUSTOMIZED-PAGE.md`.
- **Memory:** anything worth keeping goes into the project files (AGENTS.md rule 11), not only into Claude's
  auto-memory, so other agents and accounts get it too.

## Sessions started in a country folder (user, 2026-11-20)
The user may start a session in `countries/<Country>/` instead of this folder. Then:
- **The country is the folder the session started in.** `/customized-page` with no country means that one.
- **Every path in `AGENTS.md`, `CUSTOMIZED-PAGE.md`, `WORKFLOW.md`, `PROMPT.md` and `rules/` is relative to this
  folder** (`Customized Corporate Training/`), which is `../..` from the country folder. So `rules/deviations.md` is
  `../../rules/deviations.md`, `countries/<Country>/DOMAIN.md` is just `DOMAIN.md`, `../Lunch Talks/` (and `LT/`) is
  `../../../Lunch Talks/`, and `../_shared/` is `../../../_shared/`.
- **Run tools from this folder**, in the same command: `cd ../.. && python3 -I tools/new-country.py check <Country>`.
- The country folder's `.claude/settings.json` gives the session access to the whole project folder (rules, tools,
  `../Lunch Talks/`, `../_shared/`) by its absolute path. If reads and edits outside the country folder still ask for
  permission (for example after the project folder moved), run `/add-dir ../../..` and fix the path in that file.
