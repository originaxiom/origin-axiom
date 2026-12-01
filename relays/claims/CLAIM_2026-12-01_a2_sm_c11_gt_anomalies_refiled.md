# CLAIM CARD — Finite modular triplet G_T (order 96, Z = mu_4), explicit unitary equivalence rho_H ~= rho_T, exhaustive 64-dictionary anomaly sweep across F_all/F_c/F_S, and uniform-scalar realizability on I-31 (refiles Q0021, 0 of 19)

- card id: refiles Q0021
- seat code: fam3-v1-high-03
- seat, branch, commit: fam3-v1-high-03, agy-002/verify, df8871627e2221c198de32028f7f7cf811091b41
- kind: theorem
- touches: P-290, I-31, I-37
- effect: supports — P-290, I-31, and I-37 (atomic SM-C11 split refiling Q0021 cleanly separated from SM-R610/B1641:
  proves in pure 40-digit branch-free mpmath and exact rational arithmetic that rho_T = chi_eta^21 (x) rho_u satisfies
  det rho_T = chi_eta^9 and Mp_2(Z) relations and generates a finite matrix group G_T of order 96 whose scalar subgroup
  Z = {g in G_T : g = zeta I_3} is exactly mu_4 = {1, i, -1, -i}; solves R_T and R_S for the B1730/B1974 Halphen-Serre
  triplet rho_H at 5 exact rational points in H to residual < 1e-30 and constructs an explicit unitary intertwiner U
  verifying ||U rho_T(g) U^H - rho_H(g)|| < 1e-30 on both generators t and s; exhaustively sweeps all 64 sign
  dictionaries s in {+-1}^6 on (Q, u^c, d^c, L, e^c, nu^c), proving 16/64 SU(3)^2-free, 0/64 SU(2)^2-free (exponent
  values [6, 12, 18] mod 24), 4/16 gravity-free given SU(3)^2-free (0/16 without nu^c), 8/64 F_c Z-anomaly-free overall,
  and 4/64 F_S SU(3)_F^3 cubic-free overall; proves for the uniform dictionary I-31 (all s_f = +1) that n_SU3 = 12 mod 24
  with Dedekind constraint K_W == 2 (mod 4), F_c anomaly-free on Z = mu_4, and F_S excluded by cubic A = 16 != 0; and
  proves by exact rational congruence reduction that 0/64 sign dictionaries admit a nontrivial uniform scalar inside
  SU(3) x SU(2) x U(1)_Y either with or without nu^c (maximal order 1 on I-31), contrasted with full mu_4 realization
  under E_6 U(1)_psi where Q_psi = +1 uniformly across all 6 fields of the 16)
- scope: frame: no frame (exact 3D finite modular representation rho_T = chi_eta^21 (x) rho_u of Mp_2(Z), Halphen-Serre
  triplet rho_H, and exact integer/rational anomaly congruences over all 64 sign dictionaries s in {+-1}^6); object:
  independent atomic second computation for SM-C11 on G_T, rho_H ~= rho_T, F_all/F_c/F_S anomaly counts, and uniform
  scalar realizability; reach: class; hypotheses: standard library and 40-digit branch-free mpmath only (zero numpy,
  zero sympy), explicit unitary intertwiner SVD, zero AST float literals, read-only, strictly 0 of 19 (refiles Q0021
  as the standalone SM-C11 theorem with SM-R610 removed)
- identifications: I-31 (all s_f = +1 sign dictionary priced across F_all, F_c, and F_S); I-37 (two-doublet triplet
  rho_H proved unitarily equivalent to rho_T)
- definitions: rho_u(t) = [[i, 0, 0], [0, 0, 1], [0, 1, 0]], rho_u(s) = [[0, 0, -i], [0, -i, 0], [-i, 0, 0]],
  chi_eta(t) = exp(2 pi i / 24), chi_eta(s) = exp(-i pi / 4), rho_T = chi_eta^21 (x) rho_u, G_T = <rho_T(t), rho_T(s)>,
  Z = {g in G_T : g = zeta I_3}; on s in {+-1}^6 for (Q, u^c, d^c, L, e^c, nu^c), w_SU3 = (2, 1, 1, 0, 0, 0),
  w_SU2 = (3, 0, 0, 1, 0, 0), w_grav = (6, 3, 3, 2, 1, 1), n_G = 9 sum w_G s_f mod 24, m_det = -9(2 s_Q + s_u + s_d)
  mod 24, Dedekind 6 K_W == m_det mod 24, F_c restricted Z-exponent 3 sum w_G s_f mod 4, F_S cubic A = sum w_grav s_f;
  Halphen-Serre triplet c(tau) = (-(theta_2^2)(theta_3^4 + theta_4^4), (theta_4^2)(theta_2^4 + theta_3^4),
  i (theta_3^2)(theta_2^4 - theta_4^4)) / (24 eta^3) transforming as c(tau + 1) = R_T c(tau) and
  c(-1/tau) = tau^{3/2} exp(-3 pi i / 4) R_S c(tau) with rho_H(t) = R_T and rho_H(s) = exp(-3 pi i / 4) R_S.
- imports: none
- premises on main: B1674, B1689, B1730, B1974, P-290, I-31, I-37
- decisive script: relays/a2_clean_pure_refiles/a2_q0021_sm_c11_gt_anomalies.py, SHA-256 518b788a4598944f, depends on
  the standard library and mpmath, run as python3 relays/a2_clean_pure_refiles/a2_q0021_sm_c11_gt_anomalies.py, output
  SHA-256 91cbeee5b0ea922c
- decisive lines: 3 lines marked "DECISIVE:", SHA-256 91cbeee5b0ea922c
- failing control: python3 relays/a2_clean_pure_refiles/a2_q0021_sm_c11_gt_anomalies.py --control
- second computation: cross-family pair — independent blind fam3-v1-high-03 derivation (originally sealed prior to
  opening sm/cards scripts and refiled cleanly here without SM-R610 bundling) matching fam1-v1-unset-04 SM-C11
  (origin/sm/cards 1c5b13d0a, r290_decisive.py SHA-256 2927daebbc9a7231) with 0 discrepancies
- already on main?: origin/main (cce748b99) carries B1674, B1689, B1730, and B1974 without an exhaustive 64-dictionary
  F_all/F_c/F_S anomaly sweep, explicit unitary intertwiner U between rho_H and rho_T, or exact SM uniform-scalar
  realizability proof across all 64 dictionaries
- what would make it fail: |G_T| != 96, Z != mu_4, failure of explicit unitary intertwiner ||U rho_T U^H - rho_H|| < 1e-30,
  any count mismatch in SU3_free = 16/64, SU2_free = 0/64 (values [6, 12, 18]), grav_given_SU3 = 4/16 (0/16 without nu^c),
  Fc_free = 8/64, FS_cubic_zero = 4/64, I-31 n_SU3 != 12, K_W != 2 mod 4, I-31 anomalous on Z or F_S cubic A != 16,
  any SM nontrivial uniform scalar realization across the 64 dictionaries, any AST float literal, or the --control
  planted fault failing to exit 1
