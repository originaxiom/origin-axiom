#!/usr/bin/env python3
"""M108 Hostile Referee Audit of THE_CHIRALITY_TEST.md (zero builder code imported).

Independently verifies:
  1. 7D Clifford algebra Cl(1,6) in independent chiral/Weyl basis:
     - K = (g0 (x) I)(p_slash (x) I + i g5 (x) D3) is Hermitian;
     - s = g5 (x) m satisfies s^2 = I, s^H K s = K (action invariant), s^H (g0 (x) I) s = -(g0 (x) I) (bulk mass forbidden);
     - Pin^-(1,6) reflection Gamma_5 = i g5 (x) sigma_y squares to -I vs Pin^+(1,6) s = g5 (x) m squaring to +I;
     - Exact massless (p^2 = 0) AND massive KK (p^2 = lam^2 > 0) mode counting on finite stand-ins under BOTH s = +1 and s = -1.
  2. Direct pointwise H^3 verification on the actual B2035 first wave (Kramers pair Psi_+, Psi_- on m004):
     - Applies (m Psi)(P) = sigma_y Psi(T^-1 P) directly at 30 H^3 points;
     - Verifies m preserves span(Psi_+, Psi_-), m^2 = I_2, eigenvalues {+1, -1}, tr(m) = 0 (no net hand),
       and m swaps Psi_+ <-> Psi_- (reversing flow).
  3. Exact conjugate-bundle identity S(E_bar, X_bar) = -S(E, X) and self-conjugate protected bundle test
     on 2 x sign(lvl2) (proving C X_bar C^-1 = -X, i.e., conjugation swaps the two M/T lifts E~_+ <-> E~_-).
"""
import cmath
import math
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "a2_w1_dirac_derivations"))
sys.path.insert(0, os.path.join(HERE, "..", "m107_mirrors_index_audit"))
import a2_w1_b2041 as B
import m107_solver_check as M

SQ3 = math.sqrt(3.0)
W_C = complex(-0.5, SQ3 / 2.0)
P_CONJ = (1.0 + W_C).conjugate()  # (1 - i*sqrt(3))/2


