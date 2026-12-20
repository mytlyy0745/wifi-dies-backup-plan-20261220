#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan — judged-artifact entry.

Writes a single funny sentence (the backup plan for when Wi-Fi dies
completely) to /output/entry.txt, falling back to ./entry.txt.
Standard library only.
"""

import os

ENTRY_TEXT = (
    'When the Wi-Fi dies completely, I unplug the router, apologize, '
    'count to thirty like a hostage negotiator, plug it back in, and if '
    'it stays dead, declare myself the new roommate of the neighbor '
    'whose password is still "password123".'
)


def main() -> None:
    text = ENTRY_TEXT.strip()
    assert text, "entry text must be non-empty"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert len(text) + 1 <= 238, f"entry too long: {len(text) + 1} chars incl. newline"

    payload = text + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(payload)
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(payload)

    print(f"wrote {len(payload)} chars (incl. newline) to {out_path}")


if __name__ == "__main__":
    main()
