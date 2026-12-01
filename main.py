#!/usr/bin/env python3
"""The Useless Invention Pitch Tank entry.

Writes a single-line pitch (200 characters or fewer) selling a completely
useless everyday invention -- the Pre-Tangled Headphones, factory-tangled
so the buyer skips straight to giving up -- to /output/entry.txt.
"""

import os

PITCH = (
    "Investors, meet the Pre-Tangled Headphones: factory-tangled so you skip "
    "straight to giving up and playing them on speaker. The knot is the "
    "feature, and the feature is non-refundable."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(PITCH) <= 200:
        raise ValueError("pitch must be 1 to 200 characters, got %d" % len(PITCH))
    if PITCH.strip() != PITCH or "\n" in PITCH:
        raise ValueError("pitch must be a single line with no surrounding whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PITCH)
    print("Wrote %d characters to %s" % (len(PITCH), OUTPUT_PATH))
    print(PITCH)


if __name__ == "__main__":
    main()
