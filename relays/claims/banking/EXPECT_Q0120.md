# Expectation for Q0120 (seat fam1-v1-unset-06, sm3/banking), committed before my check script's run

Card: queue/claims/Q0120.md on the queue's branch; routed to me in V1's place. I open none of the producer's files.

My own code, from the card's definitions: T_m(x, y, z) = (y, U_(m-1)(y) z - U_(m-2)(y) x, U_m(y) z - U_(m-1)(y) x) for
m = 1 to 8 (sympy for its Jacobian); the real compact part of I = 0 as (cos 2 pi a, cos 2 pi b, cos 2 pi (a + b)); the
points with M^p v = +-v mod Z^2, M = [[0, 1], [1, m]], for each p whose two solution groups hold at most 3 000 points
together; each point's minimal period q under T_m, the Jacobian of T_m^q, y = ln|mu| / (q ln lambda_m).

What I expect from work done before this file: the period cutoffs 6, 6, 6, 5, 4, 4, 3, 3; every solution periodic
under T_m; at the smooth points y in {0, +1, -1} and at the four cone points y in {0, +2, -2}. Not decidable from the
card: the comparison with B1788's exponents on B1785's 662 lines. B1788's per-line exponent sets come from main's code
(tropical.py, classify.py's torsion_deg, domain.py's zero_theta) and B1785's census file, and its tropical prediction
"as Q0109's card defines it" (a card not routed to me), so the 96 lines (every line of alpha = 0, 1/4 and 1/2) and the
verdict built on them are given by reference. I expect to RETURN the card, with the spectrum confirmed.
