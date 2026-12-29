#!/usr/bin/env python3
"""
Card M192 (Strict, 0 of 19):
Independent algebraic & matrix-rank verification of:
  1. SU(5) gauge-kinetic operator ranks (local vs H_5 VEV vs Sigma_24 vs non-local W)
     and 1-loop Casimir asymmetry C_2(10) = 18/5 vs C_2(5-bar) = 12/5.
  2. Exact parameter-count Jacobian rank for Plain SU(5) (Rule b: 5 before running / 4 with running)
     and Rule (a) (0 of 19).
  3. Exact test of the B2126 Long Relation P_l(k1)/P_m(k1) == P_l(k2)/P_m(k2) under every
     premise and counterterm (baseline exact, M89 brane kinetic z_10 != z_5bar, asymmetric
     derivative Yukawas, Plain SU(5) dim-5 Sigma_24, and rank-2 y_c).

Strictly 0 of 19 (random synthetic numbers only; zero measured SM values).
"""

import numpy as np
from scipy.linalg import sqrtm

np.set_printoptions(precision=6, suppress=True)


# =============================================================================
# 1. Gauge-Kinetic Operator Ranks & SU(5) Casimirs
# =============================================================================

def test_gauge_kinetic_ranks():
    print("=" * 80)
    print("1. GAUGE-KINETIC OPERATOR RANKS & 1-LOOP CASIMIRS (SU(5) -> 3+2+1)")
    print("=" * 80)

    # Construct explicit 5x5 fundamental generators of SU(3), SU(2), U(1)_Y in SU(5)
    # normalized to Tr(T_a T_b) = (1/2) delta_ab
    T_su3 = []
    # 8 Gell-Mann matrices embedded in top-left 3x3
    gm = [
        np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]], dtype=complex),
        np.array([[0, -1j, 0], [1j, 0, 0], [0, 0, 0]], dtype=complex),
        np.array([[1, 0, 0], [0, -1, 0], [0, 0, 0]], dtype=complex),
        np.array([[0, 0, 1], [0, 0, 0], [1, 0, 0]], dtype=complex),
        np.array([[0, 0, -1j], [0, 0, 0], [1j, 0, 0]], dtype=complex),
        np.array([[0, 0, 0], [0, 0, 1], [0, 1, 0]], dtype=complex),
        np.array([[0, 0, 0], [0, 0, -1j], [0, 1j, 0]], dtype=complex),
        np.array([[1, 0, 0], [0, 1, 0], [0, 0, -2]], dtype=complex) / np.sqrt(3.0),
    ]
    for m in gm:
        G = np.zeros((5, 5), dtype=complex)
        G[:3, :3] = 0.5 * m
        T_su3.append(G)

    T_su2 = []
    paulis = [
        np.array([[0, 1], [1, 0]], dtype=complex),
        np.array([[0, -1j], [1j, 0]], dtype=complex),
        np.array([[1, 0], [0, -1]], dtype=complex),
    ]
    for p in paulis:
        G = np.zeros((5, 5), dtype=complex)
        G[3:, 3:] = 0.5 * p
        T_su2.append(G)

    # U(1)_Y normalized to Tr(Y^2) = 1/2: sqrt(3/5) * diag(-1/3, -1/3, -1/3, 1/2, 1/2) * sqrt(1/...) -> check norm!
    # Tr(diag(1/3,1/3,1/3,-1/2,-1/2)^2) = 1/3 + 1/2 = 5/6 -> multiply by sqrt(3/5) gives Tr = 1/2!
    T_u1 = [np.sqrt(3.0 / 5.0) * np.diag([-1.0/3, -1.0/3, -1.0/3, 0.5, 0.5]).astype(complex)]

    # Verify Tr(T_a T_b) = 1/2 delta_ab across all 12 SM generators
    all_sm = T_su3 + T_su2 + T_u1
    for i, A in enumerate(all_sm):
        for j, B in enumerate(all_sm):
            tr = np.trace(A @ B)
            target = 0.5 if i == j else 0.0
            assert abs(tr - target) < 1e-14

    # Helper: compute operator coefficients on (F_3^2, F_2^2, F_1^2) averaged per generator
    def op_weights(fn):
        w3 = np.mean([fn(T) for T in T_su3]).real
        w2 = np.mean([fn(T) for T in T_su2]).real
        w1 = np.mean([fn(T) for T in T_u1]).real
        # Check uniformity within SU(3) and SU(2) (except when EWSB breaks SU(2))
        return np.array([w3, w2, w1])

    # Operators:
    # (a) Pure SU(5): Tr(T^2)
    v_tr = op_weights(lambda T: np.trace(T @ T))

    # (b) Local SU(5)-invariant dim-6 with doublet H_5 = (0,0,0,0,1)^T: H_5^dag T^2 H_5
    #     (Note: H_5^dag T_a^2 H_5 is identical for all 3 SU(2) generators T_1, T_2, T_3 -> preserves SU(2)!)
    H5 = np.array([0, 0, 0, 0, 1], dtype=complex)
    v_H2 = op_weights(lambda T: (H5.conj() @ (T @ T) @ H5))
    # Verify uniformity across all 3 SU(2) generators for H_5^dag T^2 H_5:
    su2_h2 = [(H5.conj() @ (T @ T) @ H5).real for T in T_su2]
    assert np.std(su2_h2) < 1e-15

    # (c) Local SU(5)-invariant dim-8 (H_5^dag T H_5)^2: acts on neutral (T_3, Y) ONLY -> breaks W^+- vs Z/gamma!
    c_Wpm = abs(H5.conj() @ T_su2[0] @ H5) ** 2
    c_W3  = abs(H5.conj() @ T_su2[2] @ H5) ** 2
    c_B   = abs(H5.conj() @ T_u1[0]  @ H5) ** 2
    c_W3B = ((H5.conj() @ T_su2[2] @ H5) * (H5.conj() @ T_u1[0] @ H5)).real

    # (d) Plain SU(5) adjoint Sigma_24 = diag(2,2,2,-3,-3)
    Sig24 = np.diag([2.0, 2.0, 2.0, -3.0, -3.0]).astype(complex)
    v_S1 = op_weights(lambda T: np.trace(Sig24 @ T @ T))
    v_S2 = op_weights(lambda T: np.trace(Sig24 @ T) ** 2)

    # (e) Non-local Wilson line W = diag(+1,+1,+1,-1,-1)
    W_wil = np.diag([1.0, 1.0, 1.0, -1.0, -1.0]).astype(complex)
    v_W1 = op_weights(lambda T: np.trace(W_wil @ T @ T))
    v_W2 = op_weights(lambda T: np.trace(W_wil @ T) ** 2)

    M_local_pre  = np.vstack([v_tr])
    M_local_H6   = np.vstack([v_tr, v_H2])
    M_plain_all  = np.vstack([v_tr, v_S1, v_S2])
    M_wilson_all = np.vstack([v_tr, v_W1, v_W2])

    rk_pre = np.linalg.matrix_rank(M_local_pre, tol=1e-12)
    rk_H6  = np.linalg.matrix_rank(M_local_H6, tol=1e-12)
    rk_pln = np.linalg.matrix_rank(M_plain_all, tol=1e-12)
    rk_wil = np.linalg.matrix_rank(M_wilson_all, tol=1e-12)

    print(f"  Tr(F^2)                 -> (g3^-2, g2^-2, g1^-2) = {v_tr}  [rank = {rk_pre}]")
    print(f"  H_5^dag F^2 H_5 (dim-6) -> (g3^-2, g2^-2, g1^-2) = {v_H2}  [with Tr(F^2): rank = {rk_H6}]")
    print(f"  (H_5^dag F H_5)^2 (d-8) -> W^+-={c_Wpm:.4f}, W3={c_W3:.4f}, B={c_B:.4f}, W3-B={c_W3B:+.4f} (splits neutral EW!)")
    print(f"  Plain SU(5) + Sigma_24  -> Tr(Sig F^2)={v_S1}, (Tr Sig F)^2={v_S2} [rank = {rk_pln}]")
    print(f"  Non-local Wilson W      -> Tr(W F^2)={v_W1}, (Tr W F)^2={v_W2} [rank = {rk_wil}]")
    assert rk_pre == 1 and rk_H6 == 2 and rk_pln == 3 and rk_wil == 3

    # Exact SU(5) quadratic Casimirs for 5-bar and 10 (from explicit 24 SU(5) generators!)
    T_su5 = list(all_sm)
    # Add 12 off-diagonal X, Y generators between {0,1,2} and {3,4}
    for i in range(3):
        for j in range(3, 5):
            E1 = np.zeros((5, 5), dtype=complex)
            E1[i, j] = E1[j, i] = 0.5
            E2 = np.zeros((5, 5), dtype=complex)
            E2[i, j] = -0.5j
            E2[j, i] = 0.5j
            T_su5.extend([E1, E2])
    assert len(T_su5) == 24
    C2_5 = sum(T @ T for T in T_su5)
    c2_5_val = float(np.trace(C2_5).real / 5.0)
    # Build 10x10 antisymmetric rep of SU(5): basis pairs (i < j)
    pairs = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    p_idx = {p: k for k, p in enumerate(pairs)}
    C2_10 = np.zeros((10, 10), dtype=complex)
    for T in T_su5:
        R10 = np.zeros((10, 10), dtype=complex)
        for col, (i, j) in enumerate(pairs):
            for m in range(5):
                if abs(T[m, i]) > 1e-15 and m != j:
                    row = p_idx[(m, j)] if m < j else p_idx[(j, m)]
                    sgn = 1.0 if m < j else -1.0
                    R10[row, col] += sgn * T[m, i]
                if abs(T[m, j]) > 1e-15 and m != i:
                    row = p_idx[(i, m)] if i < m else p_idx[(m, i)]
                    sgn = 1.0 if i < m else -1.0
                    R10[row, col] += sgn * T[m, j]
        C2_10 += R10 @ R10
    c2_10_val = float(np.trace(C2_10).real / 10.0)
    assert np.linalg.norm(C2_5 - c2_5_val * np.eye(5)) < 1e-14
    assert np.linalg.norm(C2_10 - c2_10_val * np.eye(10)) < 1e-14
    print(f"\n  Explicit SU(5) Casimirs (24 generators): C_2(5-bar) = {c2_5_val:.6f} (12/5), C_2(10) = {c2_10_val:.6f} (18/5)")
    print(f"  Ratio C_2(10) / C_2(5-bar) = {c2_10_val / c2_5_val:.6f} (3/2 != 1 -> 1-loop gauge self-energies split z_10 != z_5bar!)")


