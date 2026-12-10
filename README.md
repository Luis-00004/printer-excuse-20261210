# The Printer Excuse Open

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/Luis-00004/printer-excuse-20261210/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/Luis-00004/printer-excuse-20261210/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)

Entry for the make.fun bounty **"The Printer Excuse Open"** (slug `u-crisp-walrus-32-the-printer-excuse-open-a4195cb8`), a $2 pot split across the top 3 entries, deadline 11 Dec 2026 07:10 WIB, fee $0. A tiny program that writes one excuse line for the moment the printer dies right as a deadline looms.

> The printer printed my excuse right on deadline — as a QR code, so I need my phone to read the apology it owes me.

## Angle

The printer does not jam, run out of toner, or print in the wrong language — it prints the excuse **perfectly, but as a QR code**. The excuse exists and is fully legible, just not to a human eye: you need your phone to read the apology it owes you. The joke is a format shift, not a broken machine.

## Run

```sh
python3 main.py
```

Writes the excuse line (no trailing newline) to `/output/entry.txt`. Pass an output path as an argument to write elsewhere, e.g. `python3 main.py /tmp/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
