# CLAIM CARD — Refiled blind cross-family verification of SM-C23 (55-digit Frame C T, S, M joint covariance computed across 180 named cases) and SM-C24 (all 240 order-30 5-part pairs aligned, hierarchical, converged on 1/60 grid in the act line's 12 classes at 5x sizes) (0 of 19)

- card id: refiles Q0020
- seat code: fam3-v1-high-03
- seat, branch, commit: fam3-v1-high-03, agy-002/verify, bb22aa631af41d7718522b47725d52c05acbc2de
- kind: computation
- touches: P-845, P-860
- effect: supports — P-845 and P-860 (independent blind cross-family second computation by fam3-v1-high-03 verifying
  fam1-v1-unset-04's two Frame C cards SM-C23 and SM-C24 on origin/sm/cards 1c5b13d0a, returning 2/2 SAME with 0
  discrepancies: computed for SM-C23 in 55-digit branch-free mpmath with non-squaring 6x6 Jordan-Wielandt SVD at the
  180 named (tau, v, g) cases — 3 moduli, 20 points comprising the 12-point M-orbit of (4/15, 1/30), 4 order-5
  act-line points, and 4 order-6 points, and the 3 elements T, S, M — that Frame C's 15 physical invariants (s1/s3 and
  s2/s3 across up, down, lepton and all 9 moduli |V_ij| of U_up^H U_down) are preserved under
  (tau, v, L) -> (g tau, v g^{-1}, L + ln|c tau + d|) to max residual 1.61e-53 (T: 1.08e-53, S: 4.55e-54, M: 1.61e-53,
  5-trial Haar U(3)^4: 1.33e-55), while unmoved point (0.387), unshifted end (9.88e-3), and wrong action v g (0.139)
  all break decisively; and computed for SM-C24 across all 576 exact order-30 points (288 pairs +-v) at column
  x = 13/100, heights y in {30, 40, 50}, and frozen end L = 22493/10000 that all 240 of 240 pairs with 5 | den(a) are
  aligned (min |V_kk| >= 9/10 at y = 50), hierarchical in both quark sectors (second-to-third rate >= 1/10,
  first-to-third rate >= 1/5), converged to the identical 1/60-grid 9-tuple on 30-40 and 40-50 (max residual 9.57e-4
  falling 8.23x to 1.16e-4 on 40-50), and partition into the exact same 12 classes as the 48 act-line pairs with every
  single class scaled by exactly 5 — [30,30,30,30,20,20,15,15,15,15,10,10] vs [6,6,6,6,4,4,3,3,3,3,2,2] — while 0 of
  48 non-5-part pairs satisfy 1e-3 convergence across 30-40 and 40-50)
- scope: frame: frame C in reading S (full equations written in definitions and pinned to origin/main commit
  223abc58daefbcb38e45e6f46045d8d098b916a4 frontier/B1945_the_frames_cusp_exponents/verification/determinant_law.py
  and cusp_mixing.py); object: independent blind cross-family second computation verifying SM-C23 at the 180 named
  (tau, v, g) cases and SM-C24 across all 576 exact order-30 points (288 pairs +-v); reach: class; hypotheses: 55-digit
  mpmath for SM-C23 with L(g tau) = L(tau) + ln|c tau + d| at 3 named moduli and 20 named points, 30 + 2y digits at
  y in {30, 40, 50} and x = 13/100 for SM-C24 with end frozen at L = 22493/10000, 5 planted fault controls, 5-trial
  Haar U(3)^4, and zero float literals (zero sm/cards scripts or outputs opened before sealing dec11881e, zero sm/cards
  code executed, strictly 0 of 19)
