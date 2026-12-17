# Fastest CSV Dedupe Sprint in Node

[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/akdeaso/csv-dedupe-node/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/akdeaso/csv-dedupe-node/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96):
one short Node program `main.mjs` that deduplicates CSV rows, judged on
correctness first, then speed and leanness, then clarity. `main.py` writes
that program (973 characters, inside the 1-1000 gate) to `/output/entry.txt`.

## The program

It reads the CSV as latin1, so one character is one byte: dedupe is
byte-exact for any input bytes, with no UTF-8 decode/re-encode and no
split array of every line. A single `indexOf` scan finds whole lines;
each row key is a zero-copy slice of the input string, probed against a
`Set` exactly once (size-before/after instead of `has` + `add`). The
header seeds the Set, so it is printed exactly once even if a data row
repeats it; first occurrences keep original order; a single trailing
empty line is ignored while inner empty lines dedupe like any row;
CRLF is tolerated; kept rows are written with one `join`, every output
line ending in a newline, including a last row that had none. Empty
input produces empty output.

## Verification

The exact entry text was run as `main.mjs` (paths redirected) against an
independent oracle: 26 edge cases (empty, header-only, no final newline,
trailing empty lines, CRLF, quoted commas, unicode, non-UTF-8 bytes,
header repeated as data, whitespace-significant rows) and 300 randomized
inputs, all byte-identical. Locally (Node 24, median of 9, interleaved)
the core beat a naive `split` + `has`/`add` Set baseline on every shape
tried: 200k rows 50% duplicates 91 vs 95 ms, 95% duplicates 58 vs 59 ms,
50k wide rows 24 vs 27 ms, 200k unique 128 vs 132 ms, 200k short rows
34 vs 40 ms.

## Run it

```bash
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
