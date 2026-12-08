# Agent Development Workflow

> Version: 1.5.0  
> Status: Canonical process sketch for any new project started from this repository  
> Audience: Every AI coding, planning, design, review, and documentation agent working in a project that uses this sketch

## 1. Mandatory startup protocol

**Every agent must read this file and the root `AGENTS.md` before doing repository work.** Then:

1. Identify the user's requested outcome and whether the request authorizes analysis, documentation, design, planning, code changes, or GitHub operations.
2. Read the canonical workflow document for the active stage (see §3), the approved PRD and decision log when relevant, and applicable technical/design artifacts.
3. Determine the current project stage from repository artifacts and explicit user approvals—not from assumptions, file existence, a previous agent's claim, or review status alone.
4. State the current stage, completed gates, missing prerequisites, and the work permitted by the user's request.
5. Execute only the requested work within the current stage. Do not silently advance to another stage.

If a user explicitly requests a later-stage task, verify its prerequisites first. If prerequisites are missing or approval is unclear, stop at the safe boundary and ask one focused question or propose the missing gate. Do not repeat completed stages unnecessarily.

## 1A. Change tiers (decide first)

**Small change** — all of these are true: a bug fix, refactor, copy or style tweak, or tooling change; no new product behavior; no change to a public API, persisted data, authentication, permissions, secrets, or deployment; no new dependency.

Path: state what will change and how it will be verified → the user authorizes the code change → implement → report what ran. It needs no PRD, Technical Design, UI/UX package, or reviewer gate, and only §1, §1A, and "Authorization and change boundaries" in §4 need to be read. Deploy still needs separate authorization.

**Full lifecycle** — everything else, including every new product. If any condition stops being true during the work, stop and move to the full lifecycle. When in doubt, ask the user which tier applies.

## 2. End-to-end lifecycle

The required lifecycle is:

1. **Product Discovery** — establish user needs, business rules, MVP scope, requirements, and acceptance criteria.
2. **PRD approval** — the user explicitly approves the product baseline.
2A. **UI direction** (products with a UI) — UI/UX Stages 0–2: readiness, information architecture and flows, visual brief, and the Gate 1 openable page set, approved with **V**. It runs before Technical Design so that screens can still change the data model and interfaces cheaply.
3. **Technical Design** — inspect the repository, establish technical requirements, architecture, domain/data/application design, security, consistency, error handling, and test strategy. It reads the approved Gate 1 page set.
4. **Technical Design approval** — the user explicitly approves the complete technical design.
5. **Implementation Planning** — convert the approved design into sequenced epics/tasks, dependencies, milestones, and verification work. Planning is not implementation authorization.
6. **Implementation Plan review / baseline confirmation** — present the plan, dependencies, risks, and any assumptions for user review. Do not treat a generated plan as approved unless the user explicitly confirms it.
7. **UI/UX Design** — UI/UX Stages 3–7, after the Technical Design is approved and the user has confirmed the implementation plan: token and component system; wireframes, page specifications, high-fidelity visuals, and interaction specifications; visual/design-system validation; independent review.
8. **UI/UX approval and implementation readiness** — verify requirement traceability, design/technical consistency, visual-system compliance, review findings, accessibility/state coverage, and plan alignment. The user explicitly approves the design and any plan changes.
9. **Implementation authorization** — obtain separate, explicit user authorization to write application code. Approval of the PRD, Technical Design, Implementation Plan, or UI/UX Design is not coding authorization.
10. **Coding & Testing** — implement only the approved scope and design, with tests at the primary verification layers named in `09-test-strategy.md` (`docs/process/CODING_AND_TESTING.md`).
11. **Implementation review and delivery** — review changes, verify acceptance criteria, report `RUN` / `NOT RUN` / `FAIL` per AC. Deploy/release only with separate authorization.

The flowchart below is the order. Stage procedures stay in the stage documents named in section 3. The Chinese translation carries the same chart.

```mermaid
flowchart TD
  A["1. Product Discovery<br/>Product Interviewer"] --> B["Requirements Baseline Gate<br/>Requirements Reviewer"]
  B --> C["PRD Draft Gate<br/>PRD Quality Auditor"]
  C --> D["2. User approves the PRD"]
  D --> D2["2A. UI direction, Gate 1 page set<br/>(skip without UI)"]
  D2 --> E["3. Technical Design<br/>Technical Designer"]
  E --> F["Architecture Baseline Gate<br/>Technical Design Reviewer"]
  F --> G["Detailed Design Gate<br/>Technical Design Reviewer"]
  G --> H["4. User approves Technical Design"]
  H --> I["5. Implementation Planning<br/>Implementation Planner"]
  I --> J["6. User confirms the plan baseline"]
  J --> K["7. UI/UX Design<br/>UI/UX Designer"]
  K --> L["Readiness, flows, screens, tokens, wireframes, visuals"]
  L --> M["UI/UX Design Review Gate<br/>UI/UX Design Reviewer"]
  M --> N["8. User approves UI/UX and readiness"]
  N --> O{"9. Separate coding authorization?"}
  O -- "No" --> P["Stop: no application code"]
  O -- "Yes" --> Q["10. Coding and Testing"]
  Q --> R["11. Implementation review and delivery"]
  R --> S{"Separate deploy authorization?"}
  S -- "No" --> T["Stop: no deploy or release"]
  S -- "Yes" --> U["Deploy or release"]
```

