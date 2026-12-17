# How do I catch unit errors when doing cash game math?

[Cash games practice exercises](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

You work a hand out in chips, a study partner works it out in big blinds, and the two pot-odds answers do not match. Percentages do not depend on units, so one of you has mixed them.

## The concept

Any ratio of chips to chips, or big blinds to big blinds, gives the same percentage. A mismatch means a chip figure was divided by a big blind figure somewhere. Solving a hand both ways is a quick audit. This game combines prices after rake, raises and value bets with the numbers given in each question, and it is marked as a VIP game.

## Worked exercise

The big blind is 2 chips. The pot is 60 chips and the bet is 30 chips.

In chips:

1. Final pot: 60 + 30 + 30 = 120.
2. Price: 30 / 120 = 25%.

In big blinds:

1. Pot 30, bet 15, call 15. Final pot: 60.
2. Price: 15 / 60 = 25%.

The answers match. Now add rake capped at 4 chips, which is 2 big blinds.

- Chips: 30 / (120 - 4) = 30 / 116, about 25.9%.
- Big blinds: 15 / (60 - 2) = 15 / 58, about 25.9%.

They still match. If the 4 chip cap were subtracted from the big blind pot by accident, the result would be 15 / 56, about 26.8%, and the gap would expose the error.

## Common mistake

Converting the bet to big blinds while leaving the pot or the rake cap in chips. Pick one unit at the start, convert every figure once, and label each number as you write it down.

## Practice it in the game

Open [Cash Math Challenge](https://smarter.poker/hub/training/play/cash-025) in Training. Read the numbers and assumptions given in each question, choose an answer, then review the calculation shown. The questions you see can vary, so work the exercise above on paper first.

## Related reading

- [How do I work out the price of calling a preflop raise from each blind?](preflop-math.md)
- [How do I compare continuation bet sizes on the flop?](continuation-bet-sizing.md)
- [Cash Math Challenge](../../manual/cash-games-practice-exercises.md#cash-math-challenge) in the player and organizer manual
