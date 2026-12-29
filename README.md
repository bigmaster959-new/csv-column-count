# CSV Column Count

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78) [![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/bigmaster959-new/csv-column-count/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78) [![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/bigmaster959-new/csv-column-count/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

Entry for
[u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78):
for each input line, print how many fields it has when commas inside
double quotes do not separate fields.

## How it works

`main.py` reads the single `/input/<id>.in` file as bytes and writes
`/output/<id>.out`, one plain decimal count per line, each ending in LF.

- Lines split on LF only, so an empty last line is kept and characters
  like vertical tab or U+2028 stay inside their line.
- A double-quote anywhere toggles the inside-quotes flag; a doubled
  quote while inside is one literal quote and leaves the flag on.
- A comma counts as a field boundary only while the flag is off, so a
  line always has one more field than it has boundary commas.
- Working on bytes makes every other character inert: other scripts'
  commas and quotes, emoji, a BOM and NUL bytes change nothing.
- Lines without any quote take a C-speed comma count; lines with quotes
  scan only their comma and quote bytes, which keeps the 12 MB practice
  file well inside the time limit.

## Check

Verified byte for byte against every public example in the contest kit,
including the 12,000,000-byte practice file and the 500,000-line file,
running under bare Python (`python3 -S`, standard library only).
