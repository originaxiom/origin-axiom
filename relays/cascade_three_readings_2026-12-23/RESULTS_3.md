# The mirror pair: outcome, settled; and the survivor is not structured

*PLAN_3.md was pushed (abbc0a38c) before `pair.py` was written or run. Outputs in `output_3.txt` and `output_3_bound.txt`. Data-free. One seat's work, not banked. 0 of 19.*

| question | outcome |
|---|---|
| Q1, do the action and the tick hold together? | **yes**, on a pair: one member carries the action's phases, the other their conjugates, and the tick exchanges them |
| Q2, is the swap's square fixed? | **yes, +1.** In the action the mirror is complex conjugation, so the swap is antilinear and no phase of it can change its square |
| Q3, one sector? | **yes, at all five strengths tested** (see the correction below)**:** eta's character and its conjugate, exchanged by the tick, of value 2 cos 15 + 2g |
| Q4, structured? | **no.** Each member has dimension 1. The moves generate a group of order 24 on it, phases aside: rotations and an exchange |

By the plan's marks: **settled.** The disagreement of RESULTS_2.md is gone.

## How firm each part is
- **The value is a maximum over every dimension.** After the first run a bound was added (`pair_bound.py`): a convex problem whose answer holds for all representations at once.
  It meets the pair's value at each strength, to 3e-11 or better. The hand bound in the plan was not sharp.
- **That the sector is the only one** rests on the search (members of dimension 1 to 3; larger ones reach the same value and no more, to 4, and to 6 at g = 1). It is not proved here.
  *[2026-12-25: the web seat proves it, at all five strengths (A153).]*
- For the sign the action does not give, P^2 = -1, the maximum is 2 sqrt(1 + g^2), first reached with members of dimension 3; two sectors appear at some strengths.

## What it says
- **The rule needs no further choice, once one thing is granted:** that a history's phase is the action's. Then the mirror, the swap's square and the survivor follow, and the
  strength of the tick does not matter, *as long as it is above 0.2066 of L's.* **[Corrected 2026-12-25: this line said "does not matter" without a limit, and that is wrong.
  The web seat found it (A153): below (sqrt(24 - 6 sqrt 3) - sqrt 6)/6 = 0.206562 a sector whose members have dimension 2 passes the pair. Confirmed here by `threshold.py`.
  The weakest tick tested was 1/4, just above. So the strength is one more thing that matters, as a side of a line and not as a value.]**
  *[2026-12-25, later: RESULTS_4.md describes that sector. There the value of g does matter: the sector slides with it.]*
- **What remains is a hand and its mirror, together.** The sum does not pick one. This is the pair GENESIS SE2 describes at v1.65, with an observer at one member.

## What it does not say
- No force, family, mass or number of physics. One bit, unchosen, is all the structure there is.
- That a history's phase is the action's is an assumption: this test makes it consistent, not true.
- As in RESULTS.md, a single survivor appears only when sectors are admitted beforehand; on the bare histories the sum spreads.

## Next, and what to expect of it
The survivor transforms as eta does. So the natural next step, phases that depend on place, has a natural candidate already on the record: the function y^(1/4) |eta(tau)|. Its only
stationary points are i and the hexagonal point, where it is largest (B1684). Not run here. If that is where the sum settles, it gives a place and no size: the record found no hierarchy at that
point on the ruled branch (B1617). A plan should say beforehand what else it could show.
