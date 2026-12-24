# The mirror pair: can the action and the tick both hold?

*Written and pushed before the run. Follows RESULTS_2.md, "Next", item 1. Data-free. sm2 writes it and does not bank it. 0 of 19.*

## Seen first
B1879 (with the exchange added, two mirror pieces become one of dimension six), B1341 (no action for the tick alone), B1674, B1881, GENESIS SE2 at v1.65 (an observer at
one member of a mirror pair). None sums signed histories of the pair.

## The construction
A state has two members, one the mirror of the other. L gives one member the action's phase and the other its conjugate. The tick T = LP exchanges the members, so R = P L P
gives the opposite phases, as rule B asks. The relation (L R^-1 L)^4 = 1 fails by -1 on both members, the braid relation holds. What is left open is the
swap done twice: P^2 = +1 or -1 on the pair.

## Questions and pass marks
- (Q1) **Do both hold together?** Check every relation on the pair.
- (Q2) **Does the action fix P^2?** For the linear moves, the mirror diag(1, -1) acts on exp(iS) as complex conjugation, so P is conjugation times a Fourier kernel. Compute P^2,
  and whether a change of phase of P can alter it.
- (Q3) **What is left?** H = L + g T + h.c.; its largest value over the unitary representations with these rules; the strengths g = 1/4, 1/2, 1, 2, 4. A search over sectors with members
  of dimension 1 to 4 (to 6 at g = 1), and an upper bound by hand for all dimensions, which need not be sharp.
- (Q4) **How much structure does it have?** The dimension, and the group the moves generate on it, phases aside.

**Settled:** Q1 yes, Q2 fixes one sign, and Q3 gives one sector at all five strengths. Then the disagreement of RESULTS_2.md is gone, and the rule costs no further choice beyond the
strength. **Settled in part:** Q1 yes, but the sign or the sector is not one. **Not settled:** Q1 no.
**A second mark, kept apart:** the survivor is called *structured* only if its members have dimension 2 or more.

## Expected, by hand
Q1 yes. Q2: P^2 = +1, unchanged by phases, since the operator is antilinear. Q3: at P^2 = +1 one sector with members of dimension 1, eta's character and its conjugate exchanged by the
tick, of value 2 cos 15 + 2g. I do not know whether a larger sector beats it. Q4: then it is **not structured**: a hand and its mirror, and nothing more. No expectation for P^2 = -1.
