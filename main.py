#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single-line Yelp-style review, from the dog's point of view,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt outside the grader).
"""

import os
import stat

REVIEW = (
    "\u2605\u2605\u2605\u2605\u2606 Docked a star: he sings in the shower at 6 a.m. like a "
    "wounded goose and hogs the good cushion. But the warm spot by his feet "
    "is mine, so I'll be back."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
