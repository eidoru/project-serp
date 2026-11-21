# Course Enquiry Form (Forminator)

**User, 2026-11-20: course pages use the Nigeria form**, the same fields as the Customized pages
(`../Customized Corporate Training/rules/forminator-form.md`: Name · Phone · Email · Company · Number of participants ·
Training needs · Consent · reCAPTCHA · "Send My Enquiry"). This **overrides checklist §28**, which asks for the SG
enquiry-form layout with a "Training topic or course title" field. Behaviour, reCAPTCHA and testing follow
`../Lunch Talks/rules/forminator-form.md`.

## One form per domain, shared by every course page
*(default, first-page decision 2; check on the first page)*
- A **copy** of the domain's Customized form, so course enquiries get their own subject. Export the Customized form
  (Pakistan **84407**, Nigeria 8531), change the name and subject, import it, and record its ID in `DOMAIN.md` →
  *Course form ID*. Every course page of the domain embeds that one form.
- The email shows **which course** the enquiry came from: Nigeria's email body already has *Page* and *Page link* rows.
  Put Forminator's `{embed_title}` macro in the subject too, then confirm it in the first test enquiry. If the macro
  doesn't fill in, keep the plain subject and rely on the *Page* row.
- Alternative the user may pick instead: embed the Customized form ID itself (no new form; subject says "Customized").

## Localisation (on top of the Customized form's)
| Setting | Value |
|---|---|
| Form name | `Course Enquiry (<Country>)` (check the lowercase `form_name` slug too) |
| Subject | **`Corporate Training Course Enquiry (<Country>): {embed_title}`** |
| Recipient | `contact@knowlesti.sg` |
| From | `Knowles Training Institute <Country>` · the domain's WP Mail SMTP sender (`DOMAIN.md`) |
| Phone default | the domain's country (`DOMAIN.md` → Phone default) |
| Brand colour | the domain's course-page primary (`DESIGN.md`) |
| Training needs placeholder | "Tell us about the course you're interested in, your team and the outcomes you want." *(default)* |

Then search the JSON for the source country's name and code: nothing may be left. The user adds the reCAPTCHA keys.

## Around the form (page HTML, §28)
Beside or above the white form card: the section heading + intro (fixed), and a **contact panel** with the domain's
Contact Us details: office location, `contact@knowlesti.sg`, phone, business hours with time zone (`DOMAIN.md` →
*Per-country content*). Inside the card, as on Customized: small label **ENQUIRY FORM**, H3 "Tell us your training
requirements.", "We reply within one working day.", the form, then "We use your details only to respond to this
enquiry. See our privacy policy." with the privacy-policy link.
**No character counter** (user, 2026-11-20): the page CSS hides Forminator's "0 / 1000" counter under Training needs
(`.forminator-description>span[data-limit]`, and the description wrapper when that is all it holds). The form's
1000-character limit itself stays; turning it off would mean saving the form, which goes live at once.

## Test values
As Customized: Name John Doe · Email adrian.gerbise@gmail.com · Phone +63 9602074809 · Company Test Company ·
Number of participants 5 · Training needs "Testing" · consent ticked. **The user ticks the reCAPTCHA.**
Test on the domain's first course page; later course pages share the form, so check it renders with its CAPTCHA.
