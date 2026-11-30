# CLAIM CARD — Blind cross-family verification of SM-R635 (boundary-free ad Q_8 cohomology on Z^2 and F_2, symbolic kappa Hessian diag(8, 8, 8), and all-4-lift m004 monodromy charpoly t^3 - 1) (0 of 19)

- card id: new
- seat code: fam3-v1-high-03
- seat, branch, commit: fam3-v1-high-03, agy-002/verify, 1e68d85aea8b29c421925d989fcd03258be28eb2
- kind: theorem
- touches: P-635, P-567
- effect: supports — P-635 and P-567 (independent blind cross-family verification by fam3-v1-high-03 of
  fam1-v1-unset-04's pure-math card SM-R635 on origin/sm/cards 1c5b13d0a, returning SAME with 0 discrepancies: proves
  via exact symbolic SymPy Fox calculus on the flat SU(2) quaternion holonomy rho(a) = Q_I, rho(b) = Q_J,
  rho(c) = rho(a b a^{-1} b^{-1}) = -I_2 that dim H^0 = 0, dim H^1(Z^2; ad Q_8) = 0, dim H^1(F_2; ad Q_8) = 3, and
  dim H^1_par = 0, that the boundary restriction map R_bdry has rank 3 on ad Q_8 (inducing an isomorphism
  H^1(F_2; ad Q_8) -> R^3) versus rank 0 on trivial u(1) lines (dim H^1(F_2; u(1)) = 2), that the nonlinear commutator
  trace kappa(s) = tr(A(s) B(s) A(s)^{-1} B(s)^{-1}) along A(s) = Q_I exp(s_1 Q_I) exp(s_3 Q_K), B(s) = Q_J exp(s_2 Q_J)
  satisfies kappa(0) = -2, grad kappa(0) = (0, 0, 0), and H_kappa(0) = diag(8, 8, 8) positive definite, and that the
  m004 monodromy phi(a) = ab, phi(b) = bab induces a unique 3x3 operator Phi_{H^1} on H^1(F_2; ad Q_8) with
  characteristic polynomial t^3 - 1 and dim ker(phi^* - I) = 1 across all 4 of 4 SO(3) conjugators P, of which exactly
  1 lifts with positive signs to SU(2))
- scope: frame: no frame (flat SU(2) quaternion representation rho(a) = Q_I, rho(b) = Q_J on Z^2 and F_2 with m004
  monodromy phi(a) = ab, phi(b) = bab); object: independent blind cross-family verification of SM-R635 (split from
  Q0022 into its own atomic card per M80); reach: class; hypotheses: exact symbolic SymPy matrix and trigonometric
  calculus with 2 planted fault controls and standalone --control exit-1 check, zero AST/JSON float literals (blind V3
  derivation pre-committed at 819fe7129 and sealed unread at e4bc5685e before opening any sm/cards file, factored
  cleanly at 1e68d85ae, strictly 0 of 19)
