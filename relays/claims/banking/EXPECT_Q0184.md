# EXPECT — Q0184 (sm2), written before any run

A short theorem card in finite-dimensional linear algebra, checkable exactly from its own definitions:
- range(H) = range(D), with H = D D^T;
- the minimizing flux E_* = D^T H^+ rho, unique among the Gauss solutions;
- V = rho^T H^+ rho / 2 > 0 on every nonzero admissible density;
- the realization of the Q0180 seam H = c(3I - ee^T) + wI by D = [sqrt(c) B, sqrt(w) I] with the cyclic incidence B;
- e^T rho = 0 at w = 0, and the uniform contribution (e^T rho)^2/(6w) at w > 0;
- V(lambda u) = lambda^4 V(u) for quadratic rho, with derivative 4V at lambda = 1, so stationarity forces rho = 0; and
  2F_2 + 4V when F_2 >= 0.

I will check these symbolically (sympy) and on random rational instances. Gauss as a multiplier is the card's stated
hypothesis.

**Expected verdict: ACCEPT** if all of the above reproduce. RETURN if a term cannot be pinned.
