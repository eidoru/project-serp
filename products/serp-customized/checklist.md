# Customized Corporate Training page: content checklist

It wins over the mock-up's copy and section contents; the mock-ups set the look. Content is required, design is flexible
(`shared/rules/core/design.md`).

- **Fixed** = the same text on every domain, only the country changes. One spelling throughout, as on the rest of the domain.
- **Optional** (only if the mock-up has them): taglines, bottom bars, decorative illustrations (U24), the images marked so.
- Every section except the hero: small uppercase label + H2 + intro. One H1 only.

## Sections
| # | id | Section | Must contain |
|---|---|---|---|
| 1 | `ct-hero` | **Hero** | **No eyebrow** above the H1 (U23) · **H1 "Customized Corporate Training in [Country]"** (only H1) · 1-line subtitle (e.g. "Tailored learning for high-performing [Country] organizations.") · short description: Knowles helps organizations run existing courses, customize proven programs or build bespoke learning (fixed) · hero image: a corporate team in a training workshop with a facilitator, recognisably [Country] · 2 buttons: **start your enquiry** (→ `#ct-enquire`) and **browse corporate courses** (→ course hub, new tab) |
| 2 | `ct-formats` | **Training formats strip** | 5 quick facts: in-house at your office · live online anywhere in [Country] · blended learning · 1,500+ courses · tailored to your team and goals |
| 3 | `ct-why` | **Start with what you see at work** | Heading "Start with what you see at work" + intro: you don't need to diagnose the training need yourself (fixed) · **4 example quotes**: problems a manager might describe in their own words (e.g. "Our new supervisors were promoted for technical skill, not for leading people."). They are examples, not testimonials: no names or companies · **3 promises**: no training brief needed · reply within one working day · ask before you commit · (optional) [Country] city/workplace image, up to half the section |
| 4 | `ct-enquire` | **Enquiry form** | Heading (e.g. "What would you like your team to achieve?") + intro · **form: our Customized form** (`shared/rules/core/forms.md`) · privacy note: details used only to respond, with a link to the privacy policy · (optional) image of professionals in [Country], up to half the section, darkened/faded |
| 5 | `ct-approach` | **Three ways to build the right program** | Heading + intro · 3 options, each icon + name + 1–2 lines: **Run an existing course** (from 1,500+ courses) · **Customize a course** (sector, team and objectives) · **Develop a bespoke program** · (optional) card band with a button to the enquiry form |
| 6 | `ct-fit` | **What we can fit to your team** | Heading + intro · image: colleagues in [Country] planning a tailored program · 6 elements (icon + name + 1 line): objectives and content · examples and industry context ([Country] market) · activities and scenarios · roles and experience levels · duration and format · sequence and pathways |
| 7 | `ct-journey` | **A clear next step at every stage** | Heading + intro · 4 numbered steps (name + 1 line): Tell us your priorities · We clarify the requirement · We recommend an approach · You review the proposal (content, format, timeline and investment) |
| 8 | `ct-topics` | **What does your team need to strengthen?** | Heading + intro · ~7 topic tiles, each an SVG icon/illustration (not a photo; the icon itself fills the tile's art area, no pattern or drawn scenery behind it), a name and a link to a **real category page** on the domain (leadership, corporate communication, interpersonal communication, sales, customer service, soft skills, personal development) · "See all" link to the course hub |
| 9 | `ct-locations` | **Planning across teams and locations?** | Heading + intro: training across multiple sites, flexible delivery · 4 planning options: multi-site delivery across [Country] · multiple cohorts and phased rollouts · pilot sessions · in-person / virtual / blended · **map** of [Country] (main element of the panel), real borders, each location pinned at its true position and labelled (`shared/rules/core/layout.md` → The map) · location list in text with a count summary using the country's own regions (e.g. "7 Emirates, 11 Locations") |
| 10 | `ct-testimonials` | **What clients say** | Heading + intro · **3 real reviews, word for word** from [Country]'s reviews page (`shared/rules/core/content.md` → Testimonial card format), preferably not those of the course page |
| 11 | `ct-faq` | **FAQ** | Heading (e.g. "Questions we are asked most") + intro naming [Country] · **exactly 10**, all closed on load, one open at a time; topics: choosing the right course · where training is delivered in [Country] · live online and in-house · response time · several teams or locations at once · what can be customized · industry-specific examples · what affects the quote and lead time · how far ahead to book · certificate · the locations answer names the same cities as the map · answers based on KTI's published FAQ answers, not invented · (optional) [Country] image as section background |
| 12 | `ct-cta` | **Shape the right program for your team** | Heading + intro · [Country] skyline/landmark image **as the background** · button to explore all corporate courses (hub) · 4 benefits: tailored to your goals · practical and relevant learning · support from [Country]-based experts · results that make a difference |
| — | `ct-footer` | **Global footer** | `shared/rules/core/footer.md` |

## Photos
Hero · fit to your team (§6) · CTA skyline background (§12) · (optional) one more. Topic tiles, map and footer are SVG and CSS.
