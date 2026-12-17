# How sure can I be of my win rate?

[Tool articles](README.md) · [All guides](../README.md) · [A–Z feature index](../topics.md)

A win rate measured over a sample is an estimate. The true rate lies somewhere in a range around it. The [win-rate confidence calculator](https://smarter.poker/tools/winrate-confidence-calculator) gives that range.

## A worked example

A player has won 5 big blinds per 100 hands over 50,000 hands, with a standard deviation of 90 per 100.

The standard error is the standard deviation divided by the square root of the number of 100-hand blocks. There are 500 blocks. The square root is about 22.4, so the standard error is about 4.

A 95 percent interval is roughly two standard errors either side. The true rate lies between about minus 3 and plus 13.

After 50,000 hands, this player cannot rule out being a small loser.

## How the range narrows

Quadrupling the sample halves the range. At 200,000 hands with the same figures, the interval is about 1 to 9. To be confident a rate is positive takes far more hands than most players assume.

## Reading it sensibly

- The centre of the range is still the best single estimate.
- A range that includes zero does not mean you are a losing player. It means the sample cannot settle the question.
- Live players at 30 hands an hour need years to reach samples that online players reach in months.

## Where the model strains

The calculation assumes every hand is drawn from the same conditions. Changes in stakes, opponents and your own play break that assumption. Use the most recent results in one game type where possible.

See the [variance calculator](https://smarter.poker/tools/variance-calculator) for the forward-looking version of the same idea.

## Related reading

- [How many buy-ins should a bankroll hold?](bankroll-calculator.md)
- [What records should a poker player keep for taxes?](poker-tax-calculator.md)
- [Planning and reviewing a session](../manual/planning-and-reviewing-a-session.md#win-rate-confidence) in the player and organizer manual
- [All Smarter.Poker tools](https://smarter.poker/tools)