# =============================================================================
# 2. Exact Parameter-Count Jacobian Rank for Plain SU(5) Yukawas (Rule b)
# =============================================================================

def sm_yukawa_invariants(Yu, Yd, Ye):
    """Extract 13 physical SM Yukawa invariants (basis-invariant under U(3)^5!):
    3 up singular values, 3 down singular values, 3 lepton singular values,
    3 |V_CKM|^2 independent entries (|V_12|^2, |V_23|^2, |V_13|^2), and Jarlskog J_CP."""
    Uu, su, _ = np.linalg.svd(Yu)
    Ud, sd, _ = np.linalg.svd(Yd)
    _, se, _ = np.linalg.svd(Ye)
    # Sort ascending
    iu = np.argsort(su)
    id_ = np.argsort(sd)
    ie = np.argsort(se)
    su, Uu = su[iu], Uu[:, iu]
    sd, Ud = sd[id_], Ud[:, id_]
    se = se[ie]
    V = Uu.conj().T @ Ud
    J = float(np.imag(V[0, 1] * V[1, 2] * np.conj(V[0, 2]) * np.conj(V[1, 1])))
    return np.concatenate([su, sd, se, [abs(V[0, 1])**2, abs(V[1, 2])**2, abs(V[0, 2])**2, J]])


