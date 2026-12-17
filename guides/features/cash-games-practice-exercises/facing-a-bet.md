# How do I calculate pot odds when I am facing a bet?

[Cash games practice exercises](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

The pot is 30 and your opponent bets 15. Before thinking about your cards, you can write down exactly how often a call needs to win.

## The concept

The price of a call is the amount you must put in divided by the final pot, which is the pot after your call goes in. That fraction is the break-even equity: win more often than that and the call gains chips over time, win less often and it loses them. This game practices call thresholds, blind defense and the expected value of a call with the numbers given in each question.

## Worked exercise

Heads-up:

1. Pot before the bet: 30. Bet: 15. Your call: 15.
2. Final pot: 30 + 15 + 15 = 60.
3. Price: 15 / 60 = 25%.

Now suppose a second player has already called the 15 before the action reaches you.

1. Pot facing you: 30 + 15 + 15 = 60.
2. Final pot after your call: 75.
3. Price: 15 / 75 = 20%.

The extra caller lowers your price by five points. To check a call's value, try 30% equity in the heads-up case: you win 45 three times in ten and lose 15 seven times in ten, so 0.30 x 45 - 0.70 x 15 = 13.5 - 10.5 = +3 per call.

## Common mistake

Dividing the call by the pot facing you: 15 / 45 gives 33%, which is too high. The pot is laying 45 to 15, or 3 to 1, and 3 to 1 means one part in four, so the true figure is 25%. Use the final pot, including your own call, as the divisor every time.

## Practice it in the game

Open [Facing A Bet](https://smarter.poker/hub/training/play/cash-003) in Training. It may also appear under the name Defense Matrix. Read the numbers and assumptions given in each question, choose an answer, then review the calculation shown. The questions you see can vary, so work the exercise above on paper first.

## Related reading

- [How do I decide whether a river bet is a value bet?](river-value.md)
- [How do I calculate the maximum raise in pot-limit Omaha?](omaha-pot-limits.md)
- [Facing A Bet](../../manual/cash-games-practice-exercises.md#facing-a-bet) in the player and organizer manual
