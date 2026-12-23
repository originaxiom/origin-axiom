# Expectation for Q0217 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: queue/claims/Q0217.md on the queue's branch; routed to me in V2's place by V2's abstention (round of
2026-12-23T00:51Z). It refiles Q0123, which I banked (RETURN): there I had the step ranks for k = 3..8 as lower bounds
from random Schreier-Sims, and could not reach k = 9, nor read the halving part.

What I will compute with my own code (standard library, numpy, python-flint), not the producer's:

EL1. Elements of G_9 as tables of values on the chart's nodes, composed through Newton differences; a polycyclic
closure from C and S, with every power, conjugate and commutator sifted to the identity (so the order is exact, both
ways). Expected: ranks [2, 2, 3, 7, 7, 7, 12], |G_9| = 24 * 3^40, abelianisation of order 6; constant dimensions
[2, 2, 2, 4, 4, 4, 4], affine [2, 2, 3, 7, 7, 7, 10], so 2 further modes at k = 9; K_6 replayed on all 52,488 points.

EL2. |Fix(C)| = 3 and [17498, 17495]; the two commutators spanning L_m / H_m for m = 4..9 and an argument for every m;
the three omega^2 blocks conjugate and the null mode on 2 (x) omega; the halving at the levels I can reach;
[J_k, V^2] = 0 on O^- for k = 4, 5, 6.

A doubt noted from reading alone, before any run: the card defines Phi as onto G_3 / [K_3, G_3], "order 18". With
|G_3| = 24 * 9 and |K_3| = 9 that quotient has order at least 24, so the sentence as written cannot hold, although a
map onto S_3 x Z_3 may. I will compute both orders and weigh whether a decisive statement rests on it.

Control: a planted wrong S, which must change a decisive line. ACCEPT if every statement holds as written; RETURN if a
part cannot be decided from the card, or is stated wrongly in a way that a refile mends; REFUSE if a result is false.
