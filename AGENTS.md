# Agent Entry Point and Engineering Guardrails

## Mandatory workflow startup
**Before any repository task, read `docs/process/DEVELOPMENT_WORKFLOW.md` §1 and §1A and decide the change tier.** A small change (§1A) follows the short path there. Everything else requires reading that file in full. It is the single source of truth for the development lifecycle, stage order, approval gates, agent responsibilities, scope boundaries, and authorization rules. Chinese reference: `docs/process/DEVELOPMENT_WORKFLOW-zh.md`.

For the full lifecycle, then:
1. Identify the user's requested outcome and explicitly authorized actions.
2. Read `docs/product/PROJECT-PROFILE.md`. If product name or slug is empty, do not invent them.
3. Determine the current lifecycle stage from documented user approvals and canonical artifacts.
4. Read the relevant stage workflow in full: `docs/process/PRODUCT_DISCOVERY.md`, `docs/process/TECHNICAL_DESIGN.md`, `docs/process/UI_UX_DESIGN.md`, or `docs/process/CODING_AND_TESTING.md`.
5. Read applicable PRD, decision log, review reports, technical/design artifacts, and app/package documentation.
6. State missing prerequisites or ambiguous approvals; do not advance stages by assumption.
7. Execute only the requested work at the current authorized stage.

The lifecycle flowchart is in `docs/process/DEVELOPMENT_WORKFLOW.md`. Follow that file for binding rules. Do not duplicate stage procedures here; update the canonical workflow first.

This repository is a process sketch. A new project starts at Product Discovery unless the user has already recorded an approval in this repository's artifacts. File existence is not approval.

## Global engineering and safety rules
- Infer the repository layout from `docs/product/PROJECT-PROFILE.md` and the files that actually exist. Do not assume a TypeScript monorepo, pnpm workspaces, Electron, React, or an `apps/` directory.
- Do not invent product requirements, domain entities, or business workflows. Preserve approved scope. Product exclusions come only from this product's approved PRD.
- Never commit secrets, credentials, private keys, tokens, or real customer data.
- Do not access production systems or credentials.
- Do not deploy, publish releases, modify cloud resources, or change repository permissions without explicit authorization.
- Do not delete repositories, branches, or user data.
- Create a focused branch from latest main. Never push directly to main or force-push.
- Keep commits small and descriptive. Open a PR with context and verification results.
- Do not merge your own PR unless explicitly instructed.
- When the project uses TypeScript, enable strict mode, avoid `any`, and validate untrusted input at boundaries. When it does not, follow the language's equivalent strictness; do not introduce TypeScript solely because this file mentions it.
- Prefer simple, maintainable designs. Keep application boundaries clear.
- Add/update tests for behavior changes at the primary layer named in `09-test-strategy.md` (`docs/process/CODING_AND_TESTING.md`). Typecheck and source scans are not AC evidence. Update docs and environment examples when configuration changes.
- Do not silently change public APIs or persistence contracts.
- Run formatting, type checking, linting, unit tests, and build where those tools exist. Report checks that could not be run; never claim a check passed without output.

## Tooling and skill locations
- Shared Codex-compatible skills: `.agents/skills/`
- Claude workflows: `.claude/skills/`
- Tool-specific agent definitions: `.cursor/agents/`, `.claude/agents/`, and `.codex/agents/`
- `.agents/skills/` is the source for shared skills. After editing one, run `python3 scripts/process/check.py --sync`; do not edit the `.claude/skills/` copy.
- Skills define reusable procedures; they are not automatically isolated subagents.
- Reviewer roles require real native delegation and tool-level read-only controls where available. Prompt-only restrictions are not a security sandbox.

## Tool-specific overlays
- Claude Code reads `CLAUDE.md`. That file must point to this file and add only Claude skill/agent paths. Do not copy these guardrails into `CLAUDE.md`.
- Cursor uses this file plus `.cursor/rules/` and `.cursor/agents/`.
- Codex uses this file plus `.agents/skills/` and `.codex/agents/`.
