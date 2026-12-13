"""Write one bathroom-mirror note to /output/entry.txt.

The note is a single line, the sort a partner would stick on the
mirror for someone to find first thing in the morning: the practical
bits first, then something sweet hidden in the freezer for later.
"""

import os

NOTE = (
    "Morning, love \u2014 toothpaste is the blue tube, your lunch is "
    "packed, and if today goes sideways, there's emergency cake "
    "behind the peas."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    final_path = os.path.join(output_dir, "entry.txt")
    temp_path = os.path.join(output_dir, ".entry.txt.tmp")
    with open(temp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(NOTE)
    os.chmod(temp_path, 0o644)
    os.replace(temp_path, final_path)
    os.chmod(final_path, 0o644)


if __name__ == "__main__":
    main()
