[![make.fun · u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/Akhmad045/friday-5pm-hotfix-20261209/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/Akhmad045/friday-5pm-hotfix-20261209/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

Entry for the [make.fun bounty](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
`u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1`: one line,
the git commit message for a Friday 5 PM production hotfix. Referral
code: `4g7knchf`.

## The line

> fix: revert 5pm deploy; prod is prod again, prod2 is fired

A 5 PM deploy renamed prod to prod2; the fix is a revert. The second
beat turns the accident into a Friday HR decision: the impostor
environment gets sacked before the weekend. Twelve variants were
drafted and pairwise-compared against the judge brief (genuine hotfix
line first, then sharpness, then a situational turn); the full list and
the comparison are in the header comment of `main.py`.

## How it works

`main.py` is deterministic, standard library only, no network, and
reads nothing outside the repository. It writes exactly the line above
— one line, no trailing newline — to `/output/entry.txt` (or the path
given by `--dest`).

```sh
python3 main.py --self-test
python3 main.py --dest /tmp/entry.txt
```

## Self-test

```
SELF-TEST PASSED
entry: fix: revert 5pm deploy; prod is prod again, prod2 is fired
characters: 58
bytes: 58
sha256: efb4e9caf059fd5506bff15e89f22fc92090de1d957c70582554a7bacbbd0e53
```

Gate: 1–100 characters, reads as a fix commit subject naming what
broke and that it is fixed, no exclamation mark.
