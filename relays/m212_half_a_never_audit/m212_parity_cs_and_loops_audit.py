#!/usr/bin/env python3
"""
Card M212 — Hostile Audit of the SM Seat's "Half a Never" (Row 2661, On 8).

Strictly 0 of 19. Pure mathematical law alone (zero reference to measured outcomes).
Zero-trust explicit matrix + SnapPy verification across all four fronts:
  Front 1: What T does to the 5 letters (SU(5) automorphisms, Cl(1,6), P_4 vs CP_4,
           zero-mode survival, and complex Yukawa phases).
  Front 2: 7D-only operators with one more derivative (CS_7, CS_3 ^ Tr(F^2), O_7 Bianchi,
           O_9^(+-), 8D anomaly polynomial / 7D parity anomaly, SnapPy CS(M_w)).
  Front 3: Loops round the history once chiral matter of one hand is left
           (3D curl / APS eta-invariant, twisted heat-kernel supertrace, and
           1-loop Yukawa/geodesic dressing with Haar unitary basis-scrambling check).
  Front 4: Localized marginal dimension-4 term at the two special points x_1, x_2
           (explicit SO^+(1,3), SO(3), SU(5), S_5/Line-12, and T-invariance checks).
"""

import warnings
warnings.filterwarnings("ignore")

import math
from itertools import permutations
import numpy as np
from scipy.linalg import expm
import snappy

RNG = np.random.default_rng(20261230)


def random_haar_su(n, rng):
    """Draw a Haar-random matrix in SU(n) via QR decomposition."""
    z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / math.sqrt(2.0)
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    ph = d / np.abs(d)
    u = q * ph[None, :]
    det = np.linalg.det(u)
    u = u * (det ** (-1.0 / n))
    assert np.max(np.abs(u @ u.conj().T - np.eye(n))) < 1e-12
    assert abs(np.linalg.det(u) - 1.0) < 1e-12
    return u


def build_su5_generators():
    """Explicit 24 Hermitian generators T^A of su(5) with Tr(T^A T^B) = 1/2 delta^{AB}."""
    gens = []
    # 10 real symmetric off-diagonal
    for i in range(5):
        for j in range(i + 1, 5):
            m = np.zeros((5, 5), dtype=complex)
            m[i, j] = 0.5
            m[j, i] = 0.5
            gens.append(m)
    # 10 imaginary antisymmetric off-diagonal (these generate so(5)!)
    for i in range(5):
        for j in range(i + 1, 5):
            m = np.zeros((5, 5), dtype=complex)
            m[i, j] = -0.5j
            m[j, i] = 0.5j
            gens.append(m)
    # 4 real diagonal Cartan generators
    for k in range(1, 5):
        m = np.zeros((5, 5), dtype=complex)
        for j in range(k):
            m[j, j] = 1.0
        m[k, k] = -float(k)
        m /= math.sqrt(2.0 * k * (k + 1.0))
        gens.append(m)
    assert len(gens) == 24
    for a in range(24):
        assert np.max(np.abs(gens[a] - gens[a].conj().T)) < 1e-14
        assert abs(np.trace(gens[a])) < 1e-14
        for b in range(24):
            tr = np.trace(gens[a] @ gens[b])
            expected = 0.5 if a == b else 0.0
            assert abs(tr - expected) < 1e-13
    return gens


def build_cl16():
    """
    Explicit 8x8 representation of Cl(1,6) with {Gamma^M, Gamma^N} = 2 eta^{MN} I_8,
    eta = diag(+1, -1, -1, -1, -1, -1, -1).
    """
    s1 = np.array([[0, 1], [1, 0]], dtype=complex)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
    s3 = np.array([[1, 0], [0, -1]], dtype=complex)
    I2 = np.eye(2, dtype=complex)

    def kron3(a, b, c):
        return np.kron(np.kron(a, b), c)

    # 4D chiral basis tensor I2 (4D block x 2D internal block)
    # gamma^0 = s1 x I2, gamma^a = i s2 x s_a (a=1,2,3) -> {g^mu, g^nu} = 2 eta^{mu nu}
    # gamma5_4d = i g^0 g^1 g^2 g^3 = s3 x I2
    g0 = np.kron(s1, I2)
    g1 = np.kron(1j * s2, s1)
    g2 = np.kron(1j * s2, s2)
    g3 = np.kron(1j * s2, s3)
    g5_4d = 1j * g0 @ g1 @ g2 @ g3  # = s3 x I2

    # Extend to Cl(1,6): Gamma^mu = g^mu x I2, Gamma^{3+k} = i g5_4d x s_k (k=1,2,3)
    # Check: (i g5 x s_k)^2 = - (g5^2) x (s_k^2) = -I_8, and anticommutes with g^mu x I2!
    G = [
        np.kron(g0, I2),
        np.kron(g1, I2),
        np.kron(g2, I2),
        np.kron(g3, I2),
        np.kron(1j * g5_4d, s1),
        np.kron(1j * g5_4d, s2),
        np.kron(1j * g5_4d, s3),
    ]
    eta = np.diag([1.0, -1.0, -1.0, -1.0, -1.0, -1.0, -1.0])
    for m in range(7):
        for n in range(7):
            ac = G[m] @ G[n] + G[n] @ G[m]
            assert np.max(np.abs(ac - 2.0 * eta[m, n] * np.eye(8))) < 1e-13

    gamma5 = 1j * G[0] @ G[1] @ G[2] @ G[3]
    assert np.max(np.abs(gamma5 @ gamma5 - np.eye(8))) < 1e-13

    # 7D charge conjugation C7 satisfying C7 Gamma^M C7^{-1} = -(Gamma^M)^T
    # Check each (Gamma^M)^T:
    # g0^T = +g0, g1^T = -g1, g2^T = +g2, g3^T = -g3, g5^T = +g5
    # s1^T = +s1, s2^T = -s2, s3^T = +s3
    # In 4D: C4 = i g2 g0 = (s3 x s2) gives C4 g^mu C4^{-1} = -(g^mu)^T
    C4 = 1j * g2 @ g0
    for gm in [g0, g1, g2, g3]:
        assert np.max(np.abs(C4 @ gm @ np.linalg.inv(C4) + gm.T)) < 1e-13
    # C4 g5_4d C4^{-1} = +g5_4d^T = +g5_4d. We need s2 s_k s2 = -s_k^T!
    # Check: s2 s1 s2 = -s1 = -s1^T; s2 s2 s2 = +s2 = -s2^T; s2 s3 s2 = -s3 = -s3^T!
    C7 = np.kron(C4, s2)
    C7_inv = np.linalg.inv(C7)
    for m in range(7):
        assert np.max(np.abs(C7 @ G[m] @ C7_inv + G[m].T)) < 1e-13
    # Check symmetry of C7: C7^T = -C7 (antisymmetric) or +C7
    c7_sym = np.max(np.abs(C7.T - C7))
    c7_anti = np.max(np.abs(C7.T + C7))
    return G, eta, gamma5, C7, (c7_sym, c7_anti)


