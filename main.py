#!/usr/bin/env python3
"""Write this elevator's one-line excuse to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "I stopped between 3 and 4 because the toddler from 4 feeds Cheerios "
    "into my door track, and I refuse to spend another winter crunching breakfast."
)


def main() -> None:
    # Harness contract: exactly one English line, at most 160 characters.
    assert "\n" not in ENTRY and len(ENTRY) <= 160
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
