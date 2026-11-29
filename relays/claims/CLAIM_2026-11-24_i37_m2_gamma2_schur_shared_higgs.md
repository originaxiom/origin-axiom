# CLAIM CARD — Kawamura +P_5 = +1 filters B1253's 40 Spin(10) trilinears to the 16 SM Yukawas (priced at 1 bit), synced with B1974's X_0(2) valence proof and E_8 SU(5)_perp branching

- card id: new
- seat code: fam3-v1-high-02
- seat, branch, commit: fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, 7e40848f9e35e1419a306158019efc01aa7e16fa
- kind: theorem
- touches: I-37, A04, Higgs, Yukawa, P-847
- effect: supports — I-37, A04, Higgs, Yukawa, and P-847 (proves +P_5 = +1 priced at 1 discrete bit retains the 4 electroweak doublet states of 10_H and filters B1253's 40 Spin(10)-invariant 10_H * 16 * 16 trilinears down to the exact 16 SM Yukawa channels while eliminating all 24 color-triplet operators, verifies E_8 -> SU(5)_GUT x SU(5)_perp Z_5-center branching 248 = 48 + 50 + 50 + 50 + 50 with dim_perp = [10, 10] on both 5_H and 5bar_H, and adopts B1974's X_0(2) valence proof on Frame C's weight-3/2 triplet)
- scope: frame: Horava-Witten E_8 -> Spin(10) Kawamura orbifold projection synced with Frame C's B1974 weight-3/2 triplet; object: P_5 = diag(-1, -1, -1, +1, +1) action on 10_H * 16 * 16 Spin(10) invariants and 240-root E_8 Z_5-center grading; reach: single; hypotheses: exact Cl(10) spinor algebra, 240-root E_8 integer lattice arithmetic, and symbolic Jacobi q-series verification
- identifications: I-37 partial Spin(10) side (+P_5 = +1 doublet selection in 10_H; dictionary map from Frame C's weight-3/2 triplet c(tau) to 10_H remains open per B1974)
- definitions: On 10_H = 5 (+) 5bar with Kawamura parity P_5 = diag(-1, -1, -1, +1, +1), +P_5 = +1 selects the 4 electroweak doublet components (6Y = [-3, 3]) and projects B1253's 40 Spin(10)-invariant 10_H * 16 * 16 couplings onto yukawa_40_to_16 (16 SM Yukawa couplings, 0 triplet couplings), whereas -P_5 = +1 keeps minus_P5_triplets = 6 color-triplet states (24 proton-decay couplings). Under Z_5 subset SU(5)_GUT subset E_8, e8_z5_dims records grade dimensions 248 = 48 + 50 + 50 + 50 + 50, confirming both_5H_5barH_perp_dim = [10, 10].
- imports: Horava-Witten E_8 -> Spin(10) embedding and 1 discrete Kawamura parity sign bit (+P_5 = +1)
- premises on main: B1253, B1691, B1742, B1970, B1972, B1974, P-847
- decisive script: relays/x_rem_m48_pa2_verify/rm_c4_i37_kawamura_p885_decisive.py, SHA-256 e29879da85896f49, depends on the standard library, mpmath and sympy, run as python3 relays/x_rem_m48_pa2_verify/rm_c4_i37_kawamura_p885_decisive.py, output SHA-256 670c3b5d6287a992
- decisive lines: 3 lines marked "DECISIVE:", SHA-256 670c3b5d6287a992
- failing control: python3 relays/x_rem_m48_pa2_verify/rm_c4_i37_kawamura_p885_control.py
- second computation: independent of seat fam3-v1-high-01's Spin(10) 40 -> 16 trilinear filter and H1 theta-numerator computation, plus fam3-v1-high-02 disjoint 32x32-Cl(10) referee relays/x_rem_m48_pa2_referee/referee_x_rem_m48_pa2.py; adopts main's B1974 on H2/H3
- already on main?: topic_sweep.py "I-37|B1253|B1974|P-847" on origin/main: B1974 settled shared-triplet uniqueness via X_0(2) valence under P1-P3 and corrected the M_2(Gamma(2)) step; this card refiles the +P_5 = +1 40 -> 16 filter and E_8 SU(5)_perp branching verification in P-885 form per M52
- what would make it fail: kawamura_bits != 1, +P_5 = +1 retaining any color-triplet coupling, or both_5H_5barH_perp_dim differing from [10, 10]
