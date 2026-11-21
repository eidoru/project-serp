# ComfyUI Image Prompts (trial): Customized Corporate Training in Pakistan

> **Shelved 2026-11-20 (user):** not in use. The hero v2 was made with ChatGPT. Kept for a possible later trial.

**Status: trial, started 2026-11-20 (user).** We are testing whether a local ComfyUI install can replace ChatGPT for the
page photos. `image-prompts.md` is still the source of truth for every slot (size, ratio, safe area, alt text). This file
only translates those blocks into ComfyUI settings and diffusion-style prompts. If ComfyUI wins the test, the chosen
image is saved under the **same final file name** as in `image-prompts.md` and goes through Step 6 as usual.

Install: `~/ComfyUI` (local, 2× RTX 5060 Ti 16 GB). Start it the usual way and open it in the browser.
Outputs land in `~/ComfyUI/output/`.

---

## 1. Which model for which image

All four are installed in `~/ComfyUI/models/`. Load each one from **Workflow → Browse Templates** (search the name in the
first column). Use the **local** templates, not the `api_…` ones (those are paid cloud nodes).

| Model | Template | Use it for | Settings to change in the template |
|---|---|---|---|
| **Qwen Image 2.1** | `image_qwen_image_2_1_t2i` ("Qwen Image 2.1" text to image) | **IMG-01 hero first**: it renders short written text best, which the whiteboard needs | Steps **40** (template default 25; the official pipeline uses 40–50). cfg **1**. Sampler `euler` / `simple`. **`refine_prompt` off**: the rewrite can change the whiteboard words. The t2i enhancer model it expects is not installed anyway, only the `pe_i2i` one. |
| **Krea 2 Turbo** | `image_krea2_turbo_t2i` | Quick drafts of all three; IMG-02 fit and IMG-04 CTA | 8 steps, cfg 1, `euler` / `simple` (template defaults). **`prompt_enhance` off**, **`enable_lora?` off** (the installed `krea2_darkbrush` LoRA is an ink-sketch style, not photographic). |
| **Z-Image Turbo** | `image_z_image_turbo` | Second opinion on the people photos | 8 steps, cfg 1, `res_multistep` / `simple`, ModelSamplingAuraFlow 3 (template defaults). |
| MiniMax H3 Image | `image_minimax_h3_image_t2i` | Try last, only if the others fail | Works only at 4 MP and above, and its 32B text encoder is heavy for one 16 GB card: expect slow runs. Keep its caption-expansion switch off. |

**cfg 1 means the negative prompt does nothing** on all of these. Say what you *don't* want inside the positive prompt
("clean walls, no logos"), as the prompts below already do.

---

## 2. Size, seed and batch

Sizes are multiples of 32. Generate at the size below, then crop and resize to the exact final size (§5).

| Image | Final size | Qwen Image 2.1 | Krea 2 / Z-Image Turbo |
|---|---|---|---|
| IMG-01 hero | 1600×1600 (1:1) | **2048×2048** (native 2K) | 1024×1024 or 1536×1536 |
| IMG-02 fit | 1600×1600 (1:1) | 2048×2048 | 1024×1024 or 1536×1536 |
| IMG-04 CTA | 2400×1000 (12:5) | **2304×960** (exactly 12:5) | 1536×640 |

Set the size on the template's **ResolutionSelector** (or type width and height into the Empty Latent node).

- **Seed:** set `control_after_generate` to **fixed**. Run a **batch of 4**, pick the best, write its seed in the log
  (§7). To try a variation of a good image, change one word of the prompt and keep the seed.
- **Turbo drafts first:** find a composition you like with Krea 2 Turbo (seconds per image), then run the same prompt
  through Qwen Image 2.1 at full size.
- Images smaller than the final size can be enlarged with the **Image Upscale (Z-image-Turbo)** blueprint. No ESRGAN
  upscale models are installed.

---

## 3. Shared style line

Paste this **at the end** of every prompt below. It replaces the *Style* section of `image-prompts.md`.

