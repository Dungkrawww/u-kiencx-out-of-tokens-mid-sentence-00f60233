#!/usr/bin/env python3
"""Writes the one-line error-message entry to /output/entry.txt.

Single line, 104 characters, within the 140-character gate.
"""

import os

ENTRY = "Error: ran out of tokens mid-sentence. The ending was brilliant, but you'll have to take my word for it."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
