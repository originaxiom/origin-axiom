# EXPECT — Q0182 (sm2), written before any run

The card is finite-dimensional algebra:
- the quadratic E = (w x^2 + k q^2)/2 - b x q, with its stationary point, its determinant w k - b^2, and the relaxed
  form (w - b^2/k) x^2/2;
- the stability threshold;
- the general Schur-complement statement for [H, -B; -B^T, K] with K > 0, including the negative direction
  (z, K^-1 B^T z) when H z = 0 and B^T z != 0;
- the reciprocal form Erel, with its determinant w k, its zero mode at w = 0 and its off-shell identity;
- the seam compliance n^T H^-1 n = 2/(3c + w) for n = (1, -1, 0).

Each I will check symbolically with sympy. The general block claim I will check symbolically on a parametrised case and
on seeded random rational blocks (H positive semidefinite with a kernel, K positive definite).

**Expected verdict: ACCEPT.** All statements are standard and stated precisely; REFUSE only if an identity fails.
The physical readings (source, registers, P-887) are interpretation and are not checked.
