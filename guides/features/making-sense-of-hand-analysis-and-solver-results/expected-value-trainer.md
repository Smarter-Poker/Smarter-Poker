# How do I calculate the EV of a call in the Expected Value drill?

[Making sense of hand analysis and solver results](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

You face a river bet and want to know whether calling makes or loses chips on average. The Expected Value drill gives you a pot, a bet and your equity, and asks for the break-even point or the value of calling.

## Open the drill

The **Expected Value** entry page describes the game as calculating break-even equity and call EV for river bets with stated odds. The briefing shows **Content Basis** and **Difficulty**, with a **Play** button that opens the practice table.

**How It Works** gives the method in three steps:

1. **Read The Pot.** Start with the amount before the bet. Add the bet and your call.
2. **Check Your Math.** Choose the break-even equity or call EV and review the calculation.
3. **Climb The Levels.** Pass a level to advance to the next one.

## Work an example

The pot is 100. Your opponent bets 50. You have 30 percent equity.

- Final pot if you call: 100 + 50 + 50 = 200.
- Break-even equity: 50 ÷ 200 = 25 percent.
- EV of calling: 200 × 0.30 - 50 = 60 - 50 = 10.

You have more equity than the break-even point, and the call gains 10 on average.

## List every outcome

For decisions with more than two results, write each one out with its probability and its net change from this point.

| Outcome | Probability | Net change | Contribution |
| --- | --- | --- | --- |
| Call and win | 0.30 | +150 | +45 |
| Call and lose | 0.70 | -50 | -35 |

The total is 45 - 35 = 10, the same answer as before.

## Start at the decision

Winning nets 150 here, not 200, because 50 of the final pot is the call you are about to make. Chips you put in on earlier streets do not appear anywhere in the table. They are already in the pot and are part of what you can win.

Starting the calculation at the decision avoids counting those earlier chips twice. If you subtract them as a cost as well, a profitable call will look like a losing one.

## Related reading

- [How do I compare two hands on the same board with Hand comparison?](hand-comparison.md)
- [How do I upload a hand history for review?](hand-history-upload.md)
- [Expected value trainer](../../manual/making-sense-of-hand-analysis-and-solver-results.md#expected-value-trainer) in the player and organizer manual
