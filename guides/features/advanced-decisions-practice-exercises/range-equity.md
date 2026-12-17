# Why does my equity against a range change with the weighting in the Range Equity game?

[Advanced decisions practice exercises](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

You estimate your hand's equity against an opponent who holds one of two hand types. You average the two numbers and move on. The answer is off, because the two types are not equally common.

## The concept this game drills

**Range Equity** is a poker math exercise in the Advanced category. Its questions use weighted equity, equity differences and range shares, with stated inputs and four answer choices followed by the calculation.

Equity against a range is a weighted average of your equity against each part. The weights should be the share of the range each part occupies, measured in combinations.

## Worked exercise

Assume your hand has 20% equity against the opponent's pocket pair and 54% against their suited hand. These equities are stated inputs for the exercise.

**Equal class weights.**

1. Each class gets a weight of one half.
2. Equity: (20 + 54) ÷ 2 = 37%.

**Combination weights.**

1. The pair has 6 combinations and the suited hand has 4, for 10 in total.
2. Weights: 6 ÷ 10 = 60% and 4 ÷ 10 = 40%.
3. Equity: 0.60 × 20 + 0.40 × 54 = 12 + 21.6 = 33.6%.

The result moved from 37% to 33.6%, a difference of 3.4 percentage points, because the class you do worse against is the larger one.

## A common mistake

The standard error is averaging across classes as if each were equally likely. It overstates your equity whenever the hands that beat you have more combinations, and understates it in the opposite case.

A second error is forgetting that visible cards change the weights. If one of your cards removes some of the opponent's combinations, recount before weighting.

Also keep the units straight. The gap between 37% and 33.6% is 3.4 percentage points, not 3.4 percent of your equity.

Compute both versions, then [Open Range Equity](https://smarter.poker/hub/training/play/adv-008).

## Related reading

- [How do I compare the strongest hands each player can hold in the Nut Advantage game?](nut-advantage.md)
- [How do I check which boards my opening range connects with in the Board Coverage game?](board-coverage.md)
- [Range Equity](../../manual/advanced-decisions-practice-exercises.md#range-equity) in the player and organizer manual
