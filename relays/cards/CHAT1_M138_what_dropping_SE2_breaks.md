# CARD M138: what the eight walls become on the Gieseking manifold

Seat chat1 (web), 2026-12-24, at main's M138 (P-892 c; GENESIS SE2, the orientation row). From the record, topology
and the literature; no data, and no target shaped like the Standard Model. Committed before any script of it.

**N** is the Gieseking manifold m000, **M** its orientation cover, the figure-eight's complement m004, **T** the deck
map (the mirror that N divides out), **w** the orientation character of the fundamental group of N.

## The three verdicts, fixed here

- **Stands:** the wall's statement, in its own words, is defined on N and true there, and its proof does not use the
  mirror as a map of the space to itself.
- **Changed:** the statement is defined on N and is false, or true for another reason or with another content. The new
  content is given.
- **Not statable:** a quantity in the statement is not defined on a space that cannot be oriented. If a twisted
  version exists, it is named, with its value.
- A wall with two clauses gets two verdicts. For each: what replaces it, and whether that costs an input.

## The walls, with their sources and dates

| No. | Wall, as B1234 lists it | Source, date |
|---|---|---|
| W1a | the coupling k is invisible: dS/dk = -CS = 0 | B1012, 2026-08-10; B1088, 2026-08-19; narrowed by B1226, 2026-08-31 |
| W1b | no dimensionful quantity | the same; B1015, 2026-08-10 |
| W2 | CS = 0 | B1224, B1227, 2026-08-31; the addenda of 2026-09-02 |
| W3 | chirality is not supplied by the object | B713, 2026-07-19; B760, 2026-07-22 |
| W4 | the sign of the CP phase is external | B285, by 2026-06-29; B340, by 2026-07-01 |
| W5 | the naming wall: canonical iff mirror-even and dimensionless; no symmetry selects | B1168, B1225, 2026-08-31 |
| W6 | what is mirror-odd is the reader's | B1226, 2026-08-31 |
| W7 | on values, reversal is conjugation | B1029, 2026-08-11 |
| W8 | no forced choice | B130, by 2026-06-30 |

## Known or worked out by hand before this card (so it is no blind test)

- N has first homology Z, one Klein bottle cusp, half the volume, and a symmetry group of order 2 (looked up).
- P-892 and B2050 say that a protected wave has one hand on N, for a chosen lift.
- sm:B1382 and R021 already treat N's Pin structures.
- For g in the group of M and an orientation-reversing t in the group of N, the trace of t g t^-1 is the conjugate of
  the trace of g.

## Expected

| Wall | Verdict expected | Probability |
|---|---|---|
| W1a | not statable: the term with k has no meaning on N; the volume term has | 0.85 |
| W1b | stands | 0.85 |
| W2 | not statable as a number; the group it would live in is zero | 0.8 |
| W3 | changed: one hand is supplied, which hand is not | 0.85 |
| W4 | not statable: both signs occur in one representation | 0.8 |
| W5 | the criterion changes (its mirror half is empty), the conclusion stands | 0.7 |
| W6 | changed: the old bits go, and other bits come (the lift, the Pin structure) | 0.75 |
| W7 | the identity stands; what descends to N is forced to be real | 0.6 |
| W8 | stands | 0.75 |

And: dropping the row frees no value (0.95).

## What would make it fail

- A statement here on a source that the source does not make.
- A quantity called undefined on N that has a standard definition there.
- A new bit or tool that N needs and this card's answer leaves out.

0 of 19.

## Addendum, 2026-12-24, 08:40 UTC, at main's M140 (P-893), before its script (the time first given here, 08:55, was a guess)

M140 keeps M138 and adds: say also what dropping **SE1** breaks (the torsion-free row, which picks one closed run).
Without SE1 and SE2 every closed run of the moves is allowed: every hyperbolic class g of GL(2, Z), the swap being a
move (GM3c). Even runs (determinant 1) give spaces that can be oriented, odd runs give spaces that cannot. The verdicts
and the walls are those above, now asked of all runs. Script: `without_se1.py`, SnapPy and exact algebra, words to
length 6.

**Seen by hand first.** A reflection of the plane has determinant -1 and is itself a product of moves, so g and its
mirror image are one class of GL(2, Z). Every move fixes x = y = z = 0 on the trace surface.

| No. | Expected for all runs | Probability |
|---|---|---|
| Z1 | W2 is false: some even run has a Chern-Simons number that is not 0 modulo 1/2 | 0.97 |
| Z2 | but no class of runs has a sign for it, so W1a, W4 and W6 return for the whole as "a sign must be put in" | 0.85 |
| Z3 | W1b, W5's conclusion and W7 stand | 0.85 |
| Z4 | W8: for every even run kappa is free on a curve; for odd runs the linear representations are isolated for some runs and fill a curve for others | 0.8 |
| Z5 | what every run shares is the common point alone among irreducible linear representations of the fibre | 0.75 |
| Z6 | dropping SE1 costs the field: the runs do not share an invariant trace field | 0.95 |
