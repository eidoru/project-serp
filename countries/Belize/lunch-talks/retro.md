# Retro · Belize · fear-of-networking (2026-11-27)

- **Slow:** nothing much: slots, prompts, photos and the final check took one session; the photos came back usable first time.
- **Broke:** the final save refused on U21, a gap the user had chosen (§7 tagline removed in Tweaks 2) and the tools could
  not waive. Also in Tweaks 2: an extra `</div>` closed the wrapper for a few minutes (ideas 36).
- **Learned:** a deliberate rule difference belongs on the page itself (`data-lint-allow="U21"`), so later saves and
  reports agree with the review notes (rule: `design-rules.md` U21). A bridge another chat started works the same (`CLAUDE.md`).
- **Next time:** nothing new beyond ideas 36.

## 2026-11-30 · photos again (after the user deleted the Media Library images)
- **Broke:** reusing the file names: Cloudflare kept serving the deleted 13:30 hero and delivery; the plain page URL also
  served an old copy of the page after the save (a host cache the checks don't see: ideas 39).
- **Learned:** a replacement photo needs a new URL (`wordpress-rules.md`, 2026-11-30): `?v=<date>` on the src works.
