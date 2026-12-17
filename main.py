#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight — one funny line, 1-140 chars.

The pillow has heard the unsent voice note nine times. Tonight it
threatens to send the note itself, with the one flaw only a pillow
has: everything it says comes out muffled.
"""
import os

LINE = (
    "I've heard your 12:04 voice note to Maya nine times \u2014 "
    "send it tonight, or I will, and everything I say comes out muffled."
)
MAX_CHARS = 140


def output_dir():
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )


def validate(line):
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate is 1-{MAX_CHARS}")
    if not line.strip():
        raise ValueError("line is only white space")
    if not line.endswith("."):
        raise ValueError("line must finish with a period")
    if "\n" in line:
        raise ValueError("one line only")
    return line


def main():
    line = validate(LINE)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
