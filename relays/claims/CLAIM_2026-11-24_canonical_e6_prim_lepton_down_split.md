# CLAIM CARD — Coordinate-free GL(2,Z)-canonical 24-point E_tau[6]_prim torsion shell lifts rank 2 to 3 and breaks the E[5] lepton-down Yukawa tie with zero coordinate selection bits

- card id: new
- seat code: fam3-v1-high-02
- seat, branch, commit: fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, 7e40848f9e35e1419a306158019efc01aa7e16fa
- kind: theorem
- touches: A03, A10, lepton factor, Yukawa, P-706, P-845
- effect: conditions — A03, A10, lepton factor, Yukawa, P-706, and P-845 (proves cyclic order-6 subgroups on E_tau[6] require at least 1 coordinate selection bit after swap and odd-spin anchoring, whereas replacing cyclic K_6 with the GL(2,Z)-canonical 24-point primitive order-6 shell E_tau[6]_prim lifts (W_d, W_e) from rank 2 to full rank 3 and splits lepton-vs-down singular-value ratios by 11.41% to 67.98% across rational points in H with zero coordinate bits)
- scope: frame: Frame C holomorphic Szego Yukawa kernel on E_tau; object: 12 cyclic order-6 subgroups of E_tau[6] versus the complete 24-point primitive order-6 torsion shell E_tau[6]_prim paired with K_5^*; reach: general; hypotheses: exact F_3 monodromy polynomial algebra and 50-digit mpmath theta evaluation at rational points in H
- identifications: I-37 (separate electroweak doublets H_u on K_5^* and H_d on K_5^* union E_tau[6]_prim)
- definitions: On E_tau = C / (Z + tau Z), E_tau[6]_prim = {p in E_tau : 6 p = 0, 2 p != 0, 3 p != 0} is the 24-point primitive order-6 torsion shell preserved setwise by all of GL(2, Z). Paired with B1943's canonical 4-point shell K_5^* = ker(L R + I_2)_prim, W_d and W_e denote uniform unweighted averages of Frame C's holomorphic Szego Yukawa matrix over K_5^* union E_tau[6]_prim in hypercharge channels 6Y(Q, d^c) = (1, 2) and 6Y(L, e^c) = (-3, 6). Here det_nonzero asserts |det W_d|, |det W_e| > 10^-10, rel_split records |(sigma_2/sigma_3)(W_e) / (sigma_2/sigma_3)(W_d) - 1|, and k5_only_tie_lt_1e40 asserts rel_split < 10^-40 when E_tau[6]_prim is omitted.
- imports: separate up-type and down-type electroweak doublets (H_u on K_5^* and H_d on K_5^* union E_tau[6]_prim) and uniform unweighted shell averaging over E_tau[6]_prim
- premises on main: B1656, B1736, B1839, B1943, B1970, B1972, P-706, P-845
- decisive script: relays/x_rem_m48_pa2_verify/rm_c1_e6prim_p885_decisive.py, SHA-256 d40e261cdf643178, depends on the standard library, mpmath and sympy, run as python3 relays/x_rem_m48_pa2_verify/rm_c1_e6prim_p885_decisive.py, output SHA-256 32dd4b12822222c8
- decisive lines: 5 lines marked "DECISIVE:", SHA-256 f950c2c410e34e40
- failing control: python3 relays/x_rem_m48_pa2_verify/rm_c1_e6prim_p885_control.py
- second computation: fam3-v1-high-02 disjoint cold-room referee relays/x_rem_m48_pa2_referee/referee_x_rem_m48_pa2.py (CRT + mp.jtheta, zero shared helpers, agrees to 2.64e-9); cyclic K_6^+- 1-bit obstruction independently verified on main (B1972) and by seat fam3-v1-high-03
- already on main?: topic_sweep.py "B1839|B1970|B1972|P-706|P-845" on origin/main: B1839 established the E[5] lepton-down tie and B1972 sec. 1 item 4 noted cyclic K_6 requires a coordinate choice; this card refiles the GL(2,Z)-canonical 24-point E_tau[6]_prim resolution in P-885 form per M52
- what would make it fail: gl2z_canonical_zero_bits=False, det_nonzero=False at any test modulus, rel_split collapsing to zero on K_5^* union E_tau[6]_prim, or k5_only_tie_lt_1e40=False
