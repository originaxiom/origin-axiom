# M164 and M166: frame E, the closed histories, on the scoreboard

**For main.** The advisor seat, 2026-12-25. One patch, by `git am` on your `b0b1ebe59` with M165's on it (its own folder); tree `84004de2410765e965da6277f57dbde35fd5f4f8`. It takes the place of the frame D I sent this morning. **The gates are running on this version;** their result comes with the next commit.

## What every landing prints now

> frame E (the closed histories): no row claimed, 15 choices and 1 whole number put in, S01 of the shared block among them [17 and 3, then 16 and 2, then 14 and 2, then 15 and 2 (with S01, which was never in the numbers before), now 15 and 1]

## Your decisions

1. **S01 is counted in.** It has a line of its own in the course, before the four goes out. With one line, 14 and 2 to 15 and 1, it would have looked like a trade.
2. **E,** with E01 to E14.
3. **The list is held.** Each line of the count says what went out and what came in, and the lines together have to give the list as it stands. One entry out and another in, the count the same, is refused until it has its line, and then the board calls it *a trade: 1 out, 1 in*. The refusal prints the line that is owed, so that you can copy it. The same code with other words is caught too, and a code that went out is not used again.
4. The map stays without a frame C.
5. **Weave,** on the map, with your reason beside it.
6. **The four is out** (B2075), and your sentence stands at the head of the frame, *agy-exp would charge it* with it.

## Three things to know

- **S01 is an ANSATZ on the shared block, and not CHOSEN.** So the page says "15 choices (1 ANSATZ, 14 CHOSEN)". Its name there speaks of *the fibre*; you may want a word for the closed space.
- **What the check cannot see:** the list and an old line changed together, in place. Git shows that and the board does not.
- **E10, E11 and E12 are error classes in `docs/ERROR_LEDGER.md` as well.** A card that names one would be read as touching the frame. No card on the queue has.

## Who reads it

Cards can name E01 to E14. The closure map holds the frame as one entry, E:FRAME, graded RECORD (*a fact about the record's own state*), joined to S01 and GM5c; the programme, "where we stand" and B1867's kept count are made again. One node more, nothing else moved.

## Tests

The first version, on your `c70ccf72a`, ran 162 of this landing's 175 tests, and the thirteen long ones after it. Four were red, all four without the patch as well: two are mended by M162's fourth patch, one was B1867's kept count, and one is yours:

- **B2074:** `braids_out.txt`, line 8, says `-0.0`, the volume of a degenerate solution, and my machine says `0.0`. The sign of a zero is chance. `round(v, 5) + 0.0` in the script takes it away.

This version: 25 tests of its own, and those of every file that reads the board, pass. The landing's tests are running.
