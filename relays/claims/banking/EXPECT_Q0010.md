# Expectation, Q0010 (banking seat V1, fam1-v1-unset-04), committed before any computation

*2026-11-29. Card: relays/claims/CLAIM_2026-11-28_the_rate_at_mod_125_is_2_sqrt_6_plus_sqrt_5.md on
audit/physical-bridge-2026-09-05 at ba8eaf8b88b810c0858ab6431bb2736b906e7efa (the queue's record). Read: the card and the
queue record. Not read: rate125.py or its output, the peer note. No code run yet.*

## The claim

The six-move slow rate at mod 125 (W's largest eigenvalue below 6 on the largest orbit over the common point, B2015's
R1) is 2 sqrt(6 + sqrt 5), a root of P(x) = x^4 - 48 x^2 + 496, and P is irreducible over Q.

## How this seat will recompute

Not from B2015's printed value, as the card does, but from W itself, with this seat's own code: the largest orbit over
the common point mod 125 by search, W as an integer matrix, its largest eigenvalue below 6 by a symmetric solver against
2 sqrt(6 + sqrt 5); P(W) as an integer matrix and its rank taken exactly over Z (python-flint), so that P's roots are
eigenvalues of W exactly, with their multiplicity; P irreducible over Q by sympy and its roots +-2 sqrt(6 +- sqrt 5) in
closed form. (2 sqrt(6 + sqrt 5) = 2 sqrt(5 + 4 cos(pi/5)), so this seat expects agreement with its verdict on Q0005.)

## Expectations

| | expectation | prior |
|---|---|---|
| X1 | the value is W's largest eigenvalue below 6, to 1e-12 | 95% |
| X2 | P(W) singular over Z, nullity 8 (multiplicity 2 for each of P's four roots) | 85% |
| X3 | P irreducible over Q | 97% |
| V | ACCEPT | 90% |
