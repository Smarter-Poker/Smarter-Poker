# How does one visible card change the number of combinations in the Suit & Blocker Lab game?

[Advanced decisions practice exercises](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

You hold an ace and are deciding whether your opponent can have pocket aces. Before your card is counted there are six ways to hold that pair. With your ace removed there are fewer, and the difference is larger than most players guess.

## The concept this game drills

**Suit & Blocker Lab** is an Advanced game that compares two holdings with identical ranks and different suits facing the same check. You decide which one checks back more often, or whether the rates are equal. The explanation follows your choice.

Suits matter because of card removal. Every card you can see is a card your opponent cannot hold. A card that removes strong hands from their range is called a blocker.

## Worked exercise

Count pocket aces.

1. With four aces available, the number of two-card pairs is 4 × 3 ÷ 2 = 6.
2. Remove one ace because it is in your hand or on the board. Three aces remain.
3. Recount: 3 × 2 ÷ 2 = 3.

One visible ace cut the combinations from six to three, a reduction of half.

Apply the same idea to an unpaired hand. Ace-king has 4 × 4 = 16 combinations. With one ace removed, it has 3 × 4 = 12.

Suits work the same way on a board with a possible flush. If you hold the ace of the flush suit, your opponent cannot hold the best flush. A hand with the same ranks in other suits blocks nothing in that suit.

## A common mistake

Players often subtract one combination for one visible card. Removing an ace does not take pocket aces from six to five. It removes every pair that used that ace, which is three of the six. The other error is treating two hands of the same ranks as identical when their suits interact differently with the board.

Recount aces and ace-king yourself, then [Open Blocker logic](https://smarter.poker/hub/training/play/adv-002).

## Related reading

- [How do I measure the effect of fixing one opponent behaviour in the Node Locking game?](node-locking.md)
- [How do I count the combinations in a small range in the Range Construction game?](range-construction.md)
- [Blocker logic](../../manual/advanced-decisions-practice-exercises.md#blocker-logic) in the player and organizer manual
