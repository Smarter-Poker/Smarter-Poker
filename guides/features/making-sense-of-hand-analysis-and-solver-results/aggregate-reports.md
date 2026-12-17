# How do I compare board textures in the aggregate reports explorer?

[Making sense of hand analysis and solver results](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

You want to know whether paired flops are bet less often than dry ace-high ones, across many solved spots and not just one. The aggregate reports explorer groups solved flops by texture and shows the average action frequencies for each group.

## Load a dataset

1. Open the aggregate explorer from the Training tools.
2. Pick a dataset from the list. The choices cover different formats, including six-max cash and tournament sets.
3. Read **Cohort Summary Metrics**, which gives the number of analyzed nodes and the weighted flop bet and check frequencies for the whole set.

If a dataset cannot be loaded, the page says so and offers **Retry**. It does not fill the table with estimates.

## Read the texture table

**Flop Texture Breakdown** has one row per texture group. The columns are:

| Column | Meaning |
| --- | --- |
| **Board Texture** | The group, such as a paired or monotone board |
| **Nodes** | How many solved spots are in the group |
| **Bet %**, **Check %**, **Raise %** | Average frequency of each action |
| **Frequency Split** | The same figures as a bar |
| **Actions** | Links to open a sample in Spot Lab or drill it |

Use **Sort By:** to order the rows by **Bet %**, **Check %** or **Node Count**.

Below the table, **Turn & River Runout Shift Aggregates** and the **Runout Rank Aggression Curve (A To 2)** show how betting changes with the rank of the next card.

## Compare like with like

A difference between two rows means little unless the setup behind them matches. Stay inside one dataset so the positions and stack depth are the same, then compare textures.

For turn cards, pick one rank on the curve and note how the aggression frequency moves compared with its neighbors. Then check **Nodes** for that row.

An average over a handful of spots can swing on one unusual board. Sorting by **Node Count** puts the best-supported rows first. Give those more weight, and treat thin rows as a prompt to look at individual spots.

## Related reading

- [Where did the Hand analyzer go, and how do I review a hand now?](hand-analyzer.md)
- [How do I model a rake structure with the Custom rake calculator?](custom-rake.md)
- [Aggregate reports](../../manual/making-sense-of-hand-analysis-and-solver-results.md#aggregate-reports) in the player and organizer manual
