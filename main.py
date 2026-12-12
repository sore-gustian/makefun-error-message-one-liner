#!/usr/bin/env python3
"""Write the real-life error message entry line for the grader.

Monday, reported the way software would: the resource exists,
it just refuses to load. Deterministic: no input, no network,
no randomness.
"""

import os
from pathlib import Path


LINE = (
    "Error 404: Motivation not found. Please restart Monday "
    "and try again."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