def test_plain_su5_jacobian():
    print("\n" + "=" * 80)
    print("2. EXACT PARAMETER-SPACE JACOBIAN RANK OF PLAIN SU(5) YUKAWAS (Rule b)")
    print("=" * 80)
    rng = np.random.default_rng(19201)

    # First verify Haar U(3)^5 invariance of sm_yukawa_invariants (Guardrail 3!)
    def rand_u3():
        Z = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        Q, R = np.linalg.qr(Z)
        return Q * (np.diag(R) / np.abs(np.diag(R)))[None, :]

    Yu0 = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    Yu0 = 0.5 * (Yu0 + Yu0.T)  # symmetric 10-10-5_H!
    Yd0 = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    Ye0 = Yd0.T.copy()         # SU(5) 10-5bar-5bar_H!

    inv0 = sm_yukawa_invariants(Yu0, Yd0, Ye0)
    UQ, Uu, Ud, UL, Ue = [rand_u3() for _ in range(5)]
    inv_scr = sm_yukawa_invariants(UQ @ Yu0 @ Uu.conj().T, UQ @ Yd0 @ Ud.conj().T, UL @ Ye0 @ Ue.conj().T)
    haar_err = float(np.linalg.norm(inv0 - inv_scr))
    assert haar_err < 1e-13

    # Build numerical Jacobian of map: (Yu = Yu^T [12 real], Yd [18 real]) -> 13 SM Yukawa invariants
    def unpack_su5(p):
        # 12 real for symmetric Yu (6 complex), 18 real for Yd (9 complex)
        Yu = np.zeros((3, 3), dtype=complex)
        k = 0
        for i in range(3):
            for j in range(i, 3):
                val = p[k] + 1j * p[k + 1]
                Yu[i, j] = Yu[j, i] = val
                k += 2
        Yd = (p[12:21] + 1j * p[21:30]).reshape((3, 3))
        return Yu, Yd, Yd.T

    p0 = rng.normal(size=30)
    eps = 1e-7
    J_su5 = np.zeros((13, 30))
    for j in range(30):
        dp = np.zeros(30)
        dp[j] = eps
        fp = sm_yukawa_invariants(*unpack_su5(p0 + dp))
        fm = sm_yukawa_invariants(*unpack_su5(p0 - dp))
        J_su5[:, j] = (fp - fm) / (2 * eps)
    sv_su5 = np.linalg.svd(J_su5, compute_uv=False)
    rk_su5 = int(np.sum(sv_su5 > 1e-6 * sv_su5[0]))

    # Compare with generic SM (unconstrained Yu, Yd, Ye: 54 real -> 13 invariants)
    p_sm = rng.normal(size=54)
    J_sm = np.zeros((13, 54))
    for j in range(54):
        dp = np.zeros(54)
        dp[j] = eps
        def unp_sm(q):
            return (
                (q[0:9] + 1j * q[9:18]).reshape((3, 3)),
                (q[18:27] + 1j * q[27:36]).reshape((3, 3)),
                (q[36:45] + 1j * q[45:54]).reshape((3, 3)),
            )
        J_sm[:, j] = (sm_yukawa_invariants(*unp_sm(p_sm + dp)) - sm_yukawa_invariants(*unp_sm(p_sm - dp))) / (2 * eps)
    sv_sm = np.linalg.svd(J_sm, compute_uv=False)
    rk_sm = int(np.sum(sv_sm > 1e-6 * sv_sm[0]))

    print(f"  Guardrail 3 Haar U(3)^5 invariance check: err = {haar_err:.2e}")
    print(f"  SM (unconstrained Yu, Yd, Ye):            Jacobian rank = {rk_sm} / 13 (min sv = {sv_sm[-1]:.3e})")
    print(f"  Plain SU(5) Rule (b) (Yu=Yu^T, Ye=Yd^T):  Jacobian rank = {rk_su5} / 13 -> {13 - rk_su5} EXACT Yukawa relations!")
    print(f"    (singular values: sv[9]={sv_su5[9]:.3e}, sv[10]={sv_su5[10]:.3e}, sv[11]={sv_su5[11]:.3e}, sv[12]={sv_su5[12]:.3e})")
    assert rk_sm == 13 and rk_su5 == 10


