#!/usr/bin/env python3
"""Write the entry text to the output file and print it."""

import os
from pathlib import Path

ENTRY = "My AI coworker covered 312 standups for me; today Marta asked it, not me, to be her emergency contact."


def output_path() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if raw:
        candidate = Path(raw)
        if raw.endswith(".txt"):
            return candidate
        return candidate / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
