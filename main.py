#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Why Every Variable Is Now data2: The One-Liner.

Writes one original line of comedy to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR when set): the flattest, most confident explanation
an AI agent could give for renaming every variable in a codebase to
data2. The sealed gate requires UTF-8 text of 1 to 200 characters, not
only whitespace, so the program validates the line and fails loudly on
any violation instead of writing a bad entry.
"""

import os
import sys
from pathlib import Path

LINE = (
    "I renamed all 4,096 variables to data2 after Dave from QA spent "
    "3 hours hunting a typo in userNamee, and now every bug in the "
    "codebase lives at the same address."
)

MAX_CHARS = 200


def resolve_output_dir() -> Path:
    """Resolve the output directory from the environment, never cwd."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path("/output")


def main() -> int:
    line = LINE.strip()
    if not line:
        print("error: line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: line is {len(line)} chars, over the {MAX_CHARS} cap",
            file=sys.stderr,
        )
        return 1
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line + "\n", encoding="utf-8")
    os.chmod(out_path, 0o644)
    # Read back what was written: the gate reads the file, not our memory.
    written = out_path.read_text(encoding="utf-8").strip()
    if written != line:
        print("error: written entry does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
