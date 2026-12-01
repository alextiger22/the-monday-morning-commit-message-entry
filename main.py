#!/usr/bin/env python3
"""Write the winning one-liner to /output/entry.txt."""

# The gate requires 1-200 UTF-8 chars; the line below is 133.
import os

LINE = "fix: the Friday deploy set the cache TTL to 0, so every request hit the database, and the database met Monday's traffic exactly once."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
