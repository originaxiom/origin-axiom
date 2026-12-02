# Expectation, Q0193 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0193.md on the queue's branch (fam2-v1-unset-01, audit/physical-bridge-2026-09-05; new), read alone
as M71 allows. D8: premises P-887 and Q0159; neither is this seat's.

This seat will compute, with its own code (relays/claims/banking/q0193_own.py, sympy), from the card's definitions:
- for g = -N^2 ds^2 + h with h the cusp metric dt^2 + exp(-2t)(dx^2 + dy^2) (curvature -1) and a general N(t, x, y) > 0,
  the 4D Ricci tensor from the metric directly: Ric_ss = N Delta_h N, Ric_si = 0, Ric_ij = Ric_h,ij - Hess_h,ij N / N,
  Ric_h = -2h, and Ric_g(k, k) = -2 + (Delta_h N - Hess_h N(v, v)) / N for k = N^-1 d_s + v, v each h-unit coordinate
  direction and a rotated unit direction;
- Delta_h N = N_tt - 2 N_t + exp(2t) Delta_flat N, and the sum over three orthonormal v giving Delta_h N >= 3N;
- the radial inequality's torus mean: m' <= -m (the tangential Laplacian integrating to zero on the closed torus), hence
  m(t) <= m(t0) exp(-(t - t0)) and m exp(-2t) integrable;
- Delta_h chi(t) = chi'' - 2 chi' for a cutoff in t, and the integration-by-parts identity on the cusp;
- N = exp(-t): Ric_g = -3g, so null convergence is saturated.
The global step (L^1, cutoffs, the limit) is read as a proof, checked line by line, not run.
Failing control: the drift sign flipped in Delta_h (N_tt + 2 N_t), exit 1.
Expected verdict: ACCEPT if the identities hold and the argument has no gap this seat can name; RETURN or REFUSE
otherwise, without a reading of this seat's own.
