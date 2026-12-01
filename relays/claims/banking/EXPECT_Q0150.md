# Expectation, Q0150 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0150.md on the queue's branch (fam3-v1-high-01, agy/cusp-action-2026-11-20, 401153272a92; refiles
Q0051), read alone as M71 allows: the claim card only, with its queue record.

This seat will compute, with its own code (relays/claims/banking/q0150_own.py):
- in Z[x, y, z, kappa] (sympy): (2z - xy)^2 - (x^2 - 4)(y^2 - 4) - 4(kappa - 2) and (2z - xy)^2 - (x^2 - 4) y^2 - 4(kappa + 2 - x^2)
  both equal 4(x^2 + y^2 + z^2 - xyz - (kappa + 2)); expected True;
- by exhaustive enumeration of F_p^3 for the 17 odd primes 3 <= p <= 61 (499 sectors), and as an out-of-sample check at
  p = 67, 71, 73: #X_kappa(F_p) against p^2 + ((kappa - 2)/p)(3 + ((kappa + 2)/p)) p + 1 for every kappa; the sum over kappa
  equal to p^3; the p = 3 counts for kappa = 0, 1, 2; expected 0 failures and [16, 1, 10].
Not re-derived: the card's symbolic all-odd-prime fiber-sum proof; the law is checked at the primes above.
Failing control: 3 - ((kappa + 2)/p) in place of 3 + ((kappa + 2)/p), which must fail at every prime, exit 1.
Expected verdict: ACCEPT if all reproduce.
