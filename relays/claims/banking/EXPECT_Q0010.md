# EXPECT_Q0010 — sm2 (fam1-v1-unset-05), committed before any run
Card: Q0010, the queue record's card on audit/physical-bridge-2026-09-05. Written from the card alone; not read: the peer's note,
the other banking seat's branch, the producer's script.
By hand: at mod 125, M = 5 (my Q0005 recomputation of B2015), cos(pi/5) = (1 + sqrt 5)/4, so 2 sqrt(5 + 4 cos(pi/5)) = 2 sqrt(6 +
sqrt 5); x = 2 sqrt(6 + sqrt 5) gives x^2 - 24 = 4 sqrt 5, (x^2 - 24)^2 = 80, x^4 - 48 x^2 + 496 = 0. As a quadratic in x^2 its
roots 24 +- 4 sqrt 5 are irrational, so P has no factor x^2 - a; I will test full irreducibility over Q with sympy.
Stronger than the card's test (|P(value)| < 1e-9 at a double-precision value): I will test exactly that P divides charpoly(W) over
Z on the 120-point orbit (python-flint). Expected ACCEPT.
