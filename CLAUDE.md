# Claude Code entry point

@AGENTS.md

## Claude only
- **Commands:** `/<product> <Country> …` (`.claude/skills/`). First name and file the session: `.claude/sessions.md`.
- **Browser:** the built-in browser (`mcp__Claude_Browser__*`), not Claude in Chrome. Page JavaScript: `javascript_tool`.
  - `resize_window` to 1920 × 1000 before `kti.report` or a screenshot (frames are capped at the pane's width), then the
    preset back.
  - Scroll with `scrollTo({top, behavior: 'instant'})`.
- **The bridge:** `preview_start` with the name `kti-bridge`, then `navigate` a tab to the URL `bridge.py send` prints. If it
  refuses, check `curl -s http://127.0.0.1:8765/`: another chat's bridge serves the same folder.
- **Batch:** parallel `Read` calls; browser steps in one `browser_batch` or `javascript_exec`.
- Lessons go into the project files, not only into auto-memory.
