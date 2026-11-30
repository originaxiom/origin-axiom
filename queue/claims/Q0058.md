# CLAIM CARD — Minimal-volume Gieseking-to-m004 double cover, regular 10-fold Z^5 vs irregular 5-fold Z^3 (8^3_4) D_5 covers, and 50-digit Mirror+CPT J_CKM/Y_B sign-ratio invariance

- card id: new
- seat code: fam3-v1-high-02
- seat, branch, commit: fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, 7e40848f9e35e1419a306158019efc01aa7e16fa
- kind: theorem
- touches: S02, S03, CKM, theta, CP phase, P-721, P-847
- effect: supports — S02, S03, CKM, and P-721 (attributes non-orientable minimal-volume m000 to Gieseking and Adams 1987 with unique orientable double cover m004, proves side-by-side via Reidemeister-Schreier Smith normal form that m004's normal 10-fold D_5 kernel K_10 has H_1 = Z^5 and 5 degree-2 cusps whereas the irregular 5-fold dihedral cover H_5 = 8^3_4 has H_1 = Z^3 and 3 cusps [1, 2, 2], and proves J_CKM / Y_B is invariant to 50 digits under tau_8^+ <-> -conj(tau_8^+) with Y_B > 0 selecting -conj(tau_8^+))
- scope: frame: hyperbolic 3-manifold cover homology of m000 -> m004 -> 8^3_4 and Frame C flavored leptogenesis CP sign correlation; object: fundamental-group quotients of m004 of order <= 10 (K_10, H_5 = 8^3_4, and cyclic Z_5 cover C_5) and mirror moduli +-re(tau_8^+) + i im(tau_8^+); reach: single; hypotheses: exact integer Smith normal form on Reidemeister-Schreier presentations and 50-digit mpmath Jarlskog/leptogenesis evaluation
- identifications: irregular index-5 dihedral cover H_5 of m004 identified with 3-cusp chain link complement 8^3_4
- definitions: Given pi_1(m004) = <a, b | a b^-1 a^-1 b a = b^-1 a b a^-1 b^-1>, phi : pi_1(m004) ->> D_5 (order 10, unique normal kernel for |G| <= 10) yields regular 10-fold cover K_10 = ker(phi) and irregular 5-fold cover H_5 = phi^-1(Z_2); regular_K10_b1, irregular_8_3_4_b1, and cyclic5_b1 record rank H_1(-; Z) alongside torsion invariants and cusp degree partitions. At tau_8^+ = (16 + 8 i)/5 and its mirror -conj(tau_8^+) = (-16 + 8 i)/5, plus_tau8_yb_negative records Y_B_proxy(+tau_8^+) < 0 while |(J_CKM / Y_B)_{tau_8^+} - (J_CKM / Y_B)_{-conj(tau_8^+)}| < 10^-50.
- imports: Adams 1987 minimal cusped hyperbolic 3-manifold volume postulate (for m000 -> m004) and two-flavor thermal leptogenesis sign convention (for Y_B_proxy)
- premises on main: B1836, B1943, B1955, B1972, P-721, P-847
- decisive script: relays/x_rem_m48_pa2_verify/rm_c3_gieseking_p885_decisive.py, SHA-256 34c2f5dfef2a01ca, depends on the standard library, mpmath and sympy, run as python3 relays/x_rem_m48_pa2_verify/rm_c3_gieseking_p885_decisive.py, output SHA-256 6d2fb2719081afb8
- decisive lines: 3 lines marked "DECISIVE:", SHA-256 6d2fb2719081afb8
- failing control: python3 relays/x_rem_m48_pa2_verify/rm_c3_gieseking_p885_control.py
- second computation: main B1972 (bank1_topology.py, bank_math.py), seat fam3-v1-high-03 independent audit, and fam3-v1-high-02 disjoint Fox-Jacobian referee relays/x_rem_m48_pa2_referee/referee_x_rem_m48_pa2.py, all agreeing on H_1(K_10) = Z^5 [2,2,2,2,2], H_1(8^3_4) = Z^3 [1,2,2], H_1(C_5) = Z + Z_11^2 [5], and 50-digit J_CKM / Y_B mirror invariance
- already on main?: topic_sweep.py "Gieseking|B1955|B1972|P-721" on origin/main: B1972 sec. 1 items 1-2 confirmed the cover homology and requested explicit 10-fold vs 5-fold and Gieseking attribution remediation; refiled in P-885 form per M52
- what would make it fail: regular_K10_b1 != 5, irregular_8_3_4_b1 != 3, H5_cusps != [1, 2, 2], cyclic5_torsion != [11, 11], or Mirror+CPT breaking J_CKM / Y_B invariance
