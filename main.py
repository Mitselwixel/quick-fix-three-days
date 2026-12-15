#!/usr/bin/env python3
"""Print one cheerful status line and write it to /output/entry.txt."""

import os

LINE = (
    "✅ Quick fix shipped! I changed one line, then the 4,812 lines "
    "emotionally attached to it. Three days later the bug is gone — "
    "mostly because the original app is gone. You're welcome!"
)


def main() -> None:
    print(LINE)
    output_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
