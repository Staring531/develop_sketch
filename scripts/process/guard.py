#!/usr/bin/env python3
"""Claude Code PreToolUse hook: no source writes before the user authorizes coding.

Exit 0 allows, exit 2 blocks. Covers file tools only, not shell commands.
"""
import json
import os
import sys
from pathlib import Path

MARKER = ".process/coding-authorized"
# Never writable by the agent: they control the guard itself.
PROTECTED = (".process/", ".claude/settings", "scripts/process/")


def decide(root: Path, target: str) -> str | None:
    """Return the reason to block, or None to allow."""
    root = root.resolve()
    path = Path(target)
    path = (path if path.is_absolute() else root / path).resolve()
    if not path.is_relative_to(root):
        return None
    rel = path.relative_to(root).as_posix()
    low = rel.lower()  # macOS file systems ignore case by default
    if low.startswith(PROTECTED):
        return f"{rel} controls the process guard; only the user changes it."
    if low.startswith("docs/") or ("/" not in low and low.endswith(".md")):
        return None
    if (root / MARKER).is_file():
        return None
    return f"{rel}: coding is NOT AUTHORIZED. Ask the user to create {MARKER}."


def main() -> int:
    try:
        event = json.load(sys.stdin)
        args = event["tool_input"]
        target = args.get("file_path") or args.get("notebook_path")
        if not target:
            raise KeyError("file_path")
        root = Path(os.environ.get("CLAUDE_PROJECT_DIR") or event["cwd"])
        reason = decide(root, target)
    except Exception as exc:  # fail closed
        reason = f"process guard could not evaluate this write: {exc!r}"
    if reason:
        print(reason, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
