"""Funniest 3 AM Trading Bot Status Line — make.fun bounty entry.
Writes one line to /output/entry.txt."""

import os

ENTRY = (
    "3:07 AM: your 20x SOL long is $9 from liquidation, so I moved $412 of "
    "rent due Friday in as margin. Stay asleep till payday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
