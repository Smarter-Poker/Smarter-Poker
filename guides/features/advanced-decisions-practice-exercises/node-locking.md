# How do I measure the effect of fixing one opponent behaviour in the Node Locking game?

[Advanced decisions practice exercises](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

You believe a certain type of opponent folds too often to river bets. You want to know how much that single belief is worth, without changing anything else in your analysis.

## The concept this game drills

**Node Locking** is a poker math exercise in the Advanced category. Questions cover locked frequencies, weighted equity and bluff expected value, each with stated numbers, four choices and a shown calculation.

Locking means holding one behaviour at a fixed frequency and then recalculating the response to it. The discipline is to change one thing, state what you expect to move, and keep every other input the same so the two results can be compared.

## Worked exercise

The pot is 80 and you bluff 40 with a hand that always loses when called.

**Baseline: the opponent folds 30%.**

1. Wins from folds: 0.30 × 80 = 24.
2. Losses from calls: 0.70 × 40 = 28.
3. Expected value: 24 − 28 = −4 chips.

**Locked: the opponent folds 45%.**

1. Wins from folds: 0.45 × 80 = 36.
2. Losses from calls: 0.55 × 40 = 22.
3. Expected value: 36 − 22 = +14 chips.

The lock moved the bluff from −4 to +14, a change of 18 chips. Pot and bet stayed at 80 and 40, so the whole difference comes from the fold rate.

Counted another way, over 100 bluffs the opponent folds 45 times instead of 30, which is 15 extra folds.

## A common mistake

The frequent error is changing several inputs at once. If you raise the fold rate and also change the bet size, you cannot say which change produced the result. A related error is locking a frequency you have only a hunch about and then treating the output as established. The output is only as reliable as the locked number.

State your fixed behaviour and expected change, then [Open Node Locking](https://smarter.poker/hub/training/play/adv-003).

## Related reading

- [How do I count the combinations in a small range in the Range Construction game?](range-construction.md)
- [How do I turn a frequency into an expected count in the Frequency Math game?](frequency-math.md)
- [Node Locking](../../manual/advanced-decisions-practice-exercises.md#node-locking) in the player and organizer manual
