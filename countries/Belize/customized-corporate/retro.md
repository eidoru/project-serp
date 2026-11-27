# Retro · Belize · Customized Corporate Training (2026-11-27)

- **Slow:** `kti.slotsAt` on a draft returned `{}` logged out, then outran the 45 s script limit signed in (ran it in the background).
- **Broke:** the first photo save used the course session's slot list: both sessions wrote `out/images.json` and used the
  key `images` at the same minute. Fixed within a minute; the course page was untouched.
- **Learned:** every bridge file and key a job writes needs the job's name in it; check the received list before a save.
- **Next time:** `kti.finalPhotos` refusing a list that doesn't fit the page (ideas 38).
