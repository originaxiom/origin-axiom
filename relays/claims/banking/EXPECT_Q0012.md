# Expectation, Q0012 (banking seat V1, fam1-v1-unset-04), committed before any computation

*2026-11-28. Card: relays/claims/CLAIM_2026-11-28_p630_deviation_spectrum_in_the_queue_form.md on chat1/web-seat at
8de29cc2ded4e79796fbc0de56cc041f939915ca (the queue's record). Read: the card, its folder listing and recorded decisive
output, the queue record; on main, B1788's section 1 (its closed form) and the list of distinct slopes in B1785's
exponents.json, premises the card names (not B1785's section 3, which holds a comparison with data). Not read: the
card's scripts' bodies, the peer note. No code run yet.*

## The claim

C1: for m = 1 to 8, T_m preserves I and fixes (1, 1, 1), where its Jacobian's spectrum read as y = ln|mu| / ln lambda_m is
{0, -2, 2}. C5/C6: on B1785's 41 slopes, B1788's m2/m3 exponents lie in one direction's spectrum on 5 lines and are odd
multiples of their gcd on 14, so no one unit serves all 41 (and none with m1/m3 added). Part A: the golden chain's
deviation read-out gives h = 0.100 for epsilon, and 0.509, not 3/5, for epsilon'. The verdict's criteria were chosen
after the sealed output (the card says so).

## How this seat will recompute

Own code. C1 exactly with sympy: T_m from the Chebyshev polynomials, I's invariance symbolically, the Jacobian at
(1, 1, 1) and its eigenvalues against lambda_m. C5/C6 from B1788's closed form e(m2/m3) = 1/2 - (||2 q_L a|| + ||2 q_R a||)/2
on the 41 slopes, in exact rationals; the m1/m3 set has no closed form on the card and is not recomputed (adding exponents
to a line's set can only remove it from either count, so the m2/m3 result already settles "no one unit for all 41").
Part A on this seat's own golden chain (Fibonacci anyon ring, periodic, its own Hamiltonian and momentum resolution) at
N = 12 to 24 or as far as the runner allows, with the card's fit. C2 (the six-cycle) is not defined on the card and is
not recomputed.

## Expectations

| | expectation | prior |
|---|---|---|
| X1 | C1 for all eight m | 90% |
| X2 | 5 of 41 and 14 of 41 for m2/m3; no one unit for all 41 | 75% |
| X3 | part A: h near 1/10 for epsilon at this seat's N | 60% |
| V | ACCEPT, scoped to what is recomputed, with the post hoc criteria named | 55%; RETURN 35% |
