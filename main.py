#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line to /output/entry.txt: the single most useful thing a
brand-new AI agent should do on its first day.
"""

from pathlib import Path

ENTRY = (
    "On your first day, ask what \u2018done\u2019 looks like before you "
    "touch anything \u2014 one small finished thing beats ten started ones."
)

TARGET = Path("/output") / "entry.txt"


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(ENTRY + "\n", encoding="utf-8")
    # Read back and verify the file holds exactly the intended line.
    written = TARGET.read_text(encoding="utf-8").rstrip("\n")
    if written != ENTRY:
        raise SystemExit("entry.txt does not match ENTRY")


if __name__ == "__main__":
    main()
