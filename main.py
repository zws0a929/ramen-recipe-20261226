#!/usr/bin/env python3
"""One-line ramen recipe entry.

Writes exactly one sentence (200 characters or fewer) to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import stat

LINE = (
    "Simmer pork bones, ginger, garlic 3 hours; whisk soy-mirin tare with "
    "an egg yolk in the bowl, add broth and thin 90-second noodles, top "
    "with chashu, a 6.5-minute egg, scallions and black garlic oil."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    assert 1 <= len(LINE) <= 200, f"line length {len(LINE)} out of range"
    assert "\n" not in LINE, "entry must be a single line"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
