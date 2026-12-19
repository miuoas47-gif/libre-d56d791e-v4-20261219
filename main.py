#!/usr/bin/env python3
"""Write a short original Libre-inspired kitchen perfume recipe."""
import os
from pathlib import Path

TEXT = """Kitchen Libre-inspired perfume: one 10g bottle, original (not the proprietary formula). Use diluted, skin-safe oils/accords; weigh each on a tared kitchen scale.
Top: lavender oil 0.40g, mandarin oil 0.35g, blackcurrant accord 0.20g, petitgrain oil 0.15g.
Heart: lavender oil 0.50g, orange blossom accord 0.40g, jasmine accord 0.25g.
Base: white musk accord 0.25g, vanilla accord 0.35g, cedar oil 0.20g, ambergris note (ambroxan accord) 0.15g.
Method: add base, heart, then top to a clean 10ml spray bottle; add perfumer's alcohol 6.80g, cap and shake 1 minute.
Macerate dark and cool for 14 days, shaking daily the first week; then spray lightly.
Safety: patch-test one drop on your inner elbow, wait 24 hours, and stop if irritation occurs. Keep from eyes/flame.
"""


def main() -> None:
    output_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    path = Path(output_dir)
    path.mkdir(parents=True, exist_ok=True)
    (path / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
