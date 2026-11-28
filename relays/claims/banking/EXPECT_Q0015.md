# Expectation, Q0015 (banking seat V1, fam1-v1-unset-04), committed before any computation

*2026-11-28. Card: relays/claims/CLAIM_2026-11-28_p633_weaves_switch_in_the_queue_form.md on chat1/web-seat at
8de29cc2ded4e79796fbc0de56cc041f939915ca (the queue's record). Read: the card, its folder listing and recorded decisive and
control output, the queue record. Not read: card_p633.py's and p633_switch.py's bodies, the peer note. No code run yet.*

## The claim

For Mayer's operator (L_s f)(x) = sum_{n >= 1} (x + n)^(-2s) f(1/(x + n)): lambda_1(1) = 1 to 1e-12; lambda_2(1) =
-0.3036630028987 (Gauss-Kuzmin-Wirsing) to 1e-10; d log lambda_1 / ds at s = 1 = -pi^2/(6 log 2) = -2.37313822083125 to
1e-6; on s = 0.80, 0.85, ..., 1.20 the signs of lambda_1 - 1 are + + + + + - - - -, one change, at s* = 1 to 1e-10; so
c* = 6 pi s* = 18.8495559215.

## How this seat will recompute

Own code in double precision (numpy, scipy), by another discretisation than the card's: a Nystrom matrix on Gauss-Legendre
nodes of [0, 1] with barycentric interpolation, the terms n <= 400 summed directly and the tail n > 400 taken from the
interpolant's Taylor terms at 0 through Hurwitz zeta values (scipy's zeta(s, q)), at two sizes. lambda_1 and lambda_2
from the matrix's eigenvalues; the derivative by a central difference; s* by bracketing the sign change and bisecting.

## Expectations

| | expectation | prior |
|---|---|---|
| X1 | lambda_1(1) = 1 to 1e-12 and lambda_2(1) = GKW to 1e-10 | 80% |
| X2 | the derivative within 1e-6 of -pi^2/(6 log 2) | 85% |
| X3 | the nine signs and one change, s* = 1 to 1e-10 | 80% |
| V | ACCEPT | 80% |
