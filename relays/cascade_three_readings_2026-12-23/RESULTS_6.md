# Phases that depend on place: outcome, no gain

*PLAN_6.md was committed (0bac2c629) before `place.py` was written or run. Its first line says "pushed": that is not so, GitHub refused the push. The order shows only in the commit times.
`place_more.py` was added after the first run. Outputs in `output_6.txt`, `output_6_more.txt`. Data-free. One seat's work, not checked, not banked. 0 of 19.*

**The check held:** at N = 12 the places give back the pair of RESULTS_3.md, 3.931851653 for C1 and 2.931851653 for C2, as expected.

| own level | C1 (g = 1) | C2 (p = 1) | one, structured, the same? |
|---|---|---|---|
| 5, the tick's | two parts of dimension 2, a hand and its mirror | four parts tie: the same two, and two of dimension 3 | **no** |
| 13 | one, dimension 7 | one, dimension 7, with the other sign of the swap | no: not the same |
| 17 | two of dimension 9 | one of them | no |
| 25 | one, dimension 1 | the same | no: not structured |
| 29 | one, dimension 15 | one, dimension 15, with the other sign of the swap | no: not the same |

By the plan's marks: **no gain.** At N = 5 the survivor is not one, and the two rules disagree. Not one of the five levels passes.

## A gap in the plan, and what hangs on it
The plan said "the largest value" and not whether a large negative value counts. The code ranks by size, as tests 3 to 5 did. There it made no difference, since every sector had a twin of opposite sign. Here
it does, since the places admit only some sectors. Size is what governs long histories, so I keep it. **By signed value instead, N = 5 gives one part of dimension 3 for both rules,** the triplet I
expected, and the mark would be "a gain with a price": 17 still has two parts under C1, and 25 has no structure. The best mark is missed either way. Choosing the sign now would be choosing the answer.

## Against the expectation
- Right: N = 12. The even part wins at 13, 17, 25 and 29.
- Wrong: N = 5. L has its eigenvalue 1 on the even part, but by size the odd part wins, for g = 1/2 up to 4.
- Half right: no hand. On the even parts the tick acts on one member, and there is none. On the odd part at N = 5 it needs both: the two parts are a hand and its mirror.
- Not foreseen: at N = 9 and 25 the state on every third or fifth place is left as it is by L and R. At a square level the survivor is that still state, with no structure at all.

## What it says
- **The survivor depends on the level with no pattern found:** dimension 2, 7, 9, 1, 15 at the five levels. Sliding with the strength is gone, as the plan said it would be, but the level has taken its place as
  the number to be given.
- **The number of places filled grows about as the square root of N** (5.0 at 25, 6.4 at 29). So the place brings no size of its own beyond the level.
- With the plan's other half, the shape of the fibre, which gives nothing by hand, both kinds of place that were named have been tried.

## Where the series stands, after six tests
Signed sums over the histories of the moves leave: a hand and its mirror, if every sector is admitted and everything counts equally (tests 3 and 5); a structured sector that slides, if the tick is weak
(test 4); and a different sector at every level, if histories live on places (test 6). Each time structure appears, a number has to be put in to choose it. That is six tests and not a proof, but I see
no seventh of the same kind that I would expect to end otherwise.
