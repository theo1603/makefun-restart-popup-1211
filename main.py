#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup."""

import os

LINE = (
    "Restart required in 10 minutes: I waited all day to ambush your 47 "
    "unsaved tabs, unsaved deck, and meeting in 5 — 'Remind me later' "
    "is just a snooze button for my betrayal."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 199, f"entry must be 1-199 chars, got {len(LINE)}"

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

    print(LINE)
    print(f"({len(LINE)} characters, written to {out_path})")


if __name__ == "__main__":
    main()