## 3. Canonical stage documents and activation

| Stage | Canonical instructions | Activation / entry condition |
|---|---|---|
| Product Discovery | `docs/process/PRODUCT_DISCOVERY.md` | User asks to explore/define product requirements or behavior |
| UI direction (UI/UX Stages 0–2) | `docs/process/UI_UX_DESIGN.md` | PRD explicitly approved; product has a UI |
| Technical Design | `docs/process/TECHNICAL_DESIGN.md` | PRD approved; Gate 1 page set approved if the product has a UI |
| Implementation Planning | `docs/process/TECHNICAL_DESIGN.md` and `docs/technical/<product-slug>/10-implementation-plan.md` | Complete Technical Design explicitly approved |
| UI/UX Design (Stages 3–9) | `docs/process/UI_UX_DESIGN.md` | Technical Design approved; user confirmed the implementation plan |
| Coding & Testing | `docs/process/CODING_AND_TESTING.md` | User separately authorizes implementation |

Read the relevant stage document in full before executing that stage. Also read the corresponding review reports and decision records. Follow any more restrictive stage-specific constraint.

Locate this project's artifacts from `docs/product/PROJECT-PROFILE.md`. Defaults:

| Package | Default path |
|---|---|
| Product (decision log, PRD, reviews) | `docs/product/` |
| Technical Design and implementation plan | `docs/technical/<product-slug>/` |
| UI/UX design package | `docs/ui-ux/<product-slug>/` |

If the profile has no product name or slug, do not invent one. Ask the user. Do not write into another product's folder.

## 4. Universal governance rules

### User authority and scope
- The user owns product behavior, scope changes, and approval decisions.
- Approved PRD is the source of truth for product scope. Approved Technical Design is the source of truth for architecture and technical contracts. The approved implementation/design baselines govern delivery details.
- Never add features, actors, business rules, screens, data fields, integrations, or platform behavior merely because they seem useful.
- Product inclusions and exclusions live only in the approved PRD and Decision Log for this product. This workflow file must not list another product's forbidden features. Do not copy exclusions from a previous project.
- If artifacts conflict, do not silently choose one. Identify the conflict, its impact, and the owner stage; ask the user when a product decision or scope change is required.
- Recommendations, assumptions, silence, task completion, and reviewer findings are not user approval.

### Agent roles and review
- The primary agent for the active stage is the sole user-facing orchestrator. It owns canonical document edits when authorized, findings triage, and user questions.
- Reviewers are independent, read-only roles. They return findings only; they do not edit canonical artifacts, make product decisions, interview the user, or implement.
- Invoke reviewers at defined gates in the relevant stage document, not on every turn.
- Use actual platform-level read-only/sandbox controls where available. Prompt instructions alone do not prevent tool writes.
- If native subagent delegation is unavailable, disclose that limitation. A self-review is only a fallback and must never be represented as independent review.
- Classify findings by severity, evidence/source, scenario, impact, recommendation, and whether user decision is required. Resolve, explicitly accept, or track material findings before passing a gate. Re-review material changes.

### Authorization and change boundaries
- Analysis, planning, design, and review do not authorize application code changes.
- Do not install dependencies, modify application source, alter CI/deployment, access production, deploy, release, or change cloud resources unless the current task explicitly authorizes that action.
- Do not edit a higher-authority artifact from a lower-authority stage. For example, UI/UX cannot silently change PRD behavior or Technical Design contracts; implementation cannot silently redefine approved designs.
- If a lower-stage artifact requires an upstream change, document the proposed delta and route it through the owning workflow and user approval.
- Do not commit, push, merge, or release unless the user explicitly authorizes the relevant Git operation. Never push directly to main or force-push; use a focused branch and PR.

