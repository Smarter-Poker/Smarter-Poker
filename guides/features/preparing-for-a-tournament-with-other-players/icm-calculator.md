# How do I calculate tournament equity with the ICM calculator?

[Preparing for a tournament with other players](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

Three players remain and you want to know what each stack is worth in prize terms. The ICM calculator converts chip stacks and a payout structure into each player's share of the remaining prize pool.

## Enter a spot

1. [Open ICM calculator](https://smarter.poker/hub/training/icm-calculator). You can use it without signing in.
2. Start from one of the **Quick Presets**, or build the spot yourself.
3. Enter each remaining stack. Use **Add A Player** or **Remove A Player** to match the number left.
4. Enter the payout for each paid place as a percentage. Use **Add A Paid Place** or **Remove A Paid Place** as needed.
5. Enter the total prize pool.
6. Select **Calculate ICM**.

## Read the results

**ICM Results** has one row per seat:

| Column | Meaning |
| --- | --- |
| **Chips** | The stack |
| **Chip %** | Share of all chips |
| **ICM %** | Modeled share of the prize pool |
| **Diff $** | Gap between the modeled share and a straight chip share |

**Chip % Vs ICM % Comparison** draws both shares as paired bars. A bubble factor figure for the first two seats sits above the table. **Copy Shareable Spot Link** copies a link to the setup.

A PKO section can be switched on with **Enable PKO Mode** to add bounty-adjusted calling odds.

## Check that the shares add up

Enter all remaining stacks and all remaining prizes. A missing player or place makes every figure wrong.

Then add the modeled shares. They should equal the remaining prize pool, allowing for rounding. With stacks of 5,000, 3,000 and 2,000 and payouts of 50, 30 and 20:

- Modeled shares: 38.39, 32.75 and 28.86.
- Sum: 38.39 + 32.75 + 28.86 = 100.00.

Note what the model did. The leader holds 50 percent of the chips but about 38 percent of the prizes. The shortest stack holds 20 percent of the chips and nearly 29 percent of the prizes. Chips are worth less each as a stack grows, because no one can win more than first place.

## Related reading

- [How do I practice final table decisions in the Final Table ICM drill?](final-table-icm.md)
- [How do I see the effect of a chip transfer in the ICM simulator?](icm-simulator.md)
- [ICM calculator](../../manual/preparing-for-a-tournament-with-other-players.md#icm-calculator) in the player and organizer manual
