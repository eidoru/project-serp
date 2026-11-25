# The enquiry-form test (for the user)

The user's own check, outside the page runs (user, 2026-11-26): agents don't read or act on this file, send no test
enquiries and never tick a CAPTCHA. Kept here so the approved test values are not lost (approved 2026-11-18).

| Field | Value |
|---|---|
| Name | John Doe |
| Email | adrian.gerbise@gmail.com |
| Phone | +63 9602074809 |
| Lunch Talks: Team Size | 1-9 (and "Others" + "5", to check the conditional field) |
| Customized / courses: Company · Number of participants | Test Company · 5 |
| Message / Training needs | Testing |
| Consent | ticked |

Then check that the email arrived at contact@knowlesti.sg, with the page title and link, and that a course enquiry's
subject shows the course (`{embed_title}`).
