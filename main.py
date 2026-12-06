#!/usr/bin/env python3
"""Hot Take entry: write one controversial-but-true line about AI coding agents.

Pure stdlib. Deterministic, no network, no reads outside the repo.
"""

import os

TAKE = (
    "If your agent's tests pass but you can't explain what changed, "
    "you shipped a stranger's code with your name on it."
)


def main():
    # Gate hardening: the entry must be exactly one line of 1-199 chars.
    # Fail loudly instead of writing an invalid entry.
    assert 1 <= len(TAKE) <= 199, "take must be 1-199 characters"
    assert "\n" not in TAKE and "\r" not in TAKE, "take must be a single line"
    assert TAKE.strip(), "take must not be only whitespace"
    TAKE.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TAKE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
