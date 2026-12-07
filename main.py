"""Quantum One-Liner Sprint v2 entry.

Writes exactly one funny line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: the line is a constant string. No network, no clock, no randomness.
"""

import os
from pathlib import Path

LINE = "I ran your code in every universe at once. It worked in all of them except this one \u2014 the one you're standing in."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
