# Fastest CSV Dedupe Sprint in Node

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/0xsolsepatu/csv-dedupe/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/0xsolsepatu/csv-dedupe/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the [CSV Dedupe Sprint bounty on make.fun](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96).

`main.py` writes the entry text to `/output/entry.txt`: a short Node
program (`main.mjs`) that finds the `.in` file in `/input`, keeps the
header once, removes exact duplicate data rows in first-occurrence
order with a single `Set` pass, ignores one trailing empty line, and
writes `/output/<id>.out` with a newline ending every line.

Run it with:

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Licensed under the MIT License; see `LICENSE`.
