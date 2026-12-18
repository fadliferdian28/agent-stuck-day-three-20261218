#!/usr/bin/env python3
"""Write the day-three status update to the output directory."""

import os

LINE = (
    "Day three of the five-minute task: it has a nickname, "
    "a parking spot, and seniority over me."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    assert 1 <= len(LINE) <= 160, "entry must fit the one-liner gate"
    main()
