# Columbia · Leadership mother page · retro (2026-12-16)

- **Slow:** six tweak rounds in one build session; `kti.slotsAt` + an overlap pass took ~4 minutes of waiting in 45 s calls.
- **Broke:** nothing on the site. `kti.check` fired 47 link fetches at once and Cloudflare answered 28 with 522; one at a time all were 200.
- **Learned:** with "ChatGPT describes the photos" the agent cannot write alt texts ahead: they come from the finished photos before `check-photos.py --map`.
- **Next time:** `kti.check` should retry a 522 one by one before calling a link bad (`shared/ideas.md` → 58, Columbia added). Photos: `image-prompts.md` (code `c4kj7e`) is ready when the user has ChatGPT tokens.
