#!/usr/bin/env python3
"""Write the one-line entry to entry.txt in the output directory."""

import sys
from pathlib import Path

LINE = (
    "Pushed a photo-backup fix Friday; by Sunday Grandma had liked 37 "
    "screenshots in the family album — including 'how to delete these.'"
)


def main() -> int:
    output_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")

    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be one line")

    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
