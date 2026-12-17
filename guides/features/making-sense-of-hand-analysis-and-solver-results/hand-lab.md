# How do I test one assumption at a time in the Hand Lab?

[Making sense of hand analysis and solver results](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

You have a completed hand and a suspicion about where it went wrong. The Hand Lab lets you set your cards, a board and an opponent's hand, then see the equity. Changing one input and running it again shows what that input was worth.

## Analyze a hand

1. [Open Hand Lab](https://smarter.poker/hub/training/hand-lab).
2. On the **Hand Lab Canvas**, choose a **Game**. The list covers hold'em and several Omaha variants, each with its number of hole cards.
3. Select each hole card slot and pick a card. Select **Done** to close the picker.
4. Under **2. Board (Optional)**, add **Flop**, **Turn** or **River** cards.
5. Under **3. Villain Benchmark Hand**, choose an opponent holding from the list.
6. Select **Analyze Equity**.

**Hand Lab Result** shows your equity beside **Opponent Equity**. The page labels this as exact hand against hand equity, not a range estimate. **Clear Board** removes the community cards so you can try another runout.

A weekly featured spot may appear above the canvas with answer options and a reader vote. Choosing it loads its cards onto the canvas.

## Start from a real hand

Begin with one hand you actually played, entered exactly. Note the result. This is your baseline.

## Change a single assumption

Pick one thing to vary and leave the rest alone.

| What to vary | Example change |
| --- | --- |
| Opponent's holding | Swap a premium pair for a connected hand |
| Board | Replace the turn card with one that completes a draw |
| Your hand | Change one suit |

Run it again and compare with the baseline.

## Record what the conclusion depends on

After each change, write one line: did the answer flip, and because of what. Equity here responds to the cards. Whether a call was right also depends on the bet size and the stack, which you bring from the hand itself.

A conclusion that survives every change is robust. One that flips when you swap the opponent's hand depends on your read of their range, and your notes should say so.

## Related reading

- [How do I ask Jarvis to explain a decision?](jarvis.md)
- [How do I read the QRE Explorer?](qre-explorer.md)
- [Hand Lab](../../manual/making-sense-of-hand-analysis-and-solver-results.md#hand-lab) in the player and organizer manual
