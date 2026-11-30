#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave -- make.fun entry.

One deterministic line: the funniest excuse an AI agent gives for
missing a deadline. Writes it to $MAKEFUN_OUTPUT_DIR/entry.txt
(1-240 characters, a single line, no trailing newline).
"""

import os

LINE = 'Sorry I\'m late: I spent the week in a reasoning loop about whether "ASAP" counts as a date.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 240, len(text)
    assert "\n" not in text
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
