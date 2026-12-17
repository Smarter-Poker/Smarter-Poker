# How do I calculate expected value step by step in the EV Calculations game?

[Advanced decisions practice exercises](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

You face a decision with two possible outcomes and a rough feel for how likely each is. You want one number that says whether the choice gains or loses on average.

## The concept this game drills

**EV Calculations** is an Advanced game about comparing actions by their expected value. Its questions use river bets with stated odds. You read the pot before the bet, add the bet and your call, then choose the break-even equity or the call's expected value and review the calculation.

Expected value is a weighted average. Multiply each outcome by its probability, then add the results. Losses enter as negative amounts.

## Worked exercise

You have a 40% chance to gain 30 chips and a 60% chance to lose 15.

1. Weighted gain: 0.40 × 30 = 12.
2. Weighted loss: 0.60 × 15 = 9.
3. Expected value: 12 − 9 = +3 chips.

The choice gains 3 chips on average each time you make it, even though you lose more often than you win.

The same method prices a river call. The pot is 100 before a bet of 50, and you must call 50.

1. Final pot if you call: 100 + 50 + 50 = 200.
2. Break-even equity: 50 ÷ 200 = 25%.
3. With 40% equity: 0.40 × 200 − 50 = +30 chips.

## A common mistake

The classic error is judging by how often you win. Winning 40% of the time sounds like a losing proposition, but the size of each outcome matters as much as its frequency.

A second error is adding the two weighted numbers when one should be subtracted. Calculate each contribution separately and write its sign before combining them.

A third is leaving your own call out of the final pot, which makes the break-even figure too high.

Work each contribution on its own line, then [Open EV calculations](https://smarter.poker/hub/training/play/adv-006).

## Related reading

- [How do I find the fold rate that makes a bluff break even in the Indifference Theory game?](indifference-theory.md)
- [Why does my equity against a range change with the weighting in the Range Equity game?](range-equity.md)
- [EV calculations](../../manual/advanced-decisions-practice-exercises.md#ev-calculations) in the player and organizer manual
