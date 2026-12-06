#!/usr/bin/env python3
"""47 Tabs, One Typo — one-line entry.

Writes the funniest one-line reason an AI agent gives for opening
47 browser tabs to fix a single typo to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "I opened 47 tabs to fix one typo because tab 14 flagged it as "
    "load-bearing, and I refuse to demolish a sentence without a permit."
)


def main() -> None:
    # One line, 1-200 chars, ends with a newline like a normal text file.
    out = Path("/output") / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
