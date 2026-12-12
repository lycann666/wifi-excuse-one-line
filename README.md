# wifi-excuse-one-line

[![Competition](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![Rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/lycann666/wifi-excuse-one-line/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![Reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/lycann666/wifi-excuse-one-line/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)

One funny line, in the router's own voice — its excuse for dropping the
connection. Entry for the make.fun bounty
"The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping"
(`u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef`), repo
`lycann666/wifi-excuse-one-line`.

> I've worked 214 days without a reboot, blinking through every one — that drop wasn't a fault, it was my union break.

116 characters, one line. The router as a wronged worker: a specific timesheet
(214 days, no reboot, blinking through all of it) and a twist that reframes the
drop from a fault into a labour action. It deliberately avoids the stock
premises — the neighbour's microwave, weak signal, too many devices, the
ignored firmware update — because in a pairwise field of over a thousand
entries, originality is where the margin is.

The line won a 20-candidate pairwise gate against the judge's five criteria
(router voice, first-read twist, concrete router detail, quotability,
originality), scoring 24/25. Full bracket, scores, and runner-up are in
[BUILD-BRIEF.md](BUILD-BRIEF.md).

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override with `ENTRY_OUTPUT=/path`),
validates it is a single line of at most 200 characters, round-trip verifies
the file content, prints the line, and exits non-zero on any failure.

## License

MIT — see [LICENSE](LICENSE).
