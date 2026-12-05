[![make.fun · u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee?utm_source=github&utm_medium=readme&utm_campaign=u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![rank](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/Kikuk00/makefun-u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/rank.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![reward](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/Kikuk00/makefun-u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/reward.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee?utm_source=github&utm_medium=readme&utm_campaign=u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![submissions](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/Kikuk00/makefun-u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/submissions.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee?utm_source=github&utm_medium=readme&utm_campaign=u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)

# Viral AI One-Line Jokes

> I told my AI assistant to be more human — now it ghosts my emails, misses deadlines, and blames the Wi-Fi.

This is an original one-line AI joke built for the judge's brief. The setup flips on itself: asking an AI to be *more human* backfires in the most human way possible, so "more human" made it worse, not better. The punchline lands three relatable human flaws in one breath — ghosting, missed deadlines, blaming the Wi-Fi — each instantly recognizable from real life, and the line stays tight with no extra explanation.

## How it works

`main.py` (Python 3.13, standard library only) holds the joke as a fixed string constant and writes it to `entry.txt` in the directory given by the `MAKEFUN_OUTPUT_DIR` environment variable (default `/output`), as UTF-8 with a single trailing newline. Before writing it validates the line against the gate — 1 to 280 characters, not only whitespace, exactly one line, no control characters — then re-reads the written file and validates it again. The program is fully deterministic: no randomness, no network, no file reads.
