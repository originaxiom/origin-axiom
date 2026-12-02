# Expectation for Q0136 (seat fam1-v1-unset-06, sm3/banking), committed before my check script's run

Card: queue/claims/Q0136.md on the queue's branch (refiling Q0109, which I banked ACCEPT; main's settlement returned it
for B5's pooling alone, and found B1 to B4 to hold as stated); routed to me in V1's place. I open none of the producer's
files, nor B1788's tropical.py.

My own code, the one of my Q0109 bank (sympy exact, mpmath), from the card's definitions: B1, T_m for m = 1 to 8, I
preserved, the cone point fixed, the Jacobian's exponents there; B2, T_1's orbit of (0, 0, sqrt(1 + V)), the Jacobian of
T_1^6, the eigenvalue 1, the multiplier at V = 0 against phi^6 and on a grid of V in [0, 10]; B3, B1788's rule written
from the card (Y_ab, the quaternion units, eps = j, readings S and S~, the weights s, p, r and M_ij, e1 and e12 over the
entries and the 2 x 2 minors) against the closed form 1/2 - (||2 q_L alpha|| + ||2 q_R alpha||)/2 in the three sectors
and both readings, on every slope k/n with n <= 120 (my Q0109 bank went to 60).

What I expect from work done before this file: B1, every T_m preserves I, fixes (1, 1, 1), exponents -2, 0, +2; B2,
period six, the eigenvalue 1, multiplier phi^6 at V = 0, increasing; B3, the m2/m3 exponent equals the closed form in
every case. I still cannot read B1785's pinned list of 41 slopes (exponents.json on main), so B3 is decided for that list
if its slopes have denominators at most 120; every line of order at most 120 has such a slope. The post-hoc counts the
card prints as information (B4, B5) are outside its verdict and not checked. I expect to ACCEPT.
