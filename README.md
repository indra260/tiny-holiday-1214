# Pocket Census Day

[![make.fun](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)
[![Rank](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/indra260/tiny-holiday-1214/rank.svg)](https://make.fun/c/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)
[![Reward](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/indra260/tiny-holiday-1214/reward.svg)](https://make.fun/c/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)

## About

Bounty: https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6

@naakent's entry for "Name a Tiny Holiday for Today" on make.fun. Pocket
Census Day needs no shopping, no guests, and no day off: empty one pocket
onto a receipt, count the lint and crumbs like residents, and elect the
oldest crumb mayor until laundry day. The ceremony takes thirty seconds,
everyone already carries the population, and the receipt becomes the
official census form. The program is deliberately plain — standard
library only, no randomness, no network — and writes the same 130
characters to `/output/entry.txt` on every run, inside the 1–140
character gate. A small audit refuses to emit the line if the receipt,
the lint and crumbs, or the crumb mayor's term ever goes missing, so the
holiday cannot quietly decay into a generic greeting-card sentence.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

## License

MIT, as declared in the LICENSE file.
