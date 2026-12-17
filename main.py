#!/usr/bin/env python3
"""Three-word production outage alert entry.

Writes one line to /output/entry.txt: exactly three words before a
brief parenthetical reason, well under the 140-character gate.
"""

import os

ALERT = "Rollback Also Broken (the backup was me)"


def main() -> None:
    # Form guard: exactly three words before the parenthesis, gate-safe.
    assert len(ALERT.split("(", 1)[0].split()) == 3
    assert 1 <= len(ALERT) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ALERT + "\n")


if __name__ == "__main__":
    main()
