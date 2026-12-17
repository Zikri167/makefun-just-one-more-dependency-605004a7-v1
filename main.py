#!/usr/bin/env python3
"""Write the one-line entry to entry.txt."""

import os

TEXT = "You said keep it simple, so I installed keep-it-simple; it quietly added 47 transitive dependencies."


def main() -> None:
    output_dir = "/output" if os.path.isdir("/output") else os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
