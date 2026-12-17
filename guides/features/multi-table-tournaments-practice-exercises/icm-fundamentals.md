# How does ICM turn tournament chips into prize equity?

[Multi-table tournaments practice exercises](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

Three players are left and all have the same stack. Two of them play a pot and chips move between them. The third player folded, yet that player's expected prize has changed.

## The concept

The Independent Chip Model, or ICM, estimates each player's share of the remaining prizes from the stacks. The chance of finishing first equals your share of the chips. The chances of second and third depend on how everyone else's chips are spread. Prize equity is therefore different from chip share. This game practices first-place probability, second-place probability and ICM prize equity with the numbers given in each question.

## Worked exercise

Use example prizes of 50, 30 and 20 units.

Start: players A, B and C each hold 1,000 chips. Each has a 33.3% chance of first and prize equity of 100 / 3, about 33.3 units.

Now B loses 500 to C. Stacks: A 1,000, B 500, C 1,500.

- A's chance of first is still 1,000 / 3,000, about 33.3%.
- A's chance of second: C wins first half the time and A then takes second 1,000 / 1,500 of the time, about 33.3%. B wins first one time in six and A then takes second 1,000 / 2,500 of the time, about 6.7%. Total: 40%.
- A's chance of third: 100% - 33.3% - 40% = 26.7%.
- A's prize equity: 0.333 x 50 + 0.40 x 30 + 0.267 x 20 = 34.0 units.

A gained about 0.7 units without playing. B fell to 27.5 and C rose to 38.5. The three figures still total 100.

## Common mistake

Treating chip share as prize share. C holds half the chips but only 38.5 of the 100 units, because a player can win first prize only once. Each additional chip is worth less than the one before it.

## Practice it in the game

Open [ICM Fundamentals](https://smarter.poker/hub/training/play/mtt-002) in Training. Read the numbers and assumptions given in each question, choose an answer, then review the calculation shown. The questions you see can vary, so work the exercise above on paper first.

## Related reading

- [How do I work out who is under pressure on the tournament bubble?](bubble-pressure.md)
- [How do payout structures change the value of moving up at a final table?](final-table-icm.md)
- [ICM Fundamentals](../../manual/multi-table-tournaments-practice-exercises.md#icm-fundamentals) in the player and organizer manual
