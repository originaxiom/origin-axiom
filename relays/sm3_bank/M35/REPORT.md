# M35: hostile reading of B2073 (sm3, 2026-12-25)

**The theorem stands, and so does the list of 23 and five.** Six things on the page need mending; none of them breaks it. The expectations were pushed first (EXPECT_M35.md, 94b664443). I read the page only, not its scripts, outputs, table or figure, nor the session's branch. No data.

Scripts here: `fields.py` (exact), `twelve_move.py` and `closings.py` (floating point, no enclosures). Each exits 1 under `--control`. No census program is used.

## 1. Is the proof of section 2 complete?

Yes, once four things are said. `fields.py` finds 0 for all three fields on every run with a hand, 51 runs of up to nine adds, on the closed group itself.

- **Where a and b leave nothing alone, T^(2n) = 1 is not used.** The classes are already 0 on the open run, and the closed group is a quotient of the open one, so its classes are among the open run's. The page leaves the reader looking for a use of the closing there.
- **So the closing fixes just one kind of thing: what lies along T.** The three directions of the state and the parity part of the split could not be moved on the open run either. What the closing removes is one number for the state's phase and one for each direction of a field on the five that lies along T. This says better what is gained by closing.
- **The state's phase is missing from the proof.** The proof takes the state's three directions only. The phase falls to the first part: 0 on the closed run, one free number on the open one.
- **"A class is told by its value on l"** needs its line: for signs p, q of a and b, z(l) = (1 - q) z(a) + (p - 1) z(b). It is 0 just on changes of frame when p, q are not both 1. The same line holds for any phases in place of signs. So a split by a phase of order three, diag(w, w, w, 1, 1) (B2067), cannot be moved either, and the theorem can say so.

"Trace not 0" needs at least one add: the bare swap has trace 0.

## 2. "To first order and so altogether"

Right for all three, since the dimension is 0 (Weil), and for flat fields only. It means that no path leads away. It does not mean that no other field stands there.

The step does not work the other way, and the page's next remark uses it: 12 directions to first order are not yet motions. They are, though. For each parity kept on F F F, L L F and L L F F F, `twelve_move.py` finds the block of two states moved by a finite amount, with the closing kept. The page can say so.

**"On every one of them" is too wide for the split.** A run that turns the cube by a third keeps no parity, so it has no sign to move: 12 of the 28, the tick among them. The title and the verdict should say "the split, where it has room".

**"Three on three ticks and one on the others" is wrong as written.** Every unturned run has three, L L L L F F F and the longer ones too (`fields.py`, all six such runs of up to nine adds).

## 3. Is section 1 clear about what rests on one program, and about the five?

**It need no longer rest on one program.** `closings.py` builds the two matrices and the turning motion directly and closes the end up by degrees. It finds the same 23 with a volume and the same five without; the curve times the axis is above six on just those 23, and 6.0667 on L L L P. This is not an enclosure; the session's reader has that.

- **The volumes are those of the two-sided double, and the page does not say so.** The closed histories themselves go from 1.5173 to 7.2514; doubled, that is 3.0345 to 14.5028, the page's 3.03 and 14.50. The sentence "their volumes" is off by two. The bound of 0.94 is for spaces with two sides, so it should be compared with the double as well.
- **23 runs, 20 different volumes.** Three pairs are one run read forwards and backwards. Whether the two of a pair are the same space I have not looked at.
- **The five.** On four of them the volume goes to 0 as the closing completes. On L L L L L F the matrices run away to infinity while the volume shrinks (0.42 with 97% of the turn done, 0.17 with 99%). That fits "two pieces of different kinds"; it does not prove it. The names Sol, a curved surface times a line, and two pieces I have not checked. The page does say whose they are, but the table shows them beside the flat two as if they were equally known. A column "shown by" would do.
- "A longer axis is hyperbolic sooner": with three times the least axis all 28 have a volume (the control).

## 4. Does the reading follow?

The first half does: with flat fields and the space's own shape, what is left is which run. "No continuous number left except a length or two" does not follow, for three reasons.

- **The unit.** Section 1 sets it aside, rightly, for a space alone. But this road also puts in four more dimensions and a gauged group. As soon as anything else has a length, the size of the history measured in it is a pure number, and it is free, on the hyperbolic ones too. So one dial stays on every history. The page's section 4 comes near this and section 3 forgets it.
- **Flat is put in.** B2064 lets the state's connection go over into the space's own along a path, and those in between are not flat. If the state's group is gauged, that is a family without end, and an energy would have to pick from it. "Cannot be moved" is true among flat fields only.
- **A list without end can imitate a line.** Runs with a hand: 5 up to four adds, 28 up to eight, 233 up to twelve, 2604 up to sixteen, while every volume stays below 1.015 times the number of adds. So values crowd, and in single families they close in on a limit (L done k times and P, k = 3, 5, ..., 13: 1.517, 2.060, 2.243, 2.321, 2.361, 2.384). Whoever may choose freely among runs of N adds has put in about N yes-or-no choices, and can fit a number about that well. "Which history" is counted as one choice in the table; it is one only if a rule names it.

**What I would write instead:** among flat fields nothing on a closed history can be turned; what remains is its size, and which history, and the second is worth as many choices as it takes to name it.
