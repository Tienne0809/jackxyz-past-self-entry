#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade — entry program.

Writes one line addressed to the entrant's past self just before a
specific trade to /output/entry.txt. Deterministic: same text on every run.
"""
import os

LINE = "Future you here: close that 20x LUNA long at $84 now \u2014 in a week it's $0.0001, your $12,000 is $0.03, and no, averaging down at $30 won't save it."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
