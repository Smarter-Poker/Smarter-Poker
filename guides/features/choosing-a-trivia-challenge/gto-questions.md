# How should I read GTO trivia questions and their frequencies?

[Choosing a trivia challenge](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

A GTO question shows an answer such as "bet some of the time, check the rest". That can look like a contradiction if you watched a strong player take a single action in the same spot. It is not one, once you read the assumptions.

## Open the mode

In the trivia lobby, choose the **GTO Master** card. The room is called **Game Theory Booth**. Its description sets the order of work: lock your decision first, then read the frequency mix, range distribution and EV that are released after you answer.

Select **Start Challenge**. Each question shows the spot, your options and a **Decision Clock**. After you choose, the answer is marked **Decision Locked** and the explanation appears.

## Find the model assumptions

Before looking at the options, read the prompt for three things:

1. The format and stack depth, because a solution for one depth does not transfer to another.
2. The positions and the action so far.
3. The bet sizes on offer. A model only chooses among the sizes it was given.

If any of these is missing from the prompt, the spot context shows it as not stated. Treat your answer as conditional on what is written.

## What a frequency means

Suppose the explanation says the model bets 25% of the time in a spot.

- Over 20 repeated opportunities: 20 x 0.25 = 5 bets and 15 checks.

On any one of those twenty occasions you will see a single action, either a bet or a check. Seeing one check does not contradict the figure. A frequency describes the long run across identical opportunities.

## Review after the run

Missed questions are added to your study deck, and the run records your results to your stats. When you review, restate the assumption that decided the answer. If your reasoning relied on a read about a particular opponent, note that separately, because the model assumed none.

## Related reading

- [How do I approach ICM trivia questions about pay jumps?](icm-questions.md)
- [How do I compare scores fairly on the trivia leaderboard?](trivia-leaderboard.md)
- [GTO questions](../../manual/choosing-a-trivia-challenge.md#gto-questions) in the player and organizer manual
