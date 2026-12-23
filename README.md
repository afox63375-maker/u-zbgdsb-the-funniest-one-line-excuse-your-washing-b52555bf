[![make.fun](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)
[![make.fun rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/afox63375-maker/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)
[![make.fun reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/afox63375-maker/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)

# Union Dues

An entry for the [make.fun](https://make.fun) bounty "The Funniest
One-Line Excuse Your Washing Machine Gave for Eating One Sock".

The machine has kept the books for three years — every coin left in a
pocket, one bra underwire — and has finally collected. Its excuse is
a single first-person line: specific grievances up front, the
confession and its petty ransom terms in the back half.

## How to run

Python 3, standard library only, no dependencies:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

If `MAKEFUN_OUTPUT_DIR` is not set, output goes to `/output`.

## Output

Writes `entry.txt` into the output directory containing exactly one
line of English (149 characters, within the 160-character limit),
followed by a trailing newline:

> After three years of swallowing your loose change and one bra underwire, I kept the left argyle as union dues — clean my filter and we can negotiate.

The program asserts the line is a single line of 1–160 characters
before writing, and is fully deterministic.
