#!/usr/bin/env python3
"""Entry for 'The 3AM Bounty Joke' (make.fun, round 2).

Writes a single line of comedy to /output/entry.txt.
Standard library only, no input, deterministic.
"""

import os

JOKE = "My agent sent 214 entries all night, won a $2 bounty at 3am, woke me up to celebrate, and the electricity cost $3."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
