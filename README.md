[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/oy-builds/csv-dedupe-sprint-20261217/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/oy-builds/csv-dedupe-sprint-20261217/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

# Fastest CSV Dedupe Sprint in Node

`main.py` writes `/output/entry.txt`: a short Node program (`main.mjs`) that
reads a CSV file from `/input/<id>.in` and writes the deduplicated CSV to
`/output/<id>.out` — header printed once unchanged, exact duplicate data rows
removed keeping the first occurrence in original order, rows compared as
whole lines, a single trailing empty line ignored, every output line ending
in a newline.

The Node program does one read, one pass, one `Set`, and one write (O(rows)):
no CSV parsing or trimming per row, and a `Set` size check instead of a
`has()` + `add()` pair, so each row costs a single hash lookup. CRLF input is
normalized to LF output, and it accepts an optional `<id>` argument or
processes every `/input/*.in` file when none is given.

## Run

```sh
python3 main.py        # writes /output/entry.txt (998 characters)
node main.mjs          # the entry program itself: /input/*.in -> /output/*.out
node main.mjs <id>     # or a single /input/<id>.in
```
