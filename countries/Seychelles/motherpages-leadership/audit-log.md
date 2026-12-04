# Audit log · Seychelles · Leadership mother page

The page was built outside this project (live 10624, draft 15039 "(new design)", pushed 2026-12-03); these rows start with
the first tweak made here. Live and draft both read sha b1d8521f6809ba1e on 2026-12-04 before the change.

| # | Date | Stage | What | Website |
|---|---|---|---|---|
| 1 | 2026-12-04 | 3 | Tweaks 1: (1) content width `.sc2 .w` 1180 → 1240px as the lunch mother page 15053 (24px sides, 16px on phones unchanged); (2) the hero's 10px gap under the header removed (Elementor container 5e1c0a1 padding-top 0; `elFlush` also set `site-post-title` disabled). Saved with `force` (lint's 2 errors were already there: no `<prefix>-page` wrapper, footer ©). Hand check 5 widths: hero top = header bottom, wrap 1240, no overflow. Live 10624 untouched (b1d8521f6809ba1e) | **draft saved** 15039, sha acb754e9e48e7c8f |
| 2 | 2026-12-04 | 3 | Backup of live 10624 → `live-page.json` (file sha 140dcbe39ea3863b; content b1d8521f6809ba1e; `_elementor_data` b8a780daf943bed1), committed. Push 1 (user: "Push to live"): draft acb754e9e48e7c8f → live 10624 (`kti.push`, lint filtered for the 2 old errors only; title, slug, status, Yoast kept; flushed). Hand check of the public URL, 5 widths: 1240px, hero gap 0, no overflow | **live** 10624, rawSha acb754e9e48e7c8f |
| 3 | 2026-12-04 | 3 | Tweaks 1 follow-up: "a better wide hero image": 3 hero options stacked on the draft, each under a navy *Option A/B/C* bar: A 12302 (2560×918), B 12290, C 12292 (copies: H1 → styled `<p>`, lazy images); was 15045 `sc-lead-hero`. Saved with `force` (no new lint error). 5 widths: 1 H1, no overflow. Live 10624 untouched (acb754e9e48e7c8f) | **draft saved** 15039, sha 39122b8680ab5445 |
| 4 | 2026-12-04 | 3 | User: "Keep A and push": options B/C and the 3 bars removed, hero photo 12302 kept (1 hero, 1 H1) → draft 1aa596a015bd954f. Push 2: draft → live 10624 (`kti.push`, lint filtered for the 2 old errors only; title, slug, status, Yoast kept; flushed). Public URL, 5 widths: photo 12302 loads, gap 0, 1240px, no overflow | **live** 10624, rawSha 1aa596a015bd954f |