```
Photorealistic editorial corporate photograph, shot on a full-frame camera with a 35mm lens, natural depth of field, soft warm daylight, clean slightly warm colour grade with deep green and warm amber accents, real skin texture, natural hands with five fingers, candid and unposed, nobody looking at the camera, no logos, no brand names, no signage, no watermark, laptop screens facing away.
```

---

## 4. Prompts

Diffusion models ignore percentages ("25–90% across"), so the safe areas from `image-prompts.md` are written as
plain positions ("right half", "left third"). Check the safe area yourself afterwards (§6).

### IMG-01: Hero (readable whiteboard)
Final file: `customized-corporate-training-pakistan-hero-v2.webp` · 1600×1600 · model: **Qwen Image 2.1** first.

```
Medium shot of a customized in-house corporate training workshop in a bright, modern training room in Islamabad, Pakistan. On the left, a large window shows soft green trees and the Margalla Hills; the left third of the frame is calm: window, plain wall and a potted plant. In the right half stands a white whiteboard on the wall, large and in sharp focus, with real handwriting in dry-erase marker. At the top, written in dark blue marker: "Team Leadership Workshop", underlined once in red. Below it, in black marker, three bullet points: "• Set clear goals", "• Give useful feedback", "• Build trust", with a small green tick after the first line. In the lower right corner of the board, a small hand-drawn sketch of three circles joined by arrows, with no words. The handwriting is neat but clearly human, slightly uneven, with faint smudges of old marker. A confident Pakistani woman facilitator in her 40s, wearing an elegant deep-green shalwar kameez with a cream dupatta, stands just left of the whiteboard, half turned towards the group, pointing at the second bullet point while she explains it. In front of her, around a light wooden table, five engaged Pakistani participants: a man in a navy suit taking notes, a young woman in a hijab and modest business wear raising her hand to ask a question, a man in a white shalwar kameez with a dark waistcoat leaning forward, and two colleagues sharing a notebook. Laptops, notebooks, tea cups and water glasses on the table. The group and the whiteboard fill most of the frame, faces large and clearly visible, little empty floor or ceiling.
```
+ the shared style line (§3).

**If the board text comes out wrong:** first try 2–3 new seeds. Then shorten the text: drop the third bullet, then the
sketch. Keep the words in straight double quotes. Don't accept an image with a single misspelled or invented word:
that is exactly the "AI image" giveaway this revision is meant to fix.

### IMG-02: What we can fit to your team
Final file: `customized-corporate-training-pakistan-fit.webp` · 1600×1600 · model: Krea 2 Turbo or Qwen Image 2.1.
(The live page already has a ChatGPT image here. Generate this one only to compare quality.)

```
Slightly high-angle medium shot of four Pakistani colleagues and a trainer planning a tailored training program together around a small round table in a modern, light-filled office meeting room in Lahore, Pakistan. The trainer, a man in his 40s in a smart blazer and open-collar shirt, points at a spread of colourful sticky notes and simple sketches on the table. An HR manager, a woman in a soft-blue shalwar kameez with a dupatta, holds a pen and suggests an idea. A team leader in a white shirt, a young woman in a hijab with a laptop, and a senior manager in a grey suit listen and nod. A tablet, notebooks and tea cups on the table; a plant and warm wood in the background. The group forms a tight cluster in the centre of the square frame, nobody important near the edges. A collaborative planning conversation, not a lecture.
```
+ the shared style line (§3). The sticky notes may stay unreadable here: they are small, seen from an angle, and not the
focus. If they show garbled words, add "sticky notes with simple doodles and no words".

### IMG-04: Closing call to action (background)
Final file: `customized-corporate-training-pakistan-cta.webp` · 2400×1000 · model: Qwen Image 2.1 (2304×960) or Krea 2 Turbo (1536×640).
(The live page already has a ChatGPT image here. Generate this one only to compare quality.)

