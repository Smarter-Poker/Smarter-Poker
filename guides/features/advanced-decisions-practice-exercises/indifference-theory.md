# How do I find the fold rate that makes a bluff break even in the Indifference Theory game?

[Advanced decisions practice exercises](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

You are on the river with a hand that cannot win at showdown. Betting risks chips, and giving up risks nothing. You want the exact fold rate at which the two choices are worth the same.

## The concept this game drills

**Indifference Theory** is a poker math exercise in the Advanced category. Questions cover bluff thresholds, bluff catching and defence thresholds, each with stated numbers, four choices and a shown calculation.

A player is indifferent between two actions when they have equal expected value. In a simple river model, giving up with a hopeless hand is worth zero. So the bluff is indifferent when its expected value is zero too.

## Worked exercise

The pot is 100 and you bet 50. When called you always lose. Let f be the fold rate.

1. When the opponent folds, you win the pot: f × 100.
2. When the opponent calls, you lose the bet: (1 − f) × 50.
3. Set the expected value to zero: f × 100 − (1 − f) × 50 = 0.
4. Expand: 100f − 50 + 50f = 0.
5. Solve: 150f = 50, so f = 50 ÷ 150 = 33.33%.

The shortcut is bet ÷ (pot + bet). For a pot-sized bet of 100 into 100, the threshold is 100 ÷ 200 = 50%.

Above the threshold the bluff gains. Below it the bluff loses. At the threshold, betting and giving up are equally valuable.

## A common mistake

The frequent error is using bet ÷ pot. For the half-pot bet that gives 50 ÷ 100 = 50%, which is the answer for a different bet size. The denominator must include the chips you risk as well as the chips you win.

A second error is forgetting the model's assumptions. The result holds for a hand with no chance of winning when called and with no later streets. If your hand can win a showdown by checking, giving up is not worth zero.

Derive it once by hand, then [Open Indifference Theory](https://smarter.poker/hub/training/play/adv-007).

## Related reading

- [Why does my equity against a range change with the weighting in the Range Equity game?](range-equity.md)
- [How do I compare the strongest hands each player can hold in the Nut Advantage game?](nut-advantage.md)
- [Indifference Theory](../../manual/advanced-decisions-practice-exercises.md#indifference-theory) in the player and organizer manual
