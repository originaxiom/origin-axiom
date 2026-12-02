# CLAIM CARD — Roadmap Step 3 stationary boundary response with both Q0008 registers in one total action S_tot = S_bos + S_spin, Calderon / J-Lagrangian boundary-flux domain, Gauss-flux stationarity and second variation, and kinetic-normalized Fix(C) Schur complement across flat O_27 / O_81 (S01) and curved Q_216 (A07, A08, C05, C07, P-630, P-876, P-882, P-887, S01) (0 of 19)

- card id: new
- seat code: fam3-v1-high-01
- seat, branch, commit: fam3-v1-high-01, agy/cusp-action-2026-11-20, 700f75395bc381e58116d20a00b952c7eb181209
- kind: theorem
- touches: A07, A08, C05, C07, P-630, P-876, P-882, P-887, S01
- effect: conditions — A07, A08, C05, C07, P-630, P-876, P-882, P-887, and S01 (executes Roadmap Step 3 per M39 items 1 and 3 by putting
  both of Q0008's 248-dimensional e_8 peripheral registers — geometric alone at r = 0 and geometric multiplied by its commuting dihedral
  sheet lift at r = 1 — into one total core-and-end action S_{tot, r, eps_mu}^(X) = S_{bos, r}^(X) + S_{spin, r, eps_mu} with one source law
  and one boundary-flux variational prescription across flat O_27, O_81 (S01) and curved Q_216 = O_243 / K_27: (1) in S_spin[Psi] =
  (1/2) Re int_0^inf <Psi, H_E Psi> dt on the 128-weight odd spinor end [0, inf)_t x T^2 with formally Hermitian cusp-end Dirac operator
  H_E = i D_E = i J(d_t + A_bdry) (J = sigma_2, D_E = J(d_t + A_bdry) formally skew-Hermitian, J A_bdry + A_bdry J = 0) and
  bounding-longitude spin shift s_2 = 10, proves that requiring bounded (extended-L^2) stationary end solutions (d_t + A_bdry) Psi = 0
  together with maximal self-adjoint vanishing Green-Lagrange boundary flux <delta_psi(0), J psi(0)>_{L^2(T^2)} = 0 uniquely selects the
  Calderon / generalized-APS Cauchy subspace E_{>0}(A_bdry) (+) W_0 — forcing strict C05/A07 negative projection Pi_{<0}(A_bdry) psi(0) = 0
  uniquely on all non-zero tangential modes (0 parameters, since exp(+2 pi |xi| t) v_- blows up in L^2 while exp(-2 pi |xi| t) v_+ is L^2)
  and restricting ker(A_bdry) (weight multiplicity d_{r, eps_mu}) in the J = sigma_2 eigenbasis e_+- = [1, +-i]^T / sqrt(2) to a
  J-Lagrangian graph W_0 = {psi_{0, -} = U_0 psi_{0, +}} (U_0 in U(d)) of real dimension d^2 and relative extended-APS index width d —
  giving across ((0, +1), (0, -1), (1, +1), (1, -1)) exact zero-weight multiplicities [8, 0, 0, 0], domain manifold dimensions
  [64, 0, 0, 0], index widths [8, 0, 0, 0], and minimum dimensionless tangential gaps [0, 1/10, 1/20, 1/20] with multiplicities
  [8, 12, 6, 6]; (2) in S_{bos, r}^(X) on the 120-weight even bosonic end joined at t = 0 to F = Fix(C) (|F| = 3) of core X = F (+) B,
  proves vanishing outer flux plus finite end Dirichlet energy induces exact boundary impedance -d_t Phi_w(0^+) = omega_w^(r) phi_{F, w},
  reducing stationarity delta S_{bos, r}^(X) = 0 onto Fix(C) as (Sigma_DN^(X)(6 I - W_6) + omega_w^(r) I_3) phi_{F, w} = J_{F, w}^eff :=
  J_{F, w} - L_FB L_BB^(-1) J_{B, w} with exact core-to-seam Gauss charge conservation 1_3^T J_{F, w}^eff == 1_{|X|}^T J_{core, w} (both for
  W_6 and directed Y_1), yielding even zero-mode counts [12, 8], 360 x 360 second-variation Hessian nullities [12, 8], coercive
  positive-definite ranks [348, 352], minimum positive dimensionless impedances [1/5, 1/10] across [108, 112] channels, and proving that
  while Gauss-neutral sources 1_{|X|}^T J_w = 0 admit stationary coercive responses in BOTH registers (leaving the register an active choice
  unless periodic-meridian spin gap > 0 or non-neutral source support is imposed), any uniform non-neutral source on the 4 sheet-lifted
  channels Delta Z_{0->1} ((0, 0) -> (10, 0), omega = pi) violates Gauss solvability in R_geom while admitting a unique positive-Hessian
  stationary solution in R_joint; (3) tests C07/A08 and S01 after transporting the measuring map to the derived kinetic frame
  M_hat^(X)(omega) = H_kin^(X)(omega)^(-1/2) (Sigma_DN^(X)(6 I - Y_1) + omega I_3) H_kin^(X)(omega)^(-1/2) (where H_kin^(X)(omega) =
  Sigma_DN^(X)(6 I - W_6) + omega I_3 is anisotropic on C^3 with condition number 1 + 3 c_off^(X) / omega > 1 yet strictly isotropic
  (omega + 3 c_off^(X)) I_2 on 1_3^perp), proving flat O_27 and O_81 (S01) have identically zero skew-Hermitian chiral part (zero-frequency
  normalized eigenvalue 948519/620512 of multiplicity 2 on O_27) whereas curved Q_216 acquires exact non-zero skew-Hermitian chiral
  eigenvalues +- (sqrt(3)/2) |c_1 - c_2| / (omega + 3 c_off^(Q_216)) != 0 across all 120 channels in both registers (zero-frequency ratio
  81352950437731118226128/1977993448647072314681363), YET unbroken Z / 3 Z symmetry forces mu_hat_2 = conj(mu_hat_1) so |mu_hat_1| ==
  |mu_hat_2| (zero singular-value splitting across all 120 channels in both registers); and (4) verifies < 10^(-12) invariance across 12
  Haar U(3) x U(|B|) x U(120) triples and < 10^(-60) in 80-digit mpmath)
