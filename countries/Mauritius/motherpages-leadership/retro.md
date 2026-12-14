# Retro: Mauritius · Leadership Training Courses in Mauritius (Stage 4, 2026-12-14)

- **Slow:** nothing much: slots, prompts and the swap took one session; the user reopened Stage 4 six days after skipping it.
- **Broke:** nothing on the site. `check-photos.py` exits 1 on an old untracked `countries/Taiwan/map/taiwan-map-preview.png`
  (2026-12-01, not this job's), so its exit code can't gate a swap until that file is moved.
- **Learned:** the draft was trashed, so `kti.finalPhotos` went straight onto live 7648 (Elementor flushed in the save).
  An inline `object-position` set for a stand-in must be reset when the final photo is placed for a centred crop (IMG-02:
  96% 45% → 50% 45%, one `kti.edit` in the same round).
- **Next time:** write a backdrop's alt text as a real description (rule added to `shared/rules/image-prompt-rules.md`).
