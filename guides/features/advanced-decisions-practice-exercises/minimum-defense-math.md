# How do I derive the minimum defence frequency from a bet size in the Minimum Defense Math game?

[Advanced decisions practice exercises](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

An opponent bets half the pot on the river. You want to know how often you need to continue so that a pure bluff from them does not profit automatically.

## The concept this game drills

**Minimum Defense Math** is a poker math exercise in the Advanced category. Its questions use defence thresholds, fold thresholds and bluff thresholds, each with stated numbers, four choices and a shown calculation.

The minimum defence frequency is the complement of the bluff's break-even fold rate. If a bluff needs you to fold a certain share of the time to break even, you must continue with the rest.

## Worked exercise

The pot is 100 and the bet is 50. The bluff has zero equity when called.

1. The bluffer risks 50 to win 100.
2. Break-even fold rate: 50 ÷ (100 + 50) = 33.33%, or one third.
3. Minimum defence frequency: 1 − 1/3 = 2/3, or 66.67%.

Check the result. If you fold exactly one third of the time:

- Bluff wins: 1/3 × 100 = 33.33.
- Bluff loses: 2/3 × 50 = 33.33.
- Expected value: zero.

For comparison, a pot-sized bet of 100 into 100 has a break-even fold rate of 100 ÷ 200 = 50%, so the minimum defence is 50%.

## A common mistake

The frequent error is confusing this figure with the caller's price. Calling 50 to win a final pot of 200 needs 25% equity. That is a different question about one hand. The defence frequency is about how much of your whole range continues.

A second error is applying the number without its assumptions. It describes a zero-equity bluff in a simple model. When the bettor's bluffs have equity, or when the opponent rarely bluffs, the practical answer can differ.

Derive the half-pot case, then [Open Minimum Defense Math](https://smarter.poker/hub/training/play/adv-012).

## Related reading

- [How do I recount hand combinations after a card appears in the Combo Counting game?](combo-counting.md)
- [How does bet size change the caller's price and the folds a bluff needs in the Bet Sizing Theory game?](bet-sizing-theory.md)
- [Minimum Defense Math](../../manual/advanced-decisions-practice-exercises.md#minimum-defense-math) in the player and organizer manual
