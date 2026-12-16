# Image prompt rules — instructions for ChatGPT

Sources: user (2026-11-18 onwards) + Team Claude SOP tabs *Step 3: Images*, *ChatGPT Guide*, *Token-Saving Guide*.
Image prompts are written at Stage 4, the last stage (user, 2026-11-26), from slots measured on the saved page.

## Where the prompts go
- **All prompts for a page go in one file**: `countries/<Country>/<product>/image-prompts.md` (the user gives the whole
  file to ChatGPT in one go). A course domain has one file for its image library.
- The user runs them in **ChatGPT → Codex**, project "KTI - <Country>", model **GPT-6.1 Sol**, thinking effort
  **High**. Say so at the top of the file.
- **ChatGPT generates, converts and saves; nothing else** (user, 2026-11-19 and 2026-11-26). No "upload to the Media
  Library", no "tell Claude", no page or wp-admin URLs, no self-check steps (user, 2026-11-24: never tell ChatGPT to
  inspect, recheck or redo its images; the user checks them). The user uploads the images and tells the agent.

## The saving instruction (the top block of every image-prompts.md, word for word, with the folder filled in)
ChatGPT once left 34 PNGs in a new `generated_images/` folder at the project root (2026-11-26). So every file starts with:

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
The same rule is in `AGENTS.md` (rule 11), which ChatGPT/Codex reads by itself when it runs in this project.
`check-photos.py` fails while a stray image folder or file exists.

## File structure
1. **Where to run** (above) and the **saving instruction**.
2. **Style header** (applies to every image): photographic style, lighting, colour grade, "set in [Country]", the
   line "nobody appears in more than one photo", no text/logos, output `.webp`.
3. One block per image slot, in page order, with the page's `IMG-xx` (and `BG-xx`) IDs:

```markdown
### IMG-01 — Hero
- **File name:** kti-img-01-hero-k7m2q9.webp
- **Dimensions:** 1600×1000 px · **Ratio:** 16:10 · **Format:** .webp
- **Replaces:** stand-in 81946
- **Alt text:** Colleagues in a Doha office listening to each other during a team meeting
- **Placement:** Hero, right side, full-bleed to the top-right edge. Left 35% must stay calm (headline text overlaps).
  Keep faces in the centre-right so nothing key is cropped on mobile.
- **Prompt:** Photorealistic photo of four colleagues in a bright modern office in Doha, Qatar… [scene, people,
  wardrobe, setting, lighting, mood, camera]
- **Avoid:** text, logos, watermarks, distorted hands, extra fingers.
```
`check-photos.py` reads the **File name**, **Dimensions** and **Alt text** lines (and the slot from the heading), so keep
those labels exactly.

## Rules
- **Start from the mock-up's own photo** (user, 2026-11-24, every page and product): crop and study the photo the mock-up
  shows in that slot, and describe it as it is: how many people and where, how they are framed, the camera angle, the
  expressions, the setting, the light. Change only what the rules require: the country (`C/DOMAIN.md` → *Photo style*),
  no text, handwriting, badges or screen content, the slot's size and safe area, and the people (next rule). Don't invent
  a new scene. A slot whose mock-up shows no photo gets a scene in the same look as the page's other photos.
- **Each photo has its own people** (user, India 2026-11-30: the live photos were "the same woman"): mock-ups often
  repeat one person in every slot; never copy that. Describe a different person (age, face, hair, clothes) in each block,
  and never shoot two slots as the same scene with the same people.
- **Expect about 4 photos per page**: hero, workplace application, delivery, CTA (`fidelity.md`). Decorative scenery and
  collages are not prompted, **except backdrops the user asked for** (India, 2026-11-25): one prompt per backdrop slot
  (`BG-01…`, so the photos keep IMG-01…), in the mock-up's own style; line art on plain black (`mix-blend-mode:screen`)
  or plain white (`multiply`), so no transparency is needed. **A skyline or landmark slot sits behind the content at the
  section's foot, faint, with no height of its own** (U24): keep the interest low in the picture and at the left and right
  ends, and don't write a prompt that counts on the tops showing.
- **Wide strips: ask for the painting edge to edge** (India, 2026-11-25): say "the painted scene runs the full width of
  the image, from the left edge to the right edge; the fade at the end is done by the page".
