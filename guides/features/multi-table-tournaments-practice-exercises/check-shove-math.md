# How do I calculate the price of calling a check-shove?

[Multi-table tournaments practice exercises](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

A player checks the flop, an opponent bets six, and the first player moves all in for 25 in total. The bettor has a decision for the rest of that stack.

## The concept

A check-shove is a check followed by an all-in raise after an opponent bets. The all-in figure is a total, so the bettor owes only the difference between the shove and the bet already made. Since no betting can follow, the call is a pure pot odds decision. This game practices raises, the expected value of all-in calls and all-in pot odds with the numbers given in each question.

## Worked exercise

Suppose the pot was 10 before the flop betting and the bettor has the shover covered.

1. Amount already bet: 6.
2. Amount owed: 25 - 6 = 19.
3. Final pot after a call: 10 + 25 + 25 = 60.
4. Price: 19 / 60, about 31.7%.

Check the value of a call with 35% equity: 0.35 x 60 = 21 returned for 19 put in, a gain of 2. With 28% equity the return is 16.8, a loss of 2.2.

Now the shover's side. The shove risks 25 to win the 10 in the pot plus the 6 that was bet, which is 16. With no equity when called, it needs folds 25 / (25 + 16) = 25 / 41, about 61.0% of the time.

## Common mistake

Treating the 6 already bet as a reason to call. Those chips belong to the pot now and are counted in the 60. The only number that matters for the decision is the 19 still owed against that final pot.

## Practice it in the game

Open [Check-Shove Math](https://smarter.poker/hub/training/play/mtt-021) in Training. Read the numbers and assumptions given in each question, choose an answer, then review the calculation shown. The questions you see can vary, so work the exercise above on paper first.

## Related reading

- [How do I estimate how many hands are left before the blinds go up?](tournament-clock.md)
- [How do I compare entry times when registering late for a tournament?](registration-math.md)
- [Check-Shove Math](../../manual/multi-table-tournaments-practice-exercises.md#check-shove-math) in the player and organizer manual
