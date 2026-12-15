# Qatar · Lunch mother page · retro (Stage 4, 2026-12-15)
- **Slow:** the second `kti.report` link sweep hit Cloudflare's rate limit (133 × 522) minutes after a clean first run (ideas #71, open).
- **Broke:** og:image stayed empty after Push 2: the editor save after the push that brings the first featured image was skipped although `shared/PIPELINE.md` (step 3) asks for it; done after Push 3.
- **Learned:** a square photo in a square-ish desktop slot still needs its position checked at the stacked widths (718×338 at 768): the stylesheet's centred `object-position` cut off the standing presenter → `50% 28%` (now in `shared/PIPELINE.md` → Stage 4, step 3).
- **Next time:** read the slot sizes from the first report before the push, so the crop fix rides on the same push.
