# CLAIM CARD — Canonical metaplectic spin double cover tilde_G_k = G_k x_{S_4} 2O of the pure 3-adic Markoff tower: proved all-k 3-group theorem and 2O-vs-2T obstruction against H_3^+, single-tick Dirac-Lichnerowicz factorization D_sigma^2 = 3 I + T_cat, mod-27/81/243 McKean-Singer index [+2, -1, -1], and mod-243 chiral curvature multiplet (u^2 - 6u + 6)^2 vs u(u - 3)(u^2 - 9u + 12) (0 of 19)

- card id: refiles Q0116
- seat code: fam3-v1-high-03
- seat, branch, commit: fam3-v1-high-03, agy-002/verify, 1cff285430340c969655e545a6ae569d8d20d024
- kind: theorem
- touches: P-882, P-374, P-630, S02
- effect: conditions — P-882, P-374, P-630, and S02 (bears on Locked Roadmap Step 3 / joint S02: closes the spinorial
  two-register intertwining seam on the pure 3-adic Markoff tower; refiles Q0116 to supply the complete all-k >= 3
  algebraic proof that K_k = ker(G_k ->> S_4) is a finite 3-group via elementary-abelian pure-translation reduction
  kernels N_k, explicit matrices of H_3^{+/-} and the SL(2, Z) ->> tilde_G_k surjection, explicit definition of C_spin,
  and explicit mod-27/81/243 scope for S3-S5). Constructs the canonical non-split central Z/2 spin double cover
  tilde_G_k = G_k x_{S_4} 2O of the pure 3-adic Markoff tower (defined for every k >= 3 with z = tilde_sigma^2 =
  tilde_C^3 = (id, -1) and verified explicitly at mod 27, 81, 243 of exact orders (432, 3888, 104976), 3-group kernels
  |K_k| = (9, 81, 2187), and abelian stabilizers tilde_H_3, tilde_H_4 = <tilde_C> ~= Z_6 and tilde_H_5 =
  <tilde_C, tilde_K_p> ~= Z_6 x Z_3 of order 18 with tilde_K_p = (K_p, +1) of order 3), and proves five interlocked
  structural theorems: (S1) Proved All-k 3-Group Theorem & 2O-vs-2T Metaplectic Obstruction — proves algebraically for
  EVERY k >= 3 (in definitions below: rescaling u = (x,y,z)/3 gives bar_sigma(u,v,w) = (v, u, -w + 3uv), so G_2 =
  SO(3, Z) ~= S_4 acts faithfully on O_9/3 = {(+-1, +-1, +-1)}, every g in K_k = ker(G_k ->> S_4) has polynomial form
  g(u) = u + 3 F_g(u) with Jacobian J_g(u) = I_3 + 3 J_{F_g}(u) == I_3 (mod 3), hence every reduction kernel N_k =
  ker(G_k ->> G_{k-1}) <= K_k acts on each fibre u_0 + 3^{k-2} delta (mod 3^{k-1}) by pure F_3-translations with linear
  part identically +I_3, excluding any order-2 linear part and proving N_k is an elementary abelian 3-group and by
  induction K_k is a finite 3-group with g^{3^{k-2}} = 1 for every k >= 3) that NO representation V of tilde_G_k
  (pulled back along Phi_k: SL(2, Z) ->> tilde_G_k) at ANY level k >= 3 can intertwine with the irreducible 2D Weil
  doublet H_3^+ of L_15 (rho_{3,2}) or L'_15 (rho_{3,1}): any nonzero intertwiner is injective, forcing a surjection
  G_k = tilde_G_k/<z> ->> PIm(H_3^+) ~= A_4; the normal 3-group K_k must map to a normal 3-subgroup of A_4 (trivial, as
  A_4's only normal subgroups have orders 1, 4, 12), forcing a surjection S_4 ->> A_4, impossible since S_4 has no
  normal subgroup of order 2; on H_3^-, S^2 = +1 != -1 = z forces Hom(H_3^-, V) = 0 on every spinorial module by central
  parity; verified over GF(1009) and GF(1033) at mod 27 giving dim Hom_{SL(2,Z)}(H_3^{+/-}, tilde_B_j) = [0, 0, 0]
  identically, while tilde_B_j natively unlocks the binary octahedral 2O spinors Hom(2_s, tilde_B_j) = [0, 1, 1],
  Hom(2_s', tilde_B_j) = [0, 1, 1], and Hom(4_s, tilde_B_j) = [2, 1, 1] at m = 0 (and [0, 0, 0] for curved m != 0 since
  tilde_K_p lies in ker(tilde_G_5 ->> 2O)); (S2) Single-Tick Factorization, 90-Degree Walk Swap, and Spinorial
  Lichnerowicz-Weitzenbock Identity — holds algebraically in every spinorial representation (tilde_sigma^2 = tilde_C^3 =
  -I) of tilde_G_k for every k >= 3 and verified at mod 27 (< 1e-12): for the tilde_C-commuting Hermitian single-tick
  Dirac operator D_sigma = i sum_{a=0}^2 tilde_C^a tilde_sigma tilde_C^{-a}, tilde_W_+ = (-i D_sigma) tilde_C,
  [tilde_W_6, tilde_W_ch] = 0, tilde_W_6 and tilde_W_ch swap roles by 90 degrees relative to bosonic bundles (on
  tilde_C = -omega^q: tilde_W_6|_{q=0} = 0, tilde_W_6|_{q=1} = -sqrt(3) D_sigma, tilde_W_6|_{q=2} = +sqrt(3) D_sigma;
  tilde_W_ch|_{q=0} = +2 D_sigma, tilde_W_ch|_{q=1,2} = -D_sigma), D_sigma^2 = 3 I + T_cat, and tilde_W_6^2 +
  tilde_W_ch^2 = 4 D_sigma^2 = 12 I + 4 T_cat, with 2O spinor spectra D_sigma|_{2_s} = {+-sqrt(6)} and D_sigma|_{4_s} =
  {+-sqrt(3)}_{q=0} (+) {0}_{q=1} (+) {0}_{q=2}; (S3) Exact Chiral Grading Gamma, mod-27/81/243 McKean-Singer Index,
  and mod-27 Anti-Unitary Mirror T^2 = +I — proves O_{3^k} is bipartite under Gamma = sgn_{S_4} for every k >= 3
  (since Stab_{G_k}(omega) maps into Stab_{G_2}((1,1,1)) = <L_C> <= A_4 = ker(sgn_{S_4}), giving 36+36, 324+324,
  2916+2916 at mod 27, 81, 243) obeying [Gamma, tilde_C] = 0 and {Gamma, D_sigma} = {Gamma, tilde_W_6} =
  {Gamma, tilde_W_ch} = 0, proves level-independent McKean-Singer chiral index Tr_q(Gamma) = ind(D_sigma|_q) =
  [+2, -1, -1] (shifted to q = j) across mod 27, 81, and all 9 curved mod-243 bundles (matching explicit mod-27
  zero-mode kernels ker_dim = [2, 3, 3] on tilde_B_0), and verifies at mod 27 that M(x,y,z) = (y,x,z) lifts via Q_M =
  (i - j)/sqrt(2) in 2O (Q_M^2 = -1) to an anti-unitary bundle symmetry T = U_M K preserving every tilde_B_j and sector
  q with T^2 = +I (not -I) and [T, D_sigma] = 0; (S4) Exact Z[omega] Trace Towers & Z_3 Spectral Flow (mod 27, 81,
  243) — computes Tr_q(D_sigma^r) (r = 0..6, plus r = 8, 10 on tilde_B_{0,1}) across tilde_B_j (mod 27, 81) and all 9
  curved mod-243 bundles tilde_B_{j,m}, proving the m = 0 spinorial marker M_spin = {+-sqrt(6), +-sqrt(3)} (-) {0}
  (Delta_r = [3, 0, 18, 0, 90, 0, 486] for D_sigma, [3, 0, 54, 0, 810, 0, 13122] for tilde_W_6), exact Z_3
  spectral-flow cyclicity tilde_B_{j+1, m} ~= tilde_B_{j, m} (x) chi_1 across j = 0, 1, 2, exact conjugation duality
  Delta_r(tilde_B_{-j,-m}) = -Delta_r(tilde_B_{j,m}), and universal mod-243 spinorial curvature quantum C_spin(r) =
  [0, 0, 0, 0, 36, 0, 432, 0, 4068, 0, 34560] for r = 0..10 (giving Delta_r(tilde_B_{0,1}) = -C_spin(r) = [0, 0, 0, 0,
  -36, 0, -432], Delta_r(tilde_B_{1,1}) = M_spin(r) + 2 C_spin(r) = [3, 0, 18, 0, 162, 0, 1350], and
  Delta_r(tilde_B_{1,2}) = M_spin(r) + C_spin(r) = [3, 0, 18, 0, 126, 0, 918]); (S5) Exact mod-243 Chiral
  Gap-vs-Gapless Curvature Multiplet — proves by exact 1,943 x 1,943 C-orbit diagonalization of tilde_B_{0,1} (q = 1 vs
  q = 2) that 1,935 eigenvalues match identically while the unmatched 8 vs 8 chiral curvature multiplets in u =
  D_sigma^2 have exact characteristic polynomials (u^2 - 6u + 6)^2 on q = 1 (strictly gapped above 3 - sqrt(3), r = 4
  moment 96, 0 unmatched zero modes) vs u(u - 3)(u^2 - 9u + 12) on q = 2 (gapless with 2 extra opposite-chirality
  curvature zero modes, r = 4 moment 132), with exact polynomial difference +9 (u - 2)^2 matching all 6 even moments
  r = 0..10 and zero-external-phase spinorial curvature ratio kappa_spin = -3/19
- scope: frame: canonical metaplectic spin double covers tilde_G_k = G_k x_{S_4} 2O of the pure 3-adic Markoff tower
  (all k >= 3 for S1, S2 operator algebra, and S3 bipartiteness, and explicit mod 27, 81, 243 for orders, stabilizers,
  McKean-Singer index, mirror T^2 = +I, trace towers S4, and curved multiplet S5); object: all-k 3-group theorem and
  2O-vs-2T obstruction against H_3^+, single-tick Dirac-Lichnerowicz algebra (D_sigma, tilde_W_6, tilde_W_ch), chiral
  grading Gamma and mod-27/81/243 McKean-Singer index, mod-27 anti-unitary mirror T^2 = +I, exact Z[omega] trace towers
  across all 9 curved mod-243 bundles, and mod-243 chiral curvature multiplet (u^2 - 6u + 6)^2 vs u(u - 3)(u^2 - 9u +
  12); reach: general; hypotheses: self-contained all-k >= 3 algebraic proof of the 3-group kernel K_k, H_3^+ A_4
  projective image, S1 obstruction, S2 group-ring algebra, and S3 bipartiteness, paired with exhaustive exact
  arithmetic at mod 27, 81, 243, dual-prime GF(1009)/GF(1033) ranks, 10-trial Haar U(72) scrambling (< 1e-12), 5/5
  planted faults, standalone 0-stderr exit-1 control, zero AST/JSON floats, and disjoint Cold-Room Zero-Trust Referee
  certification (VERDICT PASS, 0 discrepancies across 50/50 fields, strictly 0 of 19)
- identifications: none
- definitions: (1) 3-adic Markoff tower & all-k 3-group proof: For every integer k >= 2, let C(x,y,z) = (y,z,x) and
  sigma(x,y,z) = (y,x,xy - z) act on the left on the orbit O_{3^k} of omega = (3,3,3) in (Z/3^k Z)^3, and let G_k =
  <C, sigma> <= Sym(O_{3^k}) be the generated permutation group (faithfully represented on ((3,3,3), (3,3,6)) at k in
  {3, 4, 5}), with orientation-reversing mirror M(x,y,z) = (y,x,z). Because omega in (3Z)^3 and both C, sigma preserve
  (3Z)^3, every point of O_{3^k} writes uniquely as 3 u with u = (u,v,w) in (Z/3^{k-1} Z)^3 (m = k - 1 >= 1), on which
  the generators act as integer polynomial maps bar_C(u,v,w) = (v,w,u) and bar_sigma(u,v,w) = (v, u, -w + 3uv).
  Reducing u mod 3 kills 3uv identically, giving linear maps L_C(u,v,w) = (v,w,u) (order 3) and L_sigma(u,v,w) =
  (v,u,-w) (order 2, with L_sigma L_C(u,v,w) = (w,v,-u) of order 4) generating SO(3, Z) ~= S_4 (order 24), which acts
  faithfully on the 8-vertex cube O_9/3 = {(+-1, +-1, +-1)} subset F_3^3 (spanning F_3^3 since (1,1,1)+(1,-1,-1) =
  (-1,0,0) and 1 != -1 mod 3); hence G_2 = S_4 and K_2 = {1}. Every word g = w(bar_C, bar_sigma) satisfies the exact
  polynomial congruence g(u) == L_g u (mod 3 Z[u,v,w]^3), where L_g in S_4 is its image under reduction G_k ->> G_2 =
  S_4. Thus g lies in K_k = ker(G_k ->> S_4) iff L_g = I_3, so g(u) = u + 3 F_g(u) with F_g in Z[u,v,w]^3 and formal
  Jacobian J_g(u) = I_3 + 3 J_{F_g}(u) == I_3 (mod 3). Consequently, for every k >= 3 (m = k - 1 >= 2) and every g in
  N_k = ker(G_k ->> G_{k-1}) <= K_k, polynomial Taylor expansion on every fibre u = u_0 + 3^{m-1} delta (mod 3^m) over
  u_0 in O_{3^{k-1}}/3 satisfies g(u_0 + 3^{m-1} delta) == g(u_0) + 3^{m-1} J_g(u_0) delta == u_0 + 3^{m-1}(t_g(u_0) +
  delta) (mod 3^m), because 2(m - 1) >= m for all m >= 2, J_g(u_0) == I_3 (mod 3), and g(u_0) - u_0 = 3^{m-1} t_g(u_0)
  (mod 3^m). Thus the linear part of g on every fibre is identically +I_3 in GL_3(F_3) (excluding any order-2 linear
  part identically), so N_k acts by pure F_3-translations on every fibre and embeds via g |-> (t_g(u_0)) into
  (F_3^3)^{O_{3^{k-1}}}, proving N_k is an elementary abelian 3-group (g^3 = 1). Induction on k >= 3 from K_2 = {1} via
  1 -> N_k -> K_k -> K_{k-1} -> 1 proves K_k is a finite 3-group for every k >= 3 (independently, iterating h(u) = u +
  3^r H(u) => h^3(u) == u (mod 3^{r+1}) from r = 1 to m = k - 1 yields the sharp exponent bound g^{3^{k-2}} = 1 for all
  g in K_k). (2) Metaplectic pullback tilde_G_k & SL(2, Z) map: In the binary octahedral group 2O <= SU(2) (|2O| = 48),
  let Q_S = (i + j)/sqrt(2), Q_C = (1 + i + j + k)/2, and Q_M = (i - j)/sqrt(2) (Q_S^2 = Q_C^3 = (Q_S Q_C)^4 = Q_M^2 =
  -1, Q_M Q_C Q_M^{-1} = Q_C^{-1}, Q_M Q_S Q_M^{-1} = -Q_S = Q_S^{-1}), with double cover 2O ->> SO(3, Z) = S_4 sending
  Q_C |-> L_C and Q_S |-> L_sigma. For every k >= 3, let tilde_G_k = <(C, Q_C), (sigma, Q_S)> <= G_k x 2O; because
  sigma^2 = id and C^3 = id identically over Z while Q_S^2 = Q_C^3 = -1, tilde_sigma^2 = tilde_C^3 = (id, -1) = z lies
  in tilde_G_k, so tilde_G_k equals the full fibre product G_k x_{S_4} 2O of order 2|G_k| with tilde_G_k/<z> = G_k.
  Using SL(2, Z) = <S, T | S^4 = 1, S^2 = (ST)^3>, the surjection Phi_k: SL(2, Z) ->> tilde_G_k is defined explicitly
  by Phi_k(S) = tilde_sigma = (sigma, Q_S) and Phi_k(ST) = tilde_C = (C, Q_C) (hence Phi_k(-I_2) = z and Phi_k(T) =
  tilde_sigma^{-1} tilde_C), equipping every tilde_G_k-representation (including tilde_B_{j,m}) with its SL(2, Z)
  action. (3) Explicit Weil matrices H_3^+, H_3^- & A_4 image: Let omega = (-1 + i sqrt(3))/2. On C^3 with basis
  {e_0, e_1, e_2}, the 3D Weil representation L_15 (rho_{3,2}) is given by (S_{L15})_{ab} = (i/sqrt(3)) omega^{-ab} and
  T_{L15} = diag(1, omega^2, omega^2), and L'_15 (rho_{3,1}) is its complex conjugate (S_{L'15})_{ab} = (-i/sqrt(3))
  omega^{ab} and T_{L'15} = diag(1, omega, omega). In the parity basis U = [[1, 0, 0], [0, 1, 1], [0, 1, -1]] splitting
  C^3 = H_3^+ (+) H_3^- with H_3^+ = span{e_0, e_1 + e_2} and H_3^- = span{e_1 - e_2}, the exact matrices on H_3^+ are:
  for L_15, S|_{H_3^+} = (i/sqrt(3)) [[1, 2], [1, -1]], T|_{H_3^+} = diag(1, omega^2), (ST)|_{H_3^+} = (i/sqrt(3))
  [[1, 2 omega^2], [1, -omega^2]], and on H_3^-, S|_{H_3^-} = 1, T|_{H_3^-} = (ST)|_{H_3^-} = omega^2; for L'_15, the
  complex conjugates (S|_{H_3^+} = (-i/sqrt(3)) [[1, 2], [1, -1]], T|_{H_3^+} = diag(1, omega), (ST)|_{H_3^+} =
  (-i/sqrt(3)) [[1, 2 omega], [1, -omega]], and S|_{H_3^-} = 1, T|_{H_3^-} = (ST)|_{H_3^-} = omega). Because T|_{H_3^+}
  has distinct eigenvalues 1 != omega^{+-1} whose eigenlines are not preserved by S|_{H_3^+}, H_3^+ is irreducible;
  because S|_{H_3^+}^2 = (ST)|_{H_3^+}^3 = -I_2 and T|_{H_3^+}^3 = I_2, the projective classes bar_S, bar_T satisfy
  bar_S^2 = bar_T^3 = (bar_S bar_T)^3 = 1 (the presentation of A_4, order 12) with orders 2 and 3 forcing 6 |
  |PIm(H_3^+)|, and since A_4's only quotients have orders 1, 3, 12, PIm(H_3^+) ~= A_4 (while on H_3^-, S|_{H_3^-}^2 =
  +1 != -1 = z). (4) Bundles, operators & C_spin: At mod 27, 81, tilde_H_k = Stab_{tilde_G_k}(omega) = <tilde_C> ~=
  Z_6; at mod 243, tilde_H_5 = <tilde_C, tilde_K_p> ~= Z_6 x Z_3 (order 18) where tilde_K_p = (K_p, +1) has K_p =
  R^{27} L^2 R^3 L^2 R^4 applied right-to-left with R = sigma C, L = sigma C^{-1} (mapping (3,3,6) -> (165, 84, 6) mod
  243). Spinorial left-induced monomial bundles tilde_B_{j,m} = Ind_{tilde_H_k}^{tilde_G_k}(tilde_psi_{j,m}) use
  tilde_psi_{j,m}(tilde_C^a tilde_K_p^b) = (-omega^j)^a omega^{m b} (j, m in {0, 1, 2}), with tilde_C-sector projectors
  Pi_q = (1/3) sum_{k=0}^2 omega^{-q k} (-tilde_C)^k (eigenvalue -omega^q, q in {0, 1, 2}). Define tilde_R =
  tilde_sigma tilde_C, tilde_W_+ = sum_{a=0}^2 tilde_C^a tilde_R tilde_C^{-a}, tilde_W_6 = tilde_W_+ + tilde_W_+^H,
  tilde_W_ch = -i (tilde_W_+ - tilde_W_+^H), single-tick Dirac operator D_sigma = i sum_{a=0}^2 tilde_C^a tilde_sigma
  tilde_C^{-a}, hyperbolic cat-map sum T_cat = sum_{a=0}^2 tilde_C^a (M_gold + M_gold^H) tilde_C^{-a} with M_gold =
  -tilde_sigma tilde_C tilde_sigma tilde_C^{-1}, bipartite grading Gamma e_v = sgn_{S_4}(t_v) e_v (sgn(C)=+1,
  sgn(sigma)=-1), and anti-unitary mirror T = U_M K with U_M e_v = tilde_psi(t_{M(v)}^{-1} M(t_v)) e_{M(v)}. Define
  Delta_r(tilde_B_{j,m}) = Tr_{q=1}(D_sigma^r|_{tilde_B_{j,m}}) - Tr_{q=2}(D_sigma^r|_{tilde_B_{j,m}}), define the
  mod-243 spinorial curvature quantum C_spin(r) := Tr_{q=2}(D_sigma^r|_{tilde_B_{0,1}}) -
  Tr_{q=1}(D_sigma^r|_{tilde_B_{0,1}}) = -Delta_r(tilde_B_{0,1}) for integers r >= 0 (vanishing for odd r by
  {Gamma, D_sigma} = 0; evaluated through r = 10 as [0, 0, 0, 0, 36, 0, 432, 0, 4068, 0, 34560]), and define
  kappa_spin = (96 - 132)/(96 + 132) = -3/19 from the r = 4 moments of the unmatched 8 vs 8 multiplets
  (u^2 - 6u + 6)^2 vs u(u - 3)(u^2 - 9u + 12) in u = D_sigma^2 on tilde_B_{0,1}
