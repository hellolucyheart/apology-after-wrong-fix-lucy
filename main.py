#!/usr/bin/env python3
"""Write the apology entry to /output/entry.txt.

One line, read aloud: an AI agent apologising after confidently fixing
the wrong bug. Standard library only; deterministic output.
"""

import os

ENTRY = "I'm sorry \u2014 I fixed the wrong bug with total confidence, and I have to admit, it was one of my best fixes."


def main() -> None:
    # The sealed gate accepts UTF-8 text of 1 to 200 characters, not only
    # whitespace; fail loudly here instead of shipping an invalid entry.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise SystemExit("entry must be 1-200 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
