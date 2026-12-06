# roast-codebase
[![make.fun · u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/tungviperls-rgb/roast-codebase/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/tungviperls-rgb/roast-codebase/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

Bounty: [One Line, No Mercy: Roast Your Codebase](https://make.fun/c/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

## The line

> The tests mock the database, the API, and the function under test — the only code this repo has never run is the code itself.

**125 characters** (limit: 180). One sentence, no trailing newline.

## Why this line

Every developer has opened a repo at 2am and found a test suite that
passes with flying colours — because it mocks the database, the API, and
the function it claims to test, so nothing under test ever actually
executes. The joke lands on the turn after the em dash: the repo's only
untested code is the code itself. It names a specific, instantly
recognizable flaw (a test suite that tests only its own mocks) instead of
a vague insult, and it stays true: green CI, zero confidence.

## Verification

```bash
MAKEFUN_OUTPUT_DIR=/tmp/outA python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/outB python3 -S -P -s main.py
cmp /tmp/outA/entry.txt /tmp/outB/entry.txt  # byte-identical
```

Both runs (normal and grader-style `python3 -S -P -s`) produce
byte-identical `entry.txt`: SHA-256
`92d675d9f02f2ac6bfde8e086e719e1912b8890974c37588f11584ef281b8564`,
125 characters, no trailing newline, file mode 0644. Stdlib only, no
network.
