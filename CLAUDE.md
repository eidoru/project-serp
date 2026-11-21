# Claude Code entry point

Claude Code reads this file automatically at the start of every session. The project's rules are agent-neutral and
live in `AGENTS.md` (imported below), so every agent shares them. Only Claude-specific notes go here.

@AGENTS.md

## Claude-specific notes
- **Sessions start at the project root** (this folder). Every path in the files is written from here.
- **Start a job:** `/lunch-talk <Country>`, `/customized-page <Country>` or `/course-page <Country>` run the skills in
  `.claude/skills/`, which follow the product's job guide.
- **Browser:** use the **built-in browser** (the Claude app's browser pane, tools `mcp__Claude_Browser__*`), not Claude
  in Chrome. "The browser" / "the pane" in the rules means this. If a login appears, the user signs in.
- **Running page JavaScript:** the built-in browser's `javascript_tool` (`javascript_exec`). The pane blocks pop-ups,
  so previews and drafts are saved with a fetch POST (`shared/tools/kti-browser.js` → `kti.save`, which picks Save Draft
  or Preview Changes from the page's status).
- **Hidden pane:** if `innerWidth` reads 0, the pane is hidden; set a viewport with `resize_window` before measuring.
- **Getting content in and out without the browser** (2026-11-21): `shared/tools/wp-page.py` (fetch / preview, with the
  site's Application Password in `shared/secrets/`). The pane cannot reach a local server (tested three times).
  **User, 2026-11-21:** no Application Password for now (making one needs a 2FA code from a colleague). The user signs
  in in the built-in browser instead; read the page there (REST + `admin-ajax.php?action=rest-nonce`) and, when its
  Code Block sha matches `page-copy.html`, copy only the container around it (`shared/ideas.md`, Phase E2).
- **Getting content out of the browser** (2026-11-20, the fallback): copying a long b64 by hand gets corrupted (an 8.9 KB copy went
  wrong after 4.4 KB). Copy it in **≤1100-character slices**, and check each slice's sha256 against the browser's before
  appending; then `shared/tools/unpack.py` checks the whole sha.
- **Memory:** anything worth keeping goes into the project files (`AGENTS.md` rule 11), not only into Claude's
  auto-memory, so other agents and accounts get it too.
