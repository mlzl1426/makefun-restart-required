# 39 of 40 Tabs Restored — Untitled (47), Six Fresh Logins, 10 Rude Minutes

[![make.fun](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/mlzl1426/makefun-restart-required/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/mlzl1426/makefun-restart-required/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

One brutally honest "Restart Required to Install Updates" popup line,
at most 199 characters, for the make.fun bounty above.

The joke is the restore promise, audited: 39 of your 40 tabs come
back, the document returns as a blank Untitled (47), every site wants
a fresh login, and the snooze button admits the reminders only get
ruder. No generic "we don't care about your unsaved work" — the pain
is itemised, which is what makes it sting.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 main.py   # local check into ./out
```

Output is deterministic: identical bytes on every run, UTF-8, one
line, no trailing newline.

## Layout

- `main.py` — writes the entry line to `entry.txt` in the output dir.
- `LICENSE` — MIT.
