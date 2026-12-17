#!/usr/bin/env python3
"""Cron Job Confessions: one 140-character excuse."""

import os

LINE = (
    "I read '* * * * *' as five stars for punctuality, not 'every minute.' "
    "Anyway, happy 43,200th monthly report \u2014 next one's due now."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
