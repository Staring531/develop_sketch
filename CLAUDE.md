# Claude Code overlay

Follow root `AGENTS.md` and `docs/process/DEVELOPMENT_WORKFLOW.md`. Do not restate or fork those rules here. Chinese workflow: `docs/process/DEVELOPMENT_WORKFLOW-zh.md`.

This file only names Claude Code skills and agents. Stage procedures stay in the process documents.

## Product Discovery

Canonical: `docs/process/PRODUCT_DISCOVERY.md`

- Skill: `.claude/skills/product-interview`
- Requirements Baseline Gate → `.claude/agents/requirements-reviewer.md`
- PRD Draft Gate → `.claude/agents/prd-quality-auditor.md`

## Technical Design

Canonical: `docs/process/TECHNICAL_DESIGN.md`

- Skill: `.claude/skills/technical-design`
- Architecture Baseline Gate and Detailed Design Review Gate → `.claude/agents/technical-design-reviewer.md` (Read, Grep, Glob only)
- After explicit Technical Design approval → `.claude/agents/implementation-planner.md`

## UI/UX Design

Canonical: `docs/process/UI_UX_DESIGN.md`

- Skill: `.claude/skills/ui-ux-design`
- Design Review Gate → `.claude/agents/ui-ux-design-reviewer.md` (Read, Grep, Glob only)

## Coding & Testing

Canonical: `docs/process/CODING_AND_TESTING.md`

- Skill: `.claude/skills/coding-and-testing`
- No extra reviewer role. Delivery reports `RUN` / `NOT RUN` / `FAIL` per AC at the primary layer named in `09-test-strategy.md`.

Reviewers return findings only. They do not interview the user, edit canonical documents, or write application code. If native delegation is unavailable, disclose it and label any self-check as fallback, not independent review.
