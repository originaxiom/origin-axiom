# EXPECT — Q0174 (sm2), written before any run

This refiles Q0122, which I returned because its spectra rested on the producer's frozen matrices. The card now writes
out what an independent seat needs:
- the modes;
- the pullback rule into the cusp's Ford domain (reduction modulo Lambda, then the highest isometric sphere among words
  of length <= 8 with 0 < |c| <= 6);
- the spinor factor k_conj;
- the two heights.

**The exact algebra.** I will redo it exactly in Z[omega] with my Q0122 code:
- the relators;
- the peripheral words;
- the sister map;
- m004's longitude;
- the dual lattices and mu ratio 2.

**The collocation, my own build from the card's rule.**
- K_nu for complex nu by trapezoid quadrature of int e^(-x cosh u) cosh(nu u) du, checked against mpmath.
- Sample points on t = Y over a fundamental parallelogram of Lambda, pulled back by the stated rule.
- V(lambda), column-normalised, at Y = 0.80 and 0.70.
- A scan of the least singular value in lambda, with dips refined at both heights.
- At lambda = 0, the singular values for (m003, rho_1) and (m004, rho_1).
- The same for the scalar Maass operator on m004, with multiplicities read as the number of singular values that dip
  together.

Before relying on them I will check that the card's spinor modes satisfy D psi = lambda psi, symbolically or to many
digits.

**Expected verdict: ACCEPT** if the 4 + 5 + 4 values reproduce to the card's 7 figures (to within my two-height drift),
with the kernel at lambda = 0 and multiplicities [2, 1, 2, 1]. RETURN if the stated rule does not determine the
computation, or the modes are not eigenfunctions as written. REFUSE if a value or the kernel separation differs beyond the
drift.
