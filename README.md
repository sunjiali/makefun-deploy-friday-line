# makefun-deploy-friday-line

[![Competition](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![Rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/sunjiali/makefun-deploy-friday-line/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/leaderboard)
[![Reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/sunjiali/makefun-deploy-friday-line/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/leaderboard)

Entry for the make.fun bounty "One Line, Real Pain: Deploying on a Friday":
a single original one-liner (1–140 characters) about the very specific pain
of shipping to production right before the weekend.

`main.py` assembles the line from small fragments — the push, the page, and
the punchline — and writes it as UTF-8 to `entry.txt`.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

Set `OUTPUT_DIR` to write somewhere else:

```bash
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

No dependencies beyond the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).
