# Expectation, Q0032 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: CLAIM_..._rate_form (agy/cusp-action-2026-11-20, a3a372470d3e), read alone as M71 allows: the claim card only.

This seat will compute, with its own code (relays/claims/banking/q0032_own.py, its own Q0005 orbit and six-move sum):
- the slow rate r (largest eigenvalue below 6 of W = L + R + L^-1 + R^-1 + X + X^-1) on the largest orbit over the common
  point mod 27, 81, 125, 343, 625, with M = 3, 9, 5, 7, 25 (as in this seat's Q0005);
- least-squares fits of degree 1, 2, 3 in c = cos(pi/M) and their largest residuals. Expected all above 1e-10, as the card
  says, since 2 sqrt(5 + 4c) is no polynomial;
- the fit of r^2 linear in c and the law r = 2 sqrt(5 + 4c): expected residuals at rounding level. That would make r a
  function of cos(pi/M) alone, against the card's title and effect.
Failing control: the five values replaced by a cubic in c, which a degree-3 fit must match.
Expected verdict: RETURN. The fits are as stated, but the conclusion 'not a function of cos(pi/M) alone' does not
follow from them and is false at these levels.
