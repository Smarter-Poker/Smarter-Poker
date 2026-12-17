# How do I turn outs into a percentage?

[Tool articles](README.md) · [All guides](../README.md) · [A–Z feature index](../topics.md)

You hold four cards to a flush on the flop and an opponent bets. The useful question is how often the draw arrives. The [outs calculator](https://smarter.poker/tools/outs-calculator) gives the exact figure, and a short piece of arithmetic lets you check it.

## Exact numbers for three common draws

After the flop you can see five cards, so 47 are unseen.

| Draw | Outs | Next card | By the river |
| --- | --- | --- | --- |
| Flush draw | 9 | 19.1 percent | 35.0 percent |
| Open-ended straight draw | 8 | 17.0 percent | 31.5 percent |
| Gutshot | 4 | 8.5 percent | 16.5 percent |

The two-card figure comes from the chance of missing twice. With nine outs, the miss chance is 38 out of 47 and then 37 out of 46. Multiply them, subtract from one and you get 35 percent.

## The shortcut and its limit

Multiply outs by two for one card and by four for two cards. Nine outs gives 18 and 36, close to the exact 19.1 and 35.0. The shortcut drifts high as the count grows, so use the tool for big combination draws.

## Count honestly

An out is a card that wins the hand, not a card that improves it. A flush card that pairs the board can give an opponent a full house. Remove those before you enter a number. The "by the river" figure also assumes you see both cards, which requires that no later bet forces you out.

## Related reading

- [Who wins when two players hold the same pair?](who-wins-calculator.md)
- [What makes a flop wet or dry?](board-texture-analyzer.md)
- [Calculating a price at the table](../manual/calculating-a-price-at-the-table.md#outs) in the player and organizer manual
- [All Smarter.Poker tools](https://smarter.poker/tools)
