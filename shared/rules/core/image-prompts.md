# Image prompts: instructions for ChatGPT (every page)

Written at Stage 4, the last stage, from slots measured on the saved page (`kti.slotsAt`).

## Where the prompts go
- **One file per page:** `countries/<Country>/<product>/image-prompts.md`; the user gives the whole file to ChatGPT.
- Its top says where to run it: **ChatGPT → Codex**, project "KTI - <Country>", model **GPT-6.1 Sol**, thinking effort **High**.
- **ChatGPT generates, converts and saves; nothing else.** No uploads, no site URLs, no self-checks, no "tell the agent".

## The saving instruction (the top block of every file, word for word, with the folder filled in)
```markdown
## Saving (read this before generating)
- Save each finished image **only** as a `.webp` file, with the exact file name and pixel size in its block, in
  `countries/<Country>/<product>/images/`. Nowhere else.
- Convert it to `.webp` yourself before saving (quality about 82, under about 400 KB). Never save a `.png` or `.jpg`
  copy in the project.
- **Never create a folder** (no `generated_images/`, no `outputs/`) and leave no other file anywhere in the project. If
  your tool writes images to another folder first, move the `.webp` into the folder above and delete everything else it
  wrote, folder included.
- Don't change, rename or delete any other file.
```

## File structure
1. Where to run it, and the saving instruction.
2. **Style header** for every image: photographic style, lighting, colour grade, "set in [Country]", "nobody appears in more
   than one photo", no text or logos, output `.webp`.
3. One block per slot, in page order. `check-photos.py` reads the **File name**, **Dimensions** and **Alt text** lines and the slot
   in the heading: keep those labels exactly.

```markdown
### IMG-01 — Hero
- **File name:** kti-img-01-hero-k7m2q9.webp
- **Dimensions:** 1600×1000 px · **Ratio:** 16:10 · **Format:** .webp
- **Replaces:** stand-in 81946
- **Alt text:** Colleagues in a <City> office listening to each other during a team meeting
- **Placement:** Hero, right side. Left 35% must stay calm (headline text overlaps). Faces centre-right.
- **Prompt:** Photorealistic photo of four colleagues in a bright modern office in <City>, <Country>… [scene, people,
  wardrobe, setting, lighting, mood, camera]
- **Avoid:** text, logos, watermarks, distorted hands, extra fingers.
```

## File names
**`kti-<slot>-<section>-<code>.webp`**, on every page: `<slot>` = `img-01` / `bg-01`, `<section>` = one generic word (`hero`,
`cta`, `delivery`), `<code>` = one fresh code per round from `python3 -I shared/tools/image-code.py`, never made up.
- **No country, topic, course or product words:** a page built from another one must not carry its words. They go in the alt text.
- **Never reuse a name:** a replacement photo gets a fresh code, so a new URL (Cloudflare keeps the old file for months).

## Rules
- **Start from the mock-up's own photo:** how many people and where, framing, camera angle, expressions, setting, light. Change
  only what the rules require: the country (`DOMAIN.md` → *Photo style*), no text, the slot's size and safe area, and the
  people. A slot without a mock-up photo gets a scene in the same look.
- **Each photo has its own people:** a different person (age, face, hair, clothes) in each block, never the same scene twice.
- **Set in the country:** local people, offices, landmarks. The content matches the checklist's line for its section.
- **No text, logos, screens' content or writing on boards**, without exceptions. Real text stays in the HTML.
- **Frame people close:** a medium shot, the group about 70% of the frame, faces large.
- **Copy the framing in numbers:** the shot size, each face as % across and down, and "Avoid: a wide or full-length view, small
  figures, empty floor". Never shrink people to clear a safe area.
- **Fit the whole group inside what a 1440 px screen shows.** Work that window out per width from the slot size and
  `object-position`, keep every person (hair and shoulders too) 2% inside it, and say what fills the rest.
- **Dimensions from the measured slot:** where its shape changes with the width, the ratio that crops well across the range.
  At most 2560 px wide (WordPress scales larger files), and at least twice the slot's width at 1440.
- **Placement** says where the image sits and what overlaps it.
- **Backdrops** only where the page has a slot for one: line art on plain white (`multiply`) or black (`screen`), the scene
  painted edge to edge, its interest low and at the sides (U24).
- **The alt text** serves the page and the Media Library: a real description for backdrops too, never a label like "(decorative)".
- Never keep a mock-up crop as a final photo.
