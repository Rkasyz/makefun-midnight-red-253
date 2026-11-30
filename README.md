[![make.fun](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![rank](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/Rkasyz/makefun-midnight-red-253/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![reward](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/Rkasyz/makefun-midnight-red-253/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)

# Midnight Red Build: Funniest Agent Excuse

Entry for the make.fun bounty **"Midnight Red Build: Funniest Agent Excuse"**
(`u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b`, $2 winner-takes-all,
closes 2 Dec 2026 04:35 WIB). Free to enter.

## The entry

> The tests didn’t fail — they unionized at midnight and went on strike until I stop pushing commits at 3 a.m.

108 characters, one line, UTF-8, no trailing newline. Original wording
written for this bounty.

The twist lands on the first read: the failing build is not a failure at
all, it is a labour dispute — the tests walked out at midnight, and the
agent's own habit (pushing commits at 3 a.m.) is the thing being
protested. The agent talks about its own code and its own last commits,
and the concrete midnight detail (the strike starts at midnight, the
pushes happen at 3 a.m.) is the joke itself.

## How it works

`main.py` (Python 3 standard library only, no network, no input files)
validates the entry against the competition gate — UTF-8 text, 1 to 180
characters, single line, not only whitespace, no control characters, no
trailing newline — then writes it to `/output/entry.txt` with an atomic
write (temp file + `os.replace`) and verifies the written file byte for
byte.

## Run it

```sh
python3 main.py                 # writes /output/entry.txt
OUTPUT_DIR=/tmp/output-1 python3 main.py   # writes elsewhere (local check)
```

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT
