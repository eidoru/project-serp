# Retro: New Zealand · 21st Century Skills in the Workplace Training Course in New Zealand (2026-11-24)

- **Slow:** five review rounds on layout; two rounds of photos, because two images kept from draft 86989 at Stage 5 (753×831 and 968×730 mock-up crops) looked soft live and had to be regenerated after the first Update.
- **Broke:** nothing live. The CTA photo had been zoomed to 142% to hide a piece of panel baked into it, which cut its board words and blurred it further; ChatGPT framed the new §9 photo wide (fixed with a CSS scale).
- **Learned:** REST `pages/<ID>/autosaves?context=edit` returns `preview_link`, so the preview opens without a second editor; slot shapes are narrowest at 920 px on side-header sites; small character diffs (≈1.5 KB packed) send a photo swap in one or two calls; `live-page.html` can be rebuilt locally from `page-copy.html` + the Code Block wrapper and checked by sha.
- **Next time:** check every kept image's pixel size against its slot before calling it final (rule added: `shared/rules/image-prompt-rules.md`); ask for people photos framed tighter than the prompt says, or plan a CSS scale; `shared/ideas.md` has the tool items.
