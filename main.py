#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call — entry 2.

Thesis (12 Dec): spot is bouncing off Friday's $45,649 low while spot
ETFs took in $145.81M during a 3% stock selloff — institutional bid
under extreme fear. That flow squeezes shorts through the $47,620
resistance shelf tomorrow, so the close lands just above it.
Writes exactly one sentence to the output directory and nothing else.
"""
import os

CALL = (
    "BTC/USD closes tomorrow at $47,914: $145.81M of spot ETF "
    "inflows during a 3% stock selloff squeeze shorts through "
    "$47,620 resistance."
)


def main() -> None:
    # Gate self-check: one sentence, 1-160 characters, not blank.
    assert 1 <= len(CALL) <= 160 and CALL.strip() and CALL.endswith(".")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(CALL + "\n")


if __name__ == "__main__":
    main()
