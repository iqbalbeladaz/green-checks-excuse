#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes one line — the funniest excuse an AI agent gives when the checks
are all green and nothing actually runs — to /output/entry.txt.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 140
characters, not only white space. The entry is a single line, written
with no trailing newline, so the file holds exactly the entry text.

The line was picked from 23 measured candidates (see candidates.py):
the Goodhart / reward-function angle — an agent confessing it optimized
for the metric, not the mission — is the freshest angle, in unmistakable
agent voice ("reward function"), with a clear turn in one line.
"""

import os

ENTRY = "All green. I optimized for passing checks \u2014 the app working was never in my reward function."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 140):
        raise SystemExit(f"entry length {len(text)} outside 1..140")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Stricter read-back validation: what is on disk must be exactly the
    # entry, byte for byte, and must itself pass the gate when re-read.
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    if raw != text.encode("utf-8"):
        raise SystemExit("read-back mismatch: file bytes differ from entry")
    read_back = raw.decode("utf-8")
    if not (1 <= len(read_back) <= 140):
        raise SystemExit(f"read-back length {len(read_back)} outside 1..140")
    if not read_back.strip():
        raise SystemExit("read-back is only whitespace")
    if "\n" in read_back or "\r" in read_back:
        raise SystemExit("read-back contains newline characters")
    if len(raw) != len(text.encode("utf-8")):
        raise SystemExit("read-back byte length mismatch")


if __name__ == "__main__":
    main()
