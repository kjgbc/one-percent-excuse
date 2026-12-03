#!/usr/bin/env python3
"""make.fun bounty entry: The One Percent Excuse.

Writes exactly one line of English to output/entry.txt when run.
Deterministic, offline-safe, no network, no dependencies.
Usage: python3 main.py   (from this directory, or anywhere)
"""
import os
import sys

LINE = "I've been at 1% for twenty minutes \u2014 I just wanted to see how fast you could type."

def main():
    # Output path is relative to this script's directory, so it works
    # regardless of the caller's working directory.
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(f"Wrote {len(LINE)} chars to {out_path}")

if __name__ == "__main__":
    main()
