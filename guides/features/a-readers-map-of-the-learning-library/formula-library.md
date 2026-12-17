# How do I check a calculation with the poker formula library?

[A reader’s map of the learning library](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

You worked out a required equity figure and got a number above 100 percent. That cannot be a probability, so something in the fraction is wrong. The formula library helps you find it.

## Find a formula

Open [Formula library](https://smarter.poker/learn/formulas). The index has a filter box with the prompt **Filter By Formula, Variable, Or ICM...** and category buttons. The table lists each equation with the columns **Equation Name**, **Category**, **Formula Expression**, **Benchmark Metric** and **Interactive Solver**.

Each card below the table offers **Open Worked Proof** and a button to launch the paired calculator.

## Read a formula page

A formula page gives a direct definition and the equation, then two main sections. **Equation Variables & Parameter Definitions** explains every input. **Step-By-Step Worked Table Example & Pitfall To Avoid** contains **Exact Table Calculation** and **Frequent Misapplication**. A link lets you solve your own numbers in the paired calculator.

## Label units and test with simple numbers

Take the pot odds formula as it appears in the library: required equity equals the call divided by the pot plus the bet plus the call.

1. Label each input. Pot before the bet: 100 chips. Bet: 50 chips. Call: 50 chips.
2. Add the denominator: 100 + 50 + 50 = 200.
3. Divide: 50 / 200 = 0.25, so you need 25 percent equity.

Now look at a common slip. If you flip the fraction and divide the pot and bet by the call, you get (100 + 50) / 50 = 3, or 300 percent. A result above 100 percent in a probability calculation almost always means the denominator is too small or the fraction is upside down.

Keep every input in the same unit. Mixing chips for the pot with big blinds for the bet produces an answer that looks reasonable and is wrong.

## Related reading

- [How do I look up a starting hand in the hand library?](hand-library.md)
- [How do I read a statistic on the HUD statistics pages?](hud-statistics.md)
- [Formula library](../../manual/a-readers-map-of-the-learning-library.md#formula-library) in the player and organizer manual
