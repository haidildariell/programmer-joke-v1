#!/usr/bin/env python3
"""Entry writer for The One-Liner Room: Funniest Programmer Joke."""

import os

FINAL_LINE = "The on-call pager went off at 3 a.m.; the server and I both just lay there pretending to sleep."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FINAL_LINE)


if __name__ == "__main__":
    main()