- scope: frame: the curved cusp bundle Q_216 = O_243 / K_27 free of S01 contrasted against flat congruence covers O_27, O_81, joined to the
  peripheral cusp end [0, inf)_t x T^2 carrying both Q0008 registers in one total action S_tot = S_bos + S_spin (Roadmap Step 3); object:
  Hermitian spinor end operator H_E^(r, eps_mu) = i D_E^(r, eps_mu), bosonic core-and-end action S_{bos, r}^(X), reduced 360 x 360 Hessian
  H_tot^(X, r), and kinetic-normalized chiral response M_hat^(X)(omega) on Fix(C); reach: class; hypotheses: exact integer, Fraction, SymPy
  symbolic calculus, python-flint rational linear algebra, 80-to-500-digit mpmath, and NumPy eigh/SVD scrambling (0 AST float/complex
  literals, 0 JSON floats, zero Standard-Model nouns, strictly 0 of 19)
- identifications: none
- definitions: Over k = F_5[d]/(d^2 - 2) (elements x = (x_0, x_1) in {0..4}^2, multiplication (a, b)(c, e) = ((a c + 2 b e) mod 5,
  (a e + b c) mod 5)), define pair(x) = min(x, (-x_0 mod 5, -x_1 mod 5)), reps_13 = sorted({pair(x) : x in k}) (size 13), w(x) = 2 x^2 in k,
  and periph(y) = (8 y_0 mod 20, -32 y_1 mod 20) in (Z / 20 Z)^2. From planes = sorted({pair(w(x)) : x in reps_13 and w(x) != (0, 0)})
  (size 6, indexed y^(1)..y^(6)), define z(s) = (3 sum_{j=1}^6 s_j y^(j)_0 mod 5, 3 sum_{j=1}^6 s_j y^(j)_1 mod 5) for s in {-1, +1}^6 and
  spin_64 = [z(s) for s in {-1, +1}^6] (size 64). For register r in {0, 1} (r = 0: R_geom; r = 1: R_joint with commuting dihedral sheet
  lift), vec_16(r) = [periph(w(x)) for x in reps_13] + [(0, 0), (10 r mod 20, 0), (10 r mod 20, 0)] (length 16), the 120 even weights are
  W_r^even = [((vec_16(r)[i]_0 + vec_16(r)[j]_0) mod 20, (vec_16(r)[i]_1 + vec_16(r)[j]_1) mod 20) for 0 <= i < j < 16], and the 128 odd
  weights are W_r^odd = [((m + sgn * 5 r) mod 20, (l + 10) mod 20) for z in spin_64 for (m, l) in [periph(z)] for sgn in (-1, +1)]. On
  [0, inf)_t x T^2 with bounding longitude spin shift s_2 = 10 and meridian spin shift s_1(+1) = 0 or s_1(-1) = 10, each (m_h, l_h) in
  W_r^odd and Fourier mode (k_1, k_2) in Z^2 has xi_1 = k_1 + ((m_h + s_1) mod 20)/20, xi_2 = k_2 + ((l_h + 10) mod 20)/20, A_bdry =
  2 pi (xi_1 sigma_3 + xi_2 sigma_1), J = sigma_2 (orthonormal eigenbasis e_+- = [1, +-i]^T / sqrt(2) with J e_+- = +- e_+-), skew-Hermitian
  D_E = J(d_t + A_bdry), formally Hermitian H_E = i D_E = i J(d_t + A_bdry), spinor action S_{spin, r, eps_mu}[Psi] = (1/2) Re int_0^inf
  <Psi, H_E Psi>_{L^2(T^2)} dt (whose variation on [0, L] is Re int_0^L <delta_Psi, H_E Psi> dt + (1/2)[Im<delta_Psi(t), J Psi(t)>]_0^L),
  and dimensionless gap |xi|_min = min_{w, k_1, k_2} sqrt(xi_1^2 + xi_2^2). On triples (x, y, z) mod 3^k (with (f o g)(u) = f(g(u))),
  C(x, y, z) = (y, z, x), sigma(x, y, z) = (y, x, (x y - z) mod 3^k), L(x, y, z) = (x, z, (x z - y) mod 3^k), R(x, y, z) = (z, y, (y z - x)
  mod 3^k), L^(-1)(x, y, z) = (x, (x y - z) mod 3^k, y), R^(-1)(x, y, z) = ((x y - z) mod 3^k, y, x), X = C o L o C^(-1), X^(-1) = C o
  L^(-1) o C^(-1), and O_{3^k} is the sorted orbit of (3, 3, 3) under {L, R, L^(-1), R^(-1)} mod 3^k (72 at mod 27, 648 at mod 81, 5832 at
  mod 243). On O_243, K_27 = <C o L^12 o C^(-1) o L^(-12), C o R^12 o C^(-1) o R^(-12)> (order 27, normal under L, R, C, sigma, free on
  O_243), and Q_216 = O_243 / K_27 (216 orbits ordered by min-lex representative in O_243; Fix_{Q_216}(C) = {[(3, 3, 3)], [(3, 30, 219)],
  [(3, 57, 192)]} at indices [0, 13, 24]). On X in {O_27, O_81, Q_216} with (P_M)_{M(u), u} = 1, F = Fix(C) (size 3) ordered before B = X \
  F, W_6 = P_L + P_R + P_X + P_{L^(-1)} + P_{R^(-1)} + P_{X^(-1)}, K_cusp = R^(-1) o L^(-1) o R o L, Y_1 = (P_L + P_X + P_{R^(-1)}) +
  (P_{K_cusp} + P_{C o K_cusp o C^2} + P_{C^2 o K_cusp o C}), and Sigma_DN^(X)(6 I - A) = L_FF - L_FB L_BB^(-1) L_BF (with c_off^(X) =
  -Sigma_DN^(X)(6 I - W_6)_{0, 1} and chiral row_0 = [c_0, c_1, c_2] of Sigma_DN^(X)(6 I - Y_1)). For each w = (m, l) in W_r^even, mu(c) =
  min(c mod 20, (20 - c) mod 20)/20 and omega_w^(r) = 2 pi sqrt(mu(m)^2 + mu(l)^2); in S_{tot, r, eps_mu}^(X) = S_{bos, r}^(X) +
  S_{spin, r, eps_mu}, S_{bos, r}^(X)[Phi_core, Phi_end; J_core] = (1/2)<Phi_core, (6 I - W_6) Phi_core> + (1/2) sum_{w in W_r^even}
  int_0^inf (||d_t Phi_{end, w}||^2 + omega_w^(r)^2 ||Phi_{end, w}||^2) dt - Re<J_core, Phi_core> (with Phi_{end, w}(0) = phi_{F, w})
  reduces at stationarity to H_kin^(X)(omega_w^(r)) phi_{F, w} = J_{F, w}^eff := J_{F, w} - L_FB L_BB^(-1) J_{B, w} where H_kin^(X)(omega) =
  Sigma_DN^(X)(6 I - W_6) + omega I_3, and M_hat^(X)(omega) = H_kin^(X)(omega)^(-1/2) (Sigma_DN^(X)(6 I - Y_1) + omega I_3)
  H_kin^(X)(omega)^(-1/2) (using the Moore-Penrose pseudoinverse on 1_3^perp at omega = 0). Custody & blind expectations:
  EXPECTATIONS_C108.md (8cd9136ab, committed before any Step 3 run) and forward-remediated EXPECTATIONS_C109.md (a59738be5, superseding
  unpushed AGY-C108 8cd9136ab..54efcf154, kept unrewritten). The 4 decisive lines report E1, E2, E3, and E4.
