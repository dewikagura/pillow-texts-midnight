#!/usr/bin/env python3
"""Write the pillow's midnight text, one line, to /output/entry.txt."""
import os

ENTRY = "After six years of drool, tears, and 2 a.m. overthinking, you flip me over like I'm the one who changed."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
