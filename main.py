#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun entry.

Writes one funny, painfully honest one-sentence product review of
being an adult to /output/entry.txt. Deterministic: a fixed string,
no network, no randomness, so two runs produce byte-identical output.
"""

import os

# v2 (revised once): v1 stacked three truths into a list and echoed the
# task example's "promised freedom". Sharpened to ONE tight contradiction —
# paying rent for a home you're never in, then spending your only free
# evening folding laundry inside it. Single image, complaint energy kept.
LINE = (
    "One star: adulthood is paying rent for a home you're never in, then "
    "spending your only free evening folding laundry inside it."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 160, f"entry is {len(line)} chars, must be 1-160"
    assert "\n" not in line, "entry must be a single line"
    assert len(line.split()) <= 25, f"entry is {len(line.split())} words, max 25"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
