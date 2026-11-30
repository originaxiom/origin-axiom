# CLAIM CARD — M_12 cohomological origin of P96, exact weight-0 matrix SL(2,Z) cube covariance, parameter-free 3D mapping-torus readouts, and cube-rotation churn theorem

- card id: new
- seat code: fam3-v1-high-02
- seat, branch, commit: fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, 7e40848f9e35e1419a306158019efc01aa7e16fa
- kind: theorem
- touches: A01, A03, S01, P-629, P-845, P-882, mass, mixing, CKM, Yukawa, lepton factor
- effect: conditions — A01, A03, S01, P-629, P-845, P-882, mass, mixing, CKM, Yukawa, and lepton factor (proves k = 12 is the unique minimal cyclic cover < 60 of m004 supporting global exact-order-30 flat bundles with ker(M^12 - I_2) = P96, derives Frame C's exact weight-0 matrix SL(2, Z) law via O_h ->> S_4 ~= Aut(Q_8) with ord(W(M)) = 3, and proves cut-free 3D geodesic propagation over M_12 yields zero-Im(tau) CKM alignment 0.98344 and lepton-down splitting while W(M)^3 = I_3 cube churn caps symmetric quark ratios at 0.20276)
- scope: frame: Frame C weight-0 normalized operator propagated along m004's Teichmuller geodesic on 12-fold cover M_12 and lifted to 8^3_4; object: H^1(M_k, E[30]) flat-bundle kernels, SL(2, Z) cube representation W(gamma), cut-free Floquet and 72x72 KK operators on P96's 8 orbits, and 8^3_4 3-cusp spinors; reach: class; hypotheses: 35-digit mpmath evaluation, Lame accessory solver, and 72-matrix independent local U(3) Haar scrambling (< 10^-25 drift, 0 of 19)
- identifications: P96 identified as ker(M^12 - I_2) on exact-order-30 torsion of M_12 -> m004; W(SL(2, Z)) modulo +-I_3 identified with B1984's S_4 = Aut(Q_8) cube group
- definitions: For monodromy M = L R = [[2, 1], [1, 1]] (ord(M mod 30) = 60), min_cover_deg = 12 is the smallest k < 60 with non-empty ker(M^k - I_2) on exact-order-30 points of (Z/30Z)^2, matching P96 (p96_matches = 96, n_orbits = 8). With covariant end L_cov(gamma tau) = L_cov(tau) + ln|C tau + D|, Y_hat(gamma tau, p gamma^-1) = exp(i phi) W(gamma) Y_hat(tau, p) W(gamma)^T holds to < 10^-28 (sl2z_cov_lt_1e28=True) with |<W(T), W(S)>| = 48 (order_W_Oh), projective image S_4 of order 24 (order_Aut_Q8), and ord(W(M)) = 3. Along tau(u) = (phi i e^u - phi^-1)/(i e^u + 1) over M_12, orb0_ckm_diag = 0.98344 and up_r = 0.20276 record cut-free Floquet readouts on Orbit 0 (haar72_lt_1e25=True), inv_pair_lt_1e25 certifies 8 -> 4 inversion pairing, and cusps_8_3_4 = [1, 2, 2].
- imports: none
- premises on main: B933, B1667, B1919, B1921, B1940, B1945, B1974, B1976, B1977, B1978, B1980, B1981, B1982, B1983, B1984, P-629, P-845, P-882
- decisive script: relays/x_whole_instrument_verify/wi_p885_decisive.py, SHA-256 272237ed41352c0e, depends on the standard library and mpmath, run as python3 relays/x_whole_instrument_verify/wi_p885_decisive.py, output SHA-256 f17ae77b09a018f4
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 7af40708a334bc17
- failing control: python3 relays/x_whole_instrument_verify/wi_p885_control.py
- second computation: fam3-v1-high-02 disjoint cold-room referee relays/x_whole_instrument_referee/referee_x_whole_instrument.py (CRT F_2 x F_3 x F_5 Jordan kernels, 2D Ewald channel norms, Order-14 Weierstrass Taylor-jet L_2, Denman-Beavers sqrtm, Pade-(6,6) expm, and Cayley U(3) scramblers, agreeing to 4.81e-13 across all decisive quantities)
- already on main?: topic_sweep.py "P-882|B1982|B1984|P96" on origin/main: B1982 named whole-curve/orbit readout P-882 as next open step and B1984 found S_4 cube action at the common point; refiled in P-885 form per M52
- what would make it fail: min_cover_deg != 12, p96_matches != 96, sl2z_cov_lt_1e28=False, haar72_lt_1e25=False, or symmetric cut-free quark hierarchy reaching 10^-5 without breaking W(M)'s order-3 churn
