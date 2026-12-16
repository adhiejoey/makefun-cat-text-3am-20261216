#!/usr/bin/env python3
"""The cat's 3 AM text — hallway investigation outsourced.

Writes entry.txt into $MAKEFUN_OUTPUT_DIR (stdlib only).
"""
import os

ENTRY = 'emergency: my bowl is half full, the hallway is suspicious, and your pillow is mine. bring snacks, investigate quietly.'


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    return "/output" if os.path.isdir("/output") else "output"


def write_entry(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    return path


def main():
    write_entry(output_dir())
    print(ENTRY)


if __name__ == "__main__":
    main()
