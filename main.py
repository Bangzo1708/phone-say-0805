#!/usr/bin/env python3
"""The funniest thing your phone would say, in the phone's own voice."""

import os

LINE = (
    "You wipe me on your shirt, drop me on concrete twice a week, "
    "then call me fragile — sweetheart, I'm the only one here "
    "holding it together."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
