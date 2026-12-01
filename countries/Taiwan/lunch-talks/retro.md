# Retro · Taiwan · Lunch Talks (special run, 2026-12-01)

- **Slow:** 4 tweak rounds after the build, mostly whole-section redesigns (§2 three times); the Stage 2 look followed the mock-ups closely and the user wanted richer layouts.
- **Broke:** the CTA's trust strip took the CTA wrap's padding (a nested `.lt-wrap`); the Team Size select2 kept Forminator's 121px look (the `forms.md` rule was missed); two script calls timed out in a hidden pane (the saves still went through: always read the page back before retrying).
- **Learned:** while the page is byte-identical to the builder (same sha), a whole rebuilt page can be saved with the sha check instead of many `kti.edit` ops; scope section-level rules with `>` when a class is reused inside the section.
- **Next time:** form CSS from a shared starter helper (`shared/ideas.md` #42); decide in the special run's kickoff whether the photo stage applies (here: none, user).
