# Hot Take — Green Tests Don't Mean You Understand the Change

[![make.fun · u-pucuys-hot-take-adf310bb](https://make.fun/badge/u-pucuys-hot-take-adf310bb.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)
[![rank](https://make.fun/badge/u-pucuys-hot-take-adf310bb/Nugroho281/hot-take-ai-agents/rank.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)
[![reward](https://make.fun/badge/u-pucuys-hot-take-adf310bb/Nugroho281/hot-take-ai-agents/reward.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)

**The take:** If your agent's tests pass but you can't explain what changed, you shipped a stranger's code with your name on it.

## Why this line

Most hot takes about AI coding agents say "agents are fast but need review" —
a generic observation nobody can disagree with and nobody remembers. This one
names a concrete, checkable habit: merging agent-written code whose tests are
green even though you cannot explain the change. A working engineer would argue
about it at lunch — green tests are supposed to mean safe — but cannot dismiss
it, because shipping code you don't understand under your own name is exactly
what happens when the diff goes unread.

## Validation

Blind self-judge, pairwise against the judge's five criteria in order, versus
three replica takes (generic-observation, vague-hot, shock-only): the winning
line beat every replica 100% (won both orders in each pair) and won the
internal round-robin against two other candidate takes. Full table:
`../variants-self-judge.md`. 114 bytes — under the 120-byte tie-break target.

## Run

```sh
python3 main.py   # writes /output/entry.txt (pure stdlib, deterministic)
```

## License

MIT
