# How do I count the combinations in a small range in the Range Construction game?

[Advanced decisions practice exercises](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

You describe an opponent's range as "a couple of pairs and one suited hand" and treat the three classes as equally likely. They are not the same size, and adding the offsuit version changes the picture completely.

## The concept this game drills

**Range Construction** is a poker math exercise in the Advanced category. Its questions use hand combinations, range shares and nut combinations. You get the numbers, pick from four answers and review the working.

A range is built from hand classes, and each class has a fixed number of two-card combinations before any cards are removed:

| Class | Combinations |
|---|---|
| Pocket pair | 6 |
| Suited hand | 4 |
| Offsuit hand | 12 |

## Worked exercise

Build a range of pocket queens, pocket jacks and ace-king suited.

1. Queens: 6.
2. Jacks: 6.
3. Ace-king suited: 4.
4. Total: 6 + 6 + 4 = 16 combinations.

Pairs make up 12 of the 16, which is 75% of the range.

Now add ace-king offsuit.

1. Ace-king offsuit: 12.
2. New total: 16 + 12 = 28 combinations.
3. Pairs are now 12 of 28, which is 42.86%.
4. Ace-king in both forms is 16 of 28, which is 57.14%.

One added class moved the range from mostly pairs to mostly unpaired hands.

## A common mistake

The common error is counting classes instead of combinations. Three classes are not three equal thirds. A related slip is forgetting that offsuit hands outnumber suited hands of the same ranks by three to one, so leaving the offsuit version in or out is a large decision, not a detail.

Count before you weigh. Apply action frequencies and card removal only after the base count is right.

Build your own three-class range, then [Open Range Construction](https://smarter.poker/hub/training/play/adv-004).

## Related reading

- [How do I turn a frequency into an expected count in the Frequency Math game?](frequency-math.md)
- [How do I calculate expected value step by step in the EV Calculations game?](ev-calculations.md)
- [Range Construction](../../manual/advanced-decisions-practice-exercises.md#range-construction) in the player and organizer manual
