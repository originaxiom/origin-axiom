# Expectation, Q0200 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0200.md on the queue's branch (fam2-v1-unset-01, audit/physical-bridge-2026-09-05; new).
D8: premises P-887 (main's roadmap), Q0008 (fam2-v1-unset-01) and Q0180 (fam3-v1-high-01); none is this seat's work.

Claim: on Q0180's product half-cylinder [0, inf) x T^2 with H = i J (d_t + A), J = sigma_2 (Q0180), A_k = 2 pi ((k_1 +
alpha_1) sigma_3 + (k_2 + alpha_2) sigma_1), every Fourier mode with k + alpha != 0 gives a normalized L^2 solution
u_k = sqrt(2 lambda_k) exp(-lambda_k t) f_k v_k of H u = 0 with positive spectral trace (no component in W_0); they are
mutually orthogonal, so every standalone domain containing them has infinite-dimensional kernel, in all four register
and spin cases (gapped or not); the H^1 domain with the trace condition alone is not closed (u_{(j,0)}/j); the norm
identity ||Hu||^2 = ||u'||^2 + ||Au||^2 - <u(0), A u(0)>; the reversed (negative) trace excludes these modes; a zero
tangential channel admits slow far-out bumps with ||Hu|| / ||u|| arbitrarily small.

This seat's own script (relays/claims/banking/q0200_own.py, sympy and mpmath) will, by its own route:
1. Check symbolically that A_k is Hermitian, anticommutes with sigma_2, has eigenvalues +-2 pi |k + alpha|, and that u_k
   solves (d_t + A_k) u_k = 0, has unit L^2 norm on [0, inf) x T^2 (unit torus), and positive-trace v_k.
2. Orthogonality of distinct k on the twisted torus (exact Fourier integral), for alpha taken in each of the four cases
   with Q0180's gaps [0, 1/10, 1/20, 1/20], including one case where k + alpha = 0 occurs; count solutions up to |k| <= N
   for growing N (linear in the number of modes, without bound).
3. Non-closure: partial sums of u_{(j,0)}/j have L^2 and graph norms converging (sum 1/j^2) while ||d_t||^2 of the sum
   grows like sum lambda_j^2 / j^2 (divergent), exact in closed form.
4. Derive the norm identity by integration by parts (symbolic, with A symmetric and t-independent) and check it on
   random decaying test sections numerically at 30 digits.
5. Reversed sign: the projector Pi_{>0} applied to u_k(0) vanishes for none, Pi_{<0} for all u_k (the modes excluded).
6. Zero channel: a bump phi(t / L) shifted to t ~ L^2 gives ||Hu|| / ||u|| ~ 1 / L (computed for L = 10, 100, 1000).
Expected verdict: ACCEPT if 1 to 6 hold as stated; RETURN if a stated identity holds only under a convention the card and
Q0180 do not fix (sign of J, orientation of the trace); REFUSE if the displayed u_k fail the equation or the trace rule.
Failing control: the trace sign reversed (v_k the negative eigenvector), so u_k grows; the script exits 1, no traceback.
