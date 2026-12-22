# EXPECT — Q0214 (sm2), written before any run

I will recompute:
- symbolically in Z[i][a, b, c]: T and S covariance of p with M_T and M_S as printed, and p.p = 9 a^2 b^2 c^2 modulo
  b^2 = a^2 + c^2; r in terms of x, equal to 1 at x = 1/2 and x = exp(pi i/3);
- numerically (mpmath): c(tau + 1) = exp(-pi i/4) M_T c(tau), c(-1/tau) = (-i tau)^(3/2) M_S c(tau), T-eigenvalues;
- t = (eta(tau)/eta(2 tau))^24 = 256 (1 - x)/x^2, and the 3-sheet orbit;
- the dimension law 1 + floor(delta + 1/4) + floor(2 delta) from the cusp orders, with the table
  [1, 1, 2, 3, 4, 5, 7, 10] at delta in [0, 1/4, 1/2, 3/4, 1, 3/2, 2, 3];
- the Vandermonde determinant as printed, exactly.

Points to watch: whether the orbit sheets satisfy the printed formulas; the orders of c_0 at both cusps (valence: weight
3/2 on index 3 gives total 3/8); and whether the zero at the elliptic point is forced, since the law rests on it.
"-1/8 - delta at every cusp" compares a q-exponent at infinity with a q-exponent at the width-2 cusp.

**Expected verdict: ACCEPT** if all of this holds. REFUSE on a wrong identity or a wrong dimension.
