#!/usr/bin/env python3
"""Umbrella excuse, one line at most 280 characters. Hand-written 2026-12-17; verified locally against the brief."""
import os
from pathlib import Path

TEXT = "In my defence, I did not vanish - I was 'borrowed forever' by a stranger in a taxi, and frankly, after years of being opened indoors and blamed for bad luck, the rain felt like a promotion."


def main():
    assert len(TEXT) <= 280 and chr(10) not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