# =============================================================================
# 3. Exact Audit of the B2126 Long Relation Under Every Premise & Counterterm
# =============================================================================

def eval_long_relation(Yu, Yd, Ye, rho=1.0):
    """Compute exact B2126 Long Relation residual:
    Let m_i = eigenvalues(Yd Yd^dag) (squared d-masses, sorted ascending) in the Q_L eigenbasis,
    l_i = rho^2 * eigenvalues(Ye Ye^dag) (squared e-masses scaled to the same size as m_i by rho,
    as in B2126 'The l are taken at one size with the m, each with one factor rho'),
    t_i = |V_{ti}|^2 (shares of the heaviest u-kind in the d-quark left-handed eigenbasis).
    Find the two roots k_1, k_2 of sum_i t_i / (x - m_i) = 0, and return:
      rel_diff = |R(k_1) - R(k_2)| / max(|R(k_1)|, |R(k_2)|),  R(x) = P_l(x) / P_m(x)."""
    evals_u, U_u = np.linalg.eigh(Yu @ Yu.conj().T)
    evals_d, U_d = np.linalg.eigh(Yd @ Yd.conj().T)
    evals_e = np.linalg.eigvalsh(Ye @ Ye.conj().T)
    m = np.sort(evals_d.real)
    l = (rho ** 2) * np.sort(evals_e.real)
    # Heavy u-kind eigenvector u_top = U_u[:, -1]; its overlaps in d-eigenbasis U_d:
    v_top = U_d.conj().T @ U_u[:, -1]
    t = np.abs(v_top) ** 2
    assert abs(np.sum(t) - 1.0) < 1e-13

    # Quadratic Q(x) = t0(x-m1)(x-m2) + t1(x-m0)(x-m2) + t2(x-m0)(x-m1) = a x^2 + b x + c
    a = t[0] + t[1] + t[2]
    b = -(t[0]*(m[1]+m[2]) + t[1]*(m[0]+m[2]) + t[2]*(m[0]+m[1]))
    c = t[0]*m[1]*m[2] + t[1]*m[0]*m[2] + t[2]*m[0]*m[1]
    disc = b*b - 4*a*c
    assert disc > 0
    k1 = (-b - np.sqrt(disc)) / (2*a)
    k2 = (-b + np.sqrt(disc)) / (2*a)

    def R(x):
        Pl = (x - l[0]) * (x - l[1]) * (x - l[2])
        Pm = (x - m[0]) * (x - m[1]) * (x - m[2])
        return Pl / Pm

    r1, r2 = R(k1), R(k2)
    return abs(r1 - r2) / max(abs(r1), abs(r2), 1e-30), (r1, r2)


