# How do I compare two strategies in Pro Spot and Range Lab?

[Practical poker questions](README.md) · [A–Z feature index](../topics.md)

Open [Spot Lab](https://smarter.poker/hub/training/spot-lab) with one question, such as “What changes when an opponent folds more often on this board?” Write down the positions, effective stack and line. The comparison is meaningful only when the strategic assumption is the part that changed.

## Node-Lock Exploit Diff

Choose an available study set that matches the game. A six-handed cash example, a raked example, a tournament payout decision and a three-handed spin involve different assumptions. Look at the equilibrium aggression percentage alongside the node-locked percentage. A move from 36 to 44 percent is eight percentage points. Check what behavior was constrained before interpreting that difference.

## Texture and runout aggregates

Try a flop of nine of hearts, eight of hearts and two of clubs. A queen of hearts is both an overcard and a flush-completing card. An eight pairs the board. A seven can complete straights. The same card can answer more than one question, so avoid adding filtered counts as if every group were disjoint.

The **52-Card Runout Shift Matrix** gives a way to inspect cards individually. Exclude known cards from your own count. Use the rank and suit to explain a shift before drawing a conclusion from the color.

## Paint The Range Drill

Mark the hands you expect to continue before checking a reference. Count the missing combinations, then repeat on a board differing by one suit. When working with a PioSOLVER, Flopzilla or Equilab representation, verify the order and weights after moving between formats. A matching outline can hide a different frequency.

## Related reading

- [Build a poker study session around one missed decision](../training.md)
- [How can I ask Jarvis a question that another player can check?](jarvis.md)
