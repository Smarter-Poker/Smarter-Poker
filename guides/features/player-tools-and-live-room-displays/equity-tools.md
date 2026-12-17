# How do I check my inputs in the poker equity calculators?

[Player tools and live room displays](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

You enter two hands, get a result, and realise you are not sure what the tie figure means for the total. Before trusting any calculator with a hard question, give it an easy one where you already know the answer.

## What the overview page shows

Open [Equity tools](https://smarter.poker/features/poker-equity-calculators). **Launch Odds Calculator** opens the main calculator, and **View Plain-Text Spec** opens a plain text description.

Under **Core Capabilities & Architecture**, the cards include **Tournament ICM Solver**, **Monte Carlo & Enumeration Modes**, **Turn & River Runout Heatmaps** and **Webmaster Embed Widgets**.

**How It Works** lists three steps:

1. **Choose Variant & Board.** Pick the game type and enter any board cards.
2. **Assign Player Hands or Ranges.** Give each player hole cards or a range.
3. **Calculate Equity & ICM Value.** Read the win, tie and chop probabilities.

**Frequently Asked Questions** follows.

## Enter a known tie first

1. Give two players the same two ranks in different suits, such as ace-king of spades against ace-king of hearts.
2. Leave the board empty and calculate.
3. Read the result. Almost every runout is a split, and each hand wins outright only when the board brings a flush in its suit.

The two hands should show equal equity. If they do not, an input is wrong.

## See how a shared pot is counted

Now read how the tool reports that result. Most calculators show win and tie as separate figures and then a total equity that adds the win share to half of the tie share when two players split.

For example, if a hand wins 2 percent of the time and ties 96 percent, its equity is 2 + (96 / 2) = 2 + 48 = 50 percent. The other hand has the same, and 50 + 50 = 100.

Knowing which column includes the split matters when you compare draws. Read the total equity for a calling decision, and read the win and tie columns separately when a chopped pot is likely.

## Related reading

- [How do I message or video call another player on Smarter.Poker?](messenger-and-video-calls.md)
- [How do I find a poker room near my destination?](room-discovery.md)
- [Equity tools](../../manual/player-tools-and-live-room-displays.md#equity-tools) in the player and organizer manual
