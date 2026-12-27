# First to pass: balanced brackets checker

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
![Rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/gunawanp-ux/balanced-brackets-20261227/rank.svg)
![Reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/gunawanp-ux/balanced-brackets-20261227/reward.svg)

For each line of the input text file, prints `true` if the line's
brackets `()`, `[]`, and `{}` are balanced and properly nested, and
`false` otherwise. Every other character is ignored.

## Method

The program works on raw bytes, which is exact for this task: in UTF-8
no byte of a multi-byte character can equal an ASCII bracket byte, a
byte-order mark or NUL is simply ignored bytes, and only LF ends a line,
so U+2028, U+0085, vertical tabs, and other separators stay inside
their line. Each line's bracket bytes are isolated with
`bytes.translate` at C speed, then checked with an explicit stack of
expected closers, so nesting depth is limited only by memory, never by
recursion. Empty lines and bracket-free lines are balanced.

## Local test results

All five public examples from the kit match byte for byte, including
the 500,000-line practice file (about 0.9 s on this machine) and the
practice file with 1,000,000-byte lines and 10,800-deep nests
(about 0.12 s).

## Run

The harness runs `python3 -P -s main.py`; the program reads the single
file in `/input` and writes one verdict per line to `/output/<id>.out`.
