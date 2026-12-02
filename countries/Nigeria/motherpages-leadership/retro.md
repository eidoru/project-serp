# Retro: Nigeria · Leadership Training Courses in Nigeria (2026-12-02)

The first leadership mother page and the first page saved to an Elementor site. Written after the sign-off (Stage 4
skipped by the user), at the user's request: *"audit the entire leadership process so far, and note what you've
observed from my interactions and how we could improve on this so that everything will require less intervention."*

## The job in numbers
- **One day**, 10:30 → 17:40: Stage 0–1 · Stage 2 · 2 rebuilds · 5 tweak lists and 6 follow-ups · push · live tweaks ·
  sign-off. **4 sessions**: 1 Intake, 2 Build (also Tweaks 1–2), "Tweaks 3" (Tweaks 3–5, the push and the live tweaks:
  about 3 hours), and the sign-off session.
- **19 audit rows, 23 commits, about 50 tweak items**, 3 saves broken by Cloudflare 520/524 and repaired.
- **Result:** live page 5739, sha `7e7ea59a759e9c5c`; `build-page.py` builds it byte for byte (checked 2026-12-02).

## Where the rounds went
| What | Rounds or items | Cause |
|---|---|---|
| **The look, after the build** | Stage 2 from the mock-ups → reference page given → **2 full rebuilds** (Tweaks 1–2, about 2.5 h) | the look was settled after the build, not at Intake |
| **Enquiry side panel** | **5 rounds** (photo tile → wide photo → no photo + chips → step cards → steps fill the panel) | white space in the panel each time; no rule checked it before showing |
| **Featured icons** | 3 rounds (own drawings → Phosphor duotone → the reference's sprite, rejected → reverted) | a taste question answered one option at a time |
| **Hero / CTA photo seam** | 4 (blurred copy → afterimage removed → tint to the background colour; CTA the same) | U27's fade alone still showed the join |
| **Course catalogue behaviour** | 5 (9 areas, pager, status line, fixed item size, phones) | each fix showed the next case (filtered areas, phones) |
| **Alignment and white space** | about 12 (practice rows, related, problems, feedback, FAQ heights, journey, skills, delivery, outcomes) | U14 / U15 / U25 / U28 broken by the build itself |
| **Bugs the report called clean** | 5 (a section overlapping the course list, legend text outside its border, legend over the map, related icons moved by my own CSS, the afterimage) | `kti.report` measures no overlap, no overflow out of a card, no empty space in a card |
| **Loose ends at the end** | 6 separate messages (CAPTCHA, map borders, phone line, sign-off, photos, SEO + draft delete) | open questions stayed open across rounds |

## What I observed from your interactions
1. **You judge the whole page first, then the details.** The first reaction to the full build was the overall look and a
   reference page; details came only after the look was right. So a look settled late costs whole rebuilds.
2. **You decide by seeing, and quickly.** You rejected the sprite icons in one message and named exactly what was wrong
   each time ("white space", "not aligned", "the join is still visible"). Options shown side by side would have ended the
   icon and side-panel rounds sooner. `PIPELINE.md` asks for 2–3 options on taste questions; I didn't do it.
3. **Your dislikes repeat, across every product.** The same notes came up on the Taiwan and Belize pages: empty space
   inside cards and side panels, descriptions starting at different heights because of wrapping, unequal heights in a
   row, a visible seam where a photo fades, icon sets that don't match. Most are already rules (U14, U15, U25, U27,
   U28); the page still broke them, so a rule alone isn't enough: it needs a check that runs before you look.
4. **You work in short follow-ups within one sitting**, not one numbered list per session: Tweaks 3 ran on through
   Tweaks 5, the push and the live tweaks in one session.
5. **You test what is yours to test** (the CAPTCHA, the forms) and answer open questions briefly when they're asked
   directly, but they waited until the end because nothing asked them sooner.
6. **You take the safe option on anything irreversible** (trash before a permanent delete), and **skip steps that add
   little** (photos for two slots).

## How the next job can need less of you (ranked by what it saves)
1. **Start from the finished page.** The starter is now Nigeria's signed-off builder (refreshed 2026-12-02: every tweak
   above is in it), and the look is Nigeria's in the new domain's colours by default. A new country changes words,
   photos, its map and its colours. Saves the 2 rebuilds and most of the ~50 items. *Done today.*
2. **Settle the look at Intake.** The kickoff prompt has a "Look" line (default: the Nigeria page | a reference URL).
   *Done today.*
3. **Make the report catch what you caught by eye** (idea 49): overlap and overflow, empty space at the foot of cards
   and panels, side column vs form height, text starts and heights in a row, list items across filter states.
4. **Check your known dislikes before every checkpoint** (idea 50): one screenshot per section at 1440 and 375 against
   the list of dislikes, fixed before you see the page.
5. **Taste questions get 2–3 options side by side on the first try** (icons, side panels, photo blends), as
   `PIPELINE.md` already says.
6. **Sign-off settles every open question with its default** (idea 52), so the loose ends don't need six messages.
7. **Fix the Elementor save tools before the next Elementor country** (ideas 47 and 48): two saves blanked the
   template, and the push was done by hand.
8. **Photos optional for this product** (idea 51), offered at sign-off.
9. **Sessions that match how you work** (idea 53).

## Changed today (2026-12-02)
- `job.py`: a trashed or deleted leadership draft passes the page ID to the live page; a push before Stage 4 sets
  Status `built <date> (live, pushed)` (`live …` read as done and skipped the sign-off).
- `products/motherpages-leadership/tools/starter-build.py` refreshed from Nigeria's final builder (builds the live sha).
- `LEADERSHIP-PAGE.md`: no phone line in the enquiry panel (the old default said one); the look is settled at Intake.
- `PROMPT.md`: the "Look" line. `.gitignore`: map download caches (`countries/*/map/map-src/`).

## Rule candidates (say "rule" to make them shared rules; until then they are this product's look, in the starter)
- **U27 addition:** a photo fading into a coloured band is also tinted toward that band's colour over the fade
  (Tweaks 5: the only version without a visible join).
- **Default icon set:** Phosphor duotone (MIT), one glyph colour plus one accent, for every product.
- **Rows inside cards share their lines** (CSS subgrid) wherever a card set holds labelled rows (Tweaks 3).
