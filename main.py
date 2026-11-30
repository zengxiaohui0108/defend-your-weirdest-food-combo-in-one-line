#!/usr/bin/env python3
"""Defend your weirdest food combo in one line — make.fun entry."""

from pathlib import Path

ENTRY = "Peanut butter and pickles: salty, sweet, crunchy — it's not a cry for help, it's a sandwich with range."


def save_entry(path: str = "/output/entry.txt") -> None:
    """Save the defence where the runner can read it."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")


def main() -> None:
    print(ENTRY)
    try:
        save_entry()
    except OSError:
        pass


if __name__ == "__main__":
    main()
