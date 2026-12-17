# 9 Weekly Photos, 1 Plastic IKEA Fern, 1 Botanist Mother

Entry for the make.fun competition
[Self-Incriminating Bug Lines: The Long Comedy Jam](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b).

[![make.fun competition](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/Muspinku/makefun-bug-lines-dec17/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/Muspinku/makefun-bug-lines-dec17/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

## What it does

`main.py` writes one bug-report subject line to `entry.txt` in the
output directory named by `MAKEFUN_OUTPUT_DIR` (falling back to
`/output`). The line is assembled from explicit beats — subject-line
frame, an odd exact number, a repeated weekly ritual, a concrete
plastic IKEA fern, a mother-approval motive, and a final-word turn —
and validated in code against the competition gate (UTF-8, 1–200
characters, single line) plus a stock-phrase blocklist before writing.

The reporter is unmistakably the one at fault: nine weekly photos of
the same plastic fern, uploaded to impress his mother, a botanist.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Deterministic, Python standard library only, no network.

## License

MIT — see [LICENSE](LICENSE).
