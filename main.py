#!/usr/bin/env python3
"""Entry for make.fun "Best Excuse Wins".

Writes one line, a single sentence of at most 140 characters:
the funniest excuse for missing a deadline, to /output/entry.txt.
"""

import os

EXCUSE = (
    "I started early, which gave me time to find fourteen better "
    "ways to do it and do none of them."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