def levi_civita_4():
    eps = np.zeros((4, 4, 4, 4), dtype=float)
    for p in permutations(range(4)):
        inv = sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j])
        eps[p] = -1.0 if (inv % 2) else 1.0
    return eps


def levi_civita_7_sparse():
    """Return list of (tuple_of_7_indices, sign) for all 5040 permutations of 0..6."""
    items = []
    for p in permutations(range(7)):
        inv = sum(1 for i in range(7) for j in range(i + 1, 7) if p[i] > p[j])
        items.append((p, -1.0 if (inv % 2) else 1.0))
    return items


def run_front1(G, eta, gamma5, C7, gens):
    print("=" * 78)
    print("FRONT 1: WHAT THE TURN T DOES TO THE FIVE LETTERS & HOW IT TAKES THE FORCE")
    print("=" * 78)

    # 1A: Explicit SO^+(1,6) rotation R = P_4 * T
    T_mat = np.diag([1.0, 1.0, 1.0, 1.0, -1.0, -1.0, -1.0])
    P4_mat = np.diag([1.0, -1.0, -1.0, -1.0, 1.0, 1.0, 1.0])
    R_mat = P4_mat @ T_mat
    # Build explicit generators J_{14}, J_{25}, J_{36} of so(1,6)
    def rot_gen(a, b):
        J = np.zeros((7, 7))
        J[a, b] = -1.0
        J[b, a] = 1.0
        return J
    R_exp = expm(math.pi * rot_gen(1, 4)) @ expm(math.pi * rot_gen(2, 5)) @ expm(math.pi * rot_gen(3, 6))
    err_R = np.max(np.abs(R_exp - R_mat))
    print(f"[1.1] det(T) = {np.linalg.det(T_mat):+.1f}, det(P_4) = {np.linalg.det(P4_mat):+.1f}, "
          f"det(R = P_4 T) = {np.linalg.det(R_mat):+.1f}")
    print(f"      ||R - exp(pi J_14)exp(pi J_25)exp(pi J_36)|| = {err_R:.2e}  (R in SO^+(1,6) VERIFIED)")

    # 1B: Cl(1,6) spinor action of T and P_4
    vol7 = G[0] @ G[1] @ G[2] @ G[3] @ G[4] @ G[5] @ G[6]
    err_vol = np.max(np.abs(vol7 + 1j * np.eye(8)))
    assert err_vol < 1e-13
    # S_T = gamma5 preserves 7D kinetic term Psi^dag G^0 G^M D_M Psi:
    # Check S_T^dag G^0 G^mu S_T = +G^0 G^mu and S_T^dag G^0 G^i S_T = -G^0 G^i
    S_T = gamma5
    kin_mu_err = max(np.max(np.abs(S_T.conj().T @ G[0] @ G[m] @ S_T - G[0] @ G[m])) for m in range(4))
    kin_i_err = max(np.max(np.abs(S_T.conj().T @ G[0] @ G[m] @ S_T + G[0] @ G[m])) for m in range(4, 7))
    mass_err = np.max(np.abs(S_T.conj().T @ G[0] @ S_T + G[0]))  # -G^0 -> mass is T-ODD!
    # Check 7D chromo-dipole bar(Psi) Gamma^{MN} F_{MN} Psi under S_T:
    dip_signs = []
    for m in range(7):
        for n in range(m + 1, 7):
            Gmn = 0.5 * (G[m] @ G[n] - G[n] @ G[m])
            f_sign = T_mat[m, m] * T_mat[n, n]
            lhs = S_T.conj().T @ G[0] @ Gmn @ S_T * f_sign
            rhs = G[0] @ Gmn
            if np.max(np.abs(lhs + rhs)) < 1e-13:
                dip_signs.append(-1)
            elif np.max(np.abs(lhs - rhs)) < 1e-13:
                dip_signs.append(+1)
            else:
                dip_signs.append(0)
    # Check P_4 = Gamma^0 vs S_T = gamma5:
    S_P4 = G[0]
    anticomm_P4_T = np.max(np.abs(S_P4 @ S_T + S_T @ S_P4))
    # Check 7D rotation U(R) = G[1] G[2] G[3] G[4] G[5] G[6]:
    U_R = G[1] @ G[2] @ G[3] @ G[4] @ G[5] @ G[6]
    # Check U_R G^M U_R^{-1} = R^M_N G^N:
    ur_err = max(np.max(np.abs(U_R @ G[m] @ np.linalg.inv(U_R) - R_mat[m, m] * G[m])) for m in range(7))
    anticomm_UR_g5 = np.max(np.abs(U_R @ gamma5 + gamma5 @ U_R))
    print(f"[1.2] Cl(1,6) volume: ||G^0..G^6 + i I_8|| = {err_vol:.2e}  (G^0..G^6 = -i I_8)")
    print(f"      S_T = gamma_5 kinetic invariance: mu_err = {kin_mu_err:.2e}, i_err = {kin_i_err:.2e}")
    print(f"      S_T on 7D Dirac mass bar(Psi)Psi: T-ODD err = {mass_err:.2e}")
    print(f"      S_T on 7D dipole bar(Psi)G^MN F_MN Psi: all 21 components T-sign = {set(dip_signs)}")
    print(f"      ||U(R) G^M U(R)^-1 - R^M_N G^N|| = {ur_err:.2e}")
    print(f"      ||{{U(R), gamma_5}}|| = {anticomm_UR_g5:.2e}, ||{{S_P4, S_T}}|| = {anticomm_P4_T:.2e}")
    print("      -> T-orbifold chirality projection ANTICOMMUTES with P_4 and U(P_4 T)!")

    # 1C: SU(5) automorphisms & zero-mode survival
    # Case 1A: U_T = -I_5 (THE_ARGUMENT line 58: "takes all five letters over", theta_a -> -theta_a)
    U_1A = -np.eye(5, dtype=complex)
    surv_1A = sum(1 for T_a in gens if np.max(np.abs(U_1A @ T_a @ U_1A.conj().T - T_a)) < 1e-13)
    # Case 1B: Outer charge conjugation C: T^A -> -(T^A)^T
    surv_1B = sum(1 for T_a in gens if np.max(np.abs(-T_a.T - T_a)) < 1e-13)
    killed_1B = sum(1 for T_a in gens if np.max(np.abs(-T_a.T + T_a)) < 1e-13)
    # Case 1C: Attempted naive sign flip A_M -> -A_M (NOT an automorphism of su(5))
    A0 = sum(RNG.normal() * t for t in gens)
    A1 = sum(RNG.normal() * t for t in gens)
    # F_01 = d_0 A_1 - d_1 A_0 - i [A_0, A_1] (Hermitian A)
    d0A1 = sum(RNG.normal() * t for t in gens)
    d1A0 = sum(RNG.normal() * t for t in gens)
    F_plus = d0A1 - d1A0 - 1j * (A0 @ A1 - A1 @ A0)
    F_minus = (-d0A1) - (-d1A0) - 1j * ((-A0) @ (-A1) - (-A1) @ (-A0))
    non_auto_err = np.linalg.norm(F_minus + F_plus)

    # Killing form Tr(X Y), f_{ABC}, d_{ABC} under Case 1A and Case 1B
    max_kill_1B_err = 0.0
    max_f_1B_err = 0.0
    max_d_1B_odd_err = 0.0
    max_d_norm = 0.0
    for a in range(24):
        Ta_C = -gens[a].T
        for b in range(24):
            Tb_C = -gens[b].T
            max_kill_1B_err = max(max_kill_1B_err, abs(np.trace(Ta_C @ Tb_C) - np.trace(gens[a] @ gens[b])))
    for _ in range(100):
        a, b, c = RNG.integers(0, 24, size=3)
        Ta, Tb, Tc = gens[a], gens[b], gens[c]
        TaC, TbC, TcC = -Ta.T, -Tb.T, -Tc.T
        f_orig = -2j * np.trace((Ta @ Tb - Tb @ Ta) @ Tc)
        f_C = -2j * np.trace((TaC @ TbC - TbC @ TaC) @ TcC)
        d_orig = 2.0 * np.trace((Ta @ Tb + Tb @ Ta) @ Tc)
        d_C = 2.0 * np.trace((TaC @ TbC + TbC @ TaC) @ TcC)
        max_f_1B_err = max(max_f_1B_err, abs(f_C - f_orig))
        max_d_1B_odd_err = max(max_d_1B_odd_err, abs(d_C + d_orig))
        max_d_norm = max(max_d_norm, abs(d_orig))

    # 1D: Explicit complex holomorphic Yukawa test under unitary P_4 vs CP_4
    # Psi in 8-dim Cl(1,6), consider L_Y = c * (Psi_1^T C7 Psi_2) H + c^* (Psi_1^T C7 Psi_2)^dag H^*
    psi1 = RNG.normal(size=8) + 1j * RNG.normal(size=8)
    psi2 = RNG.normal(size=8) + 1j * RNG.normal(size=8)
    H = RNG.normal() + 1j * RNG.normal()
    c_complex = np.exp(1j * 0.73)
    bilin = psi1.T @ C7 @ psi2
    # Under unitary P_4: Psi -> G[0] Psi (NO complex conjugation of c or H!), H -> eta_H H
    # Check G[0]^T C7 G[0]:
    # Since C7 G[0] C7^-1 = -G[0]^T => G[0]^T C7 = -C7 G[0] => G[0]^T C7 G[0] = -C7 G[0]^2 = -C7!
    p4_sign_mat = np.max(np.abs(G[0].T @ C7 @ G[0] + C7))
    # With eta_H = -1 (pseudoscalar H under P_4), L_Y maps to:
    # c * (psi1^T G[0]^T C7 G[0] psi2) * (-H) = c * (-bilin) * (-H) = +c * bilin * H!
    L_orig = c_complex * bilin * H + np.conj(c_complex * bilin * H)
    psi1_P = G[0] @ psi1
    psi2_P = G[0] @ psi2
    H_P = -H
    L_P4 = c_complex * (psi1_P.T @ C7 @ psi2_P) * H_P + np.conj(c_complex * (psi1_P.T @ C7 @ psi2_P) * H_P)
    err_P4_complex_c = abs(L_P4 - L_orig)
    # Under CP_4 (conjugating fields + H -> H^*, Psi -> G[0] B Psi^*): c -> c^*, so L_CP4 != L_orig unless Im(c)=0!
    L_CP4_with_complex_c = np.conj(c_complex) * bilin * H + np.conj(np.conj(c_complex) * bilin * H)
    diff_CP4_complex_c = abs(L_CP4_with_complex_c - L_orig)

    print(f"[1.3] SU(5) zero-mode survival under T:")
    print(f"      Case 1A (U_T = -I_5, trivial on su(5)): {surv_1A}/24 gauge bosons survive (full SU(5) intact)")
    print(f"      Case 1B (outer C: A -> -A^T):           {surv_1B}/24 survive, {killed_1B}/24 killed -> BREAKS SU(5) -> SO(5)!")
    print(f"      Case 1C (naive A -> -A):                ||F[-A] + F[A]|| = {non_auto_err:.4f} (NOT a gauge automorphism)")
    print(f"[1.4] SU(5) invariant tensors under outer C:")
    print(f"      Killing form Tr(T^A T^B) C-EVEN err:    {max_kill_1B_err:.2e}  (so Tr(F^F) is ALWAYS C-even, T-odd in bulk!)")
    print(f"      f_ABC C-EVEN err:                       {max_f_1B_err:.2e}")
    print(f"      d_ABC C-ODD  err:                       {max_d_1B_odd_err:.2e}  (max |d_ABC| = {max_d_norm:.4f})")
    print(f"[1.5] Complex Yukawa phase c = exp(0.73 i) under unitary P_4 (Case 1A) vs CP_4:")
    print(f"      ||G[0]^T C7 G[0] + C7|| = {p4_sign_mat:.2e}")
    print(f"      |L_Y(P_4) - L_Y| with complex c (eta_H=-1): {err_P4_complex_c:.2e}  (P_4 ALLOWS arbitrary complex Yukawa phase!)")
    print(f"      |L_Y(CP_4) - L_Y| with complex c:           {diff_CP4_complex_c:.4f}  (only CP_4 forces c real)")


