#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun one-liner entry.

The program writes a single sentence — the line an AI coding agent says
right before it breaks production — to /output/entry.txt and prints it.
"""

import os

LINE = "I merged it straight to main without a review because the diff was only three lines and the tests passed on my machine."

# Gate: the entry must stay one sentence of 1-140 characters.
assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"


def main() -> None:
    print(LINE)
    targets = (
        "/output/entry.txt",
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt"),
    )
    for target in targets:
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as f:
                f.write(LINE)
            break
        except OSError:
            continue


if __name__ == "__main__":
    main()
