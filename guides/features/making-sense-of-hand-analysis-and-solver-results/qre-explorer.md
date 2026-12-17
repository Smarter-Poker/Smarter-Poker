# How do I read the QRE Explorer?

[Making sense of hand analysis and solver results](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

A solver output often says to take one action almost always. Real players are noisier than that. The QRE Explorer is a small model that shows how a set of choices spreads out or tightens as a player becomes more or less sensitive to differences in payoff.

## Use the explorer

1. [Open QRE Explorer](https://smarter.poker/hub/training/qre-explorer).
2. Choose a **Decision Spot**, such as an early position open, an in-position continuation bet or a river bluff.
3. Move the **Concentration Parameter (λ)** slider. The caption reads **Lower = More Even → Higher = More Concentrated**.
4. Or select one of the **Illustration Presets**, which run from **Diffuse** through **Medium** to **Very Sharp**.

## Read the output

A table lists each **Action** with three figures:

| Column | Meaning |
| --- | --- |
| **Authored** | The reference frequency written for this example |
| **Model** | The frequency the model produces at the current setting |
| **Delta** | The gap between the two |

**Frequency Distribution** draws the same comparison as paired bars, labeled **Authored Reference** and **Toy Model**. **Model Observation** describes in a sentence what the current setting is doing.

## What to compare

Pick one spot and move the slider from low to high while watching a single action.

- At low settings the actions stay close together. Payoff differences barely matter.
- At high settings most of the weight moves to the best-paying action.

Notice which actions lose weight first as concentration rises. Those are the ones with the lowest payoff in the example.

## Know the limits

The page is labeled as an authored illustration with no solver or population data, and it calls its own output a toy model. Three consequences follow:

- The numbers are not a measured strategy for any game.
- A setting does not correspond to a skill level.
- A model of noisy choices does not describe a specific opponent by itself.

To say anything about a real player you need observations of that player. Use the explorer to build intuition for how imperfect play spreads across options, and stop there.

## Related reading

- [How do I compare fee structures on the Rake solutions page?](rake-solutions.md)
- [How do I review my training mistakes in the Replay theater?](replay-theater.md)
- [QRE Explorer](../../manual/making-sense-of-hand-analysis-and-solver-results.md#qre-explorer) in the player and organizer manual
