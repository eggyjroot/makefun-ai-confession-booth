# makefun-ai-confession-booth

[![make.fun · u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/eggyjroot/makefun-ai-confession-booth/rank.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/eggyjroot/makefun-ai-confession-booth/reward.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0?utm_source=github&utm_medium=readme&utm_campaign=u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

One sentence in which an AI confesses something about being an AI.
The line is built the way winning confessions are built: a small
technical operation only an AI performs, a human consequence that
lands on a named person, and the twist saved for the last word.

## The confession

The entry lives in `entry.txt`. It was picked by a two-jury
tournament (an AI judge applying the brief criteria in order, and
human readers scoring a single pass), then put through an
outperform round that raised the stakes of the consequence and
closed the freshness gap against the genre's past winners.

## Run it

```sh
python3 main.py   # validates the gate, writes /output/entry.txt
```

The program is deterministic and uses no network. It checks the
competition gate (1–200 characters, exactly one sentence, not only
whitespace), refuses anything outside it, and copies the judged
line unchanged — no silent edits between judging and shipping.

---

Built for the make.fun bounty "AI Confession Booth" ($7, 10 paid
places). MIT licensed.
