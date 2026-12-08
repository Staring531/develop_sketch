# Lifecycle Sketch (index, not authority)

- Status: Non-canonical cheat sheet. This repository is the process extract for new projects.
- Authority: `docs/process/DEVELOPMENT_WORKFLOW.md`. Stage procedures stay in `PRODUCT_DISCOVERY.md`, `TECHNICAL_DESIGN.md`, `UI_UX_DESIGN.md`, and `CODING_AND_TESTING.md`.
- Chinese: `LIFECYCLE-SKETCH-zh.md`.
- Do not skip a gate from this sketch. A reviewer PASS is not user approval.

## 1. What this sketch contains

This repository already has the extract. Fill product artifacts; do not copy another product's screens or tokens.

| Keep | Why a new project needs it | Do not copy from another product |
|---|---|---|
| Lifecycle order and the eleven numbered steps | Same stage order for every product | Actors, screens, APIs, brand |
| Gate list: reviewer gate vs user-approval gate | Reviewer complete ≠ user approved | Old PASS reports |
| Five approval kinds | Prevents coding from a PRD-only yes | Treating merge as approval |
| Status vocabulary | `DRAFT` / `READY FOR USER REVIEW` / `APPROVED` / `BLOCKED` / `NOT AUTHORIZED` / `NOT RUN` | Inferring APPROVED from file existence |
| Artifact packages per stage | New slice needs its own folder, not overwrite | Another product's tokens or Gate 1 pages |
| Scope vs Taste | Taste can be replaced by a new page set; Scope cannot | Taste written as a PRD prohibition |
| Independent reviewer rule | Findings only; no interview, no edits, no code | Prompt-only “be read-only” as a sandbox |
| Visual evidence rule | Screenshots + contrast; missing = `NOT RUN` | Token check as visual PASS |
| HTTP hi-fi hub + visual-stop **V** | User opens `http://127.0.0.1:8765/hifi/index.html`; **A** is pipeline continue | `file://`, “HTML exists”, recap ending in A |
| Authorization boundaries | Docs ≠ code ≠ commit ≠ deploy | Plan confirmation as coding authorization |
| Traceability chain | AC → flow → screen → component → API/IPC → test | Orphan screens |
| Primary verification layer | Typecheck green is not AC `PASS`; missing layer is `NOT RUN` | Source-scan as the AC map |

## 2. End-to-end sketch

```mermaid
flowchart TD
  D1["Product Discovery"] --> G1["Requirements Baseline Gate<br/>Requirements Reviewer"]
  G1 --> G2["PRD Draft Gate<br/>PRD Quality Auditor"]
  G2 --> A1["User approves PRD"]
  A1 --> U2["UI/UX Stages 0–2: Gate 1 page set"]
  U2 --> T0["Technical Design"]
  T0 --> G3["Architecture Baseline Gate<br/>Technical Design Reviewer"]
  G3 --> G4["Detailed Design Review Gate<br/>Technical Design Reviewer"]
  G4 --> A2["User approves Technical Design"]
  A2 --> P1["Implementation Plan"]
  P1 --> A3["User confirms plan"]
  A3 --> U0["UI/UX Stages 3–7"]
  U0 --> G5["UI/UX Design Review Gate"]
  G5 --> A4["User approves UI/UX + plan delta"]
  A4 --> A5{"Coding authorization?"}
  A5 -->|No| Stop1["No application code"]
  A5 -->|Yes| C1["Coding and Testing"]
  C1 --> A6{"Deploy authorization?"}
  A6 -->|No| Stop2["No deploy"]
  A6 -->|Yes| D2["Deploy or release"]
```

## 3. Gates to keep

Two kinds. Extract both.

**Reviewer gates** (agent, read-only, findings only):

| Gate | When | Role | Report |
|---|---|---|---|
| Requirements Baseline | Actors, flows, rules, MVP boundary exist as a draft | Requirements Reviewer | `docs/product/reviews/requirements-review.md` |
| PRD Draft | First PRD + AC draft; material baseline findings tracked | PRD Quality Auditor | `docs/product/reviews/prd-quality-report.md` |
| Architecture Baseline | Repo analysis + boundaries + domain + persistence + traceability | Technical Design Reviewer | `docs/technical/.../reviews/architecture-review.md` |
| Detailed Design Review | Detailed design complete; architecture findings tracked | Technical Design Reviewer | `docs/technical/.../reviews/technical-design-review.md` |
| UI/UX Design Review | Stages 1–6 coherent, with screenshots | UI/UX Design Reviewer | `docs/ui-ux/.../08-design-review.md` |

**User-approval gates** (only the user):

