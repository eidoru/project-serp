# Qatar · Corporate mother page · photo specs

**Run in:** ChatGPT → Codex, project "KTI - Qatar", model **GPT-6.1 Sol**, thinking effort **High**. Give it this whole file.

**User's instructions for this stage:**
- 2026-12-16: *"instead of letting you generate the images you want to see. I want you to generate the instructions for
  the sizing but ChatGPT will be the one to describe the image."*
- 2026-12-16: *"Remove the rules. Let ChatGPT decide what it should be. Just give it the spec."* So this file gives only
  the spec of each slot (file, size, placement, crop, safe area): no scene, content or style rules. **ChatGPT decides
  what each image is.**

Image code for this round: **3c5vhf** (`shared/tools/image-code.py`). Slots measured on draft 93301 (sha
37053810d2cd9e3d) with `kti.slotsAt` and per-width iframes, signed in, 2026-12-16. Percentages are **of the generated
image**, from its left edge (x) and its top edge (y), with the image centred in its slot (`object-position` 50% 50%, set
when the photos go in).

## Saving (read this before generating)
- Save each finished image **only** as a `.webp` file, with the exact file name and pixel size in its block, in
  `countries/Qatar/motherpages-corporate/images/`. Nowhere else.
- Convert it to `.webp` yourself before saving (quality about 82, under about 400 KB). Never save a `.png` or `.jpg`
  copy in the project.
- **Never create a folder** (no `generated_images/`, no `outputs/`) and leave no other file anywhere in the project. If
  your tool writes images to another folder first, move the `.webp` into the folder above and delete everything else it
  wrote, folder included.
- Don't change, rename or delete any other file.

### IMG-01 — Hero (§1)
- **File name:** kti-img-01-hero-3c5vhf.webp
- **Dimensions:** 1600×1600 px · **Ratio:** 1:1 · **Format:** .webp
- **Replaces:** stand-in 93278 (2400×850)
- **Alt text:** (to write from the generated photo when it is uploaded: the agent, next session)
- **Page:** Corporate Training Courses in Qatar (the hub that lists 276 workplace training courses).
- **Placement:** top of the page, right part of the hero, inside a maroon arch. The title and buttons sit to the left
  of the arch, not on the image. The image's top-left corner is rounded off by a large curve; the other corners are
  slightly rounded. A white fact strip lies across the lower left of the image. Hidden on screens up to 767 px wide.
- **Crop:**

  | Screen | Shown size | Part of the image shown | Covered by the white strip | Cut by the arch curve |
  |---|---|---|---|---|
  | 1440 px | 492 × 683 px | x 14–86% · y 0–100% | x 14–81%, y 70–95% | near x 14–46%, y 0–39% |
  | 1920 px | 722 × 617 px | x 0–100% · y 7–93% | x 0–77%, y 75–88% | near x 0–34%, y 7–41% |
  | 2560 px | 1029 × 617 px | x 0–100% · y 20–80% | x 0–53%, y 67–77% | near x 0–24%, y 20–43% |
  | 1024–1280 px | 377–450 × 750–757 px | x 20–80% (1024) · x 25–75% (1280) · y 0–100% | x 20–76%, y 72–96% | the top-left corner |

- **Safe area (always shown, never covered):** x 28–72%, y 20–66%.

### BG-01 — CTA backdrop (§21)
- **File name:** kti-bg-01-cta-3c5vhf.webp
- **Dimensions:** 2400×1200 px · **Ratio:** 2:1 · **Format:** .webp
- **Replaces:** stand-in 93282 (2400×800)
- **Alt text:** (to write from the generated photo when it is uploaded: the agent, next session)
- **Page:** the same page, its closing band.
- **Placement:** a maroon band near the foot of the page; the image fills the right 58% of the band. The page fades the
  image's left side into the maroon: invisible at its left edge, fully visible from 55% of its shown width. The heading
  and two buttons sit on the left of the band. A 52 px frosted maroon bar runs along the bottom edge, over the image.
  Hidden on screens up to 767 px wide.
- **Crop:**

  | Screen | Shown size | Part of the image shown | Fully visible (after the fade) | Under the bottom bar |
  |---|---|---|---|---|
  | 1440 px | 635 × 444 px | x 14–86% · y 0–100% | x 54–86% | y 88–100% |
  | 1920 px | 913 × 462 px | x 0–100% · y 0–100% | x 55–100% | y 89–100% |
  | 2560 px | 1284 × 462 px | x 0–100% · y 14–86% | x 55–100% | y 78–86% |
  | 1024–1280 px | 542–585 × 511–517 px | x 22–78% · y 0–100% | x 53–78% | y 79–100% |

- **Safe area (always shown, fully visible, never covered):** x 55–85%, y 16–78%.
