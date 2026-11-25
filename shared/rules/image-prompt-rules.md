# Image Prompt Rules — Instructions for ChatGPT

Sources: user (2026-11-18) + Team Claude SOP tabs *Step 3: Images*, *ChatGPT Guide*,
*Token-Saving Guide*.

## Where the prompts go
- **All prompts for a page go in one file**: `countries/<Country>/<product>/image-prompts.md` (saves
  tokens; the user copies the whole file into ChatGPT in one go).
- The user runs them in **ChatGPT → Codex**, project "KTI - <Country>", model **GPT-6.1 Sol**,
  thinking effort **High**. Mention this at the top of the file as a reminder.
- **ChatGPT only generates** (user, 2026-11-19). The file tells it to generate each image as .webp with the given name
  and size, nothing else: no "upload to the Media Library", no "tell Claude", no "after generating" steps, no page or
  wp-admin URLs. The user downloads, saves (`images/`) and uploads the images, then tells Claude.

## File structure
1. **Style header** (applies to every image): photographic style, lighting, colour grade,
   "set in [Country]", no text/logos, **output .webp**.
2. One block per image slot, in the same order and with the same `IMG-xx` IDs as on the staging page:

```markdown
### IMG-01 — Hero
- **File name:** fear-of-networking-lunch-talk-qatar-hero.webp
- **Dimensions:** 1600×1000 px · **Ratio:** 16:10 · **Format:** .webp
- **Alt text:** Colleagues in a Doha office listening to each other during a team meeting
- **Placement:** Hero, right side, full-bleed to the top-right edge. Left 35% must stay calm
  (headline text overlaps). Keep faces in the centre-right so nothing key is cropped on mobile.
- **Prompt:** Photorealistic photo of four colleagues in a bright modern office in Doha, Qatar…
  [scene, people, wardrobe, setting, lighting, mood, camera]
- **Avoid:** text, logos, watermarks, distorted hands, extra fingers.
```

## Rules
- **Start from the mock-up's own photo** (user, 2026-11-24, New Zealand Lunch Talk, for every page and product): crop and
  study the photo the mock-up shows in that slot, and describe it as it is: who is in it, how they are framed, the
  camera angle, the expressions, the clothes, the setting, the light. Change only what the rules require: the country
  (`C/DOMAIN.md` → *Photo style*), no text, handwriting, badges or screen content, and the slot's size and safe area. Don't
  invent a new scene. A slot whose mock-up shows no photo gets a scene in the same look as the page's other photos.
- **Expect about 4 photos per page**: hero, workplace application, delivery, CTA (`fidelity.md`).
  Decorative scenery and collages from templates are not prompted, **except backdrops the user asked for**
  (India Lunch Talk, 2026-11-25): one prompt per backdrop slot, in the mock-up's own watercolour style; the agent places them at Stage 6 instead of the drawn stand-ins.
  India course page (2026-11-25): slots are `BG-01…` so the photo library keeps IMG-01…11; the user wanted the prompts in `image-prompts.md` at
  the tweak, before Stage 5. Line art on plain black (`mix-blend-mode:screen`) or plain white (`multiply`), so no transparency is needed (works with real images: India Customized, 2026-11-25).
  **A skyline or landmark slot sits behind the content at the section's foot, faint, with no height of its own** (U24): cards cover most of it and it fades out upwards, so
  keep the interest low in the picture and at the left and right ends, and don't write a prompt that counts on the tops showing.
- File-name pattern (as on Seychelles): `<topic-slug>-<country>-<section>.webp`, e.g.
  `fear-of-networking-lunch-talk-seychelles-hero.webp`.
- Every block has **file name, dimensions, ratio, .webp, alt text, placement, prompt**.
- Dimensions/ratio must match the slot's `aspect-ratio` on the staging page exactly (the stand-in
  Media Library image is cropped to that slot, and the final image must fill it the same way).
- Each block names the slot's current stand-in (media ID) so the user knows which image it replaces.
- **Placement** says where the image sits *and* what overlaps it, so ChatGPT leaves clear space.
- Every photo is **set in the domain's country**: local people, offices, landmarks (e.g. Qatar:
  Gulf and Western business attire, Doha/West Bay skyline, as in the templates).
- Image content must match the checklist description for that section
  (e.g. §7 "a lunch talk in progress, never an empty room").
- No text, logos or UI inside generated images. Real text stays in the HTML.
- **No exceptions for new countries** (user, 2026-11-21): every final image is a .webp at the size in its prompt block,
  with no text, and `check-photos.py` passes before it goes on the page. Pakistan Customized's PNG hero with a
  whiteboard (`countries/Pakistan/DOMAIN.md`) is the only kept exception; never copy it.
- Keep one consistent look across the page (same lighting, grade and style).
- Alt text from this file is reused when the images are swapped in (Stage 6).
- **Never keep a mock-up crop as a final photo** (user, 2026-11-24, New Zealand courses: 753×831 and 968×730 crops looked soft after Update).
  A final photo is at least twice as wide as its slot on a 1440 px screen; for a smaller one, write a prompt, even when the user calls it final: say its size first.
- **No self-check steps** (user, 2026-11-24): never tell ChatGPT to inspect, recheck or redo its images. The user checks them.
- Replacement photos may keep the old file name once the old upload is deleted (user, 2026-11-24, New Zealand Lunch Talk:
  same URLs, and Cloudflare served the new files straight away). Check the served sha against `images/` after the upload.
- Measure the slots again when the layout changed after the first prompts, and at 880 / 920 px too (2026-11-24).
- **Wide strips: ask for the painting edge to edge** (India Lunch Talk, 2026-11-25): with "the right 20% nearly empty" and "everything in the bottom 60%",
  ChatGPT painted the 5:1 skylines on only part of the canvas (the hero and CTA strips the left half, the framework strip the middle 60%). Say in the prompt
  "the painted scene runs the full width of the image, from the left edge to the right edge; the fade at the end is done by the page", and let the page's
  mask do the fading. The builder can rescale a narrow painting (India: by height, or 1.67× wide), but an edge-to-edge one needs no tricks.
- **Width over 2560 px:** WordPress keeps the uploaded file and adds a `-scaled` 2560 px copy as the Media Library's main file (India, 3000×600 strips).
  Link the original file name (its served sha = `images/`), or prompt at 2560 px wide at most.
