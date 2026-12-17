# How does bet size change the caller's price and the folds a bluff needs in the Bet Sizing Theory game?

[Advanced decisions practice exercises](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

You are choosing between a small bet and a large one with a bluff. The small bet is cheap but easy to call. The large bet is expensive but harder to call. Two numbers describe the trade.

## The concept this game drills

**Bet Sizing Theory** is a poker math exercise in the Advanced category. Questions use bet sizes, bluff thresholds and call prices, with stated inputs and four answer choices followed by the calculation.

Every bet size sets two figures at once:

- the caller's price, which is the call divided by the final pot
- the fold rate a pure bluff needs, which is the bet divided by pot plus bet

## Worked exercise

The pot is 90.

**Bet one third of the pot: 30.**

1. Final pot after a call: 90 + 30 + 30 = 150.
2. Caller's price: 30 ÷ 150 = 20%.
3. Folds a pure bluff needs: 30 ÷ (90 + 30) = 30 ÷ 120 = 25%.

**Bet the pot: 90.**

1. Final pot after a call: 90 + 90 + 90 = 270.
2. Caller's price: 90 ÷ 270 = 33.33%.
3. Folds a pure bluff needs: 90 ÷ (90 + 90) = 90 ÷ 180 = 50%.

| Bet | Caller needs | Bluff needs folds |
|---|---|---|
| One third pot | 20% | 25% |
| Full pot | 33.33% | 50% |

The larger bet asks more of both players. The caller needs a stronger hand, and the bluff needs to work twice as often.

## A common mistake

The common error is using the same denominator for both figures. The caller's price includes the call in the final pot. The bluff threshold does not, because the bluffer is risking the bet to win the pot as it stood.

A second error is turning a fraction into chips carelessly. One third of 90 is 30, not 33.

Work both sizes on paper, then [Open Bet Sizing Theory](https://smarter.poker/hub/training/play/adv-014).

## Related reading

- [How do I check whether a population tendency applies to my spot in the Population Reads game?](population-reads.md)
- [How much is a change in an opponent's fold rate worth in the Exploit Math game?](exploit-math.md)
- [Bet Sizing Theory](../../manual/advanced-decisions-practice-exercises.md#bet-sizing-theory) in the player and organizer manual
