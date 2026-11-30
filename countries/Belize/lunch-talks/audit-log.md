# Audit log: Belize · Lunch Talks

| # | Date | Stage | What | Website |
|---|---|---|---|---|
| 1 | 2026-11-26 | 0 | Product folder re-created (lost after 1933db3) from `~/Downloads/Belize/lunch-talk` (5 mock-ups); staging page **82619** found (publish, 8 revisions, template default). Form **84934** imported (Qatar 90291 export localised: `bz`, Belize teal/coral email; check-form OK; re-export sha 13b68599fd4d270f = imported file) | form imported (live, not on any page) |
| 2 | 2026-11-26 | 1 | Backup `live-page.html` (82619, sha 9b82536bd8cf9bb0); mock-ups sliced (13, cuts by hand); section-map.md with SEO (check-seo --early OK, meta 131); DESIGN.md palette from pick-colours + icon samples; §10 six talks matched on the hub; 7 open questions with defaults | — |
| 3 | 2026-11-26 | 1 | Section map approved (user: "Approve, use defaults"); recorded in section-map.md and DOMAIN.md | — |
| 4 | 2026-11-26 | 2 | First paste on 82619 (build-page.py from the starter) + one re-save (Onsite photo on top), sha b49cf1a006d94b51; 100% Width, options + Yoast set; report clean at 5 widths; review-notes.md | live |
| 5 | 2026-11-26 | 3 | Tweaks 1: new look (Plus Jakarta Sans + Figtree, full-height photos in hero/§6/§7 cards/CTA, 2 new slots IMG-04/05), re-paste a71a9a803dc95990 + 1 edit, sha 423250f600c4fda7; report clean at 5 widths | live |
| 6 | 2026-11-26 | 3 | Tweaks 1 follow-up (8 items): hero fade as a mask, no lines, benefit chips on the photo; §3 connectors off; taglines top right; §6/§7 photo layouts; §13 side roomier; 4 slots; sha 447010f7908b0aba; report clean at 5 widths | live |
| 7 | 2026-11-26 | 3 | Tweaks 1 follow-up 2: hero benefit chips removed, §7 redone (photo beside the heading, 3 cards in a row), §8 heading line removed; sha d29db49749757443 | live |
| 8 | 2026-11-27 | 3 | Tweaks 2: §6 photo out + cards band-wide; §7 tagline out, photo left + 3 stacked cards; §10 taller designed cards; §13 side = form height; slip (extra </div>) fixed; sha 8f2bf949b7bc8008; report clean at 5 widths | live |
| 9 | 2026-11-27 | 3→4 | Layout signed off (user); slots measured (sha 8f2bf949b7bc8008 unchanged): IMG-01 hero 0.85–2.17, IMG-02 delivery 0.45–2.29, IMG-03 CTA 0.79–2.25; image-prompts.md written (3 photos) | nothing |
| 10 | 2026-11-27 | 4 | Wrapper data-lint-allow="U21" (user removed the §7 tagline; helpers 2026-11-27a) so the final lint passes; sha be8a5e07b58d5f34 | live |
| 11 | 2026-11-27 | 4 | finalPhotos: 3 slots + Media alt text + featured 84967; sha 2966beb169e705c8; report clean at 5 widths; done | live |
| 12 | 2026-11-27 | 4 | User: hero photo unlike the template → IMG-01 prompt rewritten (waist-up, framed as the mock-up), file …-hero-v2.webp; site unchanged, sha 2966beb169e705c8 | nothing |
| 13 | 2026-11-27 | 3 | Tweaks 2 follow-up: §3 card gap 16px, §7 cards flat tint, §10 "Lunch Talk" pill out; on top of the Stage 4 photos; sha a48b11f4156025a9; report clean at 5 widths | live |
| 14 | 2026-11-27 | 3 | Tweaks 2 follow-up 2: footer Quick Links + Customized Training (/customized-corporate-training-in-belize/, 404 until 84936 is published); sha 585b063462de7dba; layout clean at 5 widths, link check: that one 404 | live |
| 15 | 2026-11-30 | 3 | Tweaks 3: IMG-01 v3 hero prompt (all 4 people inside 28–72% across, the 1280 px window; own people, not the CTA woman), file …-hero-v3.webp; site unchanged, sha 585b063462de7dba | nothing |
| 16 | 2026-11-30 | 4 | User deleted every Lunch Talk image in the Media Library; check: the live page's 3 photos (hero, delivery, cta) all 404. To re-upload: delivery + cta (same files) + hero v3 (to generate); then a photos session swaps them in, featured + alt | live (images broken) |
| 17 | 2026-11-30 | 4 | Images restored from git history (byte-identical, not regenerated) into `images/`: hero (v1, the one live as 84967), delivery, cta (from c202f12^), hero-v2 (never uploaded). The page still points at `uploads/2026/11/<same name>.webp`, so the user's re-upload under the same names in November keeps those URLs; new Media IDs → featured image to reset. Hero v3 still to generate (ChatGPT); site unchanged | nothing |
| 18 | 2026-11-30 | 4 | Photos from scratch (user deleted prompts + images): new image-prompts.md, 3 slots re-measured (hero 2400×1350, delivery 1500×2000, cta 2400×1350), own people per photo; site unchanged, sha 585b063462de7dba | nothing |