### Design quality and project applicability
- This lifecycle and every stage document apply to every product started from this sketch. Clone or copy this repository, then fill `docs/product/PROJECT-PROFILE.md`. An existing project that was not started from this sketch adopts the workflow through `docs/ui-ux/PROJECT-ADOPTION-CHECKLIST.md` and must strip any leftover product-specific rules first.
- Classify each design constraint as Scope (from the approved PRD or Technical Design) or Taste (a visual preference). Only Scope binds a later redesign. The user may supersede a Taste constraint by approving a replacement. See `docs/process/UI_UX_DESIGN.md` section 4A.
- Visual quality is judged on rendered output: screenshots at a narrow and a wide viewport, and measured contrast. Token validation, lint, type checking, tests, and written descriptions are necessary but never establish it. Missing rendered evidence is NOT RUN, not PASS. UI/UX specimen review uses an HTTP hub (`docs/process/UI_UX_DESIGN.md` §10). Letter **A** used on earlier lifecycle gates means pipeline continue; it is not visual approval. Visual-stop turns use option **V** and must paste `http://127.0.0.1:8765/hifi/index.html` (or the Gate 1 direction URL) in the same message.
- Behavioral verification is judged at the primary layer named for each AC in `docs/technical/<product-slug>/09-test-strategy.md`. Typecheck, lint, and source scans are necessary but never establish an AC. Missing that layer is `NOT RUN`, not `PASS`. See `docs/process/CODING_AND_TESTING.md`.
- A stage document may not be skipped or weakened for a project without a deviation the user has approved and recorded.

### Mechanical checks
- `scripts/process/guard.py` (Claude Code `PreToolUse` hook) blocks file-tool writes outside `docs/` and root Markdown unless the user has created `.process/coding-authorized`. Only the user creates or removes that file. It does not intercept shell commands or other tools, so it is a guard rail, not a sandbox.
- `scripts/process/check.py` (CI) fails when a PRD acceptance criterion lacks exactly one primary layer in `09-test-strategy.md`, or when skill mirrors drift.

## 5. Gate and approval semantics

A stage gate means its documented entry criteria and review work are complete. It does **not** mean the user has approved the resulting artifact.

Use explicit statuses in documents:
- `DRAFT` — work in progress.
- `READY FOR REVIEW` / `READY FOR USER REVIEW` — presented for review; not approved.
- `APPROVED` — only after explicit user approval, with approver/context/date recorded where the artifact's convention supports it.
- `BLOCKED` — a prerequisite, decision, or critical finding prevents safe progress.
- `NOT AUTHORIZED` — the action (especially coding, deployment, release) has not been authorized.

Never infer `APPROVED` from a merged documentation PR, a reviewer PASS, or an agent's completion message. Keep these distinct:
- PRD: product behavior/scope approval.
- Technical Design: architecture/technical contract approval.
- Implementation Plan: task sequencing/baseline confirmation.
- UI/UX Design: presentation/interaction approval. Not inferred from **A** / 「继续」 after a process recap. Requires the HTTP hub URL and visual-stop **V** (`UI_UX_DESIGN.md` §10).
- Implementation: separate explicit authorization to modify application code.

## 6. How to respond when starting or finishing work

At task start, internally establish and, when useful, tell the user:
- requested outcome;
- current lifecycle stage;
- prerequisite approvals and completed gates;
- scope of this task;
- actions explicitly out of scope.

At task completion, report:
- artifacts/files changed;
- decisions made by the user versus recommendations/assumptions;
- gates/reviews completed and remaining findings;
- verification actually run and its results;
- next valid stage and any required user approval;
- actions not taken (for example, no code, no dependency installation, no merge) when material.

Do not claim independent review, tests, runtime validation, or successful Git operations without corresponding tool evidence.

## 7. Repository language convention

English workflow documents are canonical unless an artifact explicitly says otherwise. Chinese `-zh.md` documents are translations and must remain semantically aligned. When changing a canonical workflow, update its Chinese translation in the same change where one exists.

## 8. Maintenance rule

When adding or changing a lifecycle stage, gate, agent role, or authorization boundary:
1. Update this canonical workflow first.
2. Update the affected stage-specific workflow and role definitions.
3. Update `AGENTS.md` only if its startup instructions or global constraints change.
4. Update the flowchart in this file when the lifecycle order changes.
5. Update the Chinese translation, including its flowchart.
6. Check README links and references for consistency.
7. When a design-quality gate changes, update `docs/ui-ux/ENGINEERING-STANDARD.md`, `docs/ui-ux/PROJECT-ADOPTION-CHECKLIST.md`, and every role and skill mirror under `.claude/`, `.cursor/`, `.codex/`, and `.agents/`.
8. Keep `docs/process/REPOSITORY-LAYOUT.md` aligned if layout guidance changes. Layout remains optional and is not a lifecycle stage.

Do not duplicate full stage procedures in `AGENTS.md`. Keep it as the mandatory entry point and global guardrail; this file is the single repository-wide lifecycle authority.
