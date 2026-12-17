#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing.

Brief: one funny line, at most 280 characters, the excuse your
umbrella gave for vanishing when it rained, in the umbrella's own
voice - borrowed forever, fear of wind, broken ribs, puddle envy.
Hand-written 2026-12-17; length verified locally (189 chars).
"""
import os
from pathlib import Path

TEXT = (
    "In my defence, I did not vanish - I was 'borrowed forever' "
    "by a stranger in a taxi, and frankly, after years of being "
    "opened indoors and blamed for bad luck, the rain felt like "
    "a promotion."
)


def main():
    assert len(TEXT) <= 280, len(TEXT)
    assert "\n" not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)  # borrowed forever


if __name__ == "__main__":
    main()
