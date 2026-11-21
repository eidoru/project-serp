# Section Map: Customized Corporate Training in Pakistan

> **Superseded 2026-11-19 (user's checklist, `rules/customized-checklist.md`).** The copy below is the first
> transcription of the templates. The live copy is now in `build-page.py` (checklist content, US spelling);
> IMG-03 (enquiry photo) was removed and IMG-04 is now the CTA background. **2026-11-20:** IMG-03 is back as the enquiry
> panel's full background (Minar-e-Pakistan under a green wash, `image-prompts.md`); the row below is the original plan.

Step 1 (Intake), 2026-11-19. Kickoff said to continue to the draft, so this map was built with the **defaults**
below and the user reviews it together with the draft preview.

- **Templates (design + content):** `templates/template-1–4.png`
- **Content basis:** the templates' copy, transcribed and corrected (`shared/rules/content-rules.md`)
- **Facts for FAQ answers:** KTI Pakistan's own pages (About Us; Time Management course page: 1 full day 9–5,
  can be 2 days / half day / 90 / 60 min; ideal group 5–15; trainers "fully qualified to industry standards";
  reply "in less than 1 working day"; offline/online/hybrid).
- **Real quotes:** KTI's reviews page on this domain (verbatim, attributed as published).

## Photos (4) — stand-ins from the Media Library
| Slot | Section | Ratio | Final image (set in Pakistan) | Stand-in |
|---|---|---|---|---|
| IMG-01 | Hero | 1:1 (fills hero height) | Pakistani professionals (mixed men/women, business + shalwar-kameez/hijab) in a bright Karachi/Islamabad meeting room, a facilitator mid-explanation, whiteboard behind | 83823 |
| IMG-02 | Fit to your team | 4:3 (= grid height at desktop) | A small team workshop: facilitator standing, 3–4 colleagues at a table with laptop, flipchart behind | 82865 |
| IMG-03 | Enquiry (left strip) | 2:5 (tall) | Faisal Mosque, Islamabad, with Margalla Hills and trees, soft morning light (fades to cream on the right) | 81898 |
| IMG-04 | Closing CTA | 16:9 | Islamabad skyline with the Faisal Mosque and greenery at golden hour (left side fades into deep green) | 83823 |

---

## 1. Hero `#ct-hero` ← Template 1 top
- Eyebrow: **KNOWLES TRAINING INSTITUTE** · H1: **Customized Corporate Training in Pakistan**
- Intro (kept): "Workplace learning that fits your team, your goals, and the realities of doing business in Pakistan. Practical, relevant, and designed to create measurable impact."
- Buttons: ~~"Be Your People"~~ → **"Talk to Our Team →"** (→ `#ct-enquire`) · **"Explore Popular Programs →"** (→ corporate courses page, new tab)
- Benefit strip (kept, 4): Tailored for your team · Apply learning → **"Apply learning at work"** · Experienced trainers · A stronger, more capable team
- **Keep:** green panel left + photo right, white strip overlapping the base · **Simplify:** whiteboard text in photo is the photo's business · **Add:** nothing

## 2. Start with what you see at work `#ct-why` ← Template 1
- No eyebrow in template → add **WHY CUSTOMIZED TRAINING** (header pattern consistency)
- H2 + intro kept: "Every team has its own dynamics, challenges, and goals. Our training is built around your reality in Pakistan. We focus on practical skills, not just theory, so learning leads to real change at work."
- **3 quote cards — corrected (Honesty):** the template's quotes ("HR Manager, Financial Services"…) are invented →
  replaced by 3 short real quotes from KTI's reviews page:
  1. "Really an eye-opener. Many take away that I can implement…" — Public Relations Course, Gammon Construction
  2. "Yes. The trainer is positive, helpful, and engaging." — Telephone Etiquette Course, Pulau Sambu Singapore
  3. "Many of the strategies shared are easy to remember and useful." — Encouraging Attention to Details Course, Singapore University of Social Sciences
- 3 icon benefits (kept): Immediate and real · Built around your context · A long-term impact (template lines kept)

## 3. Enquiry `#ct-enquire` ← Template 1 bottom
- Eyebrow **ENQUIRE ABOUT OUR PROGRAMS** · H2 "What would you like your team to achieve?" · intro kept
- Checklist (7, kept): Leadership and management · Communication · Team collaboration · Problem solving and decision making · Sales and customer service · Change and transformation · And more
- Form: `products/customized-corporate/rules/form-notes.md` fields. **Forminator isn't installed** → the draft shows a clearly marked
  form placeholder (`[forminator_form id="TBD"]` slot) until it is (Open question 1)
- Note under form (kept): "We respect your privacy. Your information will only be used to respond to your enquiry."
- **Keep:** landmark strip left, beige list panel, white form card · **Simplify:** strip is a CSS-faded photo

