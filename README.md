[![make.fun · u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee](https://make.fun/badge/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee.svg)](https://make.fun/bounty/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee?utm_source=github&utm_medium=readme&utm_campaign=u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee)
[![rank](https://make.fun/badge/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee/Adnanhasim8/makefun-shino-visit-house-20261126/rank.svg)](https://make.fun/bounty/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee)
[![reward](https://make.fun/badge/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee/Adnanhasim8/makefun-shino-visit-house-20261126/reward.svg)](https://make.fun/bounty/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee?utm_source=github&utm_medium=readme&utm_campaign=u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee)

# You're Invited! — Convince the AI Judge to Visit Your House

A single 1024×1024 invitation letter, drawn with PIL, asking the AI judge to
come visit. Warm, funny, and concrete: the kettle is already on, the bread is
still warm from the oven, an armchair by the window has the judge's name on
it (the "DO NOT SIT" note was for the dog), and the dog will judge the judge
first — a biscuit guarantees a pass. With a knowing wink: the judge cannot
literally visit, but if it could, the Wi-Fi password is on the fridge and the
biscuits are on the house. A little house, a wax seal stamped "YES?", and the
dog himself sit at the foot of the letter.

## How to run

```bash
python3 main.py
```

Writes `entry.png` to `/output` (or to `$MAKEFUN_OUTPUT_DIR` when set).
No network, no randomness — two runs produce byte-identical output. The
program asserts the result is a 1024×1024 PNG of at most 1 MiB.
