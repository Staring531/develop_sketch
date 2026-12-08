# Coding and Testing Workflow

> Version: 1.1.0  
> Status: Active workflow definition  
> Scope: Implementation after separate coding authorization. Not a product, design, or deploy stage.

## Purpose and activation

Implement only the approved PRD, Technical Design, Implementation Plan, and UI/UX package. Activate after the user separately authorizes application code. Approval of those artifacts is not this authorization.

This file is the stage procedure for lifecycle steps 10–11. It defines **how verification is owned and reported**. It does not prescribe stacks, frameworks, or a product’s test cases. Those belong in that product’s `09-test-strategy.md` and implementation plan.

## Non-negotiable principles

1. Each acceptance criterion has **exactly one primary verification layer**, named in `docs/technical/<product-slug>/09-test-strategy.md`. The task that claims the AC implements that layer. Skipping it and calling the work done is a process failure.
2. Prove behavior at the boundary the AC depends on. A cheaper check in a different layer does not substitute.
3. Typecheck, lint, formatting, and source scans are **auxiliary**. They never establish an AC. Missing the named primary layer is `NOT RUN`, not `PASS`.
4. If `09` is missing, still `DRAFT` with no AC-to-layer map, or maps an AC only to auxiliary checks, **stop**. That is a Technical Design defect. Do not invent a private test plan that replaces `09`.
5. Automated layers named in `09` are implemented with the feature, including CI for those layers. They are not a pre-coding gate and not optional after coding starts.
6. Do not add product behavior to make testing easier. Do not deploy without separate authorization.
7. Do not claim tests, runtime validation, or AC `PASS` without tool evidence.

## Operating model

The primary coding session is the sole user-facing orchestrator. It implements approved scope, runs the layers `09` named, and reports `RUN` / `NOT RUN` / `FAIL` per affected AC.

There is no extra independent reviewer for every code change. Step 11 is delivery reporting against AC and `09`, not a new requirements gate.

Do not edit the approved PRD, Technical Design contracts, or UI/UX Scope from this stage. If implementation finds a missing contract, record a proposed delta and route it through the owning stage and the user.

## Relationship to `09` and the implementation plan

| Artifact | Owns | This stage must |
|---|---|---|
| PRD AC list | What must be true | Not invent or drop AC |
| `09-test-strategy.md` | Primary layer per AC; what is out of automation | Implement those layers; label skips `NOT RUN` |
| `10-implementation-plan.md` | Task order; which task owns which AC | Not mark a feature task done until its AC primary layer is `RUN` |
| This file | Ownership, evidence vocabulary, done meaning | Not add product-specific test cases |

A later coverage epic may add remaining cases. It must not be the only owner of a primary layer for ACs whose feature tasks are already marked done.

## Layer catalog

`09` picks one primary layer per AC. Tools come from the approved stack, not from this file.

| Layer | Proves |
|---|---|
| **Domain / unit** | Pure rules with no I/O |
| **Contract / integration** | Process API (HTTP, RPC, IPC, CLI, …) against the real adapters the AC depends on (store, files, clock, …) |
| **UI interaction** | Client state after a user action |
| **Schema / migrate** | Migrations and named cutover/fixture paths |
| **Out of automation** | Items `09` excluded; still `NOT RUN` until executed and recorded |

Other layers may be secondary. Auxiliary checks (typecheck, lint, ban-list scans) are listed separately in `09` and are never a primary layer.

## Definition of done

A behavior change is done only when:

1. It matches the approved PRD and Technical Design.
2. Every AC the task claims has its primary layer `RUN` with evidence.
3. Auxiliary checks that exist in the repository were run.
4. Delivery lists `RUN` / `NOT RUN` / `FAIL` per affected AC. `NOT RUN` needs a reason; it is not `PASS`.

## Implementation review and delivery (step 11)

Before asking for review, commit, or deploy authorization, report:

| AC | Primary layer (`09`) | Result | Evidence |
|---|---|---|---|
| (id) | (layer name) | `RUN` `PASS` / `RUN` `FAIL` / `NOT RUN` | command and output, or reason |

Also report: files changed; user decisions vs assumptions; remaining `NOT RUN`; material actions not taken (no commit, no deploy).

Deploy and release remain separately authorized.

## Session startup

1. Confirm coding is explicitly authorized. Do not assume deploy authorization.
2. Read this file, `09-test-strategy.md`, the confirmed plan, and the ACs for the requested work.
3. If the primary layer for those ACs does not exist, it is in scope for **this** task unless the user records a deviation.
4. After the change, run the primary layer and the repository’s auxiliary checks. Report actual results.