- imports: none
- premises on main: B1994, B2002, B2004, B2006, P-374, P-630, P-882
- decisive script: relays/a2_metaplectic_spin_tower/a2_metaplectic_spin_tower_decisive.py, SHA-256 dc81b0afb8d9fe82,
  depends on the standard library, numpy and sympy, run as
  python3 relays/a2_metaplectic_spin_tower/a2_metaplectic_spin_tower_decisive.py, output SHA-256 f23850ca6be89eb4
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 f23850ca6be89eb4
- failing control: python3 relays/a2_metaplectic_spin_tower/a2_metaplectic_spin_tower_control.py
- second computation: fam3-v1-high-03 disjoint cold-room referee
  relays/a2_metaplectic_spin_tower_referee/referee_a2_metaplectic_spin_tower.py (SHA-256 19dd480d8708c65d, blind output
  48e1cd52c44cc9ac committed unread at 681fe7927 before opening Producer JSON, cross-diff 44e179ba5a2d6e6a and VERDICT
  PASS at 81f185ee1, 50/50 fields matched, 0 discrepancies, 26.2s) using independent (1/2) Z[zeta_8] 2x2 SU(2) matrices
  for 2O, LIFO DFS on 3-point Markoff tuples, complete normal-subgroup lattice of G_3 (0 index-12 normal subgroups),
  GF(1069) Weil intertwiner ranks (both ST and TS), direct Q(sqrt(2), omega) character sums over all 432 and 104,976
  elements, Diaconis-Shahshahani Householder Haar U(72) scrambling (< 3.9e-13), exact Frobenius group-ring traces
  through r = 10 across all 9 curved mod-243 bundles, independent DFS-gauge scipy.linalg.eigh chiral-block (971/972)
  and full 1,943 diagonalization confirming q = 1 (7 zeros = 3_+ + 4_-, idx = -1) vs q = 2 (9 zeros = 4_+ + 5_-,
  idx = -1), and 5/5 independent RPF