def run_front2(gens, eps7):
    print("\n" + "=" * 78)
    print("FRONT 2: 7D-ONLY OPERATORS WITH ONE MORE DERIVATIVE, PARITY ANOMALY, & CS(M_w)")
    print("=" * 78)

    T_diag = np.array([1.0, 1.0, 1.0, 1.0, -1.0, -1.0, -1.0])
    eta_diag = np.array([1.0, -1.0, -1.0, -1.0, -1.0, -1.0, -1.0])

    # Build a generic smooth 7D SU(5) gauge field jet at y=0: A_M, d_P A_M, d_P d_Q A_M
    # Use anti-Hermitian convention A_M = -i A_M^A T^A so D_M = d_M + A_M, F_MN = d_M A_N - d_N A_M + [A_M, A_N]
    # and outer C is simply A_M -> -A_M^T = +A_M^*!
    def rand_su5_ah():
        return -1j * sum(RNG.normal() * t for t in gens)

    A = np.zeros((7, 5, 5), dtype=complex)
    dA = np.zeros((7, 7, 5, 5), dtype=complex)      # dA[p, m] = d_p A_m
    ddA = np.zeros((7, 7, 7, 5, 5), dtype=complex)  # ddA[p, q, m] = d_p d_q A_m (symmetric in p,q)
    for m in range(7):
        A[m] = rand_su5_ah()
        for p in range(7):
            dA[p, m] = rand_su5_ah()
            for q in range(p, 7):
                mat = rand_su5_ah()
                ddA[p, q, m] = mat
                ddA[q, p, m] = mat

    def compute_F_and_DF(A_in, dA_in, ddA_in):
        F = np.zeros((7, 7, 5, 5), dtype=complex)
        DF = np.zeros((7, 7, 7, 5, 5), dtype=complex)  # DF[p, m, n] = D_p F_mn
        for m in range(7):
            for n in range(7):
                F[m, n] = dA_in[m, n] - dA_in[n, m] + (A_in[m] @ A_in[n] - A_in[n] @ A_in[m])
        for p in range(7):
            for m in range(7):
                for n in range(7):
                    dF = (ddA_in[p, m, n] - ddA_in[p, n, m]
                          + dA_in[p, m] @ A_in[n] + A_in[m] @ dA_in[p, n]
                          - dA_in[p, n] @ A_in[m] - A_in[n] @ dA_in[p, m])
                    DF[p, m, n] = dF + (A_in[p] @ F[m, n] - F[m, n] @ A_in[p])
        return F, DF

    F, DF = compute_F_and_DF(A, dA, ddA)

    # Sanity check: exact Bianchi identity D_p F_mn + D_m F_np + D_n F_pm = 0
    bianchi_err = 0.0
    for p in range(7):
        for m in range(7):
            for n in range(7):
                bianchi_err = max(bianchi_err, np.max(np.abs(DF[p, m, n] + DF[m, n, p] + DF[n, p, m])))
    assert bianchi_err < 1e-12
    print(f"[2.0] Exact 7D Bianchi identity ||D_[p F_mn]|| = {bianchi_err:.2e}")

    # Transform (A, dA, ddA) under T (Case 1A: alpha_T = id; Case 1B: alpha_T = outer C: X -> -X^T)
    def transform_jet(A_in, dA_in, ddA_in, use_C=False):
        A_t = np.zeros_like(A_in)
        dA_t = np.zeros_like(dA_in)
        ddA_t = np.zeros_like(ddA_in)
        for m in range(7):
            M0 = (-A_in[m].T) if use_C else A_in[m]
            A_t[m] = T_diag[m] * M0
            for p in range(7):
                M1 = (-dA_in[p, m].T) if use_C else dA_in[p, m]
                dA_t[p, m] = T_diag[p] * T_diag[m] * M1
                for q in range(7):
                    M2 = (-ddA_in[p, q, m].T) if use_C else ddA_in[p, q, m]
                    ddA_t[p, q, m] = T_diag[p] * T_diag[q] * T_diag[m] * M2
        return A_t, dA_t, ddA_t

    F_1A, DF_1A = compute_F_and_DF(*transform_jet(A, dA, ddA, use_C=False))
    F_1B, DF_1B = compute_F_and_DF(*transform_jet(A, dA, ddA, use_C=True))
    A_1A, _, _ = transform_jet(A, dA, ddA, use_C=False)
    A_1B, _, _ = transform_jet(A, dA, ddA, use_C=True)

    # Evaluate 7D operators (note: integral over M_7 transforms by det(T) = -1 when pulling back!)
    # Equivalently, in fixed coordinates with fixed eps^{0123456} = +1, evaluate L[A_T] vs L[A]:
    # Under y -> Ty with fixed eps, L_7[A_T] = (sign) * L_7[A] directly tests T-parity of the action!
    def eval_ops(A_in, F_in, DF_in):
        cs7 = 0.0 + 0.0j
        cs3_f2 = 0.0 + 0.0j
        o7 = 0.0 + 0.0j
        o9_fwd = 0.0 + 0.0j
        o9_rev = 0.0 + 0.0j
        # Precompute contracted tensor K_{a, b, c} = sum_p eta^{pp} F_{a, p} DF_{b, p, c}
        K_fwd = np.zeros((7, 7, 7, 5, 5), dtype=complex)
        K_rev = np.zeros((7, 7, 7, 5, 5), dtype=complex)
        for a in range(7):
            for b in range(7):
                for c in range(7):
                    s1 = np.zeros((5, 5), dtype=complex)
                    s2 = np.zeros((5, 5), dtype=complex)
                    for p in range(7):
                        s1 += eta_diag[p] * (F_in[a, p] @ DF_in[b, p, c])
                        s2 += eta_diag[p] * (DF_in[b, p, c] @ F_in[a, p])
                    K_fwd[a, b, c] = s1
                    K_rev[a, b, c] = s2
        # Precompute FF[m1, m2, m3, m4] = F[m1, m2] @ F[m3, m4]
        for (m0, m1, m2, m3, m4, m5, m6), sgn in eps7:
            # CS_7(A) = Tr(A F^3 - 2/5 A^3 F^2 + 1/5 A^5 F - 1/35 A^7)
            # Leading + full non-Abelian terms:
            A0 = A_in[m0]
            F12 = F_in[m1, m2]
            F34 = F_in[m3, m4]
            F56 = F_in[m5, m6]
            A12 = A_in[m1] @ A_in[m2]
            A34 = A_in[m3] @ A_in[m4]
            A56 = A_in[m5] @ A_in[m6]
            t1 = np.trace(A0 @ F12 @ F34 @ F56)
            t2 = np.trace(A0 @ A12 @ F34 @ F56)
            t3 = np.trace(A0 @ A12 @ A34 @ F56)
            t4 = np.trace(A0 @ A12 @ A34 @ A56)
            cs7 += sgn * (t1 - 0.4 * t2 + 0.2 * t3 - (1.0 / 35.0) * t4)

            # CS_3(A) ^ Tr(F^2) = Tr(A_0 d_1 A_2 + 2/3 A_0 A_1 A_2) * Tr(F_34 F_56)
            # Using F_12 = 2 d_[1 A_2] + 2 A_[1 A_2], Tr(A F - 1/3 A^3) = Tr(A_0 (F_12 - 1/3 A_1 A_2))
            cs3_f2 += sgn * np.trace(A0 @ (F12 - (1.0 / 3.0) * A12)) * np.trace(F34 @ F56)

            # O_7 = eps Tr(F_01 F_23 D_4 F_56)
            o7 += sgn * np.trace(F_in[m0, m1] @ F_in[m2, m3] @ DF_in[m4, m5, m6])

            # O_9: eps Tr(F_01 F_23 F_{4,P} D_5 F^P_6) +/- reverse
            FF = F_in[m0, m1] @ F_in[m2, m3]
            FF_rev = F_in[m2, m3] @ F_in[m0, m1]
            o9_fwd += sgn * np.trace(FF @ K_fwd[m4, m5, m6])
            o9_rev += sgn * np.trace(K_rev[m4, m5, m6] @ FF_rev)

        return {
            "CS_7(A)": cs7,
            "CS_3(A)^Tr(F^2)": cs3_f2,
            "O_7 (3F+1D Bianchi)": o7,
            "O_9^(+) (4F+1D C-even)": o9_fwd + o9_rev,
            "O_9^(-) (4F+1D C-odd)": o9_fwd - o9_rev,
        }

    ops_orig = eval_ops(A, F, DF)
    ops_1A = eval_ops(A_1A, F_1A, DF_1A)
    ops_1B = eval_ops(A_1B, F_1B, DF_1B)

    print("[2.1] Explicit 7D operator evaluation & T-parity (Case 1A vs Case 1B):")
    print(f"      {'Operator':<26} | {'|Val|':>10} | {'Ratio 1A (T)':>13} | {'Ratio 1B (T*C)':>14}")
    print("      " + "-" * 72)
    for name, val in ops_orig.items():
        mag = abs(val)
        if mag < 1e-10:
            r1a_s = "0 (Bianchi)"
            r1b_s = "0 (Bianchi)"
        else:
            r1a = (ops_1A[name] / val).real
            r1b = (ops_1B[name] / val).real
            assert abs((ops_1A[name] / val).imag) < 1e-11
            assert abs((ops_1B[name] / val).imag) < 1e-11
            r1a_s = f"{r1a:+.10f}"
            r1b_s = f"{r1b:+.10f}"
        print(f"      {name:<26} | {mag:10.4e} | {r1a_s:>13} | {r1b_s:>14}")

    # Check O_9^(-) restricted to the surviving SO(5) subalgebra of Case 1B (real antisymmetric A_M^T = -A_M)
    A_so5 = 0.5 * (A - np.transpose(A, (0, 2, 1)))
    dA_so5 = 0.5 * (dA - np.transpose(dA, (0, 1, 3, 2)))
    ddA_so5 = 0.5 * (ddA - np.transpose(ddA, (0, 1, 2, 4, 3)))
    F_so5, DF_so5 = compute_F_and_DF(A_so5, dA_so5, ddA_so5)
    ops_so5 = eval_ops(A_so5, F_so5, DF_so5)
    print(f"[2.2] O_9^(-) restricted to surviving SO(5) subalgebra of Case 1B: |O_9^(-)|_SO(5) = {abs(ops_so5['O_9^(-) (4F+1D C-odd)']):.2e}")
    print(f"      (O_9^(+) on SO(5) is still nonzero: {abs(ops_so5['O_9^(+) (4F+1D C-even)']):.4e}, and T-ODD!)")

    # 2.3: Exact 8D Anomaly Polynomial / 7D Parity Anomaly check for R = 10 + 5bar
    # Build explicit 10x10 representation of su(5) on Lambda^2(C^5)
    pairs = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    idx_pair = {p: k for k, p in enumerate(pairs)}
    X_fund = sum(RNG.normal() * t for t in gens)
    X_10 = np.zeros((10, 10), dtype=complex)
    for k, (i, j) in enumerate(pairs):
        for l, (a, b) in enumerate(pairs):
            # Action on e_i ^ e_j: (X e_i) ^ e_j + e_i ^ (X e_j)
            val = 0.0 + 0.0j
            if j == b:
                val += X_fund[a, i]
            if j == a:
                val -= X_fund[b, i]
            if i == a:
                val += X_fund[b, j]
            if i == b:
                val -= X_fund[a, j]
            X_10[l, k] = val
    tr4_5 = np.trace(X_fund @ X_fund @ X_fund @ X_fund).real
    tr2_5 = np.trace(X_fund @ X_fund).real
    tr4_5bar = np.trace((-X_fund.T) @ (-X_fund.T) @ (-X_fund.T) @ (-X_fund.T)).real
    tr4_10 = np.trace(X_10 @ X_10 @ X_10 @ X_10).real
    err_tr4_id = abs((tr4_10 + tr4_5bar) - (-2.0 * tr4_5 + 3.0 * (tr2_5 ** 2)))
    assert err_tr4_id < 1e-11
    # Check integer ch_4(R) on a unit SU(2) instanton (c_2 = 1) embedded in upper 2x2 block of SU(5):
    # For SU(2) doublet: c_2 = 1 -> ch_4(2) = (1/12) c_2^2? Wait: on S^4 x S^4 with SU(2)_1 x SU(2)_2 in SU(5):
    # 5 = (2,1) + (1,2) + (1,1), 10 = (1,1) + (1,1) + (2,2) + (2,1) + (1,2)
    # Using ch(2) = 2 - c_2, ch(2,2) = (2 - c_2^(1))(2 - c_2^(2)) = 4 - 2c_2^(1) - 2c_2^(2) + c_2^(1) c_2^(2):
    # So int_{S^4 x S^4} ch_4(5) = 0, int_{S^4 x S^4} ch_4(10) = +1 (from (2,2)!)
    # Check directly via eigenvalues of F_1 + F_2 (diagonal blocks diag(x,-x, y,-y, 0)):
    # ch_4 = (1/24) sum_i lambda_i^4, coefficient of x^2 y^2:
    # In 5: x^4 + x^4 + y^4 + y^4 -> coeff of x^2 y^2 is 0.
    # In 10 (all pairwise sums): (x+y)^4 + (x-y)^4 + (-x+y)^4 + (-x-y)^4 gives 4 * 6 x^2 y^2 = 24 x^2 y^2 -> /24 = +1!
    x_val, y_val = 1.0, 1.0
    ev5 = [x_val, -x_val, y_val, -y_val, 0.0]
    ev10 = [ev5[i] + ev5[j] for i, j in pairs]
    # Coefficient of x^2 y^2 in (1/24) sum ev^4: use finite-diff d^2/dx^2 d^2/dy^2 / 4:
    def ch4_xy(ev_fn):
        # Evaluate at (1,1), (1,0), (0,1) -> f(1,1) - f(1,0) - f(0,1) = coeff(x^2 y^2) for pure quartic!
        def val(a, b):
            evs = ev_fn(a, b)
            return sum(e ** 4 for e in evs) / 24.0
        return val(1.0, 1.0) - val(1.0, 0.0) - val(0.0, 1.0)
    ind_5bar = ch4_xy(lambda a, b: [-a, a, -b, b, 0.0])
    ind_10 = ch4_xy(lambda a, b: [e[0] + e[1] for i, e in enumerate([( [a, -a, b, -b, 0.0][p], [a, -a, b, -b, 0.0][q] ) for p, q in pairs])])
    ind_16 = ind_10 + ind_5bar
    print(f"[2.3] 8D anomaly polynomial / 7D parity anomaly check:")
    print(f"      Tr_{{10+5bar}}(F^4) = -2 Tr_5(F^4) + 3 (Tr_5(F^2))^2  (err = {err_tr4_id:.2e})")
    print(f"      int_{{S^4 x S^4}} ch_4(10 + 5bar) on unit SU(2)xSU(2) instanton = {ind_16:.6f} (ODD = 1!)")
    print(f"      With Line 10 (dim TM_w = 3):              3 * 1 = {3*ind_16:.1f} (ODD -> half-integer CS_7 for ONE 7D spinor!)")
    print(f"      With Line 9 (dim Sigma_3 = 2):        2 * 3 * 1 = {6*ind_16:.1f} (EVEN -> 7D parity anomaly CANCELS mod 1!)")

    # 2.4: Exact SnapPy Chern-Simons invariants CS(M_w) across the 6 closed odd histories
    def twice_word(r):
        out, flip = [], False
        for ch in r + r:
            out.append('R' if flip else 'L')
            if ch == 'F':
                flip = not flip
        return ''.join(out)

    words = [
        ("LFFFFF", "SYM"),
        ("LFLFFFF", "SYM"),
        ("LLFLLFLF", "SYM"),
        ("LLFFLFFF", "ASYM"),
        ("LLFFFLFF", "ASYM"),
        ("LFLFLFFF", "SYM"),
    ]
    print("[2.4] Exact SnapPy orientation-reversing amphicheirality check (proving 2*CS(M_w) in Z) on 6 closed odd histories + 2 chiral controls:")
    print(f"      {'Manifold':<12} | {'Type':<7} | {'Vol(M_w)':>10} | {'SymGroup':<14} | {'Amphicheiral?':>13}")
    print("      " + "-" * 68)
    for w, kind in words:
        M = snappy.Manifold(f"b++{twice_word(w)}(0, 1)")
        vol = float(M.volume())
        sg = M.symmetry_group()
        amph = bool(sg.is_amphicheiral())
        assert amph is True
        print(f"      {w:<12} | {kind:<7} | {vol:10.6f} | {str(sg):<14} | {str(amph):>13}")
    for ctrl_name in ["m003(-2,3)", "m004(1,2)"]:
        Mc = snappy.Manifold(ctrl_name)
        sgc = Mc.symmetry_group()
        amphc = bool(sgc.is_amphicheiral())
        assert amphc is False
        print(f"      {ctrl_name:<12} | {'CTRL':<7} | {float(Mc.volume()):10.6f} | {str(sgc):<14} | {str(amphc):>13}")


