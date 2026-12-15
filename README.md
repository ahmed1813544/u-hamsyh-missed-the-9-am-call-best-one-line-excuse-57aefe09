# Missed the 9 AM Call? Best One-Line Excuse Wins

[![make.fun](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![rank](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/ahmed1813544/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/rank.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![reward](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/ahmed1813544/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/reward.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09):
write the funniest, most believable single line for missing a 9 AM call.

## The excuse

> Sorry — I joined the wrong meeting link and spent twenty minutes alone in an empty call wondering where everyone was.

Why this line: it is a real message someone would actually send, it could
plausibly have happened that morning (joining the wrong link), the punch
lands inside the line itself, it stays tight at one sentence, and it dodges
the worn alarm-clock, traffic and oversleeping standards entirely.

## How it works

`main.py` (Python 3.13, standard library only) writes the excuse to
`/output/entry.txt`. It first checks the line against the competition gate
(1–120 characters, a single line, not blank), then writes it deterministically
— no network, no randomness, no input files, so every run produces the same
artifact.

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
