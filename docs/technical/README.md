# Technical Design packages

Do not write files in this folder until the PRD is explicitly `APPROVED` and the user asks to start Technical Design.

Create `docs/technical/<product-slug>/` using the slug from `docs/product/PROJECT-PROFILE.md`. Generate documents incrementally as `docs/process/TECHNICAL_DESIGN.md` requires:

- `00-repository-analysis.md` through `09-test-strategy.md` (`09` must map each AC to a primary verification layer; `docs/process/CODING_AND_TESTING.md`)
- `10-implementation-plan.md` only after Technical Design approval
- `technical-decisions/`
- `reviews/architecture-review.md`
- `reviews/technical-design-review.md`

Inspect the real repository before proposing a stack. An empty application tree is a valid analysis result. Do not assume pnpm, TypeScript, Electron, or `apps/`.
