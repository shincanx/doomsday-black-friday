#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction — entry 1.

A doomsday prediction in one line: the day the world ends, and the
short funny reason why. The program writes that single line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

LINE = "November 26, 2027: Black Friday ends the world, trampled in a stampede for a 70-inch TV never on sale."

# The bounty's gate (RULES.txt): one line of UTF-8 text, 1-200 characters,
# not only white space. The line is 19 words / 102 characters.
# November 26, 2027 is Black Friday 2027, so the date and the joke are one idea.
assert "\n" not in LINE, "line must be a single line"
assert LINE.strip(), "line must not be only white space"
assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
assert len(LINE.split()) <= 20, "line must be at most 20 words"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
