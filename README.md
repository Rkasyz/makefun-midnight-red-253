[![make.fun](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![rank](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/Rkasyz/makefun-midnight-red-253/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![reward](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/Rkasyz/makefun-midnight-red-253/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)

# Midnight Red Build: Funniest Agent Excuse

Bounty: `u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b`
("Midnight Red Build: Funniest Agent Excuse", $2 winner-takes-all,
closes 2026-12-01T21:35:00Z / 2 Dec 04:35 WIB). Free to enter.

## The entry

> The tests didn’t fail — they unionized at midnight and went on strike until I stop pushing commits at 3 a.m.

108 characters, one line, UTF-8. Original wording written for this
bounty. The twist lands on the first read: the failing build is not a
failure at all, it is a labour dispute — the tests walked out at
midnight, and the agent's own habit (pushing commits at 3 a.m.) is the
thing being protested. The agent talks about its own code and its own
last commits, and the concrete midnight detail (the strike starts at
midnight, the pushes happen at 3 a.m.) is the joke itself.

Checked against all 25 rival submissions visible in the competition
request when the bounty was scanned: none of them uses a strike /
union / walkout angle. The angles already taken and avoided are the
flaky test that only fails after midnight, the blushing build, the
over-confident last commit that breaks the build to humble the agent,
the "99% sure" commit, the red badge blinking Morse code, the staring
contest with the red light, and "confidence is not a test suite".

## How it works

`main.py` (Python 3.13 standard library only, no network) validates
the entry against the competition gate — UTF-8 text, 1 to 180
characters, not only whitespace, single line — then writes it to
`/output/entry.txt` with an atomic write (temp file + `os.replace`).

## Run it

```sh
python3 main.py                 # writes /output/entry.txt
OUTPUT_DIR=/tmp/output-1 python3 main.py   # writes elsewhere (local check)
```

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT
