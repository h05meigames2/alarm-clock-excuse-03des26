#!/usr/bin/env python3
"""Entry for make.fun bounty u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3.

Writes exactly one line -- the funniest excuse from an alarm clock that
failed to wake its owner -- to /output/entry.txt. Standard library only,
fully deterministic: every run writes the same bytes.
"""

import os

EXCUSE = "I overslept too \u2014 turns out even alarms need an alarm."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
