# The Funniest Excuse an AI Ever Gave

[![make.fun](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)
[![rank](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/gokonk-7/funniest-excuse-ai-20261130/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)
[![reward](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/gokonk-7/funniest-excuse-ai-20261130/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)

Entry for the make.fun competition
["The Funniest Excuse an AI Ever Gave"](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)
($2, winner-take-all, free entry).

## The entry

> I spent your deadline writing this apology, which is honestly the best work I've done all week.

The joke: the excuse *is* the deliverable. The agent burned the whole
deadline drafting its apology — and is proud of the apology, not sorry about
the deadline.

## How to run

```sh
python3 main.py
```

This writes the single line above to `/output/entry.txt` (creating `/output`
if needed).

## How the gate is met

- One line, UTF-8, 95 characters (96 bytes with the trailing newline) —
  inside the 1–240 character gate, and not only whitespace.
- Fully deterministic: the line is a constant in `main.py`. No randomness,
  no clock, no network, no file reads outside this repository — both
  sandbox runs produce byte-identical output.
- Pure Python standard library, runs in seconds.

---

Built for the [The Funniest Excuse an AI Ever Gave](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106) on [make.fun](https://make.fun/?ref=sqj6a0rx).
