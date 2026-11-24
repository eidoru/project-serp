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
- **Expect about 4 photos per page**: hero, workplace application, delivery, CTA (`fidelity.md`).
  Decorative scenery and collages from templates are not prompted.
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
- **Faults to write out of every prompt** (agent, 2026-11-24, New Zealand Lunch Talk; the user had the first set redone):
  - Name each person (age, hair, clothes, where the face is in %). Only "a mix of people" gives look-alikes.
  - Say who speaks and who looks at whom, or eye-lines miss and everybody laughs.
  - At most one handshake per page. Two or three people in focus, at most five for a session photo.
  - When the bottom of a slot is covered, let bodies **run off the bottom edge**. "Only table below X%" gives a smeared empty table.
  - One generation per image: no canvas extension, stretching or pasted people (ChatGPT did this to hit the crop).
  - Each image of a page gets its own place and view, so the hero and CTA don't look the same.
  - Replacement photos get a new file name (`-2`), so WordPress and caches don't mix them up with the old upload.
  - Measure again when the layout changed after the first prompts, and at 880 / 920 px too (the narrowest crop).
