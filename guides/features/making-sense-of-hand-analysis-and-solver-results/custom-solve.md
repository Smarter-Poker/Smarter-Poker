# How do I look up an exact spot with Custom solve?

[Making sense of hand analysis and solver results](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

You played a hand at a particular stack depth on a particular flop and want the reference for that exact situation. Custom solve lets you enter the positions, stack and board, and returns a result only when an exact match exists.

## Set up a query

1. [Open Custom solve](https://smarter.poker/hub/training/custom-solve).
2. Under **Spot Setup**, choose **Hero Position**.
3. Choose **Villain Position**. For a first-in preflop raise there is no opponent yet, and the field says it is not applicable.
4. Choose **Effective Stack Depth**.
5. For a postflop spot, select the board cards.
6. Select **Load First-In RFI Reference** for a preflop opening range, or **Solve This Postflop Spot** once a full flop is chosen.

Results appear in the **Hand-Class Action Frequency Matrix & Heatmap**, split into bet or raise lines and check or call lines, with the value and number of combinations for each hand class. A drill button below the matrix opens a short session on the same spot.

## When there is no exact match

The page explains its rule under **Supported Corpus**. Postflop requests apply your positions, stack and every board card, and only an exact audited decision is displayed. If none exists, the request fails and no modeled result is shown.

For a flop with no stored result, you can queue a solve once signed in. The queue panel lists your jobs with their position in line. **Refresh Queue** updates it, and a finished job offers **Open Solved Matrix →** and **Drill In Arena**. If you try to queue a spot you already have, the page tells you and links to the existing one.

## Check the reference against your hand

Before trusting a result, compare three things with the hand you played: positions, effective stack and the action line.

A nearby example is not the answer. A 100-blind result cannot establish the correct play for a 35-blind hand, because the shallower stack changes which hands want to commit. If any of the three differ, label the result as a neighbor and keep looking.

## Related reading

- [How do I compare two hands in the Equity calculator?](equity-calculator.md)
- [How do I calculate the EV of a call in the Expected Value drill?](expected-value-trainer.md)
- [Custom solve](../../manual/making-sense-of-hand-analysis-and-solver-results.md#custom-solve) in the player and organizer manual