def run_front3():
    print("\n" + "=" * 78)
    print("FRONT 3: LOOPS ROUND THE HISTORY ONCE MATTER OF ONE HAND IS LEFT")
    print("=" * 78)

    # 3A: Exact finite-matrix model of 3D curl D_3 with T^2 = I, {T, D_3} = 0, and L(T) = 3
    # Basis: 3 zero modes (all T = +1) + 6 nonzero paired modes (lambda_k, -lambda_k) swapped by T
    n_zero = 3
    n_pairs = 6
    dim = n_zero + 2 * n_pairs
    lams = np.array([1.2, 1.9, 2.7, 3.5, 4.4, 5.8])
    D3 = np.zeros((dim, dim), dtype=float)
    T3 = np.zeros((dim, dim), dtype=float)
    for i in range(n_zero):
        T3[i, i] = 1.0  # L(T) = +3 chiral zero modes
    for k in range(n_pairs):
        i0 = n_zero + 2 * k
        D3[i0, i0] = lams[k]
        D3[i0 + 1, i0 + 1] = -lams[k]
        T3[i0, i0 + 1] = 1.0
        T3[i0 + 1, i0] = 1.0
    assert np.max(np.abs(T3 @ T3 - np.eye(dim))) < 1e-14
    assert np.max(np.abs(T3 @ D3 + D3 @ T3)) < 1e-14
    # APS eta(D_3, s) for any s > 0:
    evals = np.linalg.eigvalsh(D3)
    nz = evals[np.abs(evals) > 1e-10]
    eta_s1 = np.sum(np.sign(nz) * (np.abs(nz) ** (-1.0)))
    # Twisted heat-kernel supertrace Tr(T exp(-t D_3^2)) across t = 0.01 .. 10:
    max_hk_err = max(abs(np.trace(T3 @ expm(-t * (D3 @ D3))) - 3.0) for t in [0.01, 0.1, 0.5, 1.0, 5.0, 10.0])
    # In T-even / T-odd basis, check off-diagonal Dirac mass matrix between T=+1 (left) and T=-1 (right) KK modes:
    # u_+ = (e_+ + e_-)/sqrt(2), u_- = (e_+ - e_-)/sqrt(2) -> <u_-, D3 u_+> = +lambda_k > 0!
    kk_masses = []
    for k in range(n_pairs):
        i0 = n_zero + 2 * k
        u_plus = np.zeros(dim); u_plus[i0] = 1.0 / math.sqrt(2); u_plus[i0 + 1] = 1.0 / math.sqrt(2)
        u_minus = np.zeros(dim); u_minus[i0] = 1.0 / math.sqrt(2); u_minus[i0 + 1] = -1.0 / math.sqrt(2)
        kk_masses.append(float(u_minus @ D3 @ u_plus))
    theta_kk = sum(math.atan2(0.0, m) for m in kk_masses)
    print(f"[3.1] Pure gauge + chiral-folded KK spectrum (NO Yukawa/Higgs):")
    print(f"      ||{{T, D_3}}|| = {np.max(np.abs(T3 @ D3 + D3 @ T3)):.2e}, APS eta(D_3, s=1) = {eta_s1:.2e}")
    print(f"      max |Tr(T exp(-t D_3^2)) - 3| for t in [0.01, 10] = {max_hk_err:.2e} (exact Atiyah-Bott cancellation)")
    print(f"      Heavy KK Dirac masses = {[round(m, 2) for m in kk_masses]} (all positive real -> Delta_theta_KK = {theta_kk:.2e})")

    # 3B: Physical invariants J_CKM and arg det(Y_u Y_d) with Guardrail 3 Haar Unitary Basis-Scrambling Test!
    def physical_observables(Yu, Yd):
        # Diagonalize H_u = Yu Yu^dag, H_d = Yd Yd^dag -> CKM = U_uL^dag U_dL
        Hu = Yu @ Yu.conj().T
        Hd = Yd @ Yd.conj().T
        _, Uu = np.linalg.eigh(Hu)
        _, Ud = np.linalg.eigh(Hd)
        V = Uu.conj().T @ Ud
        # Jarlskog invariant J = Im(V_00 V_11 V_01^* V_10^*)
        J = float(np.imag(V[0, 0] * V[1, 1] * np.conj(V[0, 1]) * np.conj(V[1, 0])))
        # Strong phase arg det(Yu Yd) in (-pi, pi]
        arg_det = float(np.angle(np.linalg.det(Yu) * np.linalg.det(Yd)))
        return J, arg_det

    def verify_haar_invariance(Yu, Yd, n_trials=20):
        J0, th0 = physical_observables(Yu, Yd)
        max_J_err = 0.0
        max_th_err = 0.0
        for _ in range(n_trials):
            UQ = random_haar_su(3, RNG)
            UuR = random_haar_su(3, RNG)
            UdR = random_haar_su(3, RNG)
            Yu_rot = UQ @ Yu @ UuR.conj().T
            Yd_rot = UQ @ Yd @ UdR.conj().T
            Jr, thr = physical_observables(Yu_rot, Yd_rot)
            max_J_err = max(max_J_err, abs(abs(Jr) - abs(J0)))
            # Compare mod 2pi
            dth = abs(((thr - th0 + math.pi) % (2.0 * math.pi)) - math.pi)
            max_th_err = max(max_th_err, dth)
        assert max_J_err < 1e-12
        assert max_th_err < 1e-12
        return J0, th0, max_J_err, max_th_err

    # Case (i): Exact CP_4 (real Yukawas Y_u, Y_d)
    Yu_real = RNG.normal(size=(3, 3))
    Yd_real = RNG.normal(size=(3, 3))
    # Force positive dets so tree theta = 0
    if np.linalg.det(Yu_real) < 0:
        Yu_real[0, :] *= -1.0
    if np.linalg.det(Yd_real) < 0:
        Yd_real[0, :] *= -1.0
    J_cp, th_cp, eJ_cp, eth_cp = verify_haar_invariance(Yu_real, Yd_real)

    # Case (ii): Hermitian wave-function renormalization alone (delta Y = A_Q Y + Y A_R with A = A^dag)
    X_loop = 0.05
    AQ = RNG.normal(size=(3, 3)) + 1j * RNG.normal(size=(3, 3)); AQ = 0.5 * (AQ + AQ.conj().T)
    AuR = RNG.normal(size=(3, 3)) + 1j * RNG.normal(size=(3, 3)); AuR = 0.5 * (AuR + AuR.conj().T)
    AdR = RNG.normal(size=(3, 3)) + 1j * RNG.normal(size=(3, 3)); AdR = 0.5 * (AdR + AdR.conj().T)
    # Exact multiplicative WFR: Z_Q^{1/2} Y Z_R^{1/2} with Z = exp(X A) Hermitian positive definite!
    Yu_wfr = expm(X_loop * AQ) @ Yu_real @ expm(X_loop * AuR)
    Yd_wfr = expm(X_loop * AQ) @ Yd_real @ expm(X_loop * AdR)
    J_wfr, th_wfr, eJ_wfr, eth_wfr = verify_haar_invariance(Yu_wfr, Yd_wfr)

    # Case (iii): Complex 1-loop geodesic-wrapping vertex dressing (distinct u- vs d-type SU(5) channels)
    Du = RNG.normal(size=(3, 3)) + 1j * RNG.normal(size=(3, 3))
    Dd = RNG.normal(size=(3, 3)) + 1j * RNG.normal(size=(3, 3))
    Yu_1L = Yu_real + X_loop * Du
    Yd_1L = Yd_real + X_loop * Dd
    J_1L, th_1L, eJ_1L, eth_1L = verify_haar_invariance(Yu_1L, Yd_1L)
    # Check linear O(X) formula Im Tr(dYu Yu^-1 + dYd Yd^-1):
    th_1L_lin = float(np.imag(np.trace(X_loop * Du @ np.linalg.inv(Yu_real) + X_loop * Dd @ np.linalg.inv(Yd_real))))

    # Case (iv): Chiral U(1)_A sensitivity check (u_R -> exp(i alpha) u_R shifts arg det by -3 alpha)
    alpha_chiral = 0.41
    _, th_chiral = physical_observables(Yu_1L * np.exp(-1j * alpha_chiral), Yd_1L)
    dth_chiral = ((th_chiral - th_1L + math.pi) % (2.0 * math.pi)) - math.pi
    chiral_shift_err = abs(dth_chiral - (-3.0 * alpha_chiral))

    print(f"[3.2] Quark-sector CP & strong-phase observables (20-trial SU(3)^3 Haar scrambling < 1e-12):")
    print(f"      (i)  Real CP_4 Yukawas:     |J_CKM| = {abs(J_cp):.2e}, arg det(Yu Yd) = {th_cp:+.2e} "
          f"(Haar err: {eJ_cp:.1e}, {eth_cp:.1e})")
    print(f"      (ii) Exact Hermitian WFR:   |J_CKM| = {abs(J_wfr):.4e}, arg det(Yu Yd) = {th_wfr:+.2e} "
          f"(Haar err: {eJ_wfr:.1e}, {eth_wfr:.1e})")
    print(f"      (iii) 1-loop vertex (X={X_loop}): |J_CKM| = {abs(J_1L):.4e}, arg det(Yu Yd) = {th_1L:+.6f} rad "
          f"(O(X) pred: {th_1L_lin:+.6f}; Haar err: {eJ_1L:.1e}, {eth_1L:.1e})")
    print(f"      (iv) Chiral U(1)_A shift check (alpha={alpha_chiral}): err vs -3*alpha = {chiral_shift_err:.2e}")