```
Wide panoramic landscape photograph of Islamabad, Pakistan at golden hour. The Faisal Mosque, with its white tent-like prayer hall and four slender pointed minarets, stands in the right third of the frame, seen from a respectful distance, softly lit by warm amber evening light in front of the green Margalla Hills. Leafy trees and city greenery fill the foreground. The left half of the frame is open sky fading from warm amber to soft blue, with the hills continuing gently across; nothing important on the left. Calm, clear, simple composition, rich green and warm gold tones, clear sky without haze, no people in the foreground.
```
+ the shared style line (§3), minus the part about people and hands. Check the mosque's shape against a real photo:
four minarets, one prayer hall. Models often add domes or extra towers.

---

## 5. Crop, resize and save as .webp

ComfyUI saves PNG. Convert with Pillow from ComfyUI's own Python (nothing else to install). Example for the hero
(centre crop to 1:1, resize to 1600×1600, WebP quality 88):

```bash
~/ComfyUI/.venv/bin/python -c "from PIL import Image, ImageOps; im=Image.open('$HOME/ComfyUI/output/Qwen_image_2.1_00001_.png').convert('RGB'); ImageOps.fit(im,(1600,1600),Image.LANCZOS,centering=(0.5,0.5)).save('images/comfyui-test/hero-qwen-s1234.webp','WEBP',quality=88,method=6)"
```

- Change the input file name, the size (`(2400,1000)` for the CTA) and `centering` (e.g. `(0.6,0.5)` keeps more of the
  right side, like the hero's 60% shift).
- Run it from `countries/Pakistan/customized-corporate-training/`. Save test images in `images/comfyui-test/` and name
  them `<image>-<model>-s<seed>.webp`, so nothing overwrites the final files in `images/`.
- Only the image you pick gets the final file name from `image-prompts.md`.

---

## 6. Is it good enough? (check every candidate)

An image passes only if every line is a yes.

**All images**
- [ ] Looks like a real photo at 100% zoom: skin, hair, fabric, wood and glass look natural, not waxy or over-smooth.
- [ ] Hands: five fingers each, holding pens and cups naturally. Faces: no warping, no duplicated people.
- [ ] Clothing and setting read as Pakistan: shalwar kameez, dupatta, hijab and suits worn correctly; a modern office.
- [ ] No logos, signage, watermarks, readable screens or stray text, other than the hero's board text.
- [ ] The colour grade sits well with the page palette (deep green, amber, cream) and with the other two photos.

**IMG-01 hero**
- [ ] Every word on the whiteboard is spelled exactly as in the prompt, with no extra words. Read it letter by letter.
- [ ] The writing looks hand-written in marker (uneven, not a font) and is sharp, not blurred.
- [ ] Faces, hands, the facilitator and the whole whiteboard fall inside the safe area: **25–90% across, 12–80% down**.
  The left 20% may be covered by the green headline panel and the bottom 8% by the facts strip.
- [ ] Medium shot: people look large, not like a wide empty-room shot.

**IMG-02 fit:** the group sits in the middle (safe area **20–80% across, 25–75% down**), because the slot is cropped hard
on tablets and laptops.

**IMG-04 CTA:** the mosque sits in **62–92% across, 20–80% down**, and the left half is plain sky, hills and trees.

**Last test:** put the candidate next to the ChatGPT image for the same slot (`images/` and the live page). If a visitor
would believe either one is a real photo, pick the better one. If neither, say so in the log.

---

## 7. Results log

Fill in one row per candidate you keep or reject, so the comparison with ChatGPT is on record.

| Date | Image | Model | Seed | Steps · size | Pass? | Notes (what failed, what to change) |
|---|---|---|---|---|---|---|
| | IMG-01 hero | | | | | |
| | IMG-02 fit | | | | | |
| | IMG-04 CTA | | | | | |

**Verdict** (after the test): ComfyUI / ChatGPT / mixed, and why. If ComfyUI wins, record the rule in
`../Lunch Talks/rules/image-prompt-rules.md` and `rules/customized-checklist.md` → Photos, so every domain gets it.
