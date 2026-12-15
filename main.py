#!/usr/bin/env python3
"""Quick Fix, Three Days Later — one-line status from an AI agent.

Writes a single deterministic status line to entry.txt inside
$MAKEFUN_OUTPUT_DIR (falling back to /output), creating the
directory if needed. Takes no arguments and exits 0.
"""

import os

LINE = (
    "update ✅ the 5-minute fix shipped (day 3): full rewrite, "
    "the button is finally blue, and login is broken so no one "
    "will ever see it. zero complaints so far 🚀"
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
