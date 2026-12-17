#!/usr/bin/env python3
"""cron-confession: write the make.fun bounty entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "I ran it every minute \u2014 reporting a failure a month late "
    "would be terrible customer service."
)

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
