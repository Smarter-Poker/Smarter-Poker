# How do I compare two hands on the same board with Hand comparison?

[Making sense of hand analysis and solver results](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

You want to know how much a backdoor flush draw is worth, or whether one kicker beats another often enough to matter. Hand comparison puts two hands on one board and reports how often each wins.

## Set up a comparison

1. [Open Hand comparison](https://smarter.poker/hub/training/hand-comparison).
2. Pick two cards for **Hand A** and two for **Hand B**. Each slot opens a picker with every rank and suit.
3. Pick at least three **Board** cards. The label notes the minimum of three for a flop. **Turn** and **River** are optional.
4. Select **Compare Hands**.

Until both hands and a flop are set, the button area reads **Select Hands + Min 3 Board Cards To Begin**. To remove a card, click it again. **Clear All** resets everything.

## Read the result

**Comparison Results** names the leader, or shows **Equal Equity**, and gives three figures: **Hand A Wins**, **Chop** and **Hand B Wins**.

The note under the results explains that equity is the win share plus half the chop share. If Hand A wins 55 percent and chops 4 percent, its equity is 55 + 2 = 57 percent.

Results come from simulated runouts, so two runs can differ slightly. **Re-Run (New Random Run-Outs)** repeats the comparison with fresh ones. If the comparison fails, select **Retry Comparison**.

## Change one thing

The value of this tool is in controlled comparisons. Hold the opponent's hand and the board constant, then alter a single detail of your own hand.

Switching one suit is a good first test:

| Run | Hand A | What changed |
| --- | --- | --- |
| First | Two cards with no suit matching the board | Baseline |
| Second | Same ranks, one card now matching a board suit | Backdoor flush draw added |

The difference in **Hand A Wins** between the two runs is what the backdoor draw contributes on that board. Repeat on a board with two of the suit to see when the suit change matters more.

## Related reading

- [How do I upload a hand history for review?](hand-history-upload.md)
- [How do I test one assumption at a time in the Hand Lab?](hand-lab.md)
- [Hand comparison](../../manual/making-sense-of-hand-analysis-and-solver-results.md#hand-comparison) in the player and organizer manual
