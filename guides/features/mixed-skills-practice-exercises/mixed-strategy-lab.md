# How do I assign two actions to one hand in the Mixed Strategy Lab game?

[Mixed skills practice exercises](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

Your study notes say a hand should "sometimes call and sometimes raise". That is not yet a strategy. It becomes one when each action has a weight and the weights account for every time the hand comes up.

## The concept this game drills

**Mixed Strategy Lab** is a poker math exercise in the Advanced category. Questions cover mixed frequencies, locked frequencies and sample frequencies, with stated inputs and four answer choices followed by the calculation.

A mixed strategy assigns a probability to each action for the same hand in the same spot. The probabilities must sum to one, because the hand always does something.

## Worked exercise

A hand calls with weight 0.7 and raises with weight 0.3.

1. Check the sum: 0.7 + 0.3 = 1.0.
2. Over 50 occurrences, expected calls: 0.7 × 50 = 35.
3. Expected raises: 0.3 × 50 = 15.
4. Check the counts: 35 + 15 = 50.

Now explain each action in ordinary language.

- **Call:** the hand is strong enough to continue and plays well after the flop, so most of the time it keeps the pot smaller and sees more cards.
- **Raise:** some of the time it raises so that the raising range is not made up only of the very strongest hands.

If you later fix the raise weight at 0.5, the call weight must become 0.5 too. Over 50 occurrences that is 25 raises, which is 25 − 15 = 10 more than before.

## A common mistake

The frequent error is weights that do not add to one. Writing "call 70%, raise 40%" accounts for 110% of the hand. Check the sum before using the numbers.

A second error is mixing with no reason. If you cannot say in a sentence why each action is present, you are not ready to apply the mix at the table.

A third is expecting exactly 35 and 15 in a real sample of 50. Those are averages.

Write weights and a sentence for each action, then [Open Mixed Strategy Lab](https://smarter.poker/hub/training/play/mixed-strategy-lab).

## Related reading

- [How do I keep units straight across mixed questions in the Poker Math Gauntlet game?](poker-math-gauntlet.md)
- [How do I run a hand discussion that finds the real disagreement in the Study Group game?](study-group.md)
- [Mixed Strategy Lab](../../manual/mixed-skills-practice-exercises.md#mixed-strategy-lab) in the player and organizer manual
