# How do I combine blockers, a mixed frequency and a bet size in the Strategy Math Challenge game?

[Advanced decisions practice exercises](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

A single river spot asks you to count a hand class with a card removed, split it between two actions and then price the bet. Each step is easy alone. Errors appear when one result is carried into the next.

## The concept this game drills

**Strategy Math Challenge** is the hardest poker math exercise in the Advanced category. It mixes prize equity, bluff expected value and weighted equity. Questions state their numbers, offer four answers and show the calculation.

The skill is chaining. Each step uses the output of the one before, so you need a check at the end that catches a slip anywhere along the way.

## Worked exercise

Your opponent may hold ace-king. One ace is on the board.

**Step 1: blocked combinations.**

- Aces available: 3. Kings available: 4.
- Ace-king: 3 × 4 = 12 combinations.

**Step 2: mixed frequency.** The hand bets 25% of the time and checks 75%.

- Betting: 12 × 0.25 = 3 combinations.
- Checking: 12 × 0.75 = 9 combinations.

**Step 3: check the sum.**

- 3 + 9 = 12. The weighted counts add back to the intended range.

**Step 4: bet size.** The pot is 60 and the bet is two thirds of the pot.

- Bet: 60 × 2 ÷ 3 = 40.
- Final pot after a call: 60 + 40 + 40 = 140.
- Caller's price: 40 ÷ 140 = 28.57%.

## A common mistake

The usual error is applying the frequency to the unblocked count. Using 16 instead of 12 gives 4 betting combinations and 12 checking. Those also add to 16, so the sum check passes while the range is wrong. Confirm the total against the blocked count, not only against itself.

A second error is rounding too early. Carry exact values through the steps and round once at the end.

Chain the four steps with your own cards, then [Open Strategy Math Challenge](https://smarter.poker/hub/training/play/adv-020).

## Related reading

- [How do I sample a mixed strategy and judge the result in the Strategy Sampling game?](strategy-sampling.md)
- [How does one visible card change the number of combinations in the Suit & Blocker Lab game?](blocker-logic.md)
- [Strategy Math Challenge](../../manual/advanced-decisions-practice-exercises.md#strategy-math-challenge) in the player and organizer manual
