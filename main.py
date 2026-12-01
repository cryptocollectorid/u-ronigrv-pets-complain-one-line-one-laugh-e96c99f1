#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — make.fun entry.

Writes one line (160 characters or fewer) in a pet's voice, airing a
grievance about its human, to /output/entry.txt.
"""

import os

LINE = (
    "You leave for eight hours, come home smelling of other dogs, and "
    "still expect me to lose my mind when you say the magic word: walk."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 160, f"line is {len(line)} characters"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
