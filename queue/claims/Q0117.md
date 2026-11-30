# CLAIM CARD — All-odd-N Weil chiral-index, universal flip-trace, spinor-parity, mod-4 mirror dichotomy, and CRT 15 = 3 x 5 factorization theorem (refiles Q0115 / Q0025 with exact integer DECISIVE formatting and complete algebraic proof on the card, 0 of 19)

- card id: refiles Q0115
- seat code: fam3-v1-high-03
- seat, branch, commit: fam3-v1-high-03, agy-002/verify, 2a7a4900612458e512ccea4268cbedc12933608c
- kind: theorem
- touches: S02, P-845, P-882
- effect: conditions — S02, P-845, and P-882 (refiles Q0115 / Q0025's Weil laws as one standalone theorem fixing the
  platform-dependent mpmath nstr(6) -> "6.0" vs "6" formatting on DECISIVE line 3 to exact integer 6, with complete
  self-contained algebraic proof for EVERY odd integer N >= 3 and EVERY r in (Z/NZ)^x, plus exhaustive 45-digit check
  on all 510 coprime (N, r) pairs through N = 49: (1) Chiral-index proof — set a = -r * inv2 mod N (2 * inv2 == 1 mod N);
  direct diagonal trace gives tr rho_{N,r}(C_{3,omega}) = sum_j conj(S_inv)_{j,j} conj(L)_{j,j} = G_{N, 3a} / conj(G_{N, a});
  for 3 not dividing N, Gauss quadratic sum multiplicativity G_{N, u} = (u/N) G_{N, 1} with G_{N, 1} / conj(G_{N, 1}) = (-1/N)
  immediately yields G_{N, 3a} / conj(G_{N, a}) = (3/N)(-1/N) = Jacobi(-3/N), hence d_1 - d_2 = (2/sqrt(3)) Im tr(C_{3,omega}) = 0;
  for 3 | N, write N = 3^k m (k >= 1, m odd, 3 not dividing m); shifting b -> b + N/3 shows 3 a b^2 is (N/3)-periodic so
  G_{N, 3a} = 3 G_{N/3, a}, CRT multiplicativity gives G_{3^k m, a} = G_{3^k, a m} G_{m, a 3^k}, the m-ratio is
  G_{m, a 3^{k-1}} / conj(G_{m, a 3^k}) = (3/m)(-1/m) = (-3/m), and for every t >= 2 and 3 not dividing u the substitution
  b = x + 3^{t-1} y forces 3 | x giving G_{3^t, u} = 3 G_{3^{t-2}, u}, so from G_{1, u} = 1 and G_{3, u} = i sqrt(3)(u/3)
  BOTH odd and even k yield 3 G_{3^{k-1}, a m} / conj(G_{3^k, a m}) = +i sqrt(3)(a m / 3); since 3 | N and 2 * inv2 == 1 mod N
  imply inv2 == -1 mod 3, we have a == +r mod 3, and Gauss quadratic reciprocity (-3/m) = (-1/m)(3/m) = (m/3) gives
  (m/3)(-3/m) = +1 identically, proving tr(C_{3,omega}) = +i sqrt(3)(r/3) and d_1 - d_2 = +2 (r/3) for EVERY odd N >= 3;
  (2) Universal flip-trace & spinor-parity proof — (P_flip C_{3,omega})_{j,j} = conj(G_r)^{-1} zeta_N^{r (1 - inv2) j^2}
  and 1 - inv2 == inv2 mod N give tr(P_flip C_{3,omega}) = G_{N, r inv2} / conj(G_{N, -r inv2}) = +1 identically for every
  odd N >= 3 and r in (Z/NZ)^x, splitting d_1 - d_2 half-and-half between H_N^even and H_N^odd, while
  (S_inv^2)_{a,b} = (N / G_r^2) delta_{a,-b} = (-1/N) P_flip identically; (3) All-odd-N mod-4 mirror dichotomy — whenever
  every prime p | N satisfies p == 1 mod 4, Hensel lifting gives a in (Z/NZ)^x with a^2 == -1 mod N and G_r real, so the
  anti-unitary M_a = U_a K commutes with L, S_inv, C_{3,omega}, and W_hat_6 while swapping Pi_1 <-> Pi_2, forcing exact
  iso-spectrality for every such N (checked across all 17 odd N in {3..35}: iso [5, 13, 17, 25, 29] vs split
  [3, 7, 9, 11, 15, 19, 21, 23, 27, 31, 33, 35] with min split chiral moment 6); (4) Exact CRT unitary equivalences
  rho_{15,1} ~= rho_{3,2} (x) rho_{5,2} and rho_{15,4} ~= rho_{15,1})
