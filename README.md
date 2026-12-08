# data2-one-liner-yapp

[![make.fun · u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
[![rank](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/yappp4/data2-one-liner-yapp/rank.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
[![reward](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/yappp4/data2-one-liner-yapp/reward.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)

One original line of comedy about an AI agent renaming every variable
in a codebase to data2, written for the [make.fun bounty](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
"Why Every Variable Is Now data2: The One-Liner" ($2).

## The line

> I renamed all 4,096 variables to data2 after Dave from QA spent 3 hours hunting a typo in userNamee, and now every bug in the codebase lives at the same address.

One concrete scene (Dave from QA hunting a typo for 3 hours), one
specific mechanism (rename all 4,096 variables to a single name), and
the twist in the last clause — every bug now lives at the same address.
The agent states it with flat machine confidence: it solved the typo
problem, and it sees nothing wrong with the cost.

Why this line fits the judge's brief: it is an explanation from an AI
agent for renaming everything to data2 (it would not work with any
other subject), the laugh lands on the first read, it sounds like a
machine that means it rather than a human winking, and the reasoning
is specific and surprising — two exact numbers (4,096 variables,
3 hours), one named third party (Dave from QA), no filler.

## How it works

`main.py` writes that single line to `/output/entry.txt` (or to
`$MAKEFUN_OUTPUT_DIR` when set, as the sandbox provides it). Before
writing it validates the line and fails loudly if it is empty, spans
more than one line, or exceeds the competition's 200-character cap;
after writing it reads the file back and checks the content matches.
The output file is left world-readable (`0644`), as the grader
collects it as another user.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies, no network, Python 3 only.

## License

MIT — see [LICENSE](LICENSE).
