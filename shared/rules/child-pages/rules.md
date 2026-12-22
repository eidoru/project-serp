# Child pages: rules for the single pages of a country

## Page
- They are saved on Avada sites only; on an Elementor site the job stops at Stage 0.
- **Blockquotes:** Avada gives each a grey box. Reset it:
  `.x-page blockquote{background:transparent!important;border:0!important;padding:0!important;margin:0!important}`.
- **Specificity:** Avada's `.post-content h2` and the page's own `.x-page ul{padding:0}` beat a bare class: write
  `.x-page .x-h2`, `.x-page .x-list`.
- **Cards in a row line up** with `grid-template-rows:subgrid`, never fixed heights.
- **FAQ rows:** every closed row the same height (room for two lines).
- **U21 · Handwritten lines**, where a page has them: always 2 or 3 sections without one between two that have one, never over a
  photo. The builder stops if this breaks. If the user removes one and the gaps break, the wrapper gets
  `data-lint-allow="U21"`, noted in `review-notes.md`.

## Photos
- **People close:** a medium shot, the group fills about 70% of the frame, faces large. Never "generous space around the group".
- **No writing on boards:** leave whiteboards and flipcharts out of the prompt or out of frame.
- A slot that fills its layout changes shape with the width: measure it at every width (`kti.slotsAt`), pick a ratio that
  crops well across the range, and give the prompt a safe area.

## All child pages in one round
`shared/pipeline.md` → All pages of a group at once. An item is for one page only when it starts `LT:`, `CT:` or `CTC:`
(several: `CT+CTC:`). Class prefixes `lt-` / `ct-` / `ctc-`.
