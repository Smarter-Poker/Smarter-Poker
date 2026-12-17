# How do I calculate the value of a bet that can be called?

[Tool articles](README.md) · [All guides](../README.md) · [A–Z feature index](../topics.md)

A bet can win in two ways. The opponent folds, or the opponent calls and you win at showdown. The [multi-street expected value calculator](https://smarter.poker/tools/multi-street-ev-calculator) weighs every branch. One worked example shows the method.

## A single bet, worked through

The pot is 100 and you bet 50. You estimate a fold 40 percent of the time. When called, you win the showdown 30 percent of the time, and no more betting takes place.

- Fold, 40 percent: you gain the 100 already in the pot.
- Call and win, 18 percent: you gain the 100 plus the opponent's 50.
- Call and lose, 42 percent: you lose your 50.

Multiply and add: 40 plus 27 minus 21 gives 46. The bet gains 46 on average.

## Adding a street

Each extra street splits a branch again. If 60 percent of hands reach the turn and half of those reach the river, 30 percent take that full path. Weight each final outcome by the product of every probability along the way, and count every chip you paid to get there.

## Compare with the alternative

A positive figure is not the end of the question. Compare the bet with checking. If checking wins the 100 pot 45 percent of the time at showdown, it is worth 45, and the bet's edge is one chip.

The result is only as good as the estimates. Change the fold frequency by ten points and see whether the decision changes.

## Related reading

- [How much equity do I need to call a bet?](pot-odds-calculator.md)
- [How often does ace-king beat a pocket pair?](poker-odds-calculator.md)
- [Calculating a price at the table](../manual/calculating-a-price-at-the-table.md#multi-street-expected-value) in the player and organizer manual
- [All Smarter.Poker tools](https://smarter.poker/tools)
