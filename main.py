#!/usr/bin/env python3
"""Write the one-line smart-fridge group-chat message for make.fun."""

import os
from pathlib import Path

LINE = (
    "Fourth visit at 2 AM, took nothing, just moved the pickles one inch "
    "left \u2014 family, I'm not a fridge, I'm his loading screen."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
