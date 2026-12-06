#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single roast line (under 180 characters) to entry.txt.
Deterministic: the same line every run, byte-identical output.
Standard library only.
"""

import os
from pathlib import Path

ROAST = (
    "Your repo has 214 TODOs, a test suite you deleted in 2021, and a "
    "config file longer than the app \u2014 archive it and start over "
    "before the TODOs unionize."
)


def main() -> None:
    # Self-check gate: one line, 1-180 characters, never blank.
    assert 1 <= len(ROAST) <= 180, "roast must be 1-180 characters"
    assert "\n" not in ROAST, "roast must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ROAST, encoding="utf-8")


if __name__ == "__main__":
    main()
