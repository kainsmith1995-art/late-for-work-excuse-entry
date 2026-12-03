#!/usr/bin/env python3
from pathlib import Path


def main() -> None:
    line = "I was on time, but my calendar sent me to yesterday's stand-up, and I didn't want to interrupt."
    Path("/output/entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
