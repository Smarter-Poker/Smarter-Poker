# How do I check that my stack can support three bets across flop, turn and river?

[Multi-table tournaments practice exercises](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

You plan to bet the flop, the turn and the river. Each bet is sized from a pot that grows with every call, so the river bet is much larger than the flop bet. The plan only works if the chips are there.

## The concept

A barrel is a bet on a later street that follows a bet on the street before. A triple barrel is three in a row. Because each called bet enlarges the pot, bets that are a fixed fraction of the pot grow quickly. This game practices barrels, bluff thresholds and bet sizes with the numbers given in each question.

## Worked exercise

Start with 40 in the middle and use half-pot bets that are called.

| Street | Pot before | Bet | Pot after call |
|---|---|---|---|
| Flop | 40 | 20 | 80 |
| Turn | 80 | 40 | 160 |
| River | 160 | 80 | 320 |

Total bet by each player: 20 + 40 + 80 = 140, which is 3.5 times the starting pot. Each stack must hold at least 140 at the start of the flop.

With 100 behind, the flop and turn bets use 60 and leave 40. The river bet can only be 40 into 160, a quarter of the pot. That offers the caller 40 / 240, about 16.7%.

Bluff threshold for the planned river bet: 80 into 160 with no equity needs folds 80 / 240, about 33.3% of the time. The 40 bet needs only 40 / 200 = 20%, and it also folds out fewer hands.

## Common mistake

Sizing the flop bet without looking ahead. If the stacks cannot fund the river bet you have in mind, change the flop and turn sizes so the final bet is the size you want.

## Practice it in the game

Open [Triple Barrel Math](https://smarter.poker/hub/training/play/mtt-024) in Training. Read the numbers and assumptions given in each question, choose an answer, then review the calculation shown. The questions you see can vary, so work the exercise above on paper first.

## Related reading

- [How do I build a final table worksheet for tournament decisions?](tournament-math-challenge.md)
- [How do I calculate the break-even fold frequency for an all-in shove?](shove-math.md)
- [Triple Barrel Math](../../manual/multi-table-tournaments-practice-exercises.md#triple-barrel-math) in the player and organizer manual
