# How do I check which boards my opening range connects with in the Board Coverage game?

[Advanced decisions practice exercises](README.md) · [All guides](../../README.md) · [A–Z feature index](../../topics.md)

Your opening range looks strong on paper. Then a low, connected flop arrives and you realise almost none of your hands can be confident about it.

## The concept this game drills

**Board Coverage** is a poker math exercise in the Advanced category. Its questions use range shares, bet frequencies and outs. Each question states its numbers, offers four answers and shows the working.

Coverage means that some part of your range can make a strong hand on each kind of board. A range that only hits high cards can be attacked freely when low cards come.

## Worked exercise

Take a small opening range: pocket aces, pocket kings, pocket fives, pocket fours and seven-six suited.

- Total: 6 + 6 + 6 + 6 + 4 = 28 combinations.

Count sets and straights on three boards. A pocket pair that matches a board card has 3 combinations left.

| Board | Strong holdings | Count | Share of range |
|---|---|---|---|
| A K 2 (high) | Aces 3, kings 3 | 6 | 6 ÷ 28 = 21.43% |
| 5 4 2 (low) | Fives 3, fours 3 | 6 | 6 ÷ 28 = 21.43% |
| 8 5 4 (connected) | Fives 3, fours 3, seven-six suited 4 | 10 | 10 ÷ 28 = 35.71% |

Without the small pairs and the suited connector, this range would have no strong holdings on the second and third boards.

## A common mistake

The typical error is judging coverage from the high-card boards only, because those are the ones a strong range hits. Check a low board and a connected board every time.

A second error is forgetting card removal. Once a five is on the board, pocket fives has three combinations, not six. Seven-six suited keeps all four on the third board because neither rank appears there.

Pick three boards of your own, then [Open Board Coverage](https://smarter.poker/hub/training/play/adv-010).

## Related reading

- [How do I calculate the stack to pot ratio before choosing a line in the SPR Mastery game?](spr-mastery.md)
- [How do I derive the minimum defence frequency from a bet size in the Minimum Defense Math game?](minimum-defense-math.md)
- [Board Coverage](../../manual/advanced-decisions-practice-exercises.md#board-coverage) in the player and organizer manual
