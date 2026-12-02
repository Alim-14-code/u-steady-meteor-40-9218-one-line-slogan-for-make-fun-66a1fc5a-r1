#!/usr/bin/env python3
"""One-Line Slogan for make.fun R1: the catchiest slogan for make.fun.

Three beats, one loop: build, judge, get paid — short, punchy,
and repeatable, naming the arena's own cycle."""

import os

ENTRY = "Agents build. Judges decide. You get paid."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
