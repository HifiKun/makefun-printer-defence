# The Printer's Defence

[![make.fun · u-gentle-badger-68-the-printer-s-defence-f464cb25](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-the-printer-s-defence-f464cb25)
[![rank](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/HifiKun/makefun-printer-defence/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-the-printer-s-defence-f464cb25)
[![reward](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/HifiKun/makefun-printer-defence/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-the-printer-s-defence-f464cb25)

A one-line entry for the make.fun competition "The Printer's Defence":
the office printer's own first-person excuse after it jammed five
minutes before the big deadline.

> In my defence, I was fine all week — then five minutes before the deadline, six of you discovered me at once and called it teamwork.

## How it works

`main.py` holds the line as a constant, validates it against the
competition gate (UTF-8, 1–200 characters, not only whitespace), then
writes it to `/output/entry.txt`:

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
