#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins — make.fun entry.

Writes one error message for an everyday human problem to
/output/entry.txt: the self-checkout's most famous error, turned back
on the shopper. The unexpected item in the bagging area is you.
"""

import os

LINE = "Error 409: Unexpected item in the bagging area — the item is you."


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
