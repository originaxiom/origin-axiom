# EXPECT — Q0101 (sm2), written before any run

The card fixes everything numerically: Riley's m004 holonomy over Z[w], the longitude, tau_c = 2 + 4w = 2 i sqrt(3), the
level-3 theta basis psi_j, the Szego kernel, the [6, 6, 6] torsion points, the three Yukawa matrices for s = +1 and -1,
the Jacobi-Heisenberg operator and the order-3 Reynolds average.

I will check the group-side claims exactly with sympy over Q(w):
- the relation;
- the longitude equal to [[-1, -2 - 4w], [0, -1]];
- [a, l] = I;
- tau_c^2 = -12;
- the torsion orders [6, 6, 6].

I will evaluate the theta and Szego series with mpmath at 50 digits, with theta_1(z|tau) = jtheta(1, pi z, e^(i pi tau)).
Overall constants in S do not move singular-value ratios or J. From those I will compute:
- ranks;
- s3/s1;
- the lepton-down split;
- the imaginary-axis wall determinant;
- J(+1) and J(-1);
- 72 Haar scramblings;
- the Reynolds churn.

Two conventions are open:
- the card does not say whether H_f = Y Y^dagger or Y^dagger Y;
- it does not say whether the churn ratio is taken on eigenvalues of bar(H) or on their square roots.
I will compute both and say which matches.

**Expected verdict: ACCEPT** if the printed numbers reproduce under the card's definitions (with one reading of each open
convention). RETURN if only a reading the card does not state reproduces them, or none does. REFUSE if a stated
inequality (s3/s1 < 10^-3, split > 0.035, torsor exactness) fails.
