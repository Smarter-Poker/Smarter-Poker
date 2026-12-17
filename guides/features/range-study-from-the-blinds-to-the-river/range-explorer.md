# How do I compare the same hand at two positions in the preflop chart browser?

[Range study from the blinds to the river](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

You notice a hand that is raised from the cutoff and folded under the gun, and want to see exactly where the line falls. The Range explorer link opens the preflop chart browser, where you can view and compare charts by scenario, depth and position.

## Load a chart

Use **Chart Filters** to set three things:

1. **Scenario**: **RFI (Raise First In)**, **Vs 3-Bet** or **BB Defense**.
2. **Format And Stack Depth**: choose from the listed formats and depths.
3. **Position**: the seat you want to view.

The grid then shows that chart, with highlighted cells for the actions in the reference. **About This Chart** explains what the selected scenario represents.

The page states that these charts are authored study references and are not solver-exact. Use them to learn the shape of a range.

## Compare two charts

1. Select **Compare & Diff Ranges**.
2. Set **Compare Position** and **Compare Stack Depth**.
3. Read the summary: **Hands Added**, **Hands Removed** and **Net Range % Delta**.

When nothing changes, the lists read **None Added** and **None Removed**. Select **Close Range Diff Mode** to return to a single chart.

Signed in, **Save Chart To Range Library** keeps the chart for later. **Drill This Exact Chart In Arena** opens a matching game.

## Check what else changed

Find the same hand in both charts and note whether its action differs. Before you credit the difference to position, confirm the other two settings match.

| Setting | What must match |
| --- | --- |
| Scenario | Opening first in, or facing a raise |
| Stack depth | Number of big blinds |
| Position | The one thing you meant to change |

A hand that opens at one depth and folds at another has not changed because of the seat. If the scenario or depth differs between your two charts, set them equal and compare again. Only then is the remaining difference about position.

## Related reading

- [How do I use the Short deck trainer to learn the 36-card rules?](short-deck.md)
- [How do I study a solved spot in the Spot trainer?](spot-trainer.md)
- [Range explorer](../../manual/range-study-from-the-blinds-to-the-river.md#range-explorer) in the player and organizer manual
