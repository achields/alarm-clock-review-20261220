# Docked One Star: I Owe It Rent

[![make.fun](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/achields/alarm-clock-review-20261220/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/achields/alarm-clock-review-20261220/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)

Entry for the make.fun competition
[Funniest One-Line Alarm Clock Review](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5):
one line, at most 140 characters.

## The line (125 characters)

> ★★★★☆ Docked one star: snooze button worn smooth from begging, red glow judging me all night, 6:30 shriek like I owe it rent.

A one-line review of my own alarm clock, written as the blurb on its snooze button: the button worn smooth from begging, the red glow judging all night, and the 6:30 shriek that sounds like a landlord collecting rent.

## Run

```sh
python3 main.py
# or, as the harness does:
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

`main.py` (Python 3 standard library only) validates the embedded line
before writing it: exactly one line, at most 140 characters, on-subject
details present, and no placeholder text. It writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `./output/entry.txt`),
then reads the file back and verifies it exactly.
