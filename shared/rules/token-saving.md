# Token saving: lessons from Qatar · Fear of Networking (2026-11-18)

Where the tokens went: 7 rounds on one CTA band, one full round applied then undone, ~15 single-item tweak
rounds (each = rebuild → diff → paste → preview → check), a very long single session, large pasted
element selections, and retries caused by the site's HTTP 500s.

## For the user (biggest savings first)
1. **Fresh sessions, split at checkpoints** (2026-11-21): three per page (intake · build + review · photos + live),
   never one long one. A long session re-sends its whole history with every message, so late messages cost far more
   than early ones. Claude's setup: `CLAUDE.md` → Sessions in the Claude app.
   **Tweaks (2026-11-24):** each numbered list gets its own fresh session, started with the job command + `tweaks`
   (e.g. `/lunch-talk Malaysia tweaks` + the list). The session names itself "Lunch Talk · Tweaks <n>".
2. **Decide the look up front.** Put choices in the kickoff (or `countries/<Country>/<product>/DESIGN.md`): CTA style, button styles,
   padding, photo-hiding widths, "hybrid" yes/no. A reference (a URL or one screenshot: "make it like this")
   beats several rounds of "not quite".
3. **Batch tweaks:** one numbered list per message (3+ items). Every round has a fixed cost of ~5 tool calls,
   whether it changes one line or ten.
4. **Audits: "report only" first.** Approve the list, then ask for the fixes. That avoids apply-then-undo rounds.
5. **Point, don't paste.** Name the section ("related cards: smooth hover") or select **one** element. Selecting
   many elements pastes their full HTML (SVG icons included) into the message, sometimes 10–20 KB at a time.
6. **Say the check level:** "quick check" (one width, numbers only) for small tweaks, "full check" (5 widths +
   screenshots) before publishing.
7. **Keep only one editor open** on the post, and fix the server errors before a build. Both caused extra rounds today.

## For Claude
- Start from an existing `build-page.py` (same domain: change content only; new domain: restyle). Don't write from scratch.
- Use `shared/tools/`: `pack.py` once for the first paste, then `mkdiff.py` + `kti.apply()` (`kti-browser.js` lives in the
  site's `localStorage.ktiTools`, so each tweak sends only the diff). Measure with `kti.layout()` and `kti.slots()`.
- Verify with compact JSON from JavaScript run in the page (Claude: `javascript_exec`) (positions, counts, computed styles); take screenshots only when
  the look itself is the question, and at small scale.
- Read only the rules needed for the current step; `countries/<Country>/<product>/DESIGN.md` + `DOMAIN.md` replace re-reading templates
  after Stage 1.
- Check the site setup at Stage 0 so it isn't discovered mid-build.
- Ask once when an instruction is ambiguous (e.g. "remove these classes") rather than guessing and redoing.
