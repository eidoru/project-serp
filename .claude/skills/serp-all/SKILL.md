---
name: serp-all
description: Make one list of changes on all three Knowles Training Institute child pages of a country at once (the Lunch Talk, the Customized Corporate Training page and the course page on https://<country>.knowlesti.com/): the same tweak, fix or new rule applied to every product, each page saved straight to the site, checked and logged in its own files. Also a read-only status or audit of the three pages together. Use when the user types /serp-all (or the old names /all-childpages, /all-pages), or asks for a change "on all child pages", "on all three pages", "every product", "all products" or "all pages" of a country (e.g. "change the footer year on all Belize pages"), or gives a rule for all products that should also be applied to the pages already built. Not for the three mother pages (that is /mp-all). One country per session.
argument-hint: <Country> [tweaks | status | audit] [— numbered change list; prefix an item with LT / CT / CTC to limit it]
---

# /serp-all (was /all-childpages until 2026-12-17, /all-pages until 2026-12-08)

Was `/all-pages` until 2026-12-08 (user: the old name suggested every page, but the mother pages have
`/mp-all`). The **child pages** are the Lunch Talk, Customized and course pages.

Arguments: `$ARGUMENTS` — the country, an optional mode (`tweaks` is the default when a list is given) and a numbered
change list. An item applies to **all three pages** unless it starts with `LT:`, `CT:` or `CTC:` (Lunch Talk,
Customized, course page; several allowed, e.g. `CT+CTC:`). Treat every answer in them as given up front.

1. `python3 -I shared/tools/job.py all <Country> --tweaks` (`--audit` for an audit; nothing for status). Name and file
   this session as `CLAUDE.md` → *Sessions in the Claude app* says, with the product **`All child pages`** (e.g.
   "All child pages · Tweaks 2"; its number counts the country section's `All child pages · Tweaks <n>` titles and
   the old `All pages · Tweaks <n>` ones).
2. Read every file it lists in **one** batch of parallel reads, then follow `shared/PIPELINE.md` → *All three child
   pages at once* (the agent-neutral rules; don't copy them here).
3. "The browser" is the built-in browser pane; the bridge is `preview_start` "kti-bridge" (`CLAUDE.md`). One tab of the
   site serves all three pages.

Sample commands:
- `/serp-all Belize — 1. Footer: phone number +501 … 2. FAQ: answers in a lighter grey. 3. CTC: agenda break rows lighter.`
- `/serp-all Belize — New rule (all products): hero buttons always side by side from 768 px. Apply it to the three pages.`
- `/serp-all Belize status`  ·  `/serp-all Belize audit`
