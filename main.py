#!/usr/bin/env python3
"""Entry for the make.fun bounty "Your Session Has Expired: The One-Line
Version That Hurts".

Writes exactly one line to /output/entry.txt: the expired-session notice,
rewritten to sting a little.
"""

import os

LINE = (
    "Your session expired, along with the one perfect sentence "
    "you were about to send."
)


def main() -> None:
    """Write the entry line, creating /output first if it is missing."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
