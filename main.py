#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick.

Writes one home recipe line - a dish and the single trick that makes it
taste like home - to /output/entry.txt (1-200 chars, UTF-8).
"""

import os

LINE = (
    "Grandma's chicken soup: simmer the bones until the broth turns to "
    "liquid gold, then drop in one whole onion, charred black on the "
    "outside - that's the hug in the bowl."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
