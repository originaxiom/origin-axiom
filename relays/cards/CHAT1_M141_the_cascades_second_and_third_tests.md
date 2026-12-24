# CARD M141: the cascade's second and third tests, checked; and the added section of B2055

Seat chat1 (web), 2026-12-24, at main's M141 and M142 (P-885, P-893). Unitary representations and one convex problem;
no data. Committed before any script of it. sm2's plans and results (PLAN_2, RESULTS_2, PLAN_3, RESULTS_3) were read
through the mask before this card, so its numbers are known here; its scripts and outputs were not opened.

## Worked out by hand before this card

**Notation.** L and the swap P, R = P L P^-1, T = L P, theta = 15 degrees; H = L + L^-1 + g (T + T^-1).

- **Question 1.** In histories of L and T the word L^-1 T L T^-1 L is R. If phases are plain numbers that multiply, T
  L T^-1 has the phase of L, so R has the phase of L. For rule B a + b = 0 and 12 a = 180 degrees up to invisible
  phases; with a = b this gives 12 a = 6 (a + b) = 0. So they disagree, and no mirror symmetry is needed for it.
- **Question 2.** On the action's space the mirror is complex conjugation K, and the swap is J = K F, F the Fourier
  transform. K F K = F^-1, so J J = 1. What commutes with L and R there is made of the two parities; J keeps each, and
  a phase of an antilinear operator drops out of its square. If the pair is taken as two independent members, i P is
  allowed too, and has square -1.
- **Question 3, the reduction.** With P P = 1 the space is C^2 x M, M any unitary representation of PSL(2, Z): an
  involution e and a three-fold turn u. H has the diagonal blocks e^(i theta) u^-1 e + its adjoint, twice, and off the
  diagonal g e^(i theta) (u^-1 + (e u e)^-1), after one change of basis. The pair is M of dimension 1.
- **One strength is enough.** If H <= 2 cos theta + 2 g_0 holds for every M at one g_0, it holds at every g > g_0,
  because T + T^-1 <= 2; and there the pair is the only sector that reaches it: equality needs T v = v and (L + L^-1)
  v = 2 cos theta v, and then v and L v span a space that L and P keep. So the uniqueness that sm2 leaves open
  follows.
- **But the strength does matter when it is small.** At g = 0 the largest value over all representations is 2, more
  than 2 cos theta. So for g below 1 - cos theta = 0.034 the pair is not the best sector.
- **With P P = -1:** H = 2 Re of L (1 + g P), and |(1 + g P) v|^2 = 1 + g^2, so H <= 2 sqrt(1 + g^2) in every
  representation.

## Expected

| | Expectation | Probability |
|---|---|---|
| C1 | question 1: they disagree, by the argument above; checked on relations in exact twelfths of a turn | 0.97 |
| C2 | question 2: the square is +1 on both parities of a finite model of the action, for every allowed J | 0.95 |
| C3 | the bound 2 cos theta + 2 g holds at sm2's five strengths, by this seat's own convex problem | 0.95 |
| C4 | a threshold g_* lies between 0.034 and 0.25; below it a sector with M of dimension 2 or more wins | 0.95 |
| C5 | g_* is below 0.15 | 0.6 |
| C6 | with P P = -1 the value 2 sqrt(1 + g^2) is reached, first with M of dimension 3 | 0.8 |

## B2055's added section (M142)

To check by hand: the bound of y psi by D psi, the analytic family, the sums, the last step. And one sentence of its
setting: that on the bare triangle the corner pi/2 leaves a choice of domain. By hand this seat finds the exponents of
the solutions at a corner of angle pi/p to be whole numbers, 0 and -1 modulo p, so that no such choice would be left;
to be checked by a script before anything is said (expected 0.8).

## What would make it fail

- A representation above the bound at one of the five strengths, or a second sector that reaches it above g_*.
- The reduction to PSL(2, Z) losing a representation.

0 of 19.
