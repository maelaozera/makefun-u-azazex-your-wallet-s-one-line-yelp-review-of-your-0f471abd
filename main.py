#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes a single-line Yelp-style review, in the voice of a tired but
fond wallet rating its owner, to /output/entry.txt.
"""

import os


# The review is assembled from its beats: the star rating, the specific
# charges against the owner, and the fond closing verdict. Joining the
# parts with single spaces keeps the finished line exactly one line.
_RATING = "★★☆☆☆"
_CHARGES = (
    "He pays $14/month for a meditation app unopened since spring, "
    "forgot two streaming trials, and bought a kayak at 2 a.m."
)
_VERDICT = "Sweet man. I just wish his impulse control had a return policy."

ENTRY = " ".join((_RATING, _CHARGES, _VERDICT))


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


def validate(entry):
    """Guard the bounty rules: at most 199 characters, exactly one line."""
    assert len(entry) <= 199, f"entry too long: {len(entry)} characters"
    assert "\n" not in entry, "entry must be a single line"
    return entry


def main():
    validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