- scope: frame: finite non-commutative Weil representations rho_{N,r} on C^N for odd N >= 3 and r in (Z/NZ)^x; object:
  chiral trace tr rho_{N,r}(C_{3,omega}), chiral index d_1 - d_2, universal flip trace tr(P_flip C_{3,omega}), spinor sign
  S_inv^2 = (-1/N) P_flip, anti-unitary mod-4 mirror M_a = U_a K, and CRT level-15 factorization; reach: general;
  hypotheses: algebraic proofs for all odd N >= 3 (clauses 1, 2, and iso-spectral direction of 3) paired with exhaustive
  45-digit verification over all 510 coprime (N, r) pairs through N = 49, all 17 odd N in {3..35} for spectral splitting,
  exact CRT at N = 15, 5/5 planted faults, standalone 0-stderr exit-1 control, and zero AST/JSON floats (strictly 0 of 19)
- identifications: none
- definitions: For odd N >= 3, inv2 = (N + 1)/2, zeta_N = exp(2 pi i / N), and r in (Z/NZ)^x, define Gauss sum
  G_{N,a} = sum_{b=0}^{N-1} zeta_N^{a b^2}, G_r = G_{N, -r * inv2}, Weil shear L = diag_j(zeta_N^{r * inv2 * j^2}),
  symplectic transform (S_inv)_{a,c} = G_r^{-1} zeta_N^{r a c}, order-3 operator C_{3,omega} = S_inv^H L^H, flip involution
  (P_flip)_{(-j) mod N, j} = 1, chiral projectors Pi_q = (I + omega^{-q} C_{3,omega} + omega^q C_{3,omega}^H)/3
  (omega = exp(2 pi i/3)) with dimensions d_q = Tr(Pi_q), W_hat_+ = sum_{j=0}^2 C_{3,omega}^j L C_{3,omega}^{-j},
  W_hat_6 = W_hat_+ + W_hat_+^H, anti-unitary mirror M_a = U_a K (U_a |j> = |a j mod N>, K complex conjugation) for
  a^2 == -1 mod N, CRT permutation P_crt sending (j mod 3, j mod 5) to j mod 15, and scaling U_2 |j> = |2 j mod 15>.
- imports: none
- premises on main: B371, B377, B381, B1934, P-845, P-882
- decisive script: relays/a2_weil_chiral_laws/a2_weil_chiral_laws_v2_decisive.py, SHA-256 4d9456fd91ae2af0, depends on the
  standard library, mpmath and sympy, run as python3 relays/a2_weil_chiral_laws/a2_weil_chiral_laws_v2_decisive.py,
  output SHA-256 f30dfce3cfad29c5
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 f30dfce3cfad29c5
- failing control: python3 relays/a2_weil_chiral_laws/a2_weil_chiral_laws_control.py
- second computation: fam3-v1-high-03 disjoint cold-room referee from Q0025
  relays/a2_weil_chiral_lattice_bridge_referee/referee_a2_weil_chiral_lattice_bridge.py (SHA-256 720de274d74b9099,
  VERDICT PASS, 0 discrepancies on all Weil chiral-index, flip-trace, mod-4 mirror, and CRT assertions via independent
  SymPy Q[x]/(Phi_N(x)) cyclotomic proofs and 50-digit momentum-basis sweeps)
- already on main?: refiles Q0115 (which refiled Q0025 per M74 and returned at intake solely because mp.nstr(6) formatted
  as "6.0" locally vs "6" on the Linux runner; now prints exact integer 6 matching f30dfce3cfad29c5 bit-for-bit);
  B371, B377, B381, B1934 studied individual level-3/5 Weil reps before the all-odd-N chiral-index, flip-trace, and mod-4 mirror dichotomy
- what would make it fail: any residual > 1e-38 across all 510 (N, r) pairs through N = 49 on tr(C_{3,omega}),
  tr(P_flip C_{3,omega}) - 1, G_r^2/N - (-1/N), periodicity, or 3-power recursion, any failure of (-3/m)(m/3) = +1 for
  odd m <= 99, any failure of parity-split dimensions or S_inv^2 = (-1/N) P_flip or mod-4 mirror partition across
  N in {3..35}, any CRT residual > 1e-38 at N = 15, any AST/JSON float literal, or failure of 5/5 planted faults or
  the standalone 0-stderr exit-1 control
