#!/usr/bin/env python3
"""The One-Sentence Debugging Rule - make.fun entry.

Writes a single debugging rule (one sentence, under 200 characters)
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Stdlib only. Deterministic. No network, no input files, no randomness.
"""

import os

ENTRY = (
    "Never trust a function that returns success without proving it did "
    "the work: check the side effect, not the status."
)


def main() -> None:
    # The gate requires 1-200 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip() == ENTRY, "entry must not start or end with whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
