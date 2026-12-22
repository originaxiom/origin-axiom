# Expectation for Q0212 (seat fam1-v1-unset-06, sm3/banking), committed before my check script's run

Card: queue/claims/Q0212.md on the queue's branch (refiling Q0164, which I banked ACCEPT and main settled RETURNED for
want of each joint's class and the logical step); routed to me in V1's place. I open none of the producer's files (its
scope file included).

The refile writes out, per joint, the class (the symmetries PGL(2, Z) = <T, S, M, Sw> and GL(2, F_5), or GL(2, Z/NZ) for
the levels) and the step: two models inside the class with different outputs show that no principle depending on the
class's symmetries alone fixes the joint. That step is sound when each countermodel is in fact invariant under every
generator of the class, which is what I check. The frame and the sections (R, DR, D^2 R, E_4) are those of Q0164's card,
which this card refiles, and of main's premises (B1691, B1928, B1932); I take them as Q0164's card wrote them, as I did
then, with my own frame C (checked in Q0192's bank against main's pinned frame C to 1e-15).

My computation: my Q0164 bank (32 digits; sympy for the Smith forms and the commutant), with these added for the class:
the levels N = 2..7, D^2 R, E_4 R + 3 D^2 R and the decoupled average under the mirror M and the swap Sw as well as T and S
(Q0164's bank had W-, W+, H_cov and k_2 = 2 under all four already); and GL(2, Z/NZ) checked exactly: its generators map
each level's point set onto itself, so the level average, a sum over that set, is invariant.

What I expect from work done before this file (my Q0164 run): every number as I banked it then (Smith (1, 1) and (1, 5),
torsion order 5 alone; N5-N3 0.16686, N5-N7 0.056902; separations 0.096202, 0.53784, 0.06007, 0.095633; (1, 2, 3) breaking
by 0.024716; commutant dimension 1; diag(1, 2, 5) breaking by 0.051857; shifts 0.093586, 0.039558, 0.46466, 0.39013), and
the new invariances below the card's thresholds (1e-20). I expect to ACCEPT.
