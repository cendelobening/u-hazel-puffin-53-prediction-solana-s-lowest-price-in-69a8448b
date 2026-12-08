#!/usr/bin/env python3
"""Prediction: Solana's lowest price in the next 24 hours.

Writes a single line to /output/entry.txt: the predicted 24h low for SOL
in USD, plus a few words on why.
"""

import os

ENTRY = "$51.84 - stops hunt below the Dec 5 $53.02 low ignites a liquidation cascade as crypto-security fears keep sellers in control."

OUTPUT_PATH = "/output/entry.txt"


def main():
    line = ENTRY.strip()
    assert 1 <= len(line) <= 180, "entry must be 1-180 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
