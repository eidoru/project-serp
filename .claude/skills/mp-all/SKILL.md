---
name: mp-all
description: Make one list of changes on all three Knowles Training Institute mother pages of a country at once (the leadership mother page "Leadership Training Courses in <Country>", the corporate mother page "Corporate Training Courses in <Country>" and the lunch mother page "Lunch Talks in <Country>" on https://<country>.knowlesti.com/): the same tweak, fix or new rule applied to every mother page, each page saved straight to the site (its draft while one exists, else the live page), checked and logged in its own files, and pushed to live when the list says so. Also a read-only status or audit of the three mother pages together. Use when the user types /mp-all (or the old name /all-motherpages), or asks for a change "on all mother pages", "all three mother pages", "every hub" or "all motherpages" of a country (e.g. "change the enquiry heading on all Nigeria mother pages"). Not for the Lunch Talk, Customized and course pages (that is /serp-all). One country per session.
argument-hint: <Country> [tweaks | status | audit] [— numbered change list; prefix an item with ML / MC / MLT to limit it; "push to live" as a last line]
---

# /mp-all (was /all-motherpages until 2026-12-17)

Arguments: `$ARGUMENTS` — the country, an optional mode (`tweaks` is the default when a list is given) and a numbered
change list. An item applies to **all three mother pages** unless it starts with `ML:`, `MC:` or `MLT:` (leadership,
corporate, lunch mother page; several allowed, e.g. `MC+MLT:`). A last line `push to live` (or `ML: push to live` …)
pushes the drafts after the round. Treat every answer in them as given up front.

1. `python3 -I shared/tools/job.py all-mothers <Country> --tweaks` (`--audit` for an audit; nothing for status). Name
   and file this session as `CLAUDE.md` → *Sessions in the Claude app* says, with the product **`All mother pages`**
   (e.g. "All mother pages · Tweaks 1"; its number counts the country section's `All mother pages · Tweaks <n>` titles).
2. Read every file it lists in **one** batch of parallel reads, then follow `shared/PIPELINE.md` → *All three mother
   pages at once* (the agent-neutral rules; don't copy them here).
3. "The browser" is the built-in browser pane; the bridge is `preview_start` "kti-bridge" (`CLAUDE.md`). One tab of the
   site serves all three pages.

Sample commands:
- `/mp-all Nigeria — 1. Enquiry: heading "Talk to our team". 2. Footer: year 2027. 3. MLT: talk tiles a bit taller.`
- `/mp-all Nigeria — 1. Hero buttons side by side from 768 px. push to live`
- `/mp-all Nigeria status`  ·  `/mp-all Nigeria audit`
