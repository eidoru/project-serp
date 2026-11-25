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
- **Sessions in the Claude app** (user, 2026-11-21):
  - **Three fresh sessions per page**, each ending at a checkpoint and a commit:
    **1 Intake** (Stage 0 if the country is new, + Stage 1; ends when the section map is approved) ·
    **2 Build + review** (Stages 2–4; ends after the first build is pasted and reviewed; every later tweak list gets its own tweak session) ·
    **3 Photos + live** (Stages 5–8). The job guide works out the stage from the files, so a new session needs only
    the job command (plus the user's numbered tweak list, if any).
  - **Sidebar:** one section per country (create it at Stage 0 with `create_section`, reuse it if it exists); sessions
    that are not page jobs go in **Project & tools**. Name page sessions `<Product> · <n> <stage>`, e.g.
    "Lunch Talk · 2 Build + review". At the start of a job session, rename it and file it into its country's section.
    Leave the user's own sections (e.g. "Lunch Talks") alone.
  - **Tweak sessions** (user, 2026-11-24): `/<job> <Country> tweaks` + a numbered list. One list per session (job
    guide §1 step 5). **Name it yourself first**, so the user never renames by hand: `list_sessions`
    (`include_archived: true`, `limit: 200`), take the sessions in the country's section whose title is
    `<Product> · Tweaks <n>`, and `set_session_title("self", "<Product> · Tweaks <highest n + 1>")` (none yet →
    `Tweaks 1`), e.g. "Lunch Talk · Tweaks 3". Then `move_sessions(["self"])` into the country's section (create it if
    it is missing). If the session list can't be read, use the next number after the last `Tweaks <n>` row in
    `P/audit-log.md`, or 1, and say so. Each tweak round's audit row starts with `Tweaks <n>:` so the fallback works. At the
    end, suggest archiving the session.
  - **Next session:** when the user says "start the next session", use `start_session` with `context: "fresh"` and a
    short brief (job command, stage, tweak list), then name and file it as above. Never fork or hand off to continue a
    job: both copy the whole history. A session started this way is **nested** under this one, and each of its turns
    can wake this session and re-send its whole history: **call `detach_session` on it straight after starting it**
    (user, 2026-11-24), then check it is in its country's section (`move_sessions`). Then suggest archiving the old
    session. The user may also start one themselves with the job command (never nested).
  - **Next session as a card** (user, 2026-11-25): a proposed session (`start_session` `own_initiative`) that the user
    starts with a click is nested too, and the click gives this session no turn to detach it (India Customized photos).
    So the card's brief must say: **first call `detach_session("self")`, then name and file yourself** (not tested yet;
    the tool may refuse a session the user placed). If it refuses, the new session says so in one line and carries on,
    and this session detaches it at its next turn (that worked on 2026-11-25). When proposing a card, tell the user this.
  - **Brief for a build session** (2026-11-24): don't list the full mock-ups as inputs. It works from `section-map.md`,
    `DESIGN.md` and the slices in `templates/sections/`, and opens a full mock-up only when a slice isn't enough.
- **Git** (user, 2026-11-24): a local repository only, with no remote. Commit, never push. A "push" request means
  commit locally.
- **Memory:** anything worth keeping goes into the project files (`AGENTS.md` rule 11), not only into Claude's
  auto-memory, so other agents and accounts get it too.