- imports: none
- premises on main: B1966, B2004, B2007, B2011, B2014, P-630, P-876, P-882, P-887, Q0008
- decisive script: relays/agy_2026-12-01_c109/c109_step3_boundary_response_and_fixc_schur_producer.py,
  SHA-256 3c3561b4a393dd41, depends on the standard library, sympy, mpmath, numpy, and python-flint, run as
  python3 relays/agy_2026-12-01_c109/c109_step3_boundary_response_and_fixc_schur_producer.py,
  output SHA-256 3034390f04b6747e
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 3034390f04b6747e
- failing control: python3 relays/agy_2026-12-01_c109/c109_control.py
- second computation: fam3-v1-high-01 disjoint cold-room countercheck relays/agy_2026-12-01_c109/c109_countercheck.py
  (SHA-256 a22f79ed7acb3588, stdout SHA-256 5d2db02e59177879, JSON output SHA-256 49a9dfcf4ce949b6, zero shared imports
  and zero echoed producer booleans: reconstructs Spin(13) x Spin(3) <= Spin(16) and e_8 peripheral weights from the explicit 13 x 13
  finite-field Fourier involution -F|_{W_+} over F_25 (deriving eigenvalues (+1)^7, (-1)^6 and central spin sign (-1)^3 = -1 directly from
  the matrix), recovers all 3 x 3 Fix(C) boundary operators via full |X| x |X| gauge-regularized and impedance-shifted Green's matrix
  inversion ((6 I - A + omega Pi_F)^(-1))_FF^(-1) with zero block Schur elimination, evaluates H_kin^(-1/2) to 90 digits via 35-step
  Newton-Schulz iteration with zero eigendecomposition, brackets infinite-cusp impedances by finite-cut Neumann/Dirichlet shooting at L =
  115 in 500-digit arithmetic to < 10^(-60) plus spinor Calderon pullback suppression < 10^(-30) at L = 120, and tests 12 independent
  skew-Hermitian Cayley U(3) x U(|B|) x U(120) scramblings with 5/5 RPF gates passed and 0 discrepancies)
