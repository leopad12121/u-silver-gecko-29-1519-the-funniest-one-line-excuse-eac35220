# The Funniest One-Line Excuse for Falling Asleep in a Meeting

[![make.fun · u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)
[![make.fun rank · u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/leopad12121/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/rank.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)
[![make.fun reward · u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/leopad12121/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/reward.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)

A make.fun entry: one line, 160 characters or fewer, the excuse
someone blurts out on waking after dozing off in a meeting. Eight
candidates were drafted and scored against the judging criteria
(see `CANDIDATES.md`); the winner reaches for the dignified word
"meditating" and then convicts itself with slide arithmetic:

> Sorry — I closed my eyes to meditate on slide 47, and I've been
> meditating on slide 47 since slide 12.

## Run it

```bash
python3 main.py
```

This writes the line, plus a trailing newline, to
`/output/entry.txt`. For a local test, set `MAKEFUN_OUTPUT_DIR`
to redirect the output directory, e.g.
`MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py` writes
`/tmp/out/entry.txt` instead. The script asserts the line is a
single line of 1–160 characters (the entry is 102) before writing,
and sets the output file mode to 644.

## License

MIT — see `LICENSE`.
