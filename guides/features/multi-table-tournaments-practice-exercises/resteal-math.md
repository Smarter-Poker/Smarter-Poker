# How do I calculate whether a resteal shove is profitable?

[Multi-table tournaments practice exercises](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

A player in late position raises, and you suspect the raise is an attempt to take the blinds. With a medium stack you can move all in over the top. The chips already in the middle are the reward.

## The concept

A resteal is a reraise, often all in, against a player who is likely raising with a wide range of hands. It has two outcomes that must be kept apart: everyone folds and you collect what is in the middle, or someone calls and the hand goes to showdown. This game practices reraise pots, break-even steals and the expected value of all-in calls with the numbers given in each question.

## Worked exercise

Count the middle: small blind 0.5, big blind 1, big blind ante 1, original raise 2.2. Total: 4.7.

You shove 15 big blinds from the button.

Outcome 1, everyone folds: you win 4.7.

Outcome 2, the raiser calls: the pot is 15 + 15 + 2.5 = 32.5. With 35% equity your average return is 0.35 x 32.5 = 11.375, a net of 11.375 - 15 = -3.625.

Break-even fold frequency: 4.7 x f = 3.625 x (1 - f), so f = 3.625 / 8.325, about 43.5%.

With no equity when called, the same shove would need folds 15 / 19.7, about 76.1% of the time. Showdown equity is what makes the play workable.

## Common mistake

Counting only the raiser when estimating folds. The blinds are still to act behind a button shove and can wake up with a hand. The fold frequency you need applies to all remaining players combined.

## Practice it in the game

Open [Resteal Math](https://smarter.poker/hub/training/play/mtt-009) in Training. Read the numbers and assumptions given in each question, choose an answer, then review the calculation shown. The questions you see can vary, so work the exercise above on paper first.

## Related reading

- [How do I size up a squeeze after a raise and one or more callers?](squeeze-math.md)
- [How do antes change the math of stealing the blinds?](ante-theft.md)
- [Resteal Math](../../manual/multi-table-tournaments-practice-exercises.md#resteal-math) in the player and organizer manual
