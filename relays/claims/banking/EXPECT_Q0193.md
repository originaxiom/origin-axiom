# EXPECT — Q0193 (sm2), written before any run

A theorem card in Lorentzian geometry. I will check its local identities exactly (sympy), for g = -N^2 ds^2 + h with h
the hyperbolic cusp metric dt^2 + e^-2t (dx^2 + dy^2) and N(t, x, y) arbitrary:
- Ric_ss = N Delta_h N, Ric_si = 0, and Ric_ij = Ric_h,ij - Hess_h,ij N / N, with Ric_h = -2h;
- Ric_g(k, k) = -2 + (Delta_h N - Hess_h N(v, v))/N for unit spatial v, and the trace inequality Delta_h N >= 3N;
- on the cusp, Delta_h N = N_tt - 2N_t + e^2t Delta_flat N, the averaged radial inequality mean' <= -mean, and the cutoff
  Laplacian chi'' - 2chi';
- the local control N = e^-t, with Ric_g = -3g.

The global argument (the L^1 bound from the averaged radial inequality, then the cutoff pairing) is a proof I will read
and check step by step. It is not a computation.

**Expected verdict: ACCEPT** if the identities hold and the argument is sound under the card's stated hypotheses. RETURN if
a step needs an unstated hypothesis. REFUSE if an identity fails.
