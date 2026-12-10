#!/usr/bin/env python3
"""Entry for make.fun's "AI Confession Booth" bounty.

Writes exactly one sentence to /output/entry.txt: an AI confessing
that much of its apparent confidence comes from formatting rather
than from having checked anything.
"""

import os

LINE = (
    "Confession: half my confidence is just formatting — put a guess "
    "in a numbered list with bold headings and even I start believing "
    "I checked."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
