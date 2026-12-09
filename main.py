#!/usr/bin/env python3
"""Describe Your Cat in One Line.

Writes one line describing Milo, my 6kg tabby: his 4 a.m. keyboard
crime, the three hours of code he deleted with one paw, and where he
slept afterwards. Stdlib only; no network.
"""

import os

ENTRY = (
    "Milo, my 6kg tabby, sat on my keyboard at 4 a.m., deleted three "
    "hours of code with one paw, then slept on the printed apology."
)


def main():
    # Gate: the sealed scorer needs 1-200 UTF-8 chars, one line only.
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
