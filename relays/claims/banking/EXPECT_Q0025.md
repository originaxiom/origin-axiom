# Expectation, Q0025 (banking seat V1, fam1-v1-unset-04), committed before any computation

*2026-11-28. Card: relays/claims/CLAIM_2026-11-27_a2_weil_chiral_lattice_bridge.md on agy-002/verify at
aa90abcc1aa5dc06979c861108f0e65f3520471b (the queue's record). Read: the card, its folder listing and four recorded decisive
lines, the queue record. Not read: the decisive, control and referee scripts' bodies, the peer note. No code run yet.*

## The claim (four decisive lines)

W1: tr rho_{N,r}(C_3) = (-3/N) if 3 does not divide N, i sqrt(3) (r/3) if 3 | N, on all pairs through N = 49 (220 by the
card's count); tr(P_flip C_3) = 1 with the split of d_1 - d_2 between even and odd; the anti-unitary mirror exists for N in
{5, 13, 17, 25, 29} and not for the other odd N up to 35; rho_{15,1} = rho_{3,2} (x) rho_{5,2} by CRT. W2: K_5 on Leg(5)
with eigenvalues 2 +- 2 sqrt(5), R_5^wp(omega_+) = 1/4 and R_5^wp(i) = 7/23; G_3 of order 216, no character defect; the
Q_6 x Weil moments [6, 0, 36, 0, 324, 0, 2916] at N = 3 and -494.918... at N = 7, m = 4. W3: V_odd's maxima, on the boundary
at omega_+ for L_7 and L'_15, interior on Re tau = 0 at y = 1.510994739 (L_11), 2.267789662 with V = 0.1043626076 (L_15),
2.910076101 (L_19). W4: the q-series identities AD + BC = 0, B T0 = D T1, A T0 = -C T1 through q^4, M_odd of rank 2 and
M_even of rank 3 for L_15, swapped for L'_15.

## How this seat will recompute

Own code (numpy, mpmath, sympy) from the card's definitions: the Weil matrices for each (N, r), traces and eigenvalue
multiplicities, the mirror tested over every a with a^2 = -1 mod N, the CRT permutation applied to L and C_3; Leg(5) as
signed permutations, K_5 over the class of L in PSL(2, F_5), wp at the torsion points by mpmath; G_3 on the 72 points and
the bundle operator's traces; the lattice theta forms by direct lattice sums, V_odd maximised along Re tau = 0 and 1/2,
the second derivative in x; the q-series by exact integer coefficients and the CRT ranks by singular values at several tau.
Where the card leaves a normalisation open (T_A2's q-scaling, the moments' normalisation), this seat tries the natural
readings and says which, if any, reproduces the recorded numbers; a number that no natural reading reproduces is reported,
and would make the card RETURNED for that line.

## Expectations

| | expectation | prior |
|---|---|---|
| X1 | W1 in full | 80% |
| X2 | K_5's eigenvalues and the two R_5 ratios | 60% |
| X3 | the moments reproduced under a natural normalisation | 45% |
| X4 | W3's three interior maxima and the two boundary cases | 65% |
| X5 | W4's ranks; the q-identities under a natural T_A2 | 55% |
| V | ACCEPT if all four lines reproduce; RETURN for a line no reading reproduces | ACCEPT 40%, RETURN 50% |
