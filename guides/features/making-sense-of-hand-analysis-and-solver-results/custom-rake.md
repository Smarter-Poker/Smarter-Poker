# How do I model a rake structure with the Custom rake calculator?

[Making sense of hand analysis and solver results](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

Two games take the same percentage from each pot but one stops at a lower cap. You want to see how much that difference adds up to. The Custom rake calculator estimates the fee per pot for a structure you choose.

## Enter a structure

1. [Open Custom rake](https://smarter.poker/hub/training/custom-rake).
2. Under **Rake Structure**, choose a preset, or choose **Custom Rake** to enter your own.
3. Set **Rake %** and **Cap ($)**.
4. Set **Big Blind ($)** and **Stack Depth**.

The results show **Estimated Rake Per Pot** and **Estimated Rake / Hour** in big blinds, plus a longer-period figure. **Rake Sensitivity Study Prompts** lists areas of play that tend to be affected, each marked with a sensitivity level and a caution about what the model cannot tell you.

## What the model is

The page is labeled as a transparent teaching model, not a solver and not strategy advice. The prompts say this directly. Rake alone does not determine a 3-bet frequency, for example, and no postflop betting frequency can be inferred from a rake percentage without a full decision tree. Use the output to understand cost, not to change a range.

## Keep the units consistent

Write the percentage and the cap in the same currency as the pot. If the pot is counted in chips, the cap must be in chips too. Mixing a cap in one unit with a pot in big blinds is the usual source of wrong answers.

## Same percentage, different cap

Take two structures that both charge 5 percent, one capped at 3 and one capped at 6.

| Pot | 5% of pot | Fee with cap 3 | Fee with cap 6 |
| --- | --- | --- | --- |
| 40 | 2 | 2 | 2 |
| 80 | 4 | 3 | 4 |
| 200 | 10 | 3 | 6 |

In the small pot the two are identical. In the large pot one takes twice as much as the other. Structures that look the same by percentage diverge sharply once pots pass the lower cap.

## Related reading

- [How do I look up an exact spot with Custom solve?](custom-solve.md)
- [How do I compare two hands in the Equity calculator?](equity-calculator.md)
- [Custom rake](../../manual/making-sense-of-hand-analysis-and-solver-results.md#custom-rake) in the player and organizer manual
