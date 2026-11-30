# Retro: Belize · 21st Century Skills in the Workplace Training Course in Belize (2026-11-27)

- **Slow:** five tweak rounds, three of them follow-ups on fonts alone (Figtree → Bricolage → Sora → Onest, matched by measurement at last, U31).
- **Broke:** nothing live. The photo list arrived wrapped twice, because the Belize Customized photo session used the same bridge key `images` at the same time; unwrapped in the page.
- **Learned:** every slot prompted from the measured page (8 widths) needed no CSS fixes after the swap; ChatGPT kept the mock-ups' framing when faces were given as % across and down.
- **Next time:** per-job bridge keys (`<country>-<product>-images`), now in `shared/PIPELINE.md` and `check-photos.py`; idea 38 (`kti.finalPhotos` refuses another job's file names). `job.py` now finds the newest review round in newest-first files.

## 2026-11-30 · photos again (after the user deleted the Media Library images)
- **Broke:** the page kept links to deleted files (404) and old Media IDs until the swap.
- **Learned:** a replacement photo needs a new URL (`wordpress-rules.md`, 2026-11-30): `?v=<date>` on the src. Two
  `kti.finalPhotos` + `kti.edit` pairs in one call ran past the 45 s tool limit with the pane hidden: one page per call.
