# Expectation, Q0068 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0068.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, 7e40848f9e35),
read alone as M71 allows: the claim card only, with its queue record.

This seat will compute, with its own code (relays/claims/banking/q0068_own.py), part A as the card defines it: L = [[1, 1],
[0, 1]], R = [[1, 0], [1, 1]], C_omega = L R^-1, W_{6,omega} = sum_{j=0}^{2} C^j (L + R) C^-j as an operator on functions on
F_p^2 \ {0}; in each principal-series sector Ind_B(chi_d) (one character of each exact order d | p - 1, realised on the
p + 1 lines), the kernels of W - phi^2 I and W - phi^-2 I (numerically, by singular values, with the gap reported), for all
53 odd primes 3 <= p <= 251. Expected: among d = 2 sectors, a golden kernel only at p = 5; the even (ray) sectors with a
golden kernel, other than the trivial one, at p = 5 and 31 only, with d = 5 at p = 31; and, exactly over Z (python-flint),
dim ker_Q(W^2 - 3W + I) on Rays(p) minus on P^1(F_p) = [4, 0, 0, 8] for p = 5, 7, 23, 31.
Parts B and C are not recomputed: the card uses L and R on (Z/N Z)^3 (Markoff moves), C, the sectors H_0 and H_1, the
six-move weave W_6, the bipartite orbit O_243^- and the mod-81 base polynomial without defining them on the card or pinning
the file that defines them (main's M73: write the construction into the definitions or pin one file at a stated commit).
Failing control: R replaced by L in W_{6,omega}, which must change the d = 2 classification or the [4, 0, 0, 8] list.
Expected verdict: RETURN for parts B and C, with part A reported as reproduced if it is.
