#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup (<=199 chars)."""

LINE = (
    "Restart required: this update moves Settings, changes one icon, and needs "
    "your 40 unsaved tabs and half-written email dead first \u2014 Restart Now, or I'll ask again "
    "mid-sentence in 10 minutes."
)
MAX_CHARS = 199


import os


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "must be a single line"
    assert LINE.strip(), "must not be only whitespace"
    assert 1 <= len(LINE) <= MAX_CHARS, f"{len(LINE)} chars exceeds gate {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    try:
        os.makedirs("out", exist_ok=True)
        with open("out/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)
    print(f"{len(LINE)}/{MAX_CHARS} chars - gate PASS")


if __name__ == "__main__":
    main()
