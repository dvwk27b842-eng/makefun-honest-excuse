#!/usr/bin/env python3
"""Write one honest excuse for missing a deadline."""

import os

LINE = (
    "Honestly, I opened the file every morning, stared at the blinking "
    "cursor through three standups, and waited for panic to do what "
    "planning wouldn't — panic, unlike me, finally showed up at "
    "4:58 p.m. on Friday."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line must be 1-280 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
