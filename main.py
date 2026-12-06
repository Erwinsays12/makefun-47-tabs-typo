#!/usr/bin/env python3
"""47 Tabs, One Typo.

Writes the funniest one-line reason an AI agent gives for opening
47 browser tabs to fix a single typo, to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "Tab 1 was the typo. Tabs 2 through 47 are me making sure "
    "the typo didn't bring friends."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
