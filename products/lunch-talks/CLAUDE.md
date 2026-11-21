# Lunch Talks — Claude Code entry point

Claude Code reads this file automatically at the start of every session in this folder.
The project's rules are agent-neutral and live in `AGENTS.md` (imported below), so every agent shares them.
Only Claude-specific notes go here.

@AGENTS.md

## Claude-specific notes
- **Browser:** use the **built-in browser** (the Claude app's browser pane, tools `mcp__Claude_Browser__*`).
  Not Claude in Chrome. "The browser" / "the pane" in the rules means this.
- **Running page JavaScript:** the built-in browser's `javascript_tool` (`javascript_exec`). The pane blocks pop-ups,
  which is why previews are saved with a fetch POST (`tools/lt-browser-helpers.js` → `ltPreview`).
- **Start a job:** `/lunch-talk <Country> [talk-slug] [step]` runs `.claude/skills/lunch-talk/SKILL.md`, which follows
  `LUNCH-TALK.md`.
- **Memory:** anything worth keeping goes into the project files (rule 8), not only into Claude's auto-memory,
  so other agents and accounts get it too.

## Sessions started in a country folder (user, 2026-11-20)
The user may start a session in `countries/<Country>/` instead of this folder. Then:
- **The country is the folder the session started in.** `/lunch-talk` with no country means that one.
- **Every path in `AGENTS.md`, `LUNCH-TALK.md`, `WORKFLOW.md`, `PROMPT.md` and `rules/` is relative to this folder**
  (`Lunch Talks/`), which is `../..` from the country folder. So `rules/design-rules.md` is `../../rules/design-rules.md`,
  `countries/<Country>/DOMAIN.md` is just `DOMAIN.md`, and `../_shared/` is `../../../_shared/`.
- **Run tools from this folder**, in the same command: `cd ../.. && python3 -I tools/new-country.py check <Country>`.
- The country folder's `.claude/settings.json` gives the session access to the whole project folder (rules, tools,
  `../_shared/`) by its absolute path. If reads and edits outside the country folder still ask for permission (for
  example after the project folder moved), run `/add-dir ../../..` and fix the path in that file.
