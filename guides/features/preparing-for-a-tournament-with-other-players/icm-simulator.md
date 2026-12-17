# How do I see the effect of a chip transfer in the ICM simulator?

[Preparing for a tournament with other players](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

Two opponents play a big pot and you watch from the side. Your stack has not changed, yet your position in the tournament has. The ICM simulator lets you enter stacks and payouts, run the model, then change the stacks and run it again.

## Run the model

1. [Open ICM simulator](https://smarter.poker/hub/training/icm-simulator).
2. Under **Prize Pool Structure**, enter the payout for each place. **Total Prize Pool** shows the sum.
3. Under **Player Stacks**, enter a name and stack for each player.
4. Select **Run ICM Calculator**.

Until you run it, the results area reads **Run The Calculator** with the hint **Fill In Stacks And Payouts.**

**ICM Value Distribution** then lists each player with **Chips:** and **Prize EQ:**, plus a bar showing the share. **ICM Strategy Coaching** adds a short note on adjusting under payout pressure, and **Drill This ICM Spot** opens a related practice game.

## Move chips between two players

Start with three players and payouts of 50, 30 and 20.

| Player | Stack | Modeled share |
| --- | --- | --- |
| A | 5,000 | 38.39 |
| B | 3,000 | 32.75 |
| C | 2,000 | 28.86 |

Now suppose A wins 1,000 from B. Change only those two stacks, keeping the total at 10,000, and run it again.

| Player | Stack | Modeled share |
| --- | --- | --- |
| A | 6,000 | 41.00 |
| B | 2,000 | 29.50 |
| C | 2,000 | 29.50 |

## Look at the third player

Player C took no part in the hand and still gained: 29.50 - 28.86 = 0.64. B's loss of 3.25 was larger than A's gain of 2.61, and the difference went to C.

Check the arithmetic: 2.61 + 0.64 = 3.25.

This is the central lesson of the model. When two players clash, the others benefit, because one of the two is now closer to elimination. It is the reason folding can have value at a final table even with a playable hand. Always keep the chip total unchanged between runs, or the comparison no longer isolates the transfer.

## Related reading

- [How do I practice playing several tables at once?](multi-table-practice.md)
- [How do I set up a match in the Head-to-head lobby?](head-to-head-lobby.md)
- [ICM simulator](../../manual/preparing-for-a-tournament-with-other-players.md#icm-simulator) in the player and organizer manual