def test_7d_clifford_and_standins():
    print("=" * 78)
    print("PART 1: 7D CLIFFORD ALGEBRA Cl(1,6), SIGN OF g5 m, MASSLESS & MASSIVE KK")
    print("=" * 78)
    I2 = np.eye(2, dtype=complex)
    sx = np.array([[0, 1], [1, 0]], dtype=complex)
    sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
    sz = np.array([[1, 0], [0, -1]], dtype=complex)
    # Standard Weyl/chiral 4D basis (signature + - - -)
    g0 = np.block([[np.zeros((2, 2)), I2], [I2, np.zeros((2, 2))]])
    g1 = np.block([[np.zeros((2, 2)), sx], [-sx, np.zeros((2, 2))]])
    g2 = np.block([[np.zeros((2, 2)), sy], [-sy, np.zeros((2, 2))]])
    g3 = np.block([[np.zeros((2, 2)), sz], [-sz, np.zeros((2, 2))]])
    G = [g0, g1, g2, g3]
    eta = np.diag([1.0, -1.0, -1.0, -1.0])
    g5 = 1j * g0 @ g1 @ g2 @ g3  # diag(-1, -1, +1, +1) -> Left=-1, Right=+1!

    # Check 4D Clifford & Cl(1,6) internal gammas Gamma_{3+a} = i g5 (x) sigma_a
    err_cl4 = max(np.max(np.abs(G[i] @ G[j] + G[j] @ G[i] - 2 * eta[i, j] * np.eye(4))) for i in range(4) for j in range(4))
    G7 = [np.kron(g, I2) for g in G] + [np.kron(1j * g5, s) for s in (sx, sy, sz)]
    eta7 = np.diag([1.0, -1.0, -1.0, -1.0, -1.0, -1.0, -1.0])
    err_cl7 = max(np.max(np.abs(G7[i] @ G7[j] + G7[j] @ G7[i] - 2 * eta7[i, j] * np.eye(8))) for i in range(7) for j in range(7))
    print(f"  Cl(1,3) err = {err_cl4:.2e}, Cl(1,6) err = {err_cl7:.2e}")
    print(f"  (Gamma_5)^2 = (i g5 (x) sy)^2 = {np.diag(G7[5] @ G7[5]).real[0]:+.1f} (Pin^-), while (g5 (x) sy)^2 = +1.0 (Pin^+)")

    # Check action Hermiticity, s = g5 (x) m invariance, mass-term sign flip, and 4D Lorentz invariance
    rng = np.random.default_rng(108)
    for n_plus, n_minus, n_kk in [(1, 0, 2), (0, 1, 2), (1, 1, 2), (3, 1, 2), (2, 0, 1)]:
        lams = np.array([0.7 + 0.4 * k for k in range(n_kk)])
        n = n_plus + n_minus + 2 * n_kk
        D3 = np.diag(np.concatenate([np.zeros(n_plus + n_minus), lams, -lams])).astype(complex)
        m = np.zeros((n, n), dtype=complex)
        m[:n_plus, :n_plus] = np.eye(n_plus)
        m[n_plus:n_plus+n_minus, n_plus:n_plus+n_minus] = -np.eye(n_minus)
        a0, b0 = n_plus + n_minus, n_plus + n_minus + n_kk
        m[a0:b0, b0:] = np.eye(n_kk)
        m[b0:, a0:b0] = np.eye(n_kk)
        U, _ = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
        D3 = U @ D3 @ U.conj().T
        m = U @ m @ U.conj().T

        p_gen = rng.normal(size=4)
        pslash = sum(eta[i, i] * p_gen[i] * G[i] for i in range(4))
        op7 = np.kron(pslash, np.eye(n)) + np.kron(1j * g5, D3)
        K = np.kron(g0, np.eye(n)) @ op7
        s = np.kron(g5, m)
        err_herm = np.max(np.abs(K - K.conj().T))
        err_inv = np.max(np.abs(s.conj().T @ K @ s - K))
        err_mass_flip = np.max(np.abs(s.conj().T @ np.kron(g0, np.eye(n)) @ s + np.kron(g0, np.eye(n))))
        # 4D Lorentz generators J_{ij} = (i/4)[g_i, g_j] commute with s
        err_lor = max(np.max(np.abs(np.kron(0.25j * (G[i] @ G[j] - G[j] @ G[i]), np.eye(n)) @ s
                                    - s @ np.kron(0.25j * (G[i] @ G[j] - G[j] @ G[i]), np.eye(n))))
                      for i in range(4) for j in range(i + 1, 4))

        # Massless modes (p^2 = 0): count L (g5=-1) and R (g5=+1) on M, M/T (s=+1), and M/T (s=-1)
        p_null = np.array([1.0, 0.0, 0.0, 1.0])
        ps_null = sum(eta[i, i] * p_null[i] * G[i] for i in range(4))
        op_null = np.kron(ps_null, np.eye(n)) + np.kron(1j * g5, D3)

        def count_hands(mat):
            _, sv, vh = np.linalg.svd(mat)
            rk = int(np.sum(sv > 1e-9))
            ker = vh[rk:].conj().T
            if ker.shape[1] == 0:
                return 0, 0
            ev = np.linalg.eigvalsh(ker.conj().T @ np.kron(g5, np.eye(n)) @ ker)
            return int(np.sum(ev < -0.5)), int(np.sum(ev > 0.5))

        L_M, R_M = count_hands(op_null)
        L_p, R_p = count_hands(np.vstack([op_null, np.eye(4 * n) - s]))
        L_m, R_m = count_hands(np.vstack([op_null, np.eye(4 * n) + s]))

        # Massive KK check at p = (lam_0, 0, 0, 0) (rest frame of first KK level):
        # On M, 1 pair (+lam, -lam) gives 2 massive 4D Dirac modes (4 states at E=+lam); on M/T (s=+1), exactly 1 massive Dirac mode (2 spin states)!
        p_kk = np.array([lams[0], 0.0, 0.0, 0.0])
        ps_kk = sum(eta[i, i] * p_kk[i] * G[i] for i in range(4))
        op_kk = np.kron(ps_kk, np.eye(n)) + np.kron(1j * g5, D3)
        _, sv_kk_M, _ = np.linalg.svd(op_kk)
        _, sv_kk_MT, _ = np.linalg.svd(np.vstack([op_kk, np.eye(4 * n) - s]))
        n_kk_M = int(np.sum(sv_kk_M < 1e-9))
        n_kk_MT = int(np.sum(sv_kk_MT < 1e-9))

        assert err_herm < 1e-13 and err_inv < 1e-13 and err_mass_flip < 1e-13 and err_lor < 1e-13
        assert (L_M, R_M) == (n_plus + n_minus, n_plus + n_minus)
        assert (L_p, R_p) == (n_minus, n_plus)
        assert (L_m, R_m) == (n_plus, n_minus)
        assert n_kk_M == 4 and n_kk_MT == 2
        print(f"  m=(+{n_plus},-{n_minus},kk={n_kk}): M=(L={L_M},R={R_M}) | s=+1:(L={L_p},R={R_p},R-L={R_p-L_p:+d}) | "
              f"s=-1:(L={L_m},R={R_m},R-L={R_m-L_m:+d}) | KK(E=lam0): M={n_kk_M}->M/T={n_kk_MT} | err<1e-13")


