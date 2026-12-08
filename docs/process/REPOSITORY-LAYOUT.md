# Optional repository layout

> Status: guidance, not a required stage  
> Authority: `docs/process/TECHNICAL_DESIGN.md` still inspects the real tree and the approved PRD before choosing a layout.

This sketch does not create application source. Layout is a Technical Design choice after PRD approval.

## Default for a single deployable

Keep one application at the repository root, or one folder such as `src/` or `apps/<name>/`, with whatever package manager the design names. Do not add a workspace for a single process.

## Optional: pnpm workspace monorepo

Use this only when the approved product has **more than one deployable surface** that should share libraries (for example a website, an API, and a desktop app).

Industry name: **pnpm workspaces** in an **`apps/` + `packages/` monorepo**. It is not Turborepo or Nx unless those tools are separately chosen.

Minimal shape:

```text
pnpm-workspace.yaml    # packages: ["apps/*", "packages/*"]
package.json            # packageManager: pnpm@..., scripts via pnpm -r / --filter
apps/<surface>/         # deployable applications
packages/<lib>/         # shared libraries
```

Do not copy another product's `apps/desktop`, `apps/website`, or Electron dependencies into a new project.

## What this sketch never assumes

- TypeScript
- React or Electron
- pnpm
- An `apps/` directory
- A previous product's exclusions or screens
