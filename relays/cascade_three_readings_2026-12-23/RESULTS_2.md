# Does something on the record force the rule? Outcome: divided

*PLAN_2.md was pushed (ba6bdb1a5) before `forced.py` was written or run. Output in `output_2.txt`. Data-free. One seat's work, not banked. 0 of 19.*

| candidate | rule it gives |
|---|---|
| K1, the weave's determinant, eta to the ninth power (B1674) | **B** (phases 1/24 and -1/24 of a turn; to the ninth power the same class) |
| K2, the action summed as exp(iS), on Gaussian states | **B** (the braid relation holds; the fourth power gives -1) |
| K3, the volume action (B1088) | none: a positive weight, no phase |
| K4, the lifts at the common point (B1600) | none forced: the braid sign is only the choice of R's lift |
| K5, the tick as an act (GM5c's working frame) | **excludes B and C**; leaves A and the trivial rule |

By the plan's marks: **divided.** (A4) is not removed.

## Why they disagree, in one line
K1 and K2 give L and R opposite phases. The tick turns L into R, so if it is an act and phases are plain numbers, L and R must carry the same phase. Both cannot hold.
This is B1341's fact in another place: the action exists at the double tick and not at the tick.

## What it settles
- **If the tick is an act and something cancels on the histories without a swap, the rule there is A, with no further choice.** (A2) for L and R and (A4) then
  follow from the tick. "Something cancels" is needed: the trivial rule is also allowed.
- **If the action's phase is the rule, it is B,** and its largest sector is one-dimensional: a phase, no structure (RESULTS.md).
- On histories of L and T with rule (swap 0, braid 1/2), the largest sector is one, of dimension 2, for tick strengths from 1/4 to 2 of L's. At strength 4 it is
  another one, first met in dimension 3 (searched to dimension 3 there, 4 at equal strength; a search, not a bound). So the strength of the tick is a number that matters, and it is chosen.

## What it does not settle
- **The disagreement is shown for phases that are numbers.** If the tick exchanges a state with its mirror partner, the pair can carry opposite phases, one each: B on one
  member and its mirror on the other. That is a doubling, close to B1879's six-dimensional space, and it was not computed here.
- That the weave's determinant is the phase of a history is an identification, made only to test it.
- Phases that depend on place were not tried.

## Next
1. The doubled case: the pair {B, its mirror} with the tick exchanging them. Is the largest sector one, and what is it?
2. Then an action along the path, which depends on place and could carry a size.