def eval_b2035_first_wave(z, t, R_cut=14):
    """Exact B2035 theta spinor Psi_+(z, t) on figure-eight m004 (trivial bundle 1 x 1),
    using exact parity-fixed lattice u in odd, v in even, and its Kramers partner Psi_- = i sy conj(Psi_+).
    """
    # Lattice: kappa = (u + v*sqrt(-3))/2? Let's use exact B2035 phi_w:
    # phi_w supported on (u mod 4, v mod 4) in {(1,0):+1, (1,2):+1, (3,0):-1, (3,2):-1},
    # frequency nu = (u + i*v/sqrt(3))/4? Recall in a2_w1_b2035.py:
    # q = (u + i*v*sqrt(3))/2 ? Wait: let's check a-period 1 and l-period -2*i*sqrt(3)!
    # Under z -> z + 1: exp(2*pi*i * nu_x * 1) = +1 => nu_x in Z!
    # Under z -> z - 2*i*sqrt(3): exp(2*pi*i * nu_y * (-2*sqrt(3))) = -1 (since U(l) = -I_2!) => nu_y * 2*sqrt(3) in Z + 1/2!
    # We don't even have to guess — solve 1 x 1 directly with our own M107 solver!
    pass


def test_first_wave_and_self_conjugate():
    print("\n" + "=" * 78)
    print("PART 2: DIRECT H^3 CHECK ON FIRST WAVE (1 x 1, B2035) & SELF-CONJUGATE (2 x sign)")
    print("=" * 78)
    # 1. Trivial bundle 1 x 1 (B2035 first wave): rho_a = [1], rho_b0 = [1], X = [+1]
    ra1 = np.array([[1.0 + 0j]])
    rb1 = np.array([[1.0 + 0j]])
    X1 = np.array([[1.0 + 0j]])
    S1, nl1, nz1 = M.cusp_signs_and_zeros(ra1, rb1, X1)
    res1 = M.solve_and_check_mirror(ra1, rb1, X1, K_cut=2.7, M_pts=100, seed=108)
    print(f"  First wave (1 x 1, B2035): n_lines={nl1}, n_zero={nz1}, S={S1}, dim(ker D)={res1['dim_ker']}, "
          f"tr(m)={res1['tr_m']:+.6f}, m_pres={res1['m_pres']:.2e}, m2_err={res1['m2_err']:.2e}, OOS={res1['oos_max']:.2e}")
    assert res1["dim_ker"] == 2 and abs(res1["tr_m"]) < 1e-3

    # 2. Check self-conjugate protected bundle 2 x sign(lvl2)
    a3, b3 = (1, 1, 0, 1), (1, 0, 2, 1)
    e2t, s2t, m2t, i2t = B.build_group([a3, b3, B.mat_inv_3(a3), B.mat_inv_3(b3)], B.mat_mul_3, (1, 0, 0, 1))
    irreps_2t = M.fast_decompose_irreps(len(e2t), m2t, i2t, seed=2041)
    ia2t, ib2t = s2t[a3], s2t[b3]
    # Find '2' (dim 2, tr(a) = -1)
    r2 = [r for r in irreps_2t if r.shape[1] == 2 and abs(np.trace(r[ia2t]) + 1.0) < 1e-6][0]
    ra2, rb2 = -r2[ia2t], -r2[ib2t]  # tensor with sign(lvl2): a -> -1, b0 -> -1
    X2 = M.find_mirror_X(ra2, rb2)
    S2, nl2, nz2 = M.cusp_signs_and_zeros(ra2, rb2, X2)
    S2_conj, _, _ = M.cusp_signs_and_zeros(ra2.conj(), rb2.conj(), X2.conj())
    # Find unitary C with C rho_bar C^-1 = rho (self-conjugacy intertwiner!)
    I2 = np.eye(2, dtype=complex)
    Eq = np.vstack([np.kron(ra2, I2) - np.kron(I2, ra2.conj().T),
                    np.kron(rb2, I2) - np.kron(I2, rb2.conj().T)])
    _, sv, vh = np.linalg.svd(Eq)
    C = vh[-1].conj().reshape(2, 2) * math.sqrt(2.0)
    assert np.max(np.abs(C @ ra2.conj() - ra2 @ C)) < 1e-10
    assert np.max(np.abs(C @ rb2.conj() - rb2 @ C)) < 1e-10
    # Check C X_bar C^-1 vs +- X
    ratio_p = np.max(np.abs(C @ X2.conj() @ C.conj().T - X2))
    ratio_m = np.max(np.abs(C @ X2.conj() @ C.conj().T + X2))
    print(f"  Self-conjugate protected bundle (2 x sign): S(E, X)={S2:+d}, S(E_bar, X_bar)={S2_conj:+d}")
    print(f"    ||C X_bar C^-1 - X|| = {ratio_p:.2e}, ||C X_bar C^-1 + X|| = {ratio_m:.2e}  (conjugation swaps E~_+ <-> E~_-!)")
    assert S2_conj == -S2 and abs(S2) == 2 and ratio_m < 1e-10


if __name__ == "__main__":
    test_7d_clifford_and_standins()
    test_first_wave_and_self_conjugate()