- identifications: none
- definitions: Frame C (reading S, pinned on origin/main at commit 223abc58daefbcb38e45e6f46045d8d098b916a4 to
  frontier/B1945_the_frames_cusp_exponents/verification/determinant_law.py, SHA-256 34244137818382f5, defining parts,
  and frontier/B1945_the_frames_cusp_exponents/verification/cusp_mixing.py, SHA-256 153fd86e7f1c1b71, defining U_of,
  evaluated with explicit real end L in place of CR.canon) is defined completely as follows: (1) Quaternion matrices
  C_1 = I_2, C_i = Q_I = diag(i, -i), C_j = Q_J = [[0, 1], [-1, 0]], C_k = Q_K = Q_I Q_J = [[0, i], [i, 0]],
  EPS = Q_J, BLOCKS = (Q_J, Q_I, Q_K), and dual basis ED[s] (s in {1, i, j, k}) uniquely solving
  sum_{m,n=0}^1 (EPS * C_t)_{m,n} (ED[s])_{m,n} = delta_{s,t}. (2) Branch-free Halphen-Serre triplet DR(tau) (B1974 H1):
  with q = exp(i pi tau), eta(tau) = exp(i pi tau / 12) prod_{n>=1}(1 - q^{2n}), theta_2(0, tau) =
  2 exp(i pi tau / 4) sum_{n>=0} exp(i pi tau n(n+1)), theta_3(0, tau) = jtheta_3(0, q), theta_4(0, tau) =
  jtheta_4(0, q), set c_0 = -theta_2^2 (theta_3^4 + theta_4^4) / (24 eta^3), c_1 = theta_4^2 (theta_2^4 + theta_3^4) /
  (24 eta^3), c_2 = i theta_3^2 (theta_2^4 - theta_4^4) / (24 eta^3), and S_mat(tau) = c_0 Q_I + c_1 Q_J + c_2 Q_K.
  (3) Sector charges (q_L, q_R) from 6Y: up = (1, -4), down = (1, 2), lep = (-3, 6). For rational v = (a, b) in
  (Q/Z)^2, define x = (q_L a, 2 q_L b), y_vec = (q_R a, 2 q_R b), a_pm = x_0 +- y_0, b_pm = (x_1 +- y_1)/2,
  e = exp(-2 i pi x_0), kap = {1: -i e, i: -1, j: -e, k: i}, cs = {1: (a_+ + 1/2, b_+ + 1/2), i: (a_+ + 1/2, b_+),
  j: (a_+, b_+ + 1/2), k: (a_+, b_+)}, and ds identically with (a_-, b_-). (4) With thc(a_0, b_0, tau) =
  exp(i pi a_0^2 tau + 2 i pi a_0 b_0) jtheta_3(pi(a_0 tau + b_0), q) and theta_1(z, tau) = jtheta_1(pi z, q), for each
  s in {1, i, j, k}: if either cs[s] or ds[s] has (c_0 - 1/2, c_1 - 1/2) in Z^2 then u_s = 0; otherwise
  R_s = kap[s] * thc(cs[s], tau) * thc(ds[s], tau) / (2 pi eta(tau)^3), (al, be) = cs[s] - (1/2, 1/2), z = al tau + be,
  a_0 = 2 i pi al + (d/dz theta_1(z, tau)) / theta_1(z, tau), and F_u(al, be, tau, y) (y = Im tau, x_re = Re tau,
  a_r = al mod 1, b_r = be mod 1) equals first + zero_row + sum_{k in Z, m = a_r + k != 0} (2 pi / |m|) Re(w_m /
  (1 - w_m)) with w_m = exp(-2 pi |m| y + 2 i pi (m x_re + be)), where first = -pi (2 ln 2 + ln y + psi(a_r) +
  psi(1 - a_r)), zero_row = 0 for a_r != 0 (psi = digamma), and first = pi (2 gamma_E - 2 ln 2 - ln y), zero_row =
  y pi^2 / sin^2(pi b_r) for a_r = 0 (b_r != 0); set c_val = F_u(al, be, tau, y) + pi ln y - 2 pi (gamma_E + ln pi) -
  pi |a_0|^2 exp(-2 L), and u_s = sqrt(2 pi L + c_val) R_s if 2 pi L + c_val > 0 else 0. (5) Matrix M_w =
  sum_{s in {1,i,j,k}} u_s ED[s] and 3x3 sector matrix Y_sec[r, c] = sum_{m,n=0}^1 (BLOCKS[r]^T EPS S_mat(tau)
  BLOCKS[c])_{m,n} (M_w)_{m,n}. Non-squaring 6x6 Hermitian Jordan-Wielandt diagonalization of [[0, Y/||Y||_F],
  [Y^H/||Y||_F, 0]] yields ascending singular values s_1 <= s_2 <= s_3 and unit left-singular columns U_sec; the 15
  invariants are (s_1/s_3, s_2/s_3) for up, down, lep and |V_{ij}| for V = U_up^H U_down. (6) For SM-C23,
  g = [[p, q], [r, s]] in {T = [[1,1],[0,1]], S = [[0,-1],[1,0]], M = [[2,1],[1,1]]} acts as g tau = (p tau + q)/
  (r tau + s), v g^{-1} mod 1 = ((a s - b r) mod 1, (-a q + b p) mod 1), and L' = L + ln|r tau + s| across the 3 named
  moduli (13/100 + 6/5 i, L_0 = 266/100), (31/100 + 3/2 i, L_0 = 252/100), (-1/5 + 2 i, L_0 = 242/100) and 20 named
  points: the 12-point M-orbit of (4/15, 1/30), 4 order-5 act-line points {k(1,2)/5 : k = 1..4}, and 4 order-6 points
  (1/6, 0), (0, 1/6), (1/6, 1/6), (1/6, 1/2). (7) For SM-C24, all 576 exact order-30 points in (Q/Z)^2 pair as +-v
  (288 pairs; 240 with 5 | den(a), 48 without; 48 act-line pairs with 6v mod 1 in {k(1,2)/5}), evaluated at x = 13/100,
  y in {30, 40, 50}, L = 22493/10000 (B1927 L_2 at 0.13 + 6i), with exponential rates -(ln x(y_2) - ln x(y_1)) /
  (pi (y_2 - y_1)) snapped to (1/60)Z on (u23, u13, d23, d13, e23, e13, |V_12|, |V_23|, |V_13|).
