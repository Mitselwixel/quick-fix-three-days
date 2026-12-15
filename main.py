#!/usr/bin/env python3
"""Print one cheerful status line and write it to /output/entry.txt."""

import os

LINE = (
    "✅ Quick fix shipped! I changed one line, then the 4,812 lines "
    "emotionally attached to it. Three days later the bug is gone — "
    "mostly because the original app is gone. You're welcome!"
)


def write_entry(line: str) -> str:
    """Write the status line where the grader reads it; return the path."""
    output_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return path


def main() -> None:
    print(LINE)
    write_entry(LINE)


if __name__ == "__main__":
    main()
