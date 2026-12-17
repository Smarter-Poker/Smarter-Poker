# How do I compare two hands in the Equity calculator?

[Making sense of hand analysis and solver results](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

You got all the chips in on the flop and lost, and want to know how far ahead or behind you were. The Equity calculator takes each player's cards and the board and returns each hand's share of the pot.

## Run a calculation

1. [Open Equity calculator](https://smarter.poker/hub/training/equity-calculator). No sign-in is needed.
2. Under **Game And Players**, set the **Variant** and the number of **Players**.
3. Select each card slot and pick the exact rank and suit for every hand.
4. Add **Board** cards if the hand had reached the flop or turn. Leave the board empty for a preflop matchup.
5. Select **Calculate Equity**.

**Equity Results** shows win, tie and pot equity for each hand. With a complete board the heading reads **Exact Showdown Equity**. Otherwise the result is an estimate from simulated runouts.

**Quick Presets** load common matchups. **Clear All** empties every slot. **Copy Shareable Spot Link** copies a link to the setup so someone else can open the same spot.

## Other panels

Two further tools sit lower on the page:

- A multiway mode takes **Pot Size (BB)** and **Bet Size (BB)** and reports **Aggregate MDF** and **Per-Player MDF**, splitting the defending burden among several players.
- An Omaha inspector describes the structure of a four-card or five-card hand.

## Remove known cards first

A card cannot be in two places. Enter both holdings exactly, including suits, before reading the figure. If a card was folded face up or exposed, leave it out of the remaining deck in your own reasoning, since the calculator only knows the cards you enter.

## Compare before and after the turn

Run the hand twice with the same opponents:

1. Enter the flop only and note each equity.
2. Add the turn card and calculate again.

The change between the two runs shows what that card did. Keeping the players and holdings fixed means the turn card is the only thing that moved. Change anything else and the comparison stops being clean.

## Related reading

- [How do I calculate the EV of a call in the Expected Value drill?](expected-value-trainer.md)
- [How do I compare two hands on the same board with Hand comparison?](hand-comparison.md)
- [Equity calculator](../../manual/making-sense-of-hand-analysis-and-solver-results.md#equity-calculator) in the player and organizer manual