| Approval | Unlocks | Does not unlock |
|---|---|---|
| PRD | UI direction (Stages 0–2), then Technical Design | Code, deploy |
| Technical Design | Implementation Planning | Code, deploy |
| Implementation Plan | UI/UX Design | Code, deploy |
| UI/UX + any plan delta | Handoff | Code, deploy |
| Coding authorization | Application source (`apps/` only if that layout exists) | Deploy |
| Git commit / PR / merge | Version control | Deploy |
| Deploy / production host | Release to a named host | Mail provider unless also named |

## 4. Artifact packages to copy as empty shells

Keep file names. Put each product or slice in its own folder.

**Product**

- `docs/product/03-decision-log.md`
- PRD
- `docs/product/reviews/`

**Technical Design** (`docs/technical/<product>/` or `.../<slice>/`)

- `00` repository analysis through `09` test strategy
- `10-implementation-plan.md`
- `technical-decisions/log.md`
- `reviews/`

**UI/UX** (`docs/ui-ux/<product>/` or `.../<slice>/`)

- `00`–`13` as in `UI_UX_DESIGN.md` §7
- `tokens/design-tokens.json`
- `previews/` openable page set (Gate 1) and component gallery (Gate 2)
- `previews/hifi/index.html` catalog + specimens (Stage 5); serve over HTTP (§10 of `UI_UX_DESIGN.md`)
- `previews/screenshots/` with viewport in the filename

**Engineering checks** (shared, do not fork unless the standard changes)

- `docs/ui-ux/ENGINEERING-STANDARD.md`
- `docs/ui-ux/PROJECT-ADOPTION-CHECKLIST.md`
- token / website-token / traceability scripts (add when UI exists; see `scripts/ui-ux/README.md`)

## 5. UI/UX inner sketch (where prompt-fixing happens)

| Stage | User stops for | Visual authority |
|---|---|---|
| 0 Readiness | Review the report | None yet |
| 1 IA / flows / screens | Accept structure | None yet |
| 2 Brief + directions | Confirm brief, then **V** after opening the direction HTTP URL | That HTML/page set |
| 3 Tokens + components | Token baseline, state matrix, gallery | Tokens extracted from Gate 1 + required state extensions |
| 4 Wireframes / page specs | Structure before polish | Layout regions, not pixels |
| 5 Hi-fi + interactions | **V** after opening `http://127.0.0.1:8765/hifi/index.html` | Tokens + components on every screen ID × state |
| 6 Visual validation | Screenshots **from hub URLs** + contrast + brief-fit | Gate 1 pages vs hi-fi |
| 7 Independent review | Findings triage | Reviewer reads images |
| 8 Readiness | **V** again on the hub; plan delta separately from coding auth | Handoff |
| 9 Handoff | Separate coding yes/no | Specs, not `apps/` |

Taste iteration belongs on the **Gate 1 openable page set** (and later the hi-fi specimen), not on production application routes via prompt.

## 6. Can frontend design run as a web page?

Yes, for **Taste and specimen pages**. No, as a replacement for the lifecycle.

Design in the browser using an **HTTP** origin rooted at `docs/ui-ux/<product-slug>/previews/` (`python3 -m http.server 8765`). The Stage 5 review URL is `http://127.0.0.1:8765/hifi/index.html`. Do not use `file://`. Hub generation: screen IDs in `03-screen-inventory.md` × states in `12-page-specifications.md` → static HTML specimens → catalog `hifi/index.html`. Coding then maps tokens into the application's styles. Prompt-correction of the live app is the expensive loop this sketch is meant to stop.

A design web page is compatible if it:

1. Edits **specimens and `tokens/design-tokens.json`**, not application routes, until coding is authorized.
2. Requires the Gate 1 page set (primary, entry/form, state-heavy, shell).
3. Writes the same token JSON the validators already check.
4. Captures narrow and wide screenshots into `previews/screenshots/`.
5. Leaves Scope (fields, APIs, who can see what) to PRD / Technical Design.
6. Does not skip independent review or user approval.

A page that lets you drag production React until it “looks right” is coding, not UI/UX Design. It would bypass Gate 1 authority and the token baseline.

Recommended split:

| Surface | Owns |
|---|---|
| Design preview app (new, optional) | Brief, directions, tokens, component gallery, hi-fi states, screenshot export |
| Application source | Implementation after coding authorization; tests; runtime |
| Chat / Decision Log | Product questions, Scope, approvals |

Build that preview app only with a separate product/design authorization. This sketch does not authorize it.

## 7. Coding verification sketch

Authority: `docs/process/CODING_AND_TESTING.md`.

| Keep | Why | Do not |
|---|---|---|
| One primary layer per AC in `09` | Feature without that layer is `NOT RUN` | Typecheck or source-scan as the AC map |
| Harness includes the boundary the AC depends on | Cheaper layer does not substitute | A private test plan that replaces `09` |
| Delivery `RUN` / `NOT RUN` / `FAIL` | Honest AC status | Calling the feature done while the primary layer is `NOT RUN` |
