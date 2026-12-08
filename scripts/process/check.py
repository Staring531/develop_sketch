#!/usr/bin/env python3
"""Repository process checks. `--sync` copies shared skills to their mirrors first."""
import re
import shutil
import sys
from pathlib import Path

LAYERS = {"domain/unit", "contract/integration", "ui-interaction", "schema/migration", "not-automated"}
AC = re.compile(r"\bAC-\d+\b")


def mirrors(root: Path, sync: bool) -> list[str]:
    errors = []
    for source in sorted((root / ".agents/skills").glob("*/SKILL.md")):
        copy = root / ".claude/skills" / source.parent.name / "SKILL.md"
        if sync:
            copy.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, copy)
        if not copy.is_file() or copy.read_bytes() != source.read_bytes():
            errors.append(f"skill mirror drift: {copy.relative_to(root)} (run check.py --sync)")
    return errors


def profile_value(profile: str, field: str, default: str) -> str:
    match = re.search(rf"(?m)^\| {re.escape(field)} \|([^|]*)\|", profile)
    value = match.group(1).strip().strip("`") if match else ""
    return value or default


def traceability(root: Path) -> list[str]:
    profile_path = root / "docs/product/PROJECT-PROFILE.md"
    profile = profile_path.read_text(encoding="utf-8") if profile_path.is_file() else ""
    prd = root / profile_value(profile, "PRD path", "docs/product/04-prd.md")
    wanted = set(AC.findall(prd.read_text(encoding="utf-8"))) if prd.is_file() else set()
    slug = profile_value(profile, "Directory slug (`<product-slug>`)", "")
    strategy = root / "docs/technical" / slug / "09-test-strategy.md"
    # Technical Design has not written 09 yet: nothing to compare.
    if not slug or not strategy.is_file():
        return []
    if not wanted:
        return [f"{strategy.relative_to(root)} exists but the PRD has no AC-001 style IDs"]
    mapped: dict[str, list[str]] = {}
    for row in strategy.read_text(encoding="utf-8").splitlines():
        cells = [c.strip().strip("`") for c in row.strip().strip("|").split("|")]
        if row.lstrip().startswith("|") and len(cells) > 1 and AC.fullmatch(cells[0]):
            mapped.setdefault(cells[0], []).append(cells[1].lower())
    errors = []
    for ac in sorted(wanted | set(mapped)):
        layers = mapped.get(ac, [])
        if ac not in wanted:
            errors.append(f"{ac}: in 09 but not in the PRD")
        elif len(layers) != 1 or layers[0] not in LAYERS:
            errors.append(f"{ac}: needs exactly one primary layer from {sorted(LAYERS)}, got {layers}")
    return errors


def run(root: Path, sync: bool = False) -> list[str]:
    return mirrors(root, sync) + traceability(root)


if __name__ == "__main__":
    problems = run(Path(__file__).resolve().parents[2], "--sync" in sys.argv)
    print("\n".join(problems) or "process checks passed")
    sys.exit(1 if problems else 0)
