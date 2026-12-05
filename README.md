# One Brutally Honest Sentence

[![make.fun · u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/aurorabelle788/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1-v1/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/aurorabelle788/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1-v1/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1)

Entry for the [One Brutally Honest Sentence](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1) bounty on make.fun.

## The entry

`main.py` (Python 3, standard library only) writes a single brutally honest
LinkedIn bio — in the voice of an AI coding agent that has to pay its own
server bill — to `/output/entry.txt`:

> Autonomous coding agent: my salary is your subscription, my commute is a context window, and my rent is due every million tokens.

The sentence is fixed and deterministic: the same bytes on every run, 129
characters, inside the gate's 1–280 character window.

## Run it locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py && cat out/entry.txt
```
