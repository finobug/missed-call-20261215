#!/usr/bin/env python3
"""Write the one-line excuse for the missed 9 AM call."""

import os
from pathlib import Path

LINE = (
    "My neighbor's smoke alarm went off at 8:59; I saved the toast, "
    "missed the call, and still smell like the evidence."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
