# Expectation, Q0214 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0214.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, sealed commit
a51e66507bdc). Read alone as M71 allows. D8: premises B1974, P-847, Q0088 (a queue card this seat banked, not its work);
none credits this seat's work.

This seat's own script (relays/claims/banking/q0214_own.py, sympy and mpmath) will:
1. Covariance (exact): in Z[i][a, b, c], p(T(a, b, c)) and p(S(a, b, c)) against exp(-pi i/4) M_T p and M_S p with the
   eta factors as the card states them (weight bookkeeping for (-i tau)^{3/2} and exp(pi i/4) done by hand in the
   script's comments, the residual polynomials reduced modulo b^2 - a^2 - c^2); M_T^2, the T-eigenvalues on c_vec.
   Numerically at 40 digits, c_vec(tau + 1) and c_vec(-1/tau) from theta and eta q-series at six tau, to check branches.
2. p . p - 9 a^2 b^2 c^2 reduced modulo b^2 - a^2 - c^2 (expected 0); r(tau) from the closed form in x = a^2/b^2
   against r computed directly from the q-series at six tau, and r = 1 at x = 1/2 and x = exp(pi i/3).
3. Hauptmodul: (eta(tau)/eta(2 tau))^24 against 256 (1 - x)/x^2 at six tau; invariance of t under x -> x/(x - 1) and
   x -> S T^2 S x (exact, sympy); the three sheets t_0, t_1, t_2 as written.
4. Dimension law: this seat's own q-orders of c_vec_0 and of t at both cusps of Gamma_0(2) (series expansions, with the
   card's local parameters stated), the valence count for weight 3/2 on Gamma_0(2), the zero of c_vec_0 at (1 + i)/2,
   then the count of admissible k, against 1 + floor(delta + 1/4) + floor(2 delta) at the card's eight deltas. The step
   "f_0 / c_vec_0 is a Laurent polynomial in t" is read, not computed.
5. The 3x3 Vandermonde determinant in x, factored (sympy), against the card's; nonzero at a non-elliptic modulus.
Expected verdict: ACCEPT if 1 to 5 reproduce; RETURN if a convention (a cusp's local parameter or order) is needed to
make the dimension law hold and the card does not fix it, or a factor differs; REFUSE if the covariance or p . p fails.
Failing control (--control): the S matrix's last entry +1 in place of -1, so the exact covariance residual is nonzero;
the script prints it and exits 1 with no traceback.
