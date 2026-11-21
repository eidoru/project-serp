# Kickoff Prompts (optimized)

`AGENTS.md`, `CUSTOMIZED-PAGE.md`, `WORKFLOW.md` and `rules/` carry the standing rules, so a kickoff only needs what changes per job.
Start a **new session per page** (`../Lunch Talks/rules/token-saving.md`).

---

## 0. Shortest kickoff (any agent)

```
Customized page job: <Country>
```
Claude Code: `/customized-page <Country>`. The agent reads `CUSTOMIZED-PAGE.md`, works out the step from the files,
asks the first-page decisions on a new domain, and stops at each checkpoint. Add a step (`step 3`, `tweaks`,
`status`, `audit`) to jump straight there. Use the full kickoff below when you want to set the decisions yourself.

## 1. New domain + page (the usual job)

```
New Customized Corporate Training job.

Country:     <Pakistan>                 (folder: countries/<Country>/)
Domain:      https://<pakistan>.knowlesti.com/   (wp-admin: /wp-admin/)
Templates:   countries/<Country>/customized-corporate-training/templates/  (<4> images, template-1.png … in order)
Content:     rules/customized-checklist.md, template copy for gaps (rules/content-rules.md). There is no existing page.
Page:        create a new page at /wp-admin/post-new.php?post_type=page. Keep it a Draft; I publish.
Run:         Step 0 → Step 4 in one pass with the defaults, then stop with the draft preview for my review.
             (or: "stop after section-map.md for my approval")

Decisions (leave a line out to use the default in brackets):
- Look: follow the templates; reuse the technique of ../Lunch Talks Qatar, not its look  [default]
- Testimonials: placeholders flagged until I send real quotes / remove the section  [placeholders]
- Photos: ~4 (hero, fit-to-team, enquiry landmark, CTA); topic cards as icon cards  [yes]
- Hide photos on phones (≤767px)  [yes, as Qatar]
- Section padding: 24px / 64px  [template spacing]
- Footer: the global KTI footer in-page, theme footer hidden  [yes]
- Checks: quick (one width, numbers) / full (5 widths + screenshots)  [full before hand-off]

Notes for this job:
- <anything different, e.g. "skip the testimonials section", "use green buttons">
```

## 2. Another Customized page on a domain that already has one

```
New Customized page on <Country>: <page title>.
Templates: countries/<Country>/<page-folder>/templates/
Reuse countries/<Country>/DESIGN.md and the existing build-page.py; change only the content.
Run Step 1 → Step 4, then stop with the draft preview.
```

## 3. Tweaks (always one numbered list, 3+ items)

```
Tweaks:
1. Hero — make the green panel narrower.
2. Topics — use the template's photos instead of icons.
3. FAQ — shorten answer 4 to 2 sentences.
```

## 4. Give a rule mid-job

```
New rule (all domains | <Country> only): <rule>.
```
Claude records it in `rules/*.md` (all domains) or `countries/<Country>/DESIGN.md` (look), with the date.

---

### Your original prompt → what changed, and why
| Original | Optimized | Why |
|---|---|---|
| Explains the whole process in the message | Standing rules live in `CLAUDE.md` + `rules/`, shared rules point to `../Lunch Talks/` | Loaded every session; no drift between two copies of the same rule |
| "Deviations from Lunch Talks" in prose | `rules/deviations.md`, one table | Claude checks one table instead of re-deriving the differences |
| "Base the content on the template" | `rules/content-rules.md`: transcribe → correct → never invent proof | AI templates contain typos, wrong pins, and fake testimonials attributed to real companies |
| "Leave it as a preview" | Draft only: Save Draft + preview URL; never Publish/Schedule/Visibility | A new page has no "Preview Changes" stage; Draft is the safe equivalent |
| "I will guide you in creating a new page" | WORKFLOW Step 2: title, slug check, page options, record the post ID | Post IDs differ per domain; the ID is needed for every later edit |
| Design rules "refer to Lunch Talks/Qatar" | Technique from Qatar, look from the domain's own templates (`DESIGN.md`) | Lunch Talks rule: other domains never copy Qatar's look |
| — | Decisions block with defaults | Saves design rounds (Qatar's CTA took 7) |
