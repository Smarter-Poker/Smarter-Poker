# How do I split a river range into value, bluffs and checks in the Polarized Betting game?

[Advanced decisions practice exercises](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

You reach the river with a medium-strength hand and bet it because betting feels active. Better hands call, worse hands fold, and the bet achieves nothing.

## The concept this game drills

**Polarized Betting** is a poker math exercise in the Advanced category. Questions cover bluff catching, value bets and defence thresholds, with stated inputs and four answer choices followed by the calculation.

A polarized betting range contains strong value hands and bluffs, with little in between. Medium-strength hands that can win a showdown are usually better checked, because a bet rarely gets called by worse or folds out better.

## Worked exercise

On the river you sort your hands into three groups.

- Strong value hands: 8 combinations. These bet.
- Hands with no showdown value: 4 combinations. These bluff.
- Medium showdown hands: these check.

You bet the size of the pot, 100 into 100.

1. Betting range: 8 + 4 = 12 combinations.
2. Bluff share: 4 ÷ 12 = 33.33%.
3. The caller risks 100 to win a final pot of 300, so the price is 100 ÷ 300 = 33.33%.

The bluff share equals the caller's price. A bluff catcher wins exactly as often as it needs to, so calling and folding are worth the same.

Now place a medium hand in that betting range. It is not a bluff, because it can win at showdown. It is not strong value, because the hands that call beat it. Checked instead, it keeps its showdown value.

## A common mistake

The frequent error is betting medium hands "for protection" on the river, when no cards are left to come. A second error is letting the bluff count drift. With a pot-sized bet and 8 value combinations, 6 bluffs would be a share of 6 ÷ 14 = 42.86%, well above the price, and calling becomes clearly profitable.

Sort a river range of your own, then [Open Polarized Betting](https://smarter.poker/hub/training/play/adv-018).

## Related reading

- [How do I compare two expected values with different units in the Solver Output Math game?](solver-output-math.md)
- [How do I combine blockers, a mixed frequency and a bet size in the Strategy Math Challenge game?](strategy-math-challenge.md)
- [Polarized Betting](../../manual/advanced-decisions-practice-exercises.md#polarized-betting) in the player and organizer manual
