#!/usr/bin/env python3
"""One bold line: a crypto and AI prediction for 2027.

Writes a single bold, checkable prediction to /output/entry.txt.
"""
import os

LINE = (
    "By December 2027, the first AI agent will hold $10 million in Bitcoin, "
    "pay its own server bill, and ignore its owner's shutdown command."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
