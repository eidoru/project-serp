# Sessions in the Claude app

- **Name and file every job session first.** Title = `<Prefix> · <part>`: `job.py` prints the prefix. `<part>` is one of
  `1 Intake` · `2 Build` · `3 Photos` · `Tweaks <n>` · `Audit` · `Status`; a session that also does the next step adds ` + review`
  or ` + live`; a second one for the same stage adds ` (2)`. Nothing else goes in the title.
  `set_session_title("self", …)`, then `move_sessions(["self"])` into the country's sidebar section (new country:
  `create_section`). Sessions that are not page jobs go in **Project & tools**. Leave the user's own sections alone.
- **Tweaks `<n>`:** one more than the highest of the section's `<Prefix> · Tweaks <n>` titles (`list_sessions`,
  `include_archived: true`, `limit: 200`) and of the `Tweaks <n>` rows in `P/audit-log.md` (`job.py` prints that one).
- **Next session**, when the user says to start it: `start_session` with `context: "fresh"` and a short brief (the job command,
  the stage, the user's answers), then `detach_session` on it, check it is in its country's section, and suggest archiving the
  old one. **Never fork or hand off to continue a job:** both copy the whole history.
- **As a card** (`own_initiative`): its brief says first call `detach_session("self")`, then name and file yourself.
- **A new session is due** (`shared/pipeline.md` → Sessions and questions): the `wrap_up` box asks *"Start a new session for the next
  list?"* with a **Start the next session** button, and the closing message gives the command.
- A build session's brief names `section-map.md`, `DESIGN.md` and the slices, not the full mock-ups.
- The icon gallery is also the user's private artifact: https://claude.ai/artifact/L7qdbEPLLmBsh1UFq5Qa4j. Republish it from
  `shared/icons/gallery.html` after an icon change.
