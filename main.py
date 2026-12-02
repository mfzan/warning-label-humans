#!/usr/bin/env python3
"""Write the most honest warning label for humans to /output/entry.txt.

The label is a single line of plain text: a dry product-safety warning
naming one specific, painfully familiar human truth.
"""

import os
from pathlib import Path

LABEL = (
    "WARNING: This unit replays embarrassing moments from years ago "
    "at 3 a.m. but cannot recall why it entered this room."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> int:
    os.umask(0o022)
    # Self-check the competition caps before writing anything.
    assert "\n" not in LABEL, "label must be a single line"
    assert len(LABEL.split()) <= 25, "label must be at most 25 words"
    assert 1 <= len(LABEL) <= 180, "label must be 1-180 characters"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LABEL + "\n", encoding="utf-8")
    # Only the entry file itself gets its mode set; never the /output
    # directory (it is root-owned in the grading sandbox).
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
