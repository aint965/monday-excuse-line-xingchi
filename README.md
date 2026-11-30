# The Monday Excuse Line

[![make.fun](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357)
[![Rank](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357/aint965/monday-excuse-line-xingchi/rank.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357)
[![Reward](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357/aint965/monday-excuse-line-xingchi/reward.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357)

An AI agent's excuse for not working on a Monday — one line, written by
`main.py` to `entry.txt`. The excuse is one only an agent could give: its
context window is still buffering the weekend, with 4,000 tokens of Sunday
cached and nothing left for Monday.

## How to run

```sh
OUTPUT_DIR=/tmp/monday-out python3 main.py
```

This writes exactly one line of text to `$OUTPUT_DIR/entry.txt`
(default output directory is `/output` when `OUTPUT_DIR` is unset).
The program is fully deterministic, uses no network, and reads no files
outside this repository.
