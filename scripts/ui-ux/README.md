# UI/UX check scripts

**Do not copy another product's `scripts/ui-ux/*.mjs` into this sketch.** Those files hard-code that product's token JSON, CSS, and `apps/` paths.

## When they are not needed

Clone time, Product Discovery, Technical Design, and UI/UX specimen work do not need executable validators. An empty `scripts/ui-ux/` plus this README is correct. Adoption-checklist gates that depend on scripts stay `NOT RUN`.

## When they are required

`docs/ui-ux/ENGINEERING-STANDARD.md` requires token and traceability checks once this project has a user-facing UI **and** a canonical token source. Add project-local scripts before UI implementation is authorized, and wire them into CI when CI exists.

Typical set, after paths are known:

| Script | Job |
|---|---|
| Token generate or sync check | Canonical JSON → runtime artifact, or prove they match |
| Token validate | Alias cycles, duplicates, unresolved references |
| Traceability validate | Registry schema, IDs, source/test paths |

Read the token path, CSS/runtime path, and registry path from `docs/product/PROJECT-PROFILE.md` and `docs/ui-ux/ENGINEERING-STANDARD.md` section 8. Do not assume `apps/desktop` or `apps/website`.

A product with no UI never needs these scripts.
