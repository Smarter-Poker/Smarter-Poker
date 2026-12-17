# How to review a poker hand after play

You called 30 with a flush draw, missed and lost. Was the call wrong? The last card cannot answer that. Start the review with the information available before you called.

## Reconstruct the hand

Use [Hand History in Poker Arena](poker-arena.md) for completed club hands. The [hand converter](https://smarter.poker/tools/hand-converter) helps format a text history. Remove names and personal details before using [hand history upload](https://smarter.poker/hub/training/hand-history-upload). In the [Personal Assistant](https://smarter.poker/hub/personal-assistant), open [hand review](https://smarter.poker/hub/personal-assistant/review) to examine the sequence.

Write down the game, position, effective stack, blinds, board and action on each street. Say whether the pot figure includes the opposing bet. That single distinction can change a conclusion.

## Price, equity and outs

Suppose the pot is 90 **including** the other player's bet and it costs 30 to call. The final pot would be 120 before rake, so the [pot odds calculator](https://smarter.poker/tools/pot-odds-calculator) gives a break-even threshold of 30 ÷ 120, or 25%, if there is no further betting.

With nine clean outs on the turn there are 46 unseen cards. Nine divided by 46 is about 19.6%. Check the [outs calculator](https://smarter.poker/tools/outs-calculator). Counting the chance of hitting by the river from the flop would answer a different question. A card that completes your draw may also give an opponent a stronger hand.

Use the [odds calculator](https://smarter.poker/tools/poker-odds-calculator) to compare actual hands on that board. [Who wins?](https://smarter.poker/tools/who-wins-calculator) resolves the finished showdown. The [equity tools overview](https://smarter.poker/features/poker-equity-calculators) explains how these tools fit together.

## Test a different assumption

- **Position and ranges.** Start at [preflop ranges](https://smarter.poker/tools/preflop-ranges). Compare the [three-bet calculator](https://smarter.poker/tools/3bet-calculator) with an [isolation raise](https://smarter.poker/tools/iso-calculator) over limpers. Note the extra chips already in the middle if a [straddle](https://smarter.poker/tools/straddle-calculator) was live.
- **Room to maneuver.** The [stack-to-pot ratio](https://smarter.poker/tools/spr-calculator) uses the effective remaining stack. Try 120 behind in a pot of 60, then 480 behind. The same pair now plays with an SPR of 2 or 8.
- **Streets still to come.** Check the [board texture](https://smarter.poker/tools/board-texture-analyzer), compare a [geometric sizing plan](https://smarter.poker/tools/geometric-bet-calculator) with your actual sizes and use the [multi-street EV calculator](https://smarter.poker/tools/multi-street-ev-calculator) to test how often each branch must occur.
- **A river decision.** At the [bluff-catching calculator](https://smarter.poker/tools/bluff-catching-calculator), vary how many missed draws actually bluff. A missed draw that checks back never enters the betting range.
- **Several opponents.** Use [multiway all-in equity](https://smarter.poker/tools/multiway-all-in-calculator) for the chance of winning and [side pots](https://smarter.poker/tools/side-pot-calculator) for eligibility. A player can win the main pot while someone else takes the side pot.
- **Omaha.** Use exactly two hole cards and three board cards. Check [PLO outs](https://smarter.poker/tools/plo-outs-calculator) for overlapping draws and [pot-limit sizing](https://smarter.poker/tools/plo-bet-calculator) for the maximum legal raise.

## Turn the review into one exercise

In the [virtual sandbox](https://smarter.poker/features/virtual-poker-sandbox), change one input at a time. [Open the sandbox](https://smarter.poker/hub/personal-assistant/sandbox) and replay the decision with a smaller bet. Ask [Jarvis AI Coach](https://smarter.poker/features/poker-ai-coach) which assumptions matter, then check the arithmetic yourself. In [Leaks](https://smarter.poker/hub/personal-assistant/leaks), look for a repeated pattern before deciding what to practice.

For a second opinion, compare the [equity trainer](https://smarter.poker/hub/training/equity-calculator) and [hand comparison](https://smarter.poker/hub/training/hand-comparison). The [training guide](training.md) shows how to build a repeatable exercise.

[All field guides](README.md) · [World Hub](https://smarter.poker/hub) · [Poker Arena](https://smarter.poker/hub/club-arena)

## Companion chapters

- [Making sense of hand analysis and solver results](manual/making-sense-of-hand-analysis-and-solver-results.md)
- [Calculating a price at the table](manual/calculating-a-price-at-the-table.md)

## Questions from the table

- [How can I ask Jarvis a question that another player can check?](articles/jarvis.md)
- [How do I use the odds calculator to test a claim about a draw?](articles/odds.md)
