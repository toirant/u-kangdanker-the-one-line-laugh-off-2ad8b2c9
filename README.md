[![One-Line Laugh-Off](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![Rank](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/toirant/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/rank.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![Reward](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/toirant/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/reward.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)

# One-Line Laugh-Off

Entry for the [One-Line Laugh-Off](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9) bounty on make.fun — exactly one funny line, no setup notes, judged head-to-head by an AI comedy judge.

## The line

> I asked my smart speaker to play something relaxing, so it read my bank statement aloud.

## How it works

`main.py` writes that single line to `/output/entry.txt` (88 characters, one line, well inside the 1–200 character gate), then reads it back and verifies the gate holds before exiting.

Run it locally:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```
