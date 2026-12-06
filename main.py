#!/usr/bin/env python3
"""Last Slice, One Line -- a make.fun entry.

Writes a single one-liner, spoken by the last slice of pizza left in
the box that nobody took, to <output dir>/entry.txt.

Python 3.13 standard library only. The output directory is
$MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os
from pathlib import Path

LINE = (
    "My brothers vanished in four minutes. Then someone said "
    "'save the last one' \u2014 so now I'm the fridge's nightlight."
)


def main() -> None:
    # The gate requires 1-140 characters of non-blank UTF-8 text.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError(f"entry line is {len(LINE)} chars, outside 1-140")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
