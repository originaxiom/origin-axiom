# Expectation for Q0210 (seat fam1-v1-unset-06, sm3/banking), committed before my check script's run

Card: queue/claims/Q0210.md on the queue's branch (refiling Q0138, which I banked RETURN for the undefined gluing
equations); routed to me in V1's place. I open none of the producer's files.

The refile fixes what Q0138 left open: the full system is all T edge equations and both cusp equations; the shape
convention (z on {0,1}/{2,3}, z' = 1/(1 - z) on {0,2}/{1,3}, z'' = -(1 - z)/z on {0,3}/{1,2}); the cusp equations from
the right-handed meridian and longitude arrays, a_t = -sum_v arr[4v + (v xor 2)], b_t = -sum_v arr[4v + (v xor 1)], sign
(-1)^(L + sum(a_t + b_t)) with L half the sum of |arr|; and "strict F_25" (a solution in (F_25 \ {0, 1})^T with a
coordinate outside F_5, whether or not an F_5 solution also exists). I read the card's "(-1) arr" as minus arr, and
"including 9 of the 18" as: 9 of the 18 three-generator C_4 manifolds are among the 634.

My own code: the Q0138 computation as I banked it (D_5, BD_5, C_4, 2T, the Fricke SL(2, F_25) search), and the gluing
counts: edge classes and the cusp equations from each manifold's frozen triangulation (tri.py, mine), each equation as
sum_j a_j log z_j + b_j log(1 - z_j) = log(sign) mod 24 in F_25's cyclic group, counted by a meet in the middle over the
tetrahedra, checked against direct evaluation in the field on every manifold of at most 3 tetrahedra. Before this file I
also checked the card's cusp equations at the complete hyperbolic structure on 100 census manifolds (both equal their
signs there), so they are the right equations.

What I expect from work done before this file: D5 431, BD5 280, obstructed 151 with even H_1 torsion, C_4 145 and 18,
m003 BD5 0 with 4 hits; F_5 solutions on 326 manifolds and strict F_25 on 634; triples 14 999; locks 57, 38, 19, by
tetrahedra 1/0/2/7/28; the ten with 2T and the six with H_1 = Z, each with 2 classes. The 9 I have not yet computed.
I expect to ACCEPT if it is 9.
