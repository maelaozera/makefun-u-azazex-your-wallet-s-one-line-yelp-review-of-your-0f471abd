#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes a single-line Yelp-style review, in the voice of a tired but
fond wallet rating its owner, to /output/entry.txt.
"""

import os


ENTRY = (
    "★★☆☆☆ He pays $14/month for a meditation app unopened since spring, "
    "forgot two streaming trials, and bought a kayak at 2 a.m. "
    "Sweet man. I just wish his impulse control had a return policy."
)


def output_path():
    """Prefer /output/entry.txt; fall back to ./output/entry.txt locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return os.path.join("/output", "entry.txt")
    except OSError:
        local_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(local_dir, exist_ok=True)
        return os.path.join(local_dir, "entry.txt")


def main():
    assert len(ENTRY) <= 199, f"entry too long: {len(ENTRY)} characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
