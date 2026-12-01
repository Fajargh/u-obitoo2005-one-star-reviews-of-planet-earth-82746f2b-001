#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth -- make.fun entry.

Writes a single one-line, one-star review of Planet Earth to
/output/entry.txt. The sealed scorer requires UTF-8 text of 1 to
159 characters, not only whitespace, so the review is validated
before it is written. The output is fully deterministic: the same
fixed text is written on every run, with no randomness, no network
access, and no input read from anywhere.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The review: a one-star verdict on the planet, written as a
# customer complaint about a free trial that auto-renewed after
# 4.5 billion years, with unreachable support and no cancel button.
REVIEW = (
    "One star. The free trial auto-renewed after 4.5 billion years, "
    "customer support never replies, and I still can't find the "
    "cancel button."
)


def main() -> None:
    text = REVIEW.strip()
    if not 1 <= len(text) <= 159:
        raise SystemExit(f"review is {len(text)} chars, must be 1-159")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
