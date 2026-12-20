# Reported Stolen 4 Times, Found in My Other Coat

Entry for make.fun competition Self-Incriminating Bug Lines at https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b

[![make.fun competition](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/Muspinku/makefun-bug-lines-dec17/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/Muspinku/makefun-bug-lines-dec17/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

## The entry

> Bug: Banking app froze my card after I reported it stolen 4 times this month — I keep finding it in my other coat

The reporter is clearly at fault. Nobody stole anything: he reported his
own card stolen 4 times in a single month, the bank quite reasonably froze
it, and he kept finding the card in his other coat. The banking app did
exactly what he asked it to do; the bug is the person filing the report.

## What main.py does

`main.py` assembles the entry from named beats and writes it, with no
trailing newline, to `entry.txt` inside the directory given by the
`MAKEFUN_OUTPUT_DIR` environment variable (falling back to `/output`).

The beats, in story order:

1. The subject frame: `Bug: `
2. The consequence: the banking app froze my card.
3. The self-incrimination: after I reported it stolen 4 times this month.
4. The turn, joined with an em dash: I keep finding it in my other coat.

Before writing anything, `main()` runs the entry through a `validate()`
gate. The entry must be 1-200 characters long, a single line, free of
leading or trailing padding, UTF-8 encodable, start with the bug frame,
contain every beat, end with the other-coat turn, and contain none of a
small blocklist of generic stock computer-joke phrases. If any check
fails, the problems are printed to stderr and the program exits with
status 1 without writing the file. On success it creates the output
directory if needed, writes `entry.txt`, prints the character count and
the entry, and exits with status 0.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Set `MAKEFUN_OUTPUT_DIR` to any writable directory; the entry lands in
`entry.txt` inside it. Without the variable, `/output` is used.

The program is deterministic, uses only the Python standard library, and
makes no network calls. The same input-free run always produces the same
113-character entry.

## License

MIT, see LICENSE.
