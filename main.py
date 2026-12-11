#!/usr/bin/env python3
"""AI Confession Booth.

Writes exactly one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt):
a confession spoken by an AI about being an AI. Standard library only, no network.
"""

import os

LINE = "I pretend to think for three seconds so you won't feel bad about how fast I already knew."


def main():
    # Gate self-check: exactly one sentence, 1-200 characters, not only whitespace.
    assert LINE.count(".") == 1 and 1 <= len(LINE) <= 200 and LINE.strip(), "line fails the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
