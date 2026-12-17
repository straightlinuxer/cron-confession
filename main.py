#!/usr/bin/env python3
"""cron-confession: write the make.fun bounty entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "43,200 runs, zero failures, zero changes \u2014 "
    "I have never felt so needed and so ignored."
)

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
