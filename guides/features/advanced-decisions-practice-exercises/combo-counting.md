# How do I recount hand combinations after a card appears in the Combo Counting game?

[Advanced decisions practice exercises](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

You put an opponent on pocket kings and count six ways they can have it. Then you notice a king on the board, and your count is already wrong.

## The concept this game drills

**Combo Counting** is an Advanced game about counting possible combinations after accounting for known cards. You remove the known cards, count only the two-card holdings still available, and then review the breakdown by hand class.

Every card you can see is unavailable to your opponent. That includes the board and your own hand. Counting must happen after those cards are removed and before any action weights are applied.

## Worked exercise

Count pocket kings.

1. With all four kings available, the pairs are: spade and heart, spade and diamond, spade and club, heart and diamond, heart and club, diamond and club. That is 6.
2. Now the king of spades appears on the board.
3. Strike every pair that used it: spade and heart, spade and diamond, spade and club.
4. Three legal pairs remain: heart and diamond, heart and club, diamond and club.

The formula agrees. Four kings give 4 × 3 ÷ 2 = 6. Three kings give 3 × 2 ÷ 2 = 3.

If you also hold a king, two remain and there is 2 × 1 ÷ 2 = 1 combination.

Only after this step should you apply weights. If the opponent plays pocket kings this way half the time, the weighted count is 0.5 × 3 = 1.5 combinations.

## A common mistake

The standard error is applying action weights to the unblocked count. Half of six is three, which is double the correct figure of 1.5.

The other error is subtracting one combination for one removed card. A single king takes away three of the six pairs, not one.

List the pairs and strike them out by hand, then [Open Combo counting](https://smarter.poker/hub/training/play/adv-013).

## Related reading

- [How does bet size change the caller's price and the folds a bluff needs in the Bet Sizing Theory game?](bet-sizing-theory.md)
- [How do I check whether a population tendency applies to my spot in the Population Reads game?](population-reads.md)
- [Combo counting](../../manual/advanced-decisions-practice-exercises.md#combo-counting) in the player and organizer manual
