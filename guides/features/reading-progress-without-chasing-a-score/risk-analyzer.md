# How do I run the risk analyzer and read a risk of ruin estimate?

[Reading progress without chasing a score](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

You are about to move to a bigger game and want a sense of how rough the swings could get. The [Risk analyzer](https://smarter.poker/hub/training/risk-analyzer) simulates many possible futures from three numbers you supply, so the result is only as good as those numbers.

## Enter the inputs

The tool is titled **Monte Carlo Bankroll Simulator**. Under **Simulation Inputs**:

1. **True Win Rate (BB/100)**: your expected win rate in big blinds per hundred hands.
2. **Standard Deviation**: how widely your results swing. Reference values for common formats appear beside the field.
3. **Dedicated Bankroll (BBs)**: the bankroll set aside for this game, in big blinds.

Select **Calculate Risk**. While it runs, the button reads **Simulating...**.

## Read the result

**Risk Of Ruin Result** shows a single **Risk Of Ruin** figure with a short plain-language reading of it. A chart plots a sample of the simulated careers, with lines marked **Survived** or **Went Broke** against the **Bankroll** axis.

Two things are being shown, and they answer different questions:

- The spread of the lines shows likely outcomes. Most cluster together.
- The lines that reach zero show the size of the worst case. A small share of runs can still end there.

## Check which inputs are estimates

Your win rate is the least certain input. A figure taken from a short sample can be far from the truth. Run the tool again with a lower win rate and compare the two results. If the estimate changes sharply, the projection depends on a number you do not really know.

The tool states that a win rate must be positive for the bankroll to last. It describes simulated variance only. It is not financial advice and it cannot account for changes in your game, the opposition or your circumstances.

If the estimate fails, select **Retry Estimate**.

## Related reading

- [How do I review a finished training block on the Session Dashboard?](session-dashboard.md)
- [How do I write a useful session note after training?](session-notes.md)
- [Risk analyzer](../../manual/reading-progress-without-chasing-a-score.md#risk-analyzer) in the player and organizer manual
