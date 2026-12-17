# What bet size gets all the chips in by the river?

[Tool articles](README.md) · [All guides](../README.md) · [A–Z feature index](../topics.md)

You hold a very strong hand with two streets to play and want the whole stack in the middle without an oversized final bet. The [geometric bet calculator](https://smarter.poker/tools/geometric-bet-calculator) finds one pot fraction that, repeated on each street, uses the stack exactly.

## A two-street example

The pot is 100 and each player has 300 behind. Betting about 82 percent of the pot twice does it. The first bet is 82 into 100. After the call the pot is 265. The second bet is 218, which is again 82 percent of the pot and leaves nothing behind.

## A three-street example

With 100 in the pot and 1,300 behind, the answer is a full pot each time: 100, then 300, then 900. Those three bets total 1,300.

## Where the number comes from

Each called bet multiplies the pot by one plus twice the bet fraction. The final pot is the starting pot plus both stacks. The tool solves for the fraction that makes those match over the chosen number of streets.

## When to depart from it

Equal fractions grow the pot fastest when every bet is called. That suits ranges made of very strong hands and bluffs. With hands that want a call from weaker holdings, a smaller size may earn more. The geometric size is a reference point. Compare the size you planned with it and ask why they differ.

## Related reading

- [How do I calculate the value of a bet that can be called?](multi-street-ev-calculator.md)
- [How much equity do I need to call a bet?](pot-odds-calculator.md)
- [Calculating a price at the table](../manual/calculating-a-price-at-the-table.md#geometric-sizing) in the player and organizer manual
- [All Smarter.Poker tools](https://smarter.poker/tools)