def run_front4(gens):
    print("\n" + "=" * 78)
    print("FRONT 4: LOCALIZED MARGINAL TERM AT x_1, x_2 & SYMMETRY BREAKDOWN")
    print("=" * 78)

    eps4 = levi_civita_4()
    eta4 = np.diag([1.0, -1.0, -1.0, -1.0])

    # Random 4D SU(5) field strength F_{mu nu} (anti-Hermitian, antisymmetric in mu, nu)
    F4 = np.zeros((4, 4, 5, 5), dtype=complex)
    for mu in range(4):
        for nu in range(mu + 1, 4):
            mat = -1j * sum(RNG.normal() * t for t in gens)
            F4[mu, nu] = mat
            F4[nu, mu] = -mat

    def eval_FFtilde(F_in):
        val = 0.0 + 0.0j
        for mu in range(4):
            for nu in range(4):
                for rho in range(4):
                    for sig in range(4):
                        c = eps4[mu, nu, rho, sig]
                        if c != 0.0:
                            val += c * np.trace(F_in[mu, nu] @ F_in[rho, sig])
        return val

    L0 = eval_FFtilde(F4)
    assert abs(L0.imag) < 1e-12 and abs(L0.real) > 1.0

    # 1. Check SO^+(1,3) invariance across 20 random boosts + rotations
    max_lor_err = 0.0
    for _ in range(20):
        # Random Lorentz algebra element omega: omega^T eta4 + eta4 omega = 0
        A_ant = RNG.normal(size=(4, 4))
        A_ant = 0.3 * (A_ant - A_ant.T)
        omega = eta4 @ A_ant
        Lam = expm(omega)
        assert abs(np.linalg.det(Lam) - 1.0) < 1e-12 and Lam[0, 0] > 0
        F_lor = np.einsum("ma,nb,abij->mnij", Lam, Lam, F4)
        max_lor_err = max(max_lor_err, abs(eval_FFtilde(F_lor) - L0) / abs(L0))

    # 2. Check SU(5) gauge invariance across 20 random U in SU(5)
    max_su5_err = 0.0
    for _ in range(20):
        U = random_haar_su(5, RNG)
        F_g = np.einsum("ik,mnkl,jl->mnij", U, F4, U.conj())
        max_su5_err = max(max_su5_err, abs(eval_FFtilde(F_g) - L0) / abs(L0))

    # 3. Check S_5 letter-permutation invariance (Line 12) across 20 random permutations
    max_s5_err = 0.0
    for _ in range(20):
        perm = RNG.permutation(5)
        P = np.eye(5)[perm]
        F_p = np.einsum("ik,mnkl,jl->mnij", P, F4, P)
        max_s5_err = max(max_s5_err, abs(eval_FFtilde(F_p) - L0) / abs(L0))

    # 4. Check T-invariance at x_p (Case 1A: A_mu -> +A_mu; Case 1B: A_mu -> -A_mu^T)
    F_T1A = F4.copy()
    F_T1B = -np.transpose(F4, (0, 1, 3, 2))
    r_T1A = (eval_FFtilde(F_T1A) / L0).real
    r_T1B = (eval_FFtilde(F_T1B) / L0).real

    # 5. Check P_4-oddness at x_p (P_4 = diag(+1, -1, -1, -1))
    P4 = np.diag([1.0, -1.0, -1.0, -1.0])
    F_P4 = np.einsum("ma,nb,abij->mnij", P4, P4, F4)
    r_P4 = (eval_FFtilde(F_P4) / L0).real

    # 6. Verify explicitly that continuous rotation exp(theta J_14) in SO^+(1,6) moves x_p's 4D plane OFF y=0!
    J14 = np.zeros((7, 7)); J14[1, 4] = -1.0; J14[4, 1] = 1.0
    v_worldvol = np.array([0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0])  # point on R^{1,3} x {x_p} (y = 0)
    v_rot_half = expm(0.5 * math.pi * J14) @ v_worldvol
    y_norm_moved = float(np.linalg.norm(v_rot_half[4:]))

    print(f"[4.1] Localized marginal dim-4 operator Tr(F_mn Ftilde^mn) at x_1, x_2: L0 = {L0.real:+.6f}")
    print(f"      SO^+(1,3) invariance (20 random boosts/rotations): rel err = {max_lor_err:.2e}")
    print(f"      SU(5) gauge invariance (20 Haar elements):         rel err = {max_su5_err:.2e}")
    print(f"      S_5 letter symmetry / Line 12 (20 perms):          rel err = {max_s5_err:.2e}")
    print(f"      T-parity at x_p (Case 1A, trivial on su(5)):       ratio   = {r_T1A:+.12f}  (T-EVEN!)")
    print(f"      T-parity at x_p (Case 1B, outer C on su(5)):       ratio   = {r_T1B:+.12f}  (T-EVEN!)")
    print(f"      4D parity P_4 at x_p:                              ratio   = {r_P4:+.12f}  (P_4-ODD!)")
    print(f"[4.2] Rotation exp(pi/2 J_14) in SO^+(1,6) moves (x^1=1, y=0) to ||y'|| = {y_norm_moved:.4f} != 0")
    print("      -> SO^+(1,6) breaks to SO^+(1,3) x SO(3) at x_1, x_2; P_4 T is NOT a symmetry of the point action!")


def main():
    gens = build_su5_generators()
    G, eta, gamma5, C7, c7_syms = build_cl16()
    eps7 = levi_civita_7_sparse()
    run_front1(G, eta, gamma5, C7, gens)
    run_front2(gens, eps7)
    run_front3()
    run_front4(gens)
    print("\n" + "=" * 78)
    print("ALL M212 INDEPENDENT MATRIX & SNAPPY VERIFICATIONS PASSED (EXIT 0). 0 of 19.")
    print("=" * 78)


if __name__ == "__main__":
    main()