- already on main?: git grep sweep for "948519/620512|81352950437731118226128|1977993448647072314681363|E1_SPINOR_FLUX" on origin/main
  (3c4c11b4c) returns 0 hits: Step 3 of docs/THE_ROADMAP_2026-12-01.md (P-887) and M39 explicitly assign this unified core-and-end
  boundary-response test combining both Q0008 registers in one action, boundary-flux domain derivation, stationarity and second variation,
  and the bulk-eliminated Schur complement onto Fix(C); Q0008 computed the peripheral weight counts without an action, source law, second
  variation, or Fix(C) Schur elimination, and Q0154 / Q0173 computed the bare core Schur complement without Q0008's registers, cusp-end
  action, or kinetic-metric normalization
- what would make it fail: any non-Lagrangian spinor boundary subspace conserving <delta_psi, J psi> = 0, spinor zero-weight counts or
  domain dimensions deviating from [8, 0, 0, 0] and [64, 0, 0, 0] or gaps deviating from [0, 1/10, 1/20, 1/20], bulk Schur elimination
  violating 1_3^T J_F^eff == 1_{|X|}^T J_core, Hessian nullities deviating from [12, 8], flat O_27 / O_81 acquiring non-zero skew-Hermitian
  chiral phase, curved Q_216 losing skew-Hermitian chiral phase or breaking |mu_hat_1| == |mu_hat_2| without Z / 3 Z breaking, or U(3) x
  U(|B|) x U(120) scrambling drift >= 10^(-12); standalone c109_control.py plants sheet omission (64 domain parameters), non-neutral Gauss
  source mismatch (0 != 72), and flat O_27 zero vorticity, exiting 1