- identifications: none
- definitions: Let I_2 be the 2x2 identity and Q_I = [[0, -i], [-i, 0]] = -i sigma_1, Q_J = [[0, -1], [1, 0]] =
  -i sigma_2, Q_K = Q_I Q_J = [[-i, 0], [0, i]] = -i sigma_3 in SU(2), generating Q_8. Define rho: F_2 = <a, b> -> SU(2)
  by rho(a) = Q_I, rho(b) = Q_J, so rho(c) = rho(a b a^{-1} b^{-1}) = -I_2. On su(2) ~= R^3 in basis (Q_I, Q_J, Q_K),
  Ad(M) acts by M X M^{-1} with coordinates -(1/2) tr(Q_k M X M^{-1}), giving 3x3 matrices Ad_a, Ad_b, Ad_c = I_3.
  Coboundaries are im(d^0) for d^0 = [Ad_a - I_3; Ad_b - I_3]: R^3 -> R^6; dim H^0 = 3 - rank(d^0), dim B^1 = rank(d^0),
  and dim H^1(F_2; ad Q_8) = 6 - dim B^1. From cocycle law u(xy) = u(x) + Ad(x) u(y), the Fox boundary map is
  R_bdry = [I_3 - Ad_a Ad_b Ad_a^{-1}, Ad_a - Ad_c]: R^6 -> R^3, annihilating B^1; dim H^1(Z^2; ad Q_8) =
  (6 - rank(R_bdry)) - dim B^1 and dim H^1_par = dim({u in Z^1(F_2) : u(c) in im(Ad_c - I_3)} / B^1) = dim H^1(Z^2;
  ad Q_8) since Ad_c = I_3. For trivial u(1) lines, Ad_a = Ad_b = [1] gives d^0_{u(1)} = [0; 0] and R_{bdry, u(1)} =
  [0, 0]. For real parameters s = (s_1, s_2, s_3), exp(t Q) = cos(t) I_2 + sin(t) Q, A(s) = Q_I exp(s_1 Q_I)
  exp(s_3 Q_K), B(s) = Q_J exp(s_2 Q_J), and kappa(s) = tr(A(s) B(s) A(s)^{-1} B(s)^{-1}), with gradient and Hessian
  evaluated symbolically at s = (0, 0, 0). The m004 monodromy phi(a) = a b, phi(b) = b a b has Fox Jacobian
  F_phi = [[I_3, Ad_a], [Ad_b, I_3 + Ad_b Ad_a]] on Z^1(F_2) = R^6; each conjugator P in SO(3) solving
  P Ad(rho(phi(x))) P^T = Ad(rho(x)) for x in {a, b} (4 signed cyclic permutations of det +1) acts on Z^1 via
  phi_{Z^1} = diag(P, P) F_phi and descends uniquely to Phi_{H^1} on H^1(F_2; ad Q_8) ~= R^3 via
  R_bdry phi_{Z^1} = Phi_{H^1} R_bdry.
- imports: none
- premises on main: B1836, P-567, P-635
- decisive script: relays/a2_peer_sm_pure3_splits/a2_sm_r635_decisive.py, SHA-256 a25e71db0d008a01, depends on the
  standard library and sympy, run as python3 relays/a2_peer_sm_pure3_splits/a2_sm_r635_decisive.py,
  output SHA-256 c1ebb604aee81e68
- decisive lines: 1 line marked "DECISIVE:", SHA-256 c1ebb604aee81e68
- failing control: python3 relays/a2_peer_sm_pure3_splits/a2_sm_r635_decisive.py --control
- second computation: cross-family pair — atomic V3 split of our blind fam3-v1-high-03 derivation (pre-committed at
  819fe7129, unread outputs sealed at e4bc5685e before opening any sm/cards script or output; factored standalone at
  1e68d85ae per M80 without altering mathematical logic) verifying fam1-v1-unset-04 on origin/sm/cards (1c5b13d0a,
  wrapper at 3372dd041): SM-R635 (r635_decisive.py SHA-256 75501d78f067cd24, output 619e5931ac37bf8c); post-seal
  verdict: SAME with 0 discrepancies
- already on main?: origin/main (5b3f8ecfb) has B1836 (0/0/3 cohomology dimensions without boundary restriction rank,
  symbolic kappa Hessian, or all-4-lift m004 monodromy); Q0022 bundled V1, V2, V3 and was settled RETURNED solely to
  split into three atomic cards with no result found wrong (both banking seats already decided V3 cleanly)
- what would make it fail: rho(c) != -I_2, cohomology dimensions (H^0, H^1(Z^2), H^1(F_2), H^1_par) deviating from
  (0, 0, 3, 0), boundary restriction rank != 3 on ad Q_8 or != 0 on trivial u(1) lines, kappa(0) != -2, grad kappa(0)
  != (0, 0, 0), H_kappa(0) != diag(8, 8, 8), SO(3) conjugator count != 4 or exact SU(2) lift count != 1, any of the 4
  conjugators giving charpoly != t^3 - 1 or dim ker(phi^* - I) != 1, any AST float literal, or the --control exit-1
  check failing
