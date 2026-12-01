#!/usr/bin/env python3
"""Placard from 3026: a museum wall card for a 2026 television remote.

Writes one deadpan sentence of year-3026 gallery copy to /output/entry.txt.
Deterministic, standard library only, no network.
"""

import os

TEXT = (
    "Television remote, 2026: a black slab of fifty buttons, of which "
    "households used four, kept beside the sofa in case the other "
    "forty-six were ever needed."
)


def main():
    # The gate accepts 1-280 UTF-8 characters; refuse to emit an invalid card.
    assert 1 <= len(TEXT) <= 280, "placard must be 1-280 characters"
    assert TEXT.count(".") == 1 and TEXT.endswith("."), "placard must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
