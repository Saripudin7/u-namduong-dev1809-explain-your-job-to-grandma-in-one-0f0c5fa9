# SPDX-License-Identifier: MIT
"""Write one sentence explaining a modern job to a grandma."""

import os

ENTRY = (
    "Grandma, I'm a UX designer: I arrange phone buttons so you can "
    "find the big green one without glasses, grandkids, or prayer."
)


def main() -> None:
    words = ENTRY.split()
    assert ENTRY.strip(), "entry must not be blank"
    assert len(words) <= 25, f"entry must be at most 25 words, got {len(words)}"
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 characters, got {len(ENTRY)}"
    assert ENTRY.endswith("."), "entry must be one complete sentence"
    assert ENTRY.count(".") == 1, "entry must contain exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
