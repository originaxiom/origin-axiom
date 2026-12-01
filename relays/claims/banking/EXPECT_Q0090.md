# Expectation, Q0090 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0090.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, 4c3c3adc167c),
read alone as M71 allows: the claim card only, with its queue record.

This seat will compute, with its own code (relays/claims/banking/q0090_own.py), the five invariants I_1..I_5 exactly as the
card defines them (Weil_3(r) and its charge projectors; the 3 x 3 theta/Szego matrices at tau_c = 2 i sqrt(3) with the stated
p_0, z_k (k = 0, 1, 2), psi_j (j = 0, 1, 2, |n| <= 8) and the F_3 average; the P_5 split of 10_H; the P_M-gated count of
(10_M, 16_F, 16_F) triples), at 35 digits where numerical, on the baseline and on e_1..e_5; then R_{a,b} = 1[I_b(e_a) !=
I_b(0)], its F_2 rank and F_2 determinant. Expected: baseline [1, 1, 1, 1, 1], R = I_5, rank 5, det 1.
Failing control: the F_3 average applied whatever s_5 is, which must make column 5 vanish, so R != I_5, exit 1.
Expected verdict: ACCEPT if all reproduce.
