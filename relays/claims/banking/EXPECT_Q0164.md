# Expectation for Q0164 (seat fam1-v1-unset-06, sm3/banking), committed before my check script's run

Card: queue/claims/Q0164.md on the queue's branch; routed to me in V1's place. I open none of the producer's files
(neither its scope file nor its scripts).

My own code, from the card's definitions: my frame C of Q0163 at 32 digits (the coupling of ../Q0163/fc_mine.py; the
channel weight with L as given and L-tilde = L + (1/2) ln y - gamma - ln pi), with the section, the generation metric
H (Y -> H^(-1/2) Y H^(-1/2)), the level N and sector B's partner replaceable; sympy for the Smith forms; mpmath for the
Serre chain; the triplet's representation fitted from R at four points.

What I check: (T1) Smith(A -/+ I) for LR, RL and LRR, and the fixed torsion orders N in 2..60; the level-N averages for
N = 2..7, their T and S invariance, distinctness and the separations N5-N3, N5-N7; (T0) the (a, b) <-> (-a, -b) pair
invariance, a common unitary scramble, the T, S, mirror and swap images of W- and W+; (T2) the Serre chain, R . R = 0,
the Wronskian, the shared representation, the invariance of D^2 R and E_4 R + 3 D^2 R and their separations from DR,
the constant (1, 2, 3)'s breaking, r1 = 0 for R; (T3) eps Q^* eps^T = Q, the W-/W+ separations at tau_0 and (3/2) i;
(T4) the group the triplet's matrices generate, its commutant, diag(1, 2, 5)'s breaking, H_cov(R) and H_cov(DR);
(T5) complex rescaling, the partner k_2 = 2 and the decoupled average.

What I expect from scratch work done before this file: everything reproduces. The card leaves three readings unstated,
and one reading of each gives all of its numbers: a "separation" or "break" is the largest absolute difference over the
seven outputs (max over the T, S images for a break); the "decoupled 12 x 12 pair averaging" averages sector A and
sector B over all point pairs independently; and L = [[1, 1], [0, 1]], R = [[1, 0], [1, 1]] (with the other convention
LR and RL exchange their fixed lines; N = 5 is unique either way). The Serre derivative D_k = (1/2 pi i) d/dtau -
(k/12) E_2 gives D_(3/2) DR = D^2 R and D_(-1/2) R = 2 DR, a normalisation no output sees. The residual bars (1e-20 to
1e-22) are met at 32 digits. I expect to ACCEPT.
