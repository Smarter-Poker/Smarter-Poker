# How do I sample a mixed strategy and judge the result in the Strategy Sampling game?

[Advanced decisions practice exercises](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

Your study notes say to bet a hand 30% of the time. You try it for ten hands, bet five times, and wonder whether you did it wrong.

## The concept this game drills

**Strategy Sampling** is a poker math exercise in the Advanced category. Each question gives fixed numbers and four answer choices, then shows the calculation. The topics are sample frequencies, mixed frequencies and weighted equity.

A mixed strategy describes a long-run rate. A short sample will usually miss that rate by some distance, and the gap shrinks as the sample grows. Sampling with a numbered random draw keeps your own preferences out of the choice.

## Worked exercise

The intended mix is bet 30%, check 70%. Draw a number from 1 to 100 before each trial. Bet on 1 to 30 and check on 31 to 100.

1. Expected bets in 10 trials: 0.30 × 10 = 3.
2. Expected bets in 100 trials: 0.30 × 100 = 30.
3. Suppose you observe 5 bets in 10. Observed rate: 5 ÷ 10 = 50%.
4. Suppose you observe 33 bets in 100. Observed rate: 33 ÷ 100 = 33%.

The typical spread of the observed rate is about 14.5 percentage points over 10 trials and about 4.6 points over 100. So 50% after ten draws is an ordinary result, and 33% after a hundred is close to the target. Neither means the method failed.

## A common mistake

The usual error is "correcting" a short sample. After betting five times in ten, a player decides to check the next several times to get back to 30%. That makes the choices predictable and is no longer random. Each draw is independent. Keep drawing and let the count settle over a longer run.

A second error is choosing by feel and calling it mixing.

Run ten draws and then a hundred, then [Open Strategy Sampling](https://smarter.poker/hub/training/play/adv-001).

## Related reading

- [How does one visible card change the number of combinations in the Suit & Blocker Lab game?](blocker-logic.md)
- [How do I measure the effect of fixing one opponent behaviour in the Node Locking game?](node-locking.md)
- [Strategy Sampling](../../manual/advanced-decisions-practice-exercises.md#strategy-sampling) in the player and organizer manual
