# Montenegro · Contact Us page · review notes

## Tweaks 1 (2026-12-08)
User: *"Please fix the email response for the enquiry form. Make sure its design is similar to the ones we have in other
webpages. Don't change the form details, just the email response"* (the test email showed Forminator's numbered
`{all_fields}` list and "Sent from: …/contact/").

1. **Email response** — form **6619** (Montenegro: Contact Us Enquiry), notification *Admin Email*: the body is now the
   site's house email, copied from Montenegro's Customized form 5939: background #e6f3f1, white 600px card with a 4px
   #c5352d top rule, eyebrow "KNOWLES TRAINING INSTITUTE MONTENEGRO" (#0e8288), title "Contact Us Enquiry" (#1b3354,
   teal underline), then one row each: Page ({embed_title}) · Full Name · Email Address (mailto link) · Contact Number ·
   Company · Enquiry Type · Tell us briefly what you need help with · Consent ("I agree to be contacted about my
   enquiry.", the form's own line) · Page Link ({embed_url}). The labels are the form's own.
   - Unchanged: the 8 fields, subject `Contact Us enquiry (Montenegro): {select-1}`, recipient contact@knowlesti.sg,
     From "Knowles Training Institute Montenegro" <it@ssgc.group>, Reply-To {email-1}.
   - Edited in place (Forminator → form → Email Notifications → Admin Email → Code tab → Publish Changes), not by a new
     imported form: only the email changed, so the page keeps form 6619 and its entries. Re-export: 1 notification,
     body 3,016 characters (TinyMCE added `<tbody>` only), no `{all_fields}`; export sha d5e12700ef4b8332.
   - The page itself was not touched.
