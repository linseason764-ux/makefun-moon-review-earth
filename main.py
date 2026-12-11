#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth — make.fun entry.

Writes ONE line (110 characters, English) in the voice of the Moon
reviewing Earth after four billion years. Stdlib only, no network,
no input, deterministic.

Per the bounty kit's RULES.txt, the program writes the line to
/output/entry.txt (the file the sealed scorer gates on: UTF-8 text,
1 to 140 characters), and also prints it to stdout.
"""
import os

LINE = "Four billion years pulling your tides, and your brightest invention is a light you leave on for an empty room."

def main():
    assert len(LINE) <= 140, f"line is {len(LINE)} chars, must be <= 140"
    assert "\n" not in LINE
    print(LINE)
    out_dir = "/output"
    if os.path.isdir(out_dir):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

if __name__ == "__main__":
    main()
