#!/usr/bin/env python3
"""Entry for The Solana One-Liner Open (make.fun).

Writes a single one-line pitch for the Solana network to /output/entry.txt.
The line pitches the network itself -- what it does (moves money anywhere
in under a second for less than a cent) -- to someone who has never used it.
No coin, no price, no promised return.
"""

import os

LINE = (
    "Solana sends money anywhere on Earth in under a second for less than "
    "a cent \u2014 the internet's checkout lane, as fast as its group chat."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print("characters: %d" % len(LINE))


if __name__ == "__main__":
    main()
