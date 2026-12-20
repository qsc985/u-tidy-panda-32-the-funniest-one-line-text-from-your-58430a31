# The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze

[![make.fun · u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31) [![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/qsc985/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31) [![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/qsc985/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31)

Entry for the make.fun bounty "The Funniest One-Line Text From Your
Alarm Clock After the Fifth Snooze". `main.py` (pure Python 3 standard
library) writes one line of 1-139 characters to `entry.txt` in the
output directory: the text an alarm clock would send after the fifth
snooze — in this case, the clock doing the snooze arithmetic out loud,
resigning ("I'm clocking out") while the blanket wins and the 9am
meeting gets the traffic excuse.

## Run

```sh
python3 main.py
```

That writes `/output/entry.txt`. For a local test, override the output
directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/alarm-test python3 main.py
cat /tmp/alarm-test/entry.txt
```
