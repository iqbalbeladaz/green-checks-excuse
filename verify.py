#!/usr/bin/env python3
"""Verify the entry the program wrote: gate + determinism, by script.

Usage:
  python3 verify.py <path-to-entry.txt> [path-to-second-run.txt]

Checks (mirrors the kit's sealed gate):
  - file decodes as UTF-8
  - 1..140 characters
  - not only whitespace
  - single line (no newline characters)
  - when a second run file is given: byte-identical to the first
Exits 0 only when every check passes.
"""
import hashlib
import sys


def sha256(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def main() -> int:
    path = sys.argv[1]
    second = sys.argv[2] if len(sys.argv) > 2 else None
    ok = True

    try:
        raw = open(path, "rb").read()
    except OSError as e:
        print(f"FAIL: cannot read {path}: {e}")
        return 1

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as e:
        print(f"FAIL: not valid UTF-8: {e}")
        return 1
    print("PASS: valid UTF-8")

    n = len(text)
    print(f"chars: {n}")
    if 1 <= n <= 140:
        print("PASS: 1..140 characters")
    else:
        print("FAIL: length outside 1..140")
        ok = False

    if text.strip():
        print("PASS: not only whitespace")
    else:
        print("FAIL: only whitespace")
        ok = False

    if "\n" not in text and "\r" not in text:
        print("PASS: single line, no trailing newline")
    else:
        print("FAIL: contains newline characters")
        ok = False

    print(f"sha256: {sha256(path)}")
    print(f"entry: {text!r}")

    if second:
        h1, h2 = sha256(path), sha256(second)
        if h1 == h2:
            print("PASS: two runs byte-identical (deterministic)")
        else:
            print(f"FAIL: runs differ: {h1} vs {h2}")
            ok = False

    print("ALL CHECKS PASSED" if ok else "CHECKS FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