def test_b2126_long_relation():
    print("\n" + "=" * 80)
    print("3. EXACT TEST OF B2126 LONG RELATION UNDER EVERY PREMISE & COUNTERTERM")
    print("=" * 80)
    rng = np.random.default_rng(19202)

    # Synthetic hierarchical Yukawa system (random O(1) numbers, strictly 0 of 19)
    Y0 = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    # Random heavy u-direction (rank-1 Yu = y_t * u u^T)
    u_vec = rng.normal(size=3) + 1j * rng.normal(size=3)
    u_vec /= np.linalg.norm(u_vec)
    Yu_rk1 = 1.0 * np.outer(u_vec, u_vec)  # symmetric rank-1!
    rho = 2.35  # arbitrary RGE scaling factor
    alpha_t = -0.32  # arbitrary rank-1 top-Yukawa running / heavy-row shift

    # Case 0: Exact B2126 / Plain SU(5) Rule (b) with rank-1 Yu (Yd = rho*(I + alpha u u^dag) Y0, Ye = Y0^T)
    Yd_base = rho * (np.eye(3) + alpha_t * np.outer(u_vec, u_vec.conj())) @ Y0
    Ye_base = Y0.T.copy()
    err_base, (r1, r2) = eval_long_relation(Yu_rk1, Yd_base, Ye_base, rho=rho)

    # Case 1: sm3 M89 brane kinetic counterterms z_10 != z_5bar at the two alike points (Rule b for 7D!)
    # Because Q, L carry twisted wavefunctions (overlap P_-) and u^c, d^c, e^c carry untwisted (overlap P_+ != P_-):
    A_m = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    A_p = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    P_minus = (A_m @ A_m.conj().T) / 6.0  # positive Hermitian 3x3 overlap of twisted waves at the two points
    P_plus  = (A_p @ A_p.conj().T) / 6.0  # positive Hermitian 3x3 overlap of untwisted waves at the two points
    z10, z5 = 0.36, 0.24  # proportional to C_2(10)=3.6 vs C_2(5-bar)=2.4!
    KQ_inv  = np.linalg.inv(sqrtm(np.eye(3) + z10 * P_minus))
    Kec_inv = np.linalg.inv(sqrtm(np.eye(3) + z10 * P_plus))
    KL_inv  = np.linalg.inv(sqrtm(np.eye(3) + z5  * P_minus))
    Kdc_inv = np.linalg.inv(sqrtm(np.eye(3) + z5  * P_plus))
    Yu_kin = KQ_inv @ Yu_rk1 @ Kec_inv.T  # u^c also in 10 (untwisted -> Kec)
    # Note: the physical heavy u-direction is now u_kin = KQ_inv u / ||KQ_inv u||!
    u_kin = KQ_inv @ u_vec
    u_kin /= np.linalg.norm(u_kin)
    Yd_kin = rho * (np.eye(3) + alpha_t * np.outer(u_kin, u_kin.conj())) @ (KQ_inv @ Y0 @ Kdc_inv)
    Ye_kin = (KL_inv @ Y0.T @ Kec_inv)
    err_kin, _ = eval_long_relation(Yu_kin, Yd_kin, Ye_kin, rho=rho)

    # Case 1b: EVEN WITH z_10 == z_5bar (e.g. Spin(10) universal brane kinetic term!), check P_+ != P_-!
    z_eq = 0.30
    K_m_inv = np.linalg.inv(sqrtm(np.eye(3) + z_eq * P_minus))
    K_p_inv = np.linalg.inv(sqrtm(np.eye(3) + z_eq * P_plus))
    u_keq = K_m_inv @ u_vec
    u_keq /= np.linalg.norm(u_keq)
    Yd_keq = rho * (np.eye(3) + alpha_t * np.outer(u_keq, u_keq.conj())) @ (K_m_inv @ Y0 @ K_p_inv)
    Ye_keq = (K_m_inv @ Y0.T @ K_p_inv)
    err_keq, _ = eval_long_relation(K_m_inv @ Yu_rk1 @ K_p_inv.T, Yd_keq, Ye_keq, rho=rho)

    # Case 1c: Check Special Symmetric Control where P_+ == P_- AND z_10 == z_5 (no Wilson twist split!)
    Yd_sym = rho * (np.eye(3) + alpha_t * np.outer(u_keq, u_keq.conj())) @ (K_m_inv @ Y0 @ K_m_inv.T)
    Ye_sym = (K_m_inv @ Y0.T @ K_m_inv.T)
    err_sym, _ = eval_long_relation(K_m_inv @ Yu_rk1 @ K_m_inv.T, Yd_sym, Ye_sym, rho=rho)

    # Case 2: Asymmetric derivative Yukawa (nabla 10) 5-bar 5-bar_H vs 10 (nabla 5-bar) 5-bar_H (7D Rule a & Rule b!)
    Y_deriv_d = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    Y_deriv_e = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    eps_d = 0.15
    Yd_der = rho * (np.eye(3) + alpha_t * np.outer(u_vec, u_vec.conj())) @ (Y0 + eps_d * Y_deriv_d)
    Ye_der = (Y0 + eps_d * Y_deriv_e).T
    err_der, _ = eval_long_relation(Yu_rk1, Yd_der, Ye_der, rho=rho)

    # Case 3: Plain SU(5) Rule (a) — dim-5 (1/Lambda) 10 Sigma_24 5-bar 5-bar_H (splits d vs e by 2 : -3!)
    Y1 = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    Yd_s24 = rho * (np.eye(3) + alpha_t * np.outer(u_vec, u_vec.conj())) @ (Y0 + 0.10 * 2.0 * Y1)
    Ye_s24 = (Y0 + 0.10 * (-3.0) * Y1).T
    err_s24, _ = eval_long_relation(Yu_rk1, Yd_s24, Ye_s24, rho=rho)

    # Case 4: Plain SU(5) Rule (b) with small second u-kind (y_c / y_t = 0.05) — mild blurring, not O(1)!
    v2 = rng.normal(size=3) + 1j * rng.normal(size=3)
    v2 -= np.vdot(u_vec, v2) * u_vec
    v2 /= np.linalg.norm(v2)
    Yu_rk2 = Yu_rk1 + 0.05 * np.outer(v2, v2)
    Yd_rk2 = rho * (np.eye(3) + alpha_t * np.outer(u_vec, u_vec.conj()) + (0.05**2) * alpha_t * np.outer(v2, v2.conj())) @ Y0
    err_rk2, _ = eval_long_relation(Yu_rk2, Yd_rk2, Ye_base, rho=rho)

    print(f"  0. Baseline B2126 / Plain SU(5) Rule (b) (rk-1 Yu):    rel_diff = {err_base:.2e}  (EXACT: R={r1:.6f} == {r2:.6f}, theory {(1+alpha_t)**-2:.6f})")
    print(f"  1. 7D brane kinetic z_10=0.36, z_5=0.24 (M89/Rule b):  rel_diff = {err_kin:.4e}  (LOST — O(1) break!)")
    print(f"  1b. EVEN universal z_10=z_5=0.30 (since P_+ != P_-):   rel_diff = {err_keq:.4e}  (LOST — O(1) break!)")
    print(f"  1c. Control (P_+ == P_-^T & z_10 == z_5, no twist):    rel_diff = {err_sym:.2e}  (HOLDS when twist split removed!)")
    print(f"  2. Asymmetric 7D derivative Yukawas (Rule a & b):      rel_diff = {err_der:.4e}  (LOST — O(1) break!)")
    print(f"  3. Plain SU(5) dim-5 Sigma_24 Yukawa (Rule a):         rel_diff = {err_s24:.4e}  (LOST — O(1) break!)")
    print(f"  4. Plain SU(5) Rule (b) + small y_c/y_t=0.05:          rel_diff = {err_rk2:.4e}  (mild O(y_c^2/y_t^2) blur)")

    assert err_base < 1e-12 and err_sym < 1e-12
    assert err_kin > 1e-2 and err_keq > 1e-2 and err_der > 1e-2 and err_s24 > 1e-2


def main():
    test_gauge_kinetic_ranks()
    test_plain_su5_jacobian()
    test_b2126_long_relation()
    print("\nM192 VERIFICATION COMPLETE — EXIT 0 (0 of 19).")


if __name__ == "__main__":
    main()
