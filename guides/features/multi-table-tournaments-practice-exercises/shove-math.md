# How do I calculate the break-even fold frequency for an all-in shove?

[Multi-table tournaments practice exercises](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

A short stack moves all in before the flop, risking ten big blinds to pick up two already in the middle. The first number to find is how often everyone must fold for the shove to break even.

## The concept

A shove wins the pot outright when everyone folds and goes to showdown when someone calls. If the shoving hand had no chance when called, the break-even fold frequency would be risk divided by risk plus reward. Real hands win some showdowns, which lowers the requirement. This game practices all-in pot odds, break-even steals and the expected value of all-in calls with the numbers given in each question.

## Worked exercise

With no equity when called:

1. Risk: 10. Reward: 2.
2. Break-even fold frequency: 10 / (10 + 2) = 10 / 12, about 83.3%.

Now give the hand 30% equity when called by one player who was not in the blinds.

1. Showdown pot: 10 + 10 + 2 = 22.
2. Average return: 0.30 x 22 = 6.6. Net result when called: 6.6 - 10 = -3.4.
3. Break-even: 2 x f = 3.4 x (1 - f), so f = 3.4 / 5.4, about 63.0%.

Thirty percent equity cuts the required fold frequency from 83.3% to 63.0%. The same method answers the caller's side: calling 10 into a final pot of 22 needs 10 / 22, about 45.5%.

## Common mistake

Stopping at the 83.3% figure and concluding the shove is bad. That number assumes the hand always loses when called, which is almost never true. Add showdown equity before judging the play.

## Practice it in the game

Open [Shove Math](https://smarter.poker/hub/training/play/mtt-001) in Training. It may also appear under the name Push/Fold Mastery. Read the numbers and assumptions given in each question, choose an answer, then review the calculation shown. The questions you see can vary, so work the exercise above on paper first.

## Related reading

- [How does ICM turn tournament chips into prize equity?](icm-fundamentals.md)
- [How do I work out who is under pressure on the tournament bubble?](bubble-pressure.md)
- [Shove Math](../../manual/multi-table-tournaments-practice-exercises.md#shove-math) in the player and organizer manual