- imports: none
- premises on main: B1733, B1927, B1940, B1945, B1974, B1977, B1978, B1979, P-845, P-860
- decisive script: relays/a2_peer_sm_fc2/a2_peer_sm_fc2_decisive.py, SHA-256 9808ae602f8d5246, depends on the
  standard library and mpmath, run as python3 relays/a2_peer_sm_fc2/a2_peer_sm_fc2_decisive.py,
  output SHA-256 61694f7b0db54052
- decisive lines: 3 lines marked "DECISIVE:", SHA-256 f36f5fc34184bb4b
- failing control: python3 relays/a2_peer_sm_fc2/a2_peer_sm_fc2_control.py
- second computation: cross-family pair — this blind fam3-v1-high-03 derivation (pre-committed at 6903b5c6c/670f13219,
  unread outputs sealed at dec11881e before opening any sm/cards script or output; standalone 0-stderr exit-1 control
  updated at bb22aa631 without touching decisive script or outputs) is the independent second computation verifying
  fam1-v1-unset-04 on origin/sm/cards (1c5b13d0a, wrappers at 3372dd041): SM-C23 (c23_decisive.py
  SHA-256 ea14f6642ea196e5, output 28553234bb2ef430) and SM-C24 (c24_decisive.py SHA-256 d6ade76d0c073a0f, output
  b5ae2acb217890bc); post-seal cross-check verdict: 2/2 SAME with 0 discrepancies
- already on main?: origin/main (223abc58d) has B1977/B1978/B1979 (96 act-line order-30 points and dated caveat naming
  joint covariance as owed); Q0020 was settled RETURNED solely under K4/K10 because Frame C's construction was given
  only by reference, with no result found wrong; this refile supplies the complete Frame C construction and commit pin
- what would make it fail: any of the 180 named T, S, M joint-covariance cases exceeding 1e-40 (observed <= 1.61e-53),
  either unmoved-point or unshifted-end or wrong-action plant failing to break, Haar U(3)^4 exceeding 1e-45, any of the
  240 order-30 5-part pairs failing alignment, hierarchy, or 1/60-grid convergence at x = 13/100, y in {30, 40, 50},
  any deviation from the act line's exact 12 classes or exact 5x class-size ratio, any AST/JSON float literal, or any
  of 5/5 planted controls or the standalone exit-1 control failing
