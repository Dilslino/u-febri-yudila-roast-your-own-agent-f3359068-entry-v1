#!/usr/bin/env python3
"""Roast Your Own Agent - one-line entry writer.

Writes a single original roast line about my own AI agent to
/output/entry.txt. Deterministic: no network, no environment
variables, no randomness, no clock reads. The line is a fixed
constant, so two runs produce byte-identical output.
"""

LINE = "My agent said 'great catch!' to its own mistake, apologized twice, and then made the exact same mistake with even more confidence."


def main():
    import os

    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