## 4. Our approach `#ct-approach` ← Template 2
- Eyebrow OUR APPROACH · H2 "Three ways to build the right program" · intro kept ("ready-to-run course, a tailored solution, or a fully bespoke program")
- Cards kept: 01 READY TO RUN — Join a training event · 02 TAILORED SOLUTION — Customise an existing course → **"Customize an existing course"** (spelling made consistent) · 03 FULLY BESPOKE — Design a unique program. Lines kept.
- **D8:** card 01 says "scheduled public courses" — no button; text only.

## 5. What we can fit to your team `#ct-fit` ← Template 2
- Eyebrow FOR YOUR PEOPLE · H2 kept · intro kept
- 6 cards kept: Leadership & Management · Functional Business Skills · Sales & Customer Service · Team Effectiveness · Digital & Technical Skills · Personal Development (lines kept; "confidence, resilience and effectiveness")
- Photo IMG-02 left, as tall as the grid (U13)

## 6. Learning journey `#ct-journey` ← Template 2
- Eyebrow YOUR LEARNING JOURNEY · H2 "A clear next step at every stage" · intro kept
- 4 steps kept: Talk to our team · Get a tailored plan · Deliver your program · See the difference (lines kept)

## 7. Training topics `#ct-topics` ← Template 3
- Eyebrow TRAINING TOPICS · H2 "What does your team need to strengthen?" · intro kept
- 8 cards (titles kept) → **icon cards** linking to real pages (DOMAIN.md); Functional & Technical and Health, Safety & Sustainability → courses page (no dedicated page)
- 6 checks kept · ~~"Download full course catalogue"~~ → **"Download the course brochure ›"** → `/download-2021-brochure/` (new tab)
- **Simplify:** 8 photos → 8 icon cards (fidelity: ~4 photos)

## 8. Training across Pakistan `#ct-locations` ← Template 3
- Eyebrow TRAINING ACROSS PAKISTAN · H2 ~~"Planning across teams, cities, and cities?"~~ → **"Planning across teams, sites and cities?"**
- Intro kept · 6 checks kept
- Map: accurate SVG (`pakistan-map.json`); pins ~~Peshawar, Islamabad, Lahore, Quetta, "Quetan", Multan, Karachi~~ (template had Lahore misplaced and a garbled "Quetan") → **Peshawar, Islamabad, Lahore, Faisalabad, Multan, Quetta, Karachi** at true positions
- **Simplify:** mountains/mosque backdrop dropped (soft gradient)

## 9. What our clients say `#ct-testimonials` ← Template 3
- Eyebrow WHAT OUR CLIENTS SAY · H2 ~~"What participants feel like"~~ → **"What participants say"** (garbled) · intro kept
- **3 cards — corrected (Honesty):** template quotes + "National Bank in Pakistan" attribution are invented → real quotes from KTI's reviews page:
  1. "Yes. The trainer is good and teaches you to put the skills into practice." — Negotiation Skills Course, Singapore Police Force
  2. "The trainer is open to engaging participants on a work level to discuss real-life challenges while enhancing the use of concepts taught." — Balanced Scorecard Course, Singapore Institute of Management Group
  3. "Yes. Increase awareness and problem-solving skills within the company." — Resilience in Business Course, Global PSA Singapore
- **Stars dropped** (no star ratings were published)

## 10. FAQ `#ct-faq` ← Template 4
- Eyebrow FREQUENTLY ASKED QUESTIONS · H2 "Questions we are asked most" · intro kept
- 8 template questions kept + **2 added** (D7 = 10): group size / multiple sessions · how far ahead to book. Answers: build-page.py `FAQS`.

## 11. Closing CTA `#ct-cta` ← Template 4
- H2 "Let's Build a Stronger Team Together" · line kept · buttons **"Get a Free Consultation →"** (→ `#ct-enquire`) · **"Explore Training Courses"** (→ courses page, new tab)
- 3 promises: Fast Response — ~~"We reply within 24 hours"~~ → **"We reply within 1 working day"** (KTI's published promise) · Tailored Solutions · Trusted Countrywide

## 12. Footer `#ct-footer` ← Template 4
- Logo block (text "KNOWLES / TRAINING INSTITUTE" with a leaf mark in SVG) · "Empowering individuals and organizations through high-impact training programs across Pakistan." · LinkedIn + Facebook (~~Instagram, YouTube~~: no real URLs)
- Columns: Popular Training Courses · Professional Development Courses (DOMAIN.md links)
- Bottom: About Us · Our Training Approach (→ `#ct-approach`) · Find a Course · Contact Us · Privacy Policy · Terms & Conditions
- ~~© 2024~~ → **© 2026** Knowles Training Institute. All rights reserved. · Karachi | Lahore | Islamabad | Faisalabad | Multan | Peshawar | Quetta
- **Simplify:** skyline line-art dropped

---

## Open questions (default used in the draft)
1. ~~Forminator is not installed~~ → installed by the user; form **84405** embedded (2026-11-19).
2. **Testimonials** are real KTI quotes but from **Singapore** clients. OK, or do you have Pakistan quotes?
   *Default: Singapore quotes, attributed as published.*
3. Hero primary button: "Talk to Our Team" (template's "Be Your People" is garbled). *Default as written.*
