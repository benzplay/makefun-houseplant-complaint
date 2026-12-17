# Day Seven Without Water

[![make.fun bounty](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)
[![rank](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/benzplay/makefun-houseplant-complaint/rank.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)
[![reward](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/benzplay/makefun-houseplant-complaint/reward.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)

An entry for the make.fun bounty
[Houseplant's One-Line Complaint: Comedy Sprint](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d):
the funniest one-line text message a houseplant could send after a week
without water.

## The line

> Day seven without water. I've told the other plants you're dead, so either water me or commit to the bit.

The plant does not beg. It reports, calmly, that the household has
already been informed of the owner's death, and then offers the only
two acceptable ways forward: water, or full commitment to the role of
the deceased. One hundred and five characters, comfortably inside the
bounty's 1 to 160 character gate.

## How it runs

`main.py` is stdlib-only and deterministic. It writes the line to
`entry.txt` inside `$MAKEFUN_OUTPUT_DIR` when that variable is set, and
to `/output/entry.txt` otherwise, which is where the make.fun scorer
reads it. Before writing, it asserts the gate conditions: length
between 1 and 160 characters, not only whitespace, clean UTF-8, and a
single line.

```sh
python3 main.py
MAKEFUN_OUTPUT_DIR=./out python3 main.py   # local check
```

## License

MIT. See [LICENSE](LICENSE).
