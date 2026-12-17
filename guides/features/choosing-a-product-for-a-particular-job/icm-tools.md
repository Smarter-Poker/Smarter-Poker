# How do I check that two ICM calculators agree before relying on one?

[Choosing a product for a particular job](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

You are at a final table discussing a deal, and two ICM calculators show different shares. Before deciding which is right, give both a case where the answer is known without any calculation.

## What the comparison page shows

[Open ICM tools](https://smarter.poker/compare/best-free-poker-icm-calculators). The introduction explains that ICM math decides final tables and tournament bubbles. Under **Top Poker ICM Calculators Compared**, each tool has a ranked card with a **Price:** line and a short description of what it does.

**Poker ICM Calculator FAQ** follows. **Related Tournament Tools** links to the Smarter.Poker ICM calculator, a final table simulator and the odds calculator comparison.

## Start with equal stacks

When every player has the same number of chips, each must have the same share of the prize pool. No model is needed to know that.

A worked example with three players:

- Stacks: 10,000 each.
- Prizes: 50 for first, 30 for second, 20 for third. The total is 100.

Each player's share should be 100 divided by 3, which is 33.33 when rounded to two places.

1. Enter these stacks and prizes in the first tool.
2. Confirm each player shows about 33.33.
3. Add the three shares. They should return to 100, allowing for a rounding difference of a hundredth or so.
4. Repeat in the second tool.

If either tool fails this, check that you entered the prizes in the right order.

## Then make it uneven

Only after both tools pass, change the stacks to 20,000, 7,000 and 3,000 with the same prizes.

Check two things in each tool:

- The shares still total 100.
- The chip leader's share is less than first prize, and the shortest stack's share is more than third prize.

Small differences in the last decimal place are normal. A larger gap usually means one tool is using a different setting, such as a different prize entry or an option you did not notice.

## Choosing

Use the tool that passes both tests and shows its inputs clearly enough for everyone at the table to verify them.

## Related reading

- [How do I tell whether a poker odds calculator shows win chance or equity?](odds-tools.md)
- [How do I compare preflop charts and range trainers?](chart-training.md)
- [ICM tools](../../manual/choosing-a-product-for-a-particular-job.md#icm-tools) in the player and organizer manual