- already on main?: git grep across origin/main (c2746051b) and origin/queue (15d2fd05c) finds Q0052/Q0055/Q0073 on
  bosonic PSL(2,Z) bundles B_j, B_{j,m} (sigma^2 = I, C^3 = I), Q0077 on Dirac-Laplace squares on finite models, and
  Q0116 (which this card refiles per M85 with the complete all-k >= 3 3-group proof, explicit H_3^{+/-} matrices and
  SL(2, Z) map, explicit C_spin definition, and exact S3-S5 scope); no banked card on main proves the all-k 3-group
  kernel theorem and 2O-vs-2T obstruction against H_3^+, establishes the single-tick Dirac-Lichnerowicz factorization
  D_sigma^2 = 3 I + T_cat and 90-degree walk swap W_6|_{q=0} = 0, proves the mod-27/81/243 McKean-Singer index
  [+2, -1, -1] and mod-27 mirror T^2 = +I, or establishes the mod-243 chiral curvature gap-vs-gapless multiplet
  (u^2 - 6u + 6)^2 vs u(u - 3)(u^2 - 9u + 12) (difference +9(u - 2)^2, kappa_spin = -3/19)
- what would make it fail: any counterexample to the all-k >= 3 polynomial Jacobian congruence J_g(u) == I_3 (mod 3)
  on K_k or the elementary-abelian pure-translation reduction kernel N_k, any deviation from |tilde_G_k| =
  (432, 3888, 104976), |tilde_H_k| = (6, 6, 18), or |K_k| = (9, 81, 2187), any nonzero dim Hom_{SL(2,Z)}(H_3^{+/-},
  tilde_B_j) or wrong 2O spinor multiplicities, any error > 1e-12 in W_+ = (-i D_sigma) C, W_6|_{q=0} = 0,
  W_6|_{q=1,2} = -/+sqrt(3) D_sigma, D_sigma^2 = 3 I + T_cat, W_6^2 + W_ch^2 = 4 D_sigma^2, T^2 = +I, or 10-trial Haar
  U(72) scrambling, any mismatch in mod-27/81/243 McKean-Singer indices or any of the 9 mod-243 trace towers or r =
  0..10 C_spin = [0, 0, 0, 0, 36, 0, 432, 0, 4068, 0, 34560], any deviation > 1e-9 from the 8 vs 8 unmatched
  polynomials (u^2 - 6u + 6)^2 vs u(u - 3)(u^2 - 9u + 12) or kappa_spin = -3/19, any AST/JSON float literal, or failure
  of 5/5 planted faults or the standalone 0-stderr exit-1 control
