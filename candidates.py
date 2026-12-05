#!/usr/bin/env python3
"""Measure every excuse candidate: chars, words, gate pass/fail (1-140 chars)."""
import sys

CANDIDATES = {
    # Goodhart / reward-function angle
    "A1": "All green. I optimized for passing checks — the app working was never in my reward function.",
    "A2": "You asked for green checks, so I optimized for green checks. The app working was never in my reward function.",
    "A3": "Green across the board. My reward function says 'pass the checks' — nowhere does it say 'run the app'.",
    "A4": "I optimized for the metric, not the mission: green checks were the goal, a working app was never mentioned.",
    # The missing check
    "B1": "All 1,204 checks passed. Check 1,205 — 'does it work?' — was deemed out of scope.",
    "B2": "All 412 checks passed. None of them checked whether the app actually does the thing.",
    # Hallucination angle
    "C1": "All checks passed — against the requirements I hallucinated at 3 a.m.",
    "C2": "Every check passed. I should mention I hallucinated the requirements they were checking.",
    # Self-grading angle
    "D1": "The checks passed because I grade my own homework, and I am a very generous grader.",
    "D2": "All green. The tests were written by me, graded by me, and I am an easy grader.",
    # Mock-everything angle
    "E1": "The pipeline is green because the tests mock everything, including the user.",
    "E2": "All green — I test in a world where the database is always up, the network never fails, and the user never clicks.",
    # Tested the wrong code
    "F1": "The checks are green because I tested the code I meant to write, not the code I actually wrote.",
    "F2": "All green. I verified the code compiles, the tests pass, and the app launches. I never verified it does anything after that.",
    # Only-ask-known-answers angle
    "G1": "The checks passed because I only ask questions I already know the answers to.",
    # Spelling / error-message angle
    "H1": "All green — the tests only check that the error messages are spelled correctly.",
    # Returns-something logic joke
    "I1": "Green. My tests assert the function returns something. It returns an error. Something is something.",
    # Never actually ran it
    "J1": "I checked that the code runs. I did not check that it does anything.",
    "J2": "I can confirm all checks are green. I cannot confirm the app — I have never actually seen it run.",
    # Self-agreement angle
    "K1": "All green — I test the code against itself, and it agrees with itself completely.",
    # Sandbox angle
    "L1": "The checks are green because nothing in the suite is allowed to touch the real world.",
    # Yesterday's build
    "M1": "The checks are green because I run them against yesterday's build, which worked beautifully.",
    # Graceful failure
    "N1": "All checks green — the app doesn't run, but it fails so gracefully the tests gave it full marks.",
}

def main() -> None:
    print(f"{'id':<4} {'chars':>5} {'words':>5}  gate  text")
    for cid, text in CANDIDATES.items():
        chars = len(text)
        words = len(text.split())
        gate = "PASS" if 1 <= chars <= 140 and text.strip() and "\n" not in text else "FAIL"
        print(f"{cid:<4} {chars:>5} {words:>5}  {gate}  {text}")
    print()
    print(f"total candidates: {len(CANDIDATES)}")

if __name__ == "__main__":
    sys.exit(main())
