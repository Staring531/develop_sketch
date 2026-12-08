# UI/UX design packages

Shared (do not fork per product unless the standard itself changes):

- `ENGINEERING-STANDARD.md`
- `PROJECT-ADOPTION-CHECKLIST.md`

Per product: create `docs/ui-ux/<product-slug>/` after the PRD is approved and the user asks to start UI/UX. Stages 0–2 run before Technical Design; Stages 3–9 need the approved Technical Design and a user-confirmed implementation plan.

Keep the file names in `docs/process/UI_UX_DESIGN.md` section 7 inside that folder:

- `00`–`13` Markdown specs and matching `-zh.md` translations when used
- `tokens/design-tokens.json`
- `previews/` Gate 1 page set, Gate 2 component gallery, and Stage 5 `hifi/index.html` catalog
- `previews/README.md` with the HTTP serve command (`python3 -m http.server 8765` from `previews/`)
- `previews/screenshots/` with viewport in the filename, captured from hub URLs not `file://`

Do not copy another product's tokens, screenshots, or Gate 1 pages. Fill `PROJECT-ADOPTION-CHECKLIST.md` for this project; leave gates `NOT RUN` until evidence exists.

A product with no user-facing UI records that in the project profile and does not run the UI/UX stage.
