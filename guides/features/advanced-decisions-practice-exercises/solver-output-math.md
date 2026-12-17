# How do I compare two expected values with different units in the Solver Output Math game?

[Advanced decisions practice exercises](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

One line of study output says an action is worth 1.5. Another source says the alternative is worth 45. You nearly conclude that the second is thirty times better before noticing that the numbers are not in the same unit.

## The concept this game drills

**Solver Output Math** is a poker math exercise in the Advanced category. Its questions use mixed frequencies, weighted equity and equity differences. Each gives its numbers, offers four answers and shows the working.

Before comparing any two outputs, check two things. The unit, which may be big blinds or chips. And the perspective, meaning which player the figure belongs to.

## Worked exercise

Action A is listed as 1.5 big blinds. Action B is listed as 45 chips. The big blind is 20.

1. Convert A to chips: 1.5 × 20 = 30 chips.
2. Compare in chips: 45 − 30 = 15 chips in favour of B.
3. Or convert B to big blinds: 45 ÷ 20 = 2.25 big blinds.
4. Compare in big blinds: 2.25 − 1.5 = 0.75 big blinds in favour of B.

Both routes agree, since 0.75 × 20 = 15.

Now check perspective. Suppose a figure of 0.8 big blinds is listed for your opponent. In a two-player pot with nothing taken out, what one player gains the other loses, so from your side that line is worth −0.8 big blinds. Comparing it directly with your own +1.5 would be a mistake.

## A common mistake

The typical error is converting at the wrong blind level. If the hand was played with a big blind of 20 and you convert at 40, every chip figure doubles. Always use the level the hand was played at.

A second error is treating a frequency as an expected value. An action taken 28% of the time is a rate. It says how often, not how much it is worth.

Label each number with its unit and player, then [Open Solver Output Math](https://smarter.poker/hub/training/play/adv-019).

## Related reading

- [How do I combine blockers, a mixed frequency and a bet size in the Strategy Math Challenge game?](strategy-math-challenge.md)
- [How do I sample a mixed strategy and judge the result in the Strategy Sampling game?](strategy-sampling.md)
- [Solver Output Math](../../manual/advanced-decisions-practice-exercises.md#solver-output-math) in the player and organizer manual
