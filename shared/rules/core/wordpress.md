# WordPress rules (every page)

Each site's own facts (versions, template, header, fonts) are in its `DOMAIN.md`. How a page is stored and saved depends on
the site's page builder: `job.py` lists that builder's own file.

## The sites
- `DOMAIN.md` → *Page builder* says **Avada** or **Elementor** (the first one named decides). `product.json` → `builders` says
  where a product can be saved. A product that cannot be saved on this site's builder **stops at Stage 0**: tell the user,
  never improvise a way.
- The login may be hidden (`/wp-admin/` is a 404 while signed out). The user signs in.
- The theme supplies the header, menu and footer, shared by every page: report problems, never change them without the
  user's OK.
- **The sites answer HTTP 500 now and then.** The helpers retry reads and read a save back. Repeated 5xx: a server problem,
  report it before building.
- **Cloudflare keeps uploads for months:** a photo uploaded again under the same name goes on showing the old file. A
  replacement gets a new file name (`image-prompts.md`), or `?v=<yyyymmdd>` on the page's `src`.
- Some sites answer **406** to curl's default user agent: use `curl -A '<a browser user agent>'`.

## How the HTML must be shaped
- One `<style>` block, then the markup. No `<html>`, `<head>` or `<body>`, no external frameworks; small inline JS only.
- **Scope every CSS rule** under the product's wrapper (`.x-page`) with prefixed class names. Known theme fixes (lists,
  blockquotes, H2, sidebar, row width) are in `shared/tools/kti_starter.py`. A theme rule still wins → raise the
  specificity under `.x-page`.
- Google Fonts only when the site does not load a suitable font.
- WordPress strips `url(data:…)` from `style=""`: images go in the `<style>` block or in `<img>` / `<source>`.
- In generated SVG quote every attribute value (an unquoted one before `/>` swallows the slash). An element hidden with
  `hidden` needs `.x-page [hidden]{display:none!important}` when its class sets `display`.

## Saving
- Every change is saved straight to the site (`shared/pipeline.md` → Saving to the website).
- **Never** set a published page to Draft, Schedule, or change Visibility or a published slug.
- **One editor at a time:** an open editor tab can save its old copy over newer work, its template and featured image too.
- Ignore "There is an autosave…" notices: don't restore, don't ask.
- After the user updates a page themself, read the saved page and set again whatever is missing: a browser backup restores
  only title and content.

## Yoast and the featured image
- SEO title = the H1 (no site name) · focus keyphrase · meta description of 120–140 characters containing it · breadcrumb
  title = the H1. Written at Stage 1, set at the first save.
- **Featured image = the hero**, set at Stage 4; Yoast uses it for Facebook and X. `ogIsHero: false` in a report: the page has
  an old social image of its own; clear it or set it to the hero in the editor.
