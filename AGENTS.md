# Knowles Training Institute: page building

**The entry point for any AI agent.** Sessions start here, at the project root, and every path is written from here.
We turn design mock-ups of a KTI page into a working page on that country's WordPress site
(`https://<country>.knowlesti.com/`): built on a draft page, pushed to the live page on the user's word.

## Start a job
`python3 -I shared/tools/job.py <product> <Country>` finds the stage and lists what to read. Then follow
`shared/pipeline.md` and `products/<product>/guide.md`. Kickoff prompts: `products/<product>/prompt.md`.

| Product (= Claude command) | Trigger, `… job: <Country> [stage \| tweaks \| push \| status \| audit] [answers]` |
|---|---|
| `serp-lunch` | Lunch Talk |
| `serp-customized` | Customized page |
| `serp-corporate` | Course page |
| `mp-leadership` | Leadership page |
| `mp-corporate` | Corporate page |
| `mp-lunch` | Lunch mother page |
| `about-page` | About page |
| `contact-page` | Contact page |
| `serp-all` | All child pages (the three `serp-…`) |
| `mp-all` | All mother pages (the three `mp-…`) |

## Layers (a file uses only the layers below it)
4. `countries/<Country>/<product>/`: one page (`C` = the country folder, `P` = the product's folder in it)
3. `products/<product>/`: that task's guide, checklist and starter; never another product
2. `shared/rules/`: `child-pages/` · `mother-pages/` · `avada/` · `elementor/`
1. `shared/rules/core/` and `shared/tools/`: every task

**Which rule wins:** the user's direct word → the product's guide and checklist → `shared/rules/` → the mock-ups.

## Rules for every job
1. The user's answers are given up front. Ask only what no default answers.
2. Every change is saved on the site by the agent, on the draft first. **Push, publish or delete only on the user's word.**
3. **Never invent proof, prices or contact details.** Email is always **contact@knowlesti.sg**.
4. **Never enter secrets:** the user types passwords, keys and codes. One browser, signed in by the user.
5. Our Forminator forms win over a mock-up's. The form test is the user's.
6. **Images:** save only the final `.webp` files named in `image-prompts.md`, into
   `countries/<Country>/<product>/images/`. Never create another folder or leave another file.
7. Setup and audit sessions change nothing on the site (Stage 0 may import the form).
8. No browser that can run JavaScript and open `http://127.0.0.1:8765` → no saving: say so and stop.
9. Commit at each checkpoint (`shared/pipeline.md` → Commits). Push to GitHub only when asked.

## Lessons
Write a lesson down at once, in the lowest layer it fits:
- one page → its `review-notes.md` or `DESIGN.md` · one site → `DOMAIN.md`
- **a shared rule only when a second country needs it or the user says so**: the product's guide or checklist, a group's
  rules, or core. Write the current rule only: no dates, names or history. Unsure → keep it with the page and say so.
- an idea for later → `countries/ideas.md`
