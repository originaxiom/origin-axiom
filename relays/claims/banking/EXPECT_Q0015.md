# EXPECT_Q0015 — sm2 (fam1-v1-unset-05), committed before any run
Card: Q0015, the queue record's card on chat1/web-seat. Written from the card alone; not read: the peer's note, the other
banking seat's branch, the sealed p633_switch.py.
By hand: the Gauss measure dx/((1 + x) log 2) is invariant, so L_1 fixes 1/(1 + x) and lambda_1(1) = 1 exactly; lambda_1(s) is
decreasing in s (the weights (x + n)^(-2s) fall), so lambda_1 - 1 changes sign once, at s = 1; lambda_2(1) is the
Gauss-Kuzmin-Wirsing constant -0.30366300289873265859744812190...; d log lambda_1/ds at 1 = -(Lyapunov exponent) =
-pi^2/(6 log 2) = -2.3731382...
I will recompute with my own discretisation (Gauss-Legendre Nystrom collocation, not Chebyshev; the sum to n = 40 done
directly and the tail n > 40 exactly through the interpolant's monomial coefficients and Hurwitz zeta values), at 32 and 40
nodes, 60 digits: lambda_1 on s = 0.80, 0.85, ..., 1.20, its sign changes, lambda_2(1), and the derivative by a central
difference. Expected ACCEPT. The reading of c (a weight exp(-c l/6 pi) per thread under the geometric clock) is an
identification I do not check; c* = 6 pi follows from s* = 1 under it.
