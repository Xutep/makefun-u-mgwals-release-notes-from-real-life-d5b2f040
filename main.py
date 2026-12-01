#!/usr/bin/env python3
"""Release Notes From Real Life.

Writes one brutally honest changelog line for an everyday habit to
/output/entry.txt. Deterministic, stdlib only: the line is a constant,
so every run produces byte-identical output.
"""

import os

ENTRY = (
    "v1.4.2 \u2014 Fixed: 'just one more episode' now correctly ends "
    "at 02:47. Sleep schedule remains unpatched since 2019."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1-160")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
