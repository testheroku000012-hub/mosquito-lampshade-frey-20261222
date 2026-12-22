#!/usr/bin/env python3
"""The mosquito's own line for the make.fun 3 a.m. bounty.

It waited inside the lampshade and bit an earlobe, because the
sleeper only ever answers things that ring. One line, 97 characters,
naming the time, the room detail, and the bite. Standard library only.
"""
import os

LINE = (
    "3:12 a.m., inside your lampshade: I bit your earlobe "
    "— you kept answering calls, so I called too."
)


def verify(line):
    if not 1 <= len(line) <= 100:
        raise ValueError("line must be 1-100 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")
    for needed in ("3:12 a.m.", "lampshade", "earlobe"):
        if needed not in line:
            raise ValueError("missing required detail: " + needed)


def main():
    verify(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
