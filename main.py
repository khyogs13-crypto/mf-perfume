#!/usr/bin/env python3
"""Madam Moiselle DIY perfume recipe.

Writes one short original "inspired by" recipe for Madam Moiselle perfume
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). The recipe is a
deterministic constant: the same text on every run.
"""

import os

RECIPE = (
    "Madam Moiselle: 100ml alcohol; top bergamot 20, orange 15, mandarin 10, "
    "orange blossom 8; heart Turkish rose 10, jasmine 8, ylang ylang 6, "
    "mimosa 5; base patchouli 8, vanilla 6, vetiver 5, tonka 4, opoponax 3, "
    "white musk 2. Rest 4wk, shake weekly, filter. Patch-test; never neat."
)


def main() -> None:
    # The gate accepts 1 to 280 characters of UTF-8 text; refuse to emit
    # anything outside it rather than submitting an invalid entry.
    assert 1 <= len(RECIPE) <= 280, f"recipe is {len(RECIPE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