- Every block has file name, dimensions, ratio, `.webp`, the stand-in it replaces, alt text, placement, prompt, avoid.
- **Dimensions and ratio from the measured slot** (`kti.slotsAt`, Stage 4): a slot whose shape changes with the width
  gets the ratio that crops well across the range, and a safe area that avoids the overlaps. **Placement** says where the
  image sits and what overlaps it, so ChatGPT leaves that space clear.
- **Frame people close:** a medium shot, the group fills about 70% of the frame width, faces large (Pakistan, 2026-11-19).
- **Copy the mock-up photo's framing in numbers** (Belize, 2026-11-27, user: the hero "doesn't look similar to the one on
  the template"): the shot size (e.g. waist-up, the people filling the full height), each person's face as % across and
  down, and an "Avoid: a wide or full-length view, small figures, empty floor". Put the mock-up's composition, at its own
  shape, into the part of the frame a 1440 px screen shows, and fill only the extra width with background. Never shrink
  the people to clear a safe area: a faded or overlapped side may hold a foreground person, as the mock-up's does.
- **Fit the whole group inside the window a 1440 px screen shows, with a margin** (Belize, 2026-11-30): a hero slot that
  is about square at 1024–1440 px shows only about 55% of a 16:9 photo's width (Belize: 27–82% across). Work the window
  out per width from the slot size and `object-position`, keep every person (hair and shoulders too, not only the face)
  at least 2% inside it, and say in the prompt what fills the parts only big screens show ("80–100%: wall only, no
  person"). Before the upload, preview the generated photo cropped and faded as the slot does at 1440 px (`ffmpeg` crop +
  `geq` fade) and look at it: Belize's v3 hero passed its own numbers but cut the right-hand woman in half.
- Every photo is **set in the domain's country**: local people, offices, landmarks. Image content matches the checklist
  description for its section (e.g. Lunch Talks §7 "a lunch talk in progress, never an empty room").
- **No text, logos, UI, writing on boards** in generated images (no exceptions for new countries, user 2026-11-21 and
  2026-11-25; Pakistan Customized's PNG hero is the only kept exception). Real text stays in the HTML.
- One consistent look across the page (same lighting, grade, style).
- **File names: generic and unique** (user, 2026-12-16; replaces the 2026-12-14 descriptive pattern): every product,
  every country, one pattern: **`kti-<slot>-<section>-<code>.webp`**, e.g. `kti-img-01-hero-k7m2q9.webp`,
  `kti-bg-01-cta-k7m2q9.webp`. **No country, topic, course, product or page words** in the name: a new page built
  from an existing page's design (its `build-page.py`, its HTML) must not carry another country's or product's words
  in its image URLs, where the automation reads them as this page's facts. The words a page needs go in the **alt
  text** (SEO lives there). `<slot>` = the block's `IMG-xx` / `BG-xx` in lowercase, `<section>` = one generic section
  word (`hero`, `local`, `cta`, `apply`, `delivery`). **Unique, never a duplicate** (user, 2026-12-14 and
  2026-12-16): the 6-letter-and-digit code comes from `python3 -I shared/tools/image-code.py` (never made up: it checks
  that no file or prompt in the project uses it), and the slot keeps names apart inside a round, so no two files ever
  share a name. **One code per round:** every block written together shares it, so searching the code in the Media
  Library shows that round. A later round (a replacement photo, a new slot) takes a fresh code. `check-photos.py` fails
  a prompted name that is not yet on disk and does not follow the pattern, has no code, or has a code another page
  uses. Uploads made before 2026-12-16 keep their descriptive names on the site and on disk (the checker only warns).
- **Never keep a mock-up crop as a final photo** (user, 2026-11-24): a final photo is at least twice as wide as its slot
  on a 1440 px screen; say its size first.
- Replacement photos get a **fresh image code**, so a new file name and a new URL (2026-12-14; replaces the 2026-11-24
  rule that let them keep the old name once the old upload was deleted: Cloudflare serves the old file for months).
- **Width over 2560 px:** WordPress keeps the original and adds a `-scaled` 2560 px copy as the main file (India, 3000×600
  strips): link the original file name, or prompt at 2560 px wide at most.
- The alt text in this file is used for the page `<img>` and the Media Library item (set automatically at Stage 4).
  `check-photos.py --map` copies the **Alt text** line as it stands, so a backdrop gets a short real description too,
  never a label such as "(empty, decorative)": `kti.finalPhotos` would save that label as the alt text (2026-12-14).
