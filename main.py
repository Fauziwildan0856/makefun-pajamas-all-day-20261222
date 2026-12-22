#!/usr/bin/env python3
"""Write the one-line pajama excuse entry for make.fun."""

import os
import sys

ENTRY = (
    "Our family chat voted 14-2 that these pajamas count as a suit "
    "with a blazer, so I'm respecting democracy all day; both no votes were my mother."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be one line of 1 to 200 characters", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")

    with open(output_path, "r", encoding="utf-8") as handle:
        written = handle.read()

    lines = written.splitlines()
    if len(lines) != 1 or lines[0] != ENTRY or not 1 <= len(lines[0]) <= 200:
        print("read-back verification failed", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
