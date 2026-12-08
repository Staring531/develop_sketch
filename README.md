# Development process sketch

A stack-neutral starter for **new** products. It contains the agent lifecycle, roles, gates, and empty artifact shells. It does not contain a product, an approved PRD, or application code.

Chinese: [README-zh.md](README-zh.md)

## What this is

| Included | Not included |
|---|---|
| Lifecycle, gates, five approval kinds | Another product's actors, screens, tokens, APIs |
| Agent roles, skills, and rules | An approved PRD or coding authorization |
| Empty product / technical / UI shells | TypeScript, pnpm, Electron, or `apps/` |
| UI/UX engineering standard (pilot) | A visual theme to copy |

Start here: [docs/process/DEVELOPMENT_WORKFLOW.md](docs/process/DEVELOPMENT_WORKFLOW.md). Status in this clone is **Product Discovery not started**. Nothing is `APPROVED`.

## Start a new project

1. Copy or clone this repository into an empty directory. Do not copy another product's `docs/product`, `docs/technical/<old-slug>`, or `docs/ui-ux/<old-slug>`.
2. Open the project in the agent tool you use. The agent must read `AGENTS.md` and `docs/process/DEVELOPMENT_WORKFLOW.md` first.
3. Say: **start product discovery for [product name]**. If the name or directory slug is missing from `docs/product/PROJECT-PROFILE.md`, that is the first question.
4. Follow the stages below. Each user approval unlocks only the next stage. Approving a PRD does not authorize code.

Optional later: if Technical Design chooses several deployable surfaces that share libraries, use the pnpm `apps/` + `packages/` layout in [docs/process/REPOSITORY-LAYOUT.md](docs/process/REPOSITORY-LAYOUT.md). Do not add it at clone time.

Token and traceability scripts are not part of this clone. Add them only when this product has a UI and a canonical token file; see [scripts/ui-ux/README.md](scripts/ui-ux/README.md). Do not copy another product's `*.mjs` paths.

## New-project lifecycle

```text
Fill PROJECT-PROFILE
  → 1. Product Discovery (interview; Decision Log; PRD draft)
  → Requirements Baseline Gate (Requirements Reviewer)
  → PRD Draft Gate (PRD Quality Auditor)
  → 2. You approve the PRD
  → 2A. UI direction and Gate 1 page set (skip without UI)
  → 3. Technical Design (inspect the real tree; do not assume a stack)
  → Architecture Baseline Gate
  → Detailed Design Review Gate
  → 4. You approve Technical Design
  → 5. Implementation Plan
  → 6. You confirm the plan
  → 7. UI/UX Design (skip only if the profile says there is no UI)
  → UI/UX Design Review Gate
  → 8. You approve UI/UX and any plan delta
  → 9. Separate coding authorization
  → 10. Coding and testing
  → 11. Review and delivery
  → Separate deploy authorization
```

A reviewer PASS is not your approval. A file on disk is not `APPROVED`. Plan confirmation is not coding authorization.

Small changes (bug fixes, tweaks with no new behavior) skip the lifecycle: see §1A of the workflow.

`.claude/settings.json` blocks source writes until you run `mkdir -p .process && touch .process/coding-authorized`; delete the file to lock again.

UI/UX visual review (Stage 5/8) uses `http://127.0.0.1:8765/hifi/index.html`. That URL is not a generator. After Stage 4, write specimens under `docs/ui-ux/<slug>/previews/hifi/` from screen IDs × page-spec states, write the catalog last, then serve `previews/` over HTTP. Procedure: `docs/process/UI_UX_DESIGN.md` section 10. Gate 2 components live at `gate2-component-gallery.html` on the same origin.

## How to change this sketch

Process improvements belong **here**, not only in a product repo. Follow `docs/process/DEVELOPMENT_WORKFLOW.md` section 8: update this canonical workflow, the stage file (`UI_UX_DESIGN.md` for design-quality gates), the Chinese translation, `ENGINEERING-STANDARD.md`, `PROJECT-ADOPTION-CHECKLIST.md`, and every role/skill mirror under `.claude/`, `.cursor/`, `.codex/`, and `.agents/`. Do not leave a better review surface (for example the HTTP hub) only in a product repository.

## Artifact paths

Named in `docs/product/PROJECT-PROFILE.md`:

| Package | Path |
|---|---|
| Profile, Decision Log, PRD | `docs/product/` |
| Technical Design | `docs/technical/<product-slug>/` |
| UI/UX | `docs/ui-ux/<product-slug>/` |

## Workflow documents

- [Product Discovery](docs/process/PRODUCT_DISCOVERY.md)
- [Technical Design](docs/process/TECHNICAL_DESIGN.md)
- [UI/UX Design](docs/process/UI_UX_DESIGN.md)
- [Coding and Testing](docs/process/CODING_AND_TESTING.md) · [中文](docs/process/CODING_AND_TESTING-zh.md)
- [UI/UX Engineering Standard](docs/ui-ux/ENGINEERING-STANDARD.md) · [中文](docs/ui-ux/ENGINEERING-STANDARD-zh.md)
- [Project Adoption Checklist](docs/ui-ux/PROJECT-ADOPTION-CHECKLIST.md)
- [Optional repository layout](docs/process/REPOSITORY-LAYOUT.md)
- [UI/UX check scripts (later)](scripts/ui-ux/README.md)
- [Lifecycle sketch (index)](docs/process/LIFECYCLE-SKETCH.md)

## Scope and authorization

The approved PRD of **this** product is the only scope authority. This sketch lists no leftover exclusions from other products. UI/UX approval does not authorize application code. Coding and deployment each need their own explicit yes.
