# Qatar · Corporate mother page · photo briefs (sizing only)

**Run in:** ChatGPT → Codex, project "KTI - Qatar", model **GPT-6.1 Sol**, thinking effort **High**. Give it this whole file.

**User's instruction for this stage (2026-12-16):** *"instead of letting you generate the images you want to see. I want
you to generate the instructions for the sizing but ChatGPT will be the one to describe the image."* So each block below
gives only the technical brief: file name, size, where the photo sits and how the page crops it, the safe area. **ChatGPT
chooses and describes the subject and the scene itself.** This file has no scene, people or setting description of ours.

Image code for this round: **3c5vhf** (`shared/tools/image-code.py`). Slots measured on draft 93301 (sha
37053810d2cd9e3d) with `kti.slotsAt` and per-width iframes, signed in, 2026-12-16. Percentages below are **of the image
you generate**, measured from its left edge (x) and its top edge (y), with the photo centred in its slot (`object-position`
50% 50%, set when the photos go in).

## Saving (read this before generating)
- Save each finished image **only** as a `.webp` file, with the exact file name and pixel size in its block, in
  `countries/Qatar/motherpages-corporate/images/`. Nowhere else.
- Convert it to `.webp` yourself before saving (quality about 82, under about 400 KB). Never save a `.png` or `.jpg`
  copy in the project.
- **Never create a folder** (no `generated_images/`, no `outputs/`) and leave no other file anywhere in the project. If
  your tool writes images to another folder first, move the `.webp` into the folder above and delete everything else it
  wrote, folder included.
- Don't change, rename or delete any other file.

## For both images (house rules, not a description)
- **You choose and describe the subject and the scene** for each photo: they illustrate a **corporate training hub in
  Qatar** (a page that lists 276 workplace training courses for Qatar organisations). Set them in Qatar.
- **A real photograph look:** photorealistic, as if shot on a camera; not an illustration, 3D render or collage.
- **No text of any kind:** no words, letters, numbers, logos, brand marks, signage, writing on whiteboards, flipcharts,
  screens or name badges, no watermarks.
- **No overlays (U16):** no colour wash, tint, gradient, haze, vignette, frame or border baked into the image. The page
  does its own fade (CTA); paint the scene naturally **from the left edge to the right edge and from the top to the
  bottom**.
- The two photos share one lighting and colour grade (yours to choose), and **nobody appears in both photos**.
- If people are in a photo, frame them close enough to read at the slot sizes below (a medium shot, faces clearly
  visible), never small figures in a wide room.
- **Phones:** both photos are hidden on screens up to 767 px wide (D11), so compose for desktop and tablet only.

### IMG-01 — Hero (§1)
- **File name:** corporate-training-qatar-hero-3c5vhf.webp
- **Dimensions:** 1600×1600 px · **Ratio:** 1:1 (square) · **Format:** .webp
- **Replaces:** stand-in 93278 (2400×850). The slot's shape runs from tall to wide (0.40:1 at 820 px to 1.67:1 at
  2560 px; 0.72:1 at 1440, 1.17:1 at 1920), so a 2.8:1 picture would show only about a quarter of its width at 1440; a
  square crops well across the range.
- **Alt text:** (to write from the generated photo when it is uploaded: the agent, next session)
- **Placement:** top of the page, the right part of the hero, inside a maroon **arch**: the photo's **top-left corner is
  rounded off by a large curve** (about the left 34–44% of the shown width and the top 39% of its height), the other
  corners slightly rounded. The page title and buttons sit to the **left of the arch, not on the photo**. A **white fact
  strip** (four tiles) lies across the **bottom of the photo**, covering its lower left.
- **How the page crops it:**

  | Screen | Shown on the page | Part of your image shown | Hidden under the white strip |
  |---|---|---|---|
  | 1440 px | 492 × 683 px (portrait) | x 14–86% · y 0–100% (the left and right 14% cut off) | x 14–81%, y 70–95% |
  | 1920 px | 722 × 617 px (landscape) | x 0–100% · y 7–93% (the top and bottom 7% cut off) | x 0–77%, y 75–88% |
  | 2560 px | 1029 × 617 px | x 0–100% · y 20–80% | x 0–53%, y 67–77% |
  | 1024–1280 px | 377–450 × 750–757 px (tall) | x 20–80% (1024) · x 25–75% (1280) · y 0–100% | x 20–76%, y 72–96% |

  The arch curve removes the top-left corner: at 1440 the region near x 14–46%, y 0–39%; at 1920 near x 0–34%,
  y 7–41%.
- **Safe area (must hold the subject):** **x 28–72%, y 20–66%** of the image. Keep any faces within **y 22–55%**. Keep
  the top-left corner, the bottom third and the outer 14% on the left and right free of anything that matters (they are
  rounded off, covered or cut at some width): let the scene simply continue there.
- **Subject and scene:** yours to choose and describe (see *For both images*).
- **Avoid:** text, logos, watermarks, overlays or tints, distorted hands, extra fingers, small distant figures, key
  content in the top-left corner or the bottom third.

### BG-01 — CTA backdrop (§21)
- **File name:** corporate-training-qatar-cta-3c5vhf.webp
- **Dimensions:** 2400×1200 px · **Ratio:** 2:1 · **Format:** .webp
- **Replaces:** stand-in 93282 (2400×800). The slot runs from 1.43:1 (1440) to 1.98:1 (1920) and 2.78:1 (2560); a 3:1
  picture would show only half its width at 1440, a 2:1 one crops well across the range.
- **Alt text:** (to write from the generated photo when it is uploaded: the agent, next session)
- **Placement:** the closing band near the foot of the page, a **maroon band**. The photo fills the **right 58% of the
  band**. Its **left side fades into the maroon**: fully invisible at the photo's left edge, fully visible only from
  **55% of its shown width** onwards (a smooth fade done by the page; don't paint it). The heading and two buttons sit
  on the **left of the band, over the maroon and the faded part**. A **52 px frosted maroon bar** with four short
  service points runs along the **bottom edge**, covering the photo's lower part.
- **How the page crops it:**

  | Screen | Shown on the page | Part of your image shown | Fully visible (after the fade) | Under the bottom bar |
  |---|---|---|---|---|
  | 1440 px | 635 × 444 px | x 14–86% · y 0–100% | x 54–86% | y 88–100% |
  | 1920 px | 913 × 462 px | x 0–100% · y 0–100% | x 55–100% | y 89–100% |
  | 2560 px | 1284 × 462 px | x 0–100% · y 14–86% | x 55–100% | y 78–86% |
  | 1024–1280 px | 542–585 × 511–517 px | x 22–78% · y 0–100% | x 53–78% | y 79–100% (two rows of points) |

- **Safe area (must hold the subject):** **x 55–85%, y 16–78%** of the image. Keep any faces within **x 58–82%,
  y 20–60%**. The **left half** fades into maroon behind the copy: keep it calm and low in detail, with nothing that
  matters there; the scene simply continues into it. The bottom 20% is covered by the bar.
- **Subject and scene:** yours to choose and describe (see *For both images*).
- **Avoid:** text, logos, watermarks, overlays or tints, a painted fade or dark gradient, distorted hands, extra
  fingers, key content in the left half or the bottom 20%.
