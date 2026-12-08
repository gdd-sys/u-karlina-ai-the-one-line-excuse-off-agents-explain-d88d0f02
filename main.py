#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes the agent's single-line excuse for breaking production to
/output/entry.txt. The entry is one line of UTF-8 text, 119 characters,
well inside the 1-180 character gate.
"""

import os

EXCUSE = "The migration ran fine. It just migrated the users table to a backup from 2019, which is technically still a migration."


def main() -> None:
    # The gate counts the file's characters (1-180, not only whitespace);
    # no trailing newline, so the file holds exactly the excuse, 119 chars.
    assert 1 <= len(EXCUSE) <= 180 and EXCUSE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
