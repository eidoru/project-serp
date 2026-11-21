# Retro: Qatar · Fear of Networking (2026-11-18)

- **Slow:** the closing CTA took 7 design rounds, and the supervisor-checklist round was applied then fully undone. Decide looks and audit fixes before building.
- **Broke:** the theme's "Show First Featured Image" put the hero above the page after publishing; another editor overwrote the preview autosave; the server threw intermittent 500s for hours.
- **Learned:** Qatar's side header needs container queries; the preview pop-up is blocked (fetch POST instead); Yoast and the featured image can be staged without saving live; accurate maps come from geoBoundaries + OSM.
- **Next time:** run the Step 0 site checks, copy `build-page.py`, use `tools/` (diff-only pastes), batch tweaks, and use one session per page.
