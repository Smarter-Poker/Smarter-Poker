# How do I compare fee structures on the Rake solutions page?

[Making sense of hand analysis and solver results](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

You are moving between two games with different fee rules and wonder how much your preflop numbers should shift. The Rake solutions page lets you pick two structures and see illustrative values side by side.

## Compare two structures

1. [Open Rake solutions](https://smarter.poker/hub/training/rake-solutions).
2. Under **Select Rake Structure**, choose the first structure. One option is a no-rake baseline.
3. Under **Compare With**, choose a second, or leave it on **None**.
4. Choose a **Position**.

The results panel shows four display values for that seat:

| Value | What it stands for |
| --- | --- |
| **RFI %** | Raising first in |
| **Fold vs 3-Bet %** | Folding after opening and being re-raised |
| **3-Bet %** | Re-raising an opener |
| **C-Bet %** | Betting the flop as the preflop raiser |

With a comparison selected, a second set of bars appears for the other structure. A further section shows the opening adjustment across all positions.

## Read the formula

**Model Formula** states exactly how the page works. It derives a pressure figure from the rake percentage and the cap, then moves the four display values using fixed coefficients.

The page labels this as an authored toy curve and not solver or strategy data. It says it does not run a solver, measure a player pool, calculate EV or recommend a strategy. A separate panel on the page loads a verified comparison of a raked and an unraked solution when it is available.

Use the bars to see direction: higher fees pull the values one way. Do not copy the figures into a chart.

## Match the rules before comparing

Before comparing any two reference strategies, confirm the fee rules behind each. Check the percentage, the cap, and whether a fee is taken when no flop is dealt.

Pot size matters as much as the rule. Below the cap, the fee grows with the pot. Above it, the fee is fixed and becomes a smaller share as the pot grows. A small pot near the cap can therefore behave differently from a much larger one under the same structure.

## Related reading

- [How do I review my training mistakes in the Replay theater?](replay-theater.md)
- [How do I read a strategy chart using the Scenario demonstration tutorial?](scenario-demonstration.md)
- [Rake solutions](../../manual/making-sense-of-hand-analysis-and-solver-results.md#rake-solutions) in the player and organizer manual
