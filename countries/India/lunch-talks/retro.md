# Retro · India · fear-of-networking (2026-11-25)

- **Slow:** the 5:1 skyline strips came back painted on only part of their canvas, so the builder had to rescale them by hand (now a prompt rule in `image-prompt-rules.md`).
- **Broke:** nothing on the website. Rule U24 (no height for decoration) arrived after the layout sign-off, so Stage 6 also changed the layout (62–66 px less under framework and CTA); approved with the preview.
- **Learned:** a headless Firefox render with the final images as local files caught the crop, strip and tagline issues before the paste: one paste, one preview, no tweak round. A scene sized by height and anchored to its corner never cuts the tops (`layout-rules.md`).
- **Next time:** prompt wide strips edge to edge; keep prompts ≤2560 px wide or link the original; make the local render and the copy-from-base delta tools (`shared/ideas.md`). The form test is independent of the stages (user, `stages.md`).
- **Closed 2026-11-27:** Tweaks 4–5 came after the photos with no new slots, so Stage 4 was a final check only. `job.py` took the old sha from "Saved <old> → <new>" rows; it now reads the sha after the arrow.
