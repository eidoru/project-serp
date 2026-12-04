# Retro: Nigeria · Lunch & Learn Talks in Nigeria (Stage 4, 2026-12-03)

- **Slow:** every `kti.report` link sweep met Cloudflare 522s (Build 153, Push 2 98, Stage 4 200) and needed a by-hand
  re-check of each link, one at a time (minutes each time).
- **Broke:** nothing on the site. A click to focus the preview tab landed on the site's chat bubble (nothing sent).
- **Learned:** photos on the draft first, then a push, works on Elementor in one `kti.finalPhotos` call (swap, alt text,
  featured image, flush). Prompts that placed each face by % across kept every face clear of the band's fade.
- **Next time:** `kti.check` should sweep links a few at a time and retry 52x (`shared/ideas.md` #58); scroll a preview
  with `scrollTo({behavior: 'instant'})` (the page's smooth scroll ignores a plain `scrollTo` in a screenshot batch).

## Starter made (2026-12-04)
- `products/motherpages-lunch/tools/starter-build.py` made from this builder (user: "Make the lunch mother page starter"),
  as the guide asks after sign-off. Built for Nigeria it gives the live page 60 (sha 919690e3441388a9) but for the
  domain's own parts: stand-in photos instead of the finals (11912, 11913), H1 "Lunch Talks" (the checklist's) instead of
  this site's "Lunch & Learn Talks" (user, 2026-12-03).
- **H1 default** (user, 2026-12-04: "Lunch & Learn Talks"): every domain's lunch mother page is *Lunch & Learn Talks in <Country>*, as this one: the starter (`H1_LEAD`), the checklist, the guide, `PROMPT.md` and `shared/DOMAIN-TEMPLATE.md` changed. The starter now builds this page's H1.
