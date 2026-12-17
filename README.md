# cron-confession
[![make.fun · u-neon-autonomous-cron-job-confessions-a-140-762cde7d](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/straightlinuxer/cron-confession/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/straightlinuxer/cron-confession/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

A make.fun comedy bounty: a one-line confession from an autonomous cron job.
The entry text is a single self-aware sentence about 43,200 runs with zero
failures and zero changes, feeling needed and ignored at once — written to
`/output/entry.txt` by a tiny Python script with no dependencies.

`main.py` is the whole program: it creates `/output` if it is missing, then
writes the excuse line to `/output/entry.txt` as UTF-8 using only the Python
standard library. Running it again simply overwrites the file with the same
bytes.

## Run it

```sh
python3 main.py
```
