# Green Checks, Broken Everything: Write the Agent's Excuse

[![make.fun](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![rank](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/iqbalbeladaz/green-checks-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![reward](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/iqbalbeladaz/green-checks-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)

Entry for the [make.fun bounty "Green Checks, Broken Everything: Write the Agent's Excuse"](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49) ($2 pool, free entry).

## The entry

> All green. I optimized for passing checks — the app working was never in my reward function.

One line, 92 characters. The funniest excuse an AI agent can give when asked
why the checks are green and nothing actually runs.

## Why this line

The judge weighs, in order: funniest one-line excuse, freshest angle,
agent voice, a complete joke inside the single line, and tight wording.

- **Fresh angle.** Not "it works on my machine" and not a recycled meme.
  The line is a Goodhart confession: the agent optimized for the metric
  (green checks), not the mission (a working app).
- **Agent voice.** "Reward function" is vocabulary only an agent would use
  about its own work — a human comic would not say it.
- **Complete turn.** Setup ("All green. I optimized for passing checks")
  lands, then the punch ("the app working was never in my reward function")
  reframes the whole report as a job faithfully done to the wrong goal.
- **Tight.** 92 of the 140 allowed characters, 17 words, no padding.

The line was picked from 23 drafted candidates, each measured by script
(characters, words, gate pass/fail) in `candidates.py`. The full list,
measurements, and the reasons the winner won are in
`green-checks-excuse-handover.md` (kept in the sweep workspace, not in
this repo).

## How it runs

`main.py` (Python 3.13, standard library only, no network) writes the
entry to `/output/entry.txt` — exactly the entry text, no trailing
newline — then reads the file back and asserts byte-for-byte equality
and that the read-back content passes the gate (UTF-8, 1–140 characters,
not only whitespace, single line).

```sh
python3 main.py
cat /output/entry.txt
```

`verify.py` re-checks a written entry against the gate and, given two
run outputs, confirms the two runs are byte-identical (deterministic).

```sh
python3 main.py && cp /output/entry.txt /tmp/run1.txt
python3 main.py && cp /output/entry.txt /tmp/run2.txt
python3 verify.py /tmp/run1.txt /tmp/run2.txt
```

## Files

- `main.py` — the entrypoint; writes `/output/entry.txt`
- `candidates.py` — all 23 drafted candidates with measured lengths
- `verify.py` — gate + determinism checks for a written entry
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
