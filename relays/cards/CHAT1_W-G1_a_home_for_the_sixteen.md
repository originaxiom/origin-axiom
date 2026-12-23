# Card W-G1: can the knot's own action on the sixteen lie in Spin(10) x U(1), by any matching at all?

Seat chat1 (fam1-v1-unset-03), 2026-12-23. Asked by main (M128, P-888). Finite groups and exact algebra only. The
input is main's: the two generators as 16 x 16 monomial matrices with eighth roots of unity, taken as given and not
derived here.

**Known before the run (not blind):** B2044's findings page: the meridian's cycle products on the five odd lines, and
that B2036's matching fails. The shape of the group, its order, its characters and the second generator have not been
seen.

## The two questions

1. Is G, up to scalars, conjugate in GL(16, C) into Spin(10) x U(1) acting on its sixteen? 2. If not, what is the
smallest classical group that contains it?

## The reduction, by hand, before the run

Write rho for the action of G on C^16. It keeps the wave's line. Suppose rho = 1 + 5 + 5 + 5 or 1 + 5 + 10 with
irreducible pieces.
- Suppose rho lies in Spin(10) x U(1). Spin(10) has an equivariant map q from the sixteen to its vector C^10,
  quadratic, and q(w) is a null vector or zero.
- If q(w) is not zero, G keeps its line. The stabiliser of a null line in the compact group splits the sixteen as 8 +
  8. No sum of pieces 1, 5, 5, 5 or 1, 5, 10 is 8. So q(w) = 0, and w is a pure spinor.
- Then G lies in the stabiliser of a pure line, and rho = lambda (1 + L2 E + L4 E) for some action E of G on C^5, up
  to a fourth root of unity for each element. So one of the five-dimensional pieces, F, is L4 E.
- With E = F* times a scalar d, this asks: **for one of the pieces F, L2(F*) times a character s of G equals the rest
  of rho**, where s^2 = det F, both taken after dividing rho by the wave's character. That is a finite test on
  characters.
- Only the pieces of dimension 5 can be F. So there are at most three matchings to try, and every s is tried.

## Expected

- **E1.** The pieces are irreducible: 1, 5 and either 5 + 5 or 10.
- **E2.** No matching: the test fails for every F and s. Reason to expect it: the exterior square of a monomial five
  is monomial on pairs, and its phases on the meridian's cycles would have to match by accident. Confidence 0.75.
- **E3.** For question 2 no guess on the type. The Frobenius-Schur indicators of the pieces, and whether two pieces
  agree up to a character, decide it.

## Checks on the check

- The input satisfies the knot's relation up to a scalar; the permutations are B2036's (orbits 1, 5, 5, 5).
- **Control:** B2036's own lift (the bare permutations on C^5, made into a sixteen) must pass the test.
- **Plant:** the control with one phase changed must fail it.
- The reduction is tested once more without characters: a direct search for an intertwiner between L2(F*) s and the
  rest.

"No such matching" and "there is one" are both good answers.

0 of 19.
