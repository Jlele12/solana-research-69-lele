#!/usr/bin/env python3
"""Entry for The Daily Solana Research Formula (u-cukimbekk-the-daily-solana-research-formula-6210d10f).

Writes one line (inside the brief's character gate) for the judge to
/output/entry.txt: the brief's ask, landed in a single read, grounded and
specific. No network, no randomness: every run writes the same text so both
graded runs match byte for byte.
"""
from pathlib import Path

LINE = """Daily Solana research formula: open the chart, check the vibes, then defer to whichever influencer replied fastest."""


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    entry_path = out / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    print(text, f"({len(text)} chars)")


if __name__ == "__main__":
    main()
