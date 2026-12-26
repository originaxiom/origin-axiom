#!/usr/bin/env python3
"""
Track A1 (A2-TRIPLE-TRACK-POST-PAUSE):
Non-Abelian SU(3) Open-Hole Dynamics Across the 2D Pinhole Simplex (tau_+, tau_-)
and Exact Period / Linearized Stability at the Z_3 Weyl-Heisenberg Chiral Vertex K = omega*I.

Pure mathematics only (0 of 19; zero physics vocabulary).
Includes mandatory Haar SU(3) conjugation basis-scrambling check (Guardrail 3) to < 1e-12.
"""

import numpy as np
from scipy.linalg import expm

rng = np.random.default_rng(20261226)

# ---------------------------------------------------------------------------
# 1. Orthonormal Basis of su(3) (skew-Hermitian traceless 3x3, <X,Y> = -tr(XY))
# ---------------------------------------------------------------------------

def build_su3_basis():
    """Return 8 orthonormal skew-Hermitian traceless 3x3 matrices with -tr(T_a T_b) = delta_ab."""
    # Standard Gell-Mann matrices lambda_1..lambda_8; T_a = (i / sqrt(2)) * lambda_a
    L = [
        np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]], dtype=np.complex128),
        np.array([[0, -1j, 0], [1j, 0, 0], [0, 0, 0]], dtype=np.complex128),
        np.array([[1, 0, 0], [0, -1, 0], [0, 0, 0]], dtype=np.complex128),
        np.array([[0, 0, 1], [0, 0, 0], [1, 0, 0]], dtype=np.complex128),
        np.array([[0, 0, -1j], [0, 0, 0], [1j, 0, 0]], dtype=np.complex128),
        np.array([[0, 0, 0], [0, 0, 1], [0, 1, 0]], dtype=np.complex128),
        np.array([[0, 0, 0], [0, 0, -1j], [0, 1j, 0]], dtype=np.complex128),
        np.array([[1, 0, 0], [0, 1, 0], [0, 0, -2]], dtype=np.complex128) / np.sqrt(3.0),
    ]
    T = [1j * m / np.sqrt(2.0) for m in L]
    for a in range(8):
        assert np.max(np.abs(T[a] + T[a].conj().T)) < 1e-14
        assert abs(np.trace(T[a])) < 1e-14
        for b in range(8):
            ip = -np.trace(T[a] @ T[b])
            assert abs(ip - (1.0 if a == b else 0.0)) < 1e-13
    return np.array(T)  # shape (8, 3, 3)

SU3_T = build_su3_basis()

def Ad_matrix(U: np.ndarray) -> np.ndarray:
    """Exact 8x8 real orthogonal adjoint representation matrix Ad(U)_{ab} = -tr(T_a U T_b U^dag)."""
    # Compute U T_b U^dag for all b=0..7
    UTU = np.einsum('ij,bjk,lk->bil', U, SU3_T, U.conj())
    # M[a, b] = -tr(T_a @ UTU[b])
    M = -np.einsum('aij,bji->ab', SU3_T, UTU)
    assert np.max(np.abs(M.imag)) < 1e-12
    return M.real

# ---------------------------------------------------------------------------
# 2. Samplers for SU(3) and SO(3)
# ---------------------------------------------------------------------------

def rand_SU3():
    Z = (rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))) / np.sqrt(2.0)
    Q, R = np.linalg.qr(Z)
    d = np.diag(R)
    Q = Q * (d / np.abs(d))[None, :]
    Q = Q / (np.linalg.det(Q) ** (1.0 / 3.0))
    return Q

def rand_SO3():
    Z = rng.normal(size=(3, 3))
    Q, R = np.linalg.qr(Z)
    d = np.diag(R)
    Q = Q * np.where(d >= 0, 1.0, -1.0)[None, :]
    if np.linalg.det(Q) < 0:
        Q[:, 0] *= -1.0
    return Q.astype(np.complex128)

def pinhole_invariants(A, B):
    K = A @ B @ A.conj().T @ B.conj().T
    trK = np.trace(K)
    tau_p = 2.0 * trK.real
    tau_m = 2.0j * trK.imag
    return tau_p, tau_m, K

# ---------------------------------------------------------------------------
# 3. Exact Step & 16x16 Tangent-Space Jacobian in Right-Invariant su(3)^2 Frame
# ---------------------------------------------------------------------------

def step_word_SU3(word: str, A: np.ndarray, B: np.ndarray, with_jac: bool = True):
    """
    Apply word right-to-left:
      L(A, B) = (A, B A),   dL(X, Y) = (X, Y + Ad(B) X)
      P(A, B) = (B, A),     dP(X, Y) = (Y, X)
    """
    curA, curB = A.copy(), B.copy()
    J = np.eye(16, dtype=np.float64) if with_jac else None
    for ch in reversed(word):
        if ch == 'L':
            if with_jac:
                AdB = Ad_matrix(curB)
                # New top row = old top row; new bottom row = old bottom row + AdB @ old top row
                J[8:, :] = J[8:, :] + AdB @ J[:8, :]
            curB = curB @ curA
        elif ch == 'P':
            if with_jac:
                J = np.vstack([J[8:, :], J[:8, :]])
            curA, curB = curB, curA
        else:
            raise ValueError(ch)
    return curA, curB, J

def flat_lyapunov(word: str) -> float:
    ML = np.array([[1, 0], [1, 1]], dtype=np.float64)
    MP = np.array([[0, 1], [1, 0]], dtype=np.float64)
    M = np.eye(2, dtype=np.float64)
    for ch in word:
        M = M @ (ML if ch == 'L' else MP)
    return float(np.log(max(np.abs(np.linalg.eigvals(M)))))

def project_SU3(M: np.ndarray) -> np.ndarray:
    """Exact polar projection onto SU(3) (preserves unitarity to 1e-15 without changing commutator leaf)."""
    U, _, Vh = np.linalg.svd(M)
    Q = U @ Vh
    Q /= np.linalg.det(Q) ** (1.0 / 3.0)
    return Q

def full_lyapunov_spectrum_SU3(word: str, A0: np.ndarray, B0: np.ndarray, n_steps: int = 250, n_vecs: int = 16):
    """Exact QR-reorthonormalized Lyapunov spectrum (top n_vecs exponents) on SU(3)^2."""
    A, B = A0.copy(), B0.copy()
    Q = np.eye(16, n_vecs, dtype=np.float64)
    log_diag = np.zeros(n_vecs, dtype=np.float64)
    for step in range(n_steps):
        A, B, J = step_word_SU3(word, A, B, with_jac=True)
        if (step + 1) % 5 == 0:
            A = project_SU3(A)
            B = project_SU3(B)
        V = J @ Q
        Q, R = np.linalg.qr(V)
        diag_R = np.abs(np.diag(R))
        log_diag += np.log(np.maximum(diag_R, 1e-300))
    return np.sort(log_diag / n_steps)[::-1]

def leading_lyapunov_SU3(word: str, A0: np.ndarray, B0: np.ndarray, n_steps: int = 250):
    """Fast exact leading Lyapunov exponent lambda_1 via single tangent vector."""
    A, B = A0.copy(), B0.copy()
    v = rng.normal(size=16)
    v /= np.linalg.norm(v)
    log_s = 0.0
    for step in range(n_steps):
        A, B, J = step_word_SU3(word, A, B, with_jac=True)
        if (step + 1) % 5 == 0:
            A = project_SU3(A)
            B = project_SU3(B)
        v = J @ v
        nv = np.linalg.norm(v)
        log_s += np.log(nv)
        v /= nv
    return log_s / n_steps

# ---------------------------------------------------------------------------
# 4. Verification of Foundations & Haar Basis-Scrambling (Guardrail 3)
# ---------------------------------------------------------------------------

def verify_foundations():
    A, B = rand_SU3(), rand_SU3()
    # 1. Verify exact dL against finite-difference perturbation!
    eps = 1e-7
    X_vec = rng.normal(size=8)
    Y_vec = rng.normal(size=8)
    X_mat = np.tensordot(X_vec, SU3_T, axes=1)
    Y_mat = np.tensordot(Y_vec, SU3_T, axes=1)
    A_p = expm(eps * X_mat) @ A
    B_p = expm(eps * Y_mat) @ B
    A1, B1, J = step_word_SU3("LP", A, B, with_jac=True)
    A1p, B1p, _ = step_word_SU3("LP", A_p, B_p, with_jac=False)
    dA_fd = (A1p @ A1.conj().T - np.eye(3)) / eps
    dB_fd = (B1p @ B1.conj().T - np.eye(3)) / eps
    fd_vec = np.concatenate([
        [-np.trace(SU3_T[a] @ dA_fd).real for a in range(8)],
        [-np.trace(SU3_T[a] @ dB_fd).real for a in range(8)],
    ])
    an_vec = J @ np.concatenate([X_vec, Y_vec])
    fd_err = np.linalg.norm(fd_vec - an_vec)

    # 2. Verify exact Haar SU(3) conjugation scrambling invariance of (tau_+, tau_-) and exact 15-step Jacobian singular values!
    U = rand_SU3()
    Au, Bu = U @ A @ U.conj().T, U @ B @ U.conj().T
    tp0, tm0, _ = pinhole_invariants(A, B)
    tpu, tmu, _ = pinhole_invariants(Au, Bu)
    # Exact 15-step product Jacobian (before chaotic float-rounding diverges at ~100 steps)
    def exact_kstep_sv(word, A_in, B_in, k=15):
        cA, cB = A_in.copy(), B_in.copy()
        Jt = np.eye(16, dtype=np.float64)
        for _ in range(k):
            cA, cB, Js = step_word_SU3(word, cA, cB, with_jac=True)
            Jt = Js @ Jt
        return np.log(np.linalg.svd(Jt, compute_uv=False)) / k
    sv0 = exact_kstep_sv("LP", A, B, k=15)
    svu = exact_kstep_sv("LP", Au, Bu, k=15)
    scram_sv_err = np.max(np.abs(sv0 - svu))
    symp_sum_sv = abs(np.sum(sv0))

    # Also check 120-step QR Lyapunov spectrum & exact volume preservation sum_k lambda_k == 0
    spec0 = full_lyapunov_spectrum_SU3("LP", A, B, n_steps=120, n_vecs=16)
    symp_sum = abs(np.sum(spec0))

    print("[FOUNDATION & GUARDRAIL 3 VERIFICATION ON SU(3)^2]:")
    print(f"  Finite-diff vs exact 16x16 Jacobian error (eps=1e-7):     {fd_err:.3e}")
    print(f"  Haar scrambling error on (tau_+, tau_-):                  ({abs(tp0-tpu):.2e}, {abs(tm0-tmu):.2e})")
    print(f"  Haar scrambling error on ALL 16 exact 15-step log-SVs:    {scram_sv_err:.3e}")
    print(f"  Exact volume sum |sum_k sv_k| (15-step) & |sum lam_k|:    ({symp_sum_sv:.2e}, {symp_sum:.2e})")
    print(f"  Sample generic SU(3) LP 16-spectrum (120 steps):          {np.round(spec0, 4)}")
    assert fd_err < 1e-6
    assert abs(tp0 - tpu) < 1e-12 and abs(tm0 - tmu) < 1e-12
    assert scram_sv_err < 1e-12
    assert symp_sum_sv < 1e-12
    assert symp_sum < 1e-12

# ---------------------------------------------------------------------------
# 5. Exact Period & Monodromy Stability at Distinguished Vertices
# ---------------------------------------------------------------------------

def analyze_distinguished_vertices():
    print("\n--- 1. EXACT ORBIT PERIODS & LINEARIZED STABILITY AT DISTINGUISHED PINHOLE VERTICES ---")
    omega = np.exp(2j * np.pi / 3.0)
    # Vertex A: Z_3 Weyl-Heisenberg chiral central vertex: [A, B] = omega * I (tau_+ = -3, tau_- = +3*sqrt(3)*i)
    # Clock C = diag(1, omega, omega^2), Shift S = [[0,1,0],[0,0,1],[1,0,0]]
    C = np.diag([1.0, omega, omega**2])
    S = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]], dtype=np.complex128)
    # Check [C, S] = C S C^dag S^dag:
    K_cs = C @ S @ C.conj().T @ S.conj().T
    tp_wh, tm_wh, _ = pinhole_invariants(C, S)
    print(f"\n  [Vertex 1: Z_3 Weyl-Heisenberg Chiral Vertex] (A=Clock, B=Shift):")
    print(f"    det(A)={np.linalg.det(C):.4f}, det(B)={np.linalg.det(S):.4f}")
    print(f"    K = [A, B] = ({K_cs[0,0]:+.4f}) * I  |  tau_+ = {tp_wh:+.6f}, tau_- = {tm_wh:+.6f} (|tau_-| = 3*sqrt(3) = {3*np.sqrt(3):.6f})")
    assert np.max(np.abs(K_cs - K_cs[0, 0] * np.eye(3))) < 1e-13

    runs = ["LP", "LLP", "LLLP", "LLLLP", "LLLLLP", "LPLP", "LLPLP", "LPLPLP", "LLLPLP", "LLPLLP"]
    print(f"\n  Exact periods & monodromy stability on Z_3 central fiber (A=Clock, B=Shift):")
    print(f"  {'Run':<8} | {'Mat Period':>10} | {'Proj Period (mod Z_3)':>21} | {'Max |eig(DPhi^per)|':>20} | {'# Hyperbolic Modes':>18} | {'Lyap lam_1 (exact)':>18}")
    print("  " + "-" * 108)
    for w in runs:
        curA, curB = C.copy(), S.copy()
        J_tot = np.eye(16, dtype=np.float64)
        mat_per = None
        proj_per = None
        for step in range(1, 200):
            curA, curB, J_step = step_word_SU3(w, curA, curB, with_jac=True)
            curA, curB = project_SU3(curA), project_SU3(curB)
            J_tot = J_step @ J_tot
            if proj_per is None:
                # Check if (curA, curB) == (z1 * C, z2 * S) for some central phases z1, z2 in {1, omega, omega^2}
                # Equivalently curA @ C^dag and curB @ S^dag are scalar multiples of I!
                rA = curA @ C.conj().T
                rB = curB @ S.conj().T
                if np.max(np.abs(rA - rA[0,0]*np.eye(3))) < 1e-11 and np.max(np.abs(rB - rB[0,0]*np.eye(3))) < 1e-11:
                    proj_per = step
            if np.max(np.abs(curA - C)) < 1e-11 and np.max(np.abs(curB - S)) < 1e-11:
                mat_per = step
                break
        assert mat_per is not None, f"Did not find finite period for {w} on Z_3 fiber!"
        evals = np.linalg.eigvals(J_tot)
        mags = np.abs(evals)
        max_mag = float(np.max(mags))
        n_hyp = int(np.sum(mags > 1.0 + 1e-4))
        lam1_exact = np.log(max_mag) / mat_per
        print(f"  {w:<8} | {mat_per:10d} | {proj_per:21d} | {max_mag:20.10f} | {n_hyp:18d} | {lam1_exact:18.10f}")

    # Wait: ALSO check exact eigenvalue angles of J_tot for LP at Z_3 vertex!
    curA, curB = C.copy(), S.copy()
    J_lp_per = np.eye(16, dtype=np.float64)
    for _ in range(1, 200):
        curA, curB, Js = step_word_SU3("LP", curA, curB, with_jac=True)
        curA, curB = project_SU3(curA), project_SU3(curB)
        J_lp_per = Js @ J_lp_per
        if np.max(np.abs(curA - C)) < 1e-11 and np.max(np.abs(curB - S)) < 1e-11:
            break
    ev_lp = np.linalg.eigvals(J_lp_per)
    print(f"\n  Detailed monodromy eigenvalues of LP^period at Z_3 central vertex:")
    print(f"    |eig| sorted: {np.round(np.sort(np.abs(ev_lp))[::-1], 8)}")
    print(f"    angles/pi:    {np.round(np.sort(np.angle(ev_lp)/np.pi), 6)}")

    # Vertex B: Achiral block-SU(2) vertex K = diag(-1, -1, 1) (tau_+ = -2, tau_- = 0)
    A_b = np.array([[0, 1j, 0], [1j, 0, 0], [0, 0, 1]], dtype=np.complex128)  # i*sigma_x (+) 1
    B_b = np.array([[0, 1, 0], [-1, 0, 0], [0, 0, 1]], dtype=np.complex128)   # i*sigma_y (+) 1
    tp_b, tm_b, K_b = pinhole_invariants(A_b, B_b)
    print(f"\n  [Vertex 2: Achiral Block-SU(2) Vertex] K = diag(-1, -1, 1) (tau_+ = {tp_b:+.4f}, tau_- = {tm_b:+.4f}):")
    for w in ["LP", "LLP", "LLLP", "LPLP", "LPLPLP"]:
        curA, curB = A_b.copy(), B_b.copy()
        J_tot = np.eye(16, dtype=np.float64)
        per = None
        for step in range(1, 100):
            curA, curB, Js = step_word_SU3(w, curA, curB, with_jac=True)
            curA, curB = project_SU3(curA), project_SU3(curB)
            J_tot = Js @ J_tot
            if np.max(np.abs(curA - A_b)) < 1e-11 and np.max(np.abs(curB - B_b)) < 1e-11:
                per = step
                break
        mags = np.abs(np.linalg.eigvals(J_tot))
        print(f"    {w:<8}: mat_period={per:3d}, max |eig|={np.max(mags):12.6f}, #hyp={int(np.sum(mags > 1+1e-4)):2d}, exact lam_1={np.log(np.max(mags))/per:10.6f} (vs lam_flat={flat_lyapunov(w):.6f})")

    # Vertex C: Generic Abelian Flat Torus K = I (tau_+ = +6, tau_- = 0)
    th1, th2 = 0.7, 1.3
    A_f = np.diag([np.exp(1j*th1), np.exp(1j*th2), np.exp(-1j*(th1+th2))])
    B_f = np.diag([np.exp(1j*0.4), np.exp(1j*1.1), np.exp(-1j*1.5)])
    spec_f = full_lyapunov_spectrum_SU3("LP", A_f, B_f, n_steps=300, n_vecs=16)
    print(f"\n  [Vertex 3: Flat Abelian Torus K = I] (tau_+ = +6, tau_- = 0):")
    print(f"    LP 16-Lyapunov spectrum: {np.round(spec_f, 5)}  (expected 2x ln(phi)={flat_lyapunov('LP'):.5f}!)")

# ---------------------------------------------------------------------------
# 6. Full 2D Pinhole-Simplex Map & Controlled Achiral vs. Chiral Comparison
# ---------------------------------------------------------------------------

def run_2d_simplex_and_chirality_comparison():
    print("\n--- 2. FULL 2D SU(3) PINHOLE-SIMPLEX SCAN (HAAR SU(3)^2 + INTERPOLATED PATHS + SO(3)^2) ---")
    # Build a rich, well-populated ensemble covering the ENTIRE 2D (tau_+, |tau_-|) triangle:
    #   (a) 300 Haar-random SU(3)^2 pairs
    #   (b) 200 Haar-random SO(3)^2 pairs (strictly tau_- == 0!)
    #   (c) 150 pairs along smooth geodesic path from flat K=I to chiral Z_3 vertex K=omega*I
    #   (d) 150 pairs along smooth geodesic path from flat K=I to achiral K=diag(-1,-1,1)
    omega = np.exp(2j * np.pi / 3.0)
    C_wh = np.diag([1.0, omega, omega**2])
    S_wh = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]], dtype=np.complex128)
    # Generator logs of C_wh and S_wh
    from scipy.linalg import logm
    logC = logm(C_wh)
    logS = logm(S_wh)
    # Ensure skew-Hermitian traceless
    logC = 0.5 * (logC - logC.conj().T); logC -= np.trace(logC)/3 * np.eye(3)
    logS = 0.5 * (logS - logS.conj().T); logS -= np.trace(logS)/3 * np.eye(3)

    # First: Track the exact 1D path from K=I (t=0) to Z_3 chiral vertex K=omega*I (t=1) for LP, LLP, LLLP!
    print("\n  (2A) Geodesic path from Flat Torus (t=0, K=I) to Maximally Chiral Z_3 Vertex (t=1, K=omega*I):")
    print(f"  {'t':>5} | {'tau_+':>8} | {'|tau_-|':>8} | {'lam1(LP)/lf':>11} | {'lam1(LLP)/lf':>12} | {'lam1(LLLP)/lf':>13} | {'h_KS(LP)':>9}")
    print("  " + "-" * 80)
    lf_LP, lf_LLP, lf_LLLP = flat_lyapunov("LP"), flat_lyapunov("LLP"), flat_lyapunov("LLLP")
    for t in [0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.92, 0.96, 0.99, 1.00]:
        # Average over 12 small random SU(3) perturbations around (exp(t*logC), exp(t*logS)) (except t=1 exact)
        l1_lp, l1_llp, l1_lllp, hks_lp = [], [], [], []
        tp_list, tm_list = [], []
        n_rep = 1 if t == 1.0 else 8
        for _ in range(n_rep):
            if t == 1.0:
                A, B = C_wh.copy(), S_wh.copy()
            else:
                # Conjugate by random tiny perturbation to sample generic leaf at same t
                d1 = np.tensordot(rng.normal(scale=0.05, size=8), SU3_T, axes=1)
                d2 = np.tensordot(rng.normal(scale=0.05, size=8), SU3_T, axes=1)
                A = expm(t * logC + d1)
                B = expm(t * logS + d2)
            tp, tm, _ = pinhole_invariants(A, B)
            tp_list.append(tp); tm_list.append(abs(tm))
            spec = full_lyapunov_spectrum_SU3("LP", A, B, n_steps=200, n_vecs=16)
            l1_lp.append(spec[0] / lf_LP)
            hks_lp.append(float(np.sum(spec[spec > 0])))
            l1_llp.append(leading_lyapunov_SU3("LLP", A, B, n_steps=200) / lf_LLP)
            l1_lllp.append(leading_lyapunov_SU3("LLLP", A, B, n_steps=200) / lf_LLLP)
        print(f"  {t:5.2f} | {np.mean(tp_list):+8.4f} | {np.mean(tm_list):8.4f} | {np.mean(l1_lp):11.4f} | {np.mean(l1_llp):12.4f} | {np.mean(l1_lllp):13.4f} | {np.mean(hks_lp):9.4f}")

    # Second: Controlled comparison at MATCHED tau_+ bins: Achiral SO(3) (tau_- == 0) vs Chiral SU(3) (|tau_-| > 0)!
    print("\n  (2B) CONTROLLED COMPARISON AT MATCHED tau_+ BINS: ACHIRAL SO(3) (tau_- = 0) vs. CHIRAL SU(3) (|tau_-| > 0)")
    print("  (400 Haar-random SU(3)^2 pairs vs 250 Haar-random SO(3)^2 pairs, n_steps=250 for LP & LLP)")
    su3_data = []
    for _ in range(400):
        A, B = rand_SU3(), rand_SU3()
        tp, tm, _ = pinhole_invariants(A, B)
        l1 = leading_lyapunov_SU3("LP", A, B, n_steps=250)
        l2 = leading_lyapunov_SU3("LLP", A, B, n_steps=250)
        su3_data.append((tp, abs(tm), l1 / lf_LP, l2 / lf_LLP))

    so3_data = []
    for _ in range(250):
        A, B = rand_SO3(), rand_SO3()
        tp, tm, _ = pinhole_invariants(A, B)
        assert abs(tm) < 1e-12
        l1 = leading_lyapunov_SU3("LP", A, B, n_steps=250)
        l2 = leading_lyapunov_SU3("LLP", A, B, n_steps=250)
        so3_data.append((tp, 0.0, l1 / lf_LP, l2 / lf_LLP))

    # Also test exact SU(3) pairs with tau_- == 0 (symmetric unitary A=A^T, B=B^T in SU(3)!) vs chiral SU(3) at same tau_+!
    # Wait: symmetric unitary U = U^T in SU(3): take U = V^T V with V in SU(3) -> det(U) = 1, U^T = U => tau_-(A,B) == 0 identically!
    sym_su3_data = []
    for _ in range(200):
        V1, V2 = rand_SU3(), rand_SU3()
        A, B = V1.T @ V1, V2.T @ V2
        tp, tm, _ = pinhole_invariants(A, B)
        assert abs(tm) < 1e-11
        l1 = leading_lyapunov_SU3("LP", A, B, n_steps=250)
        l2 = leading_lyapunov_SU3("LLP", A, B, n_steps=250)
        sym_su3_data.append((tp, 0.0, l1 / lf_LP, l2 / lf_LLP))

    bins = [(-3.0, -1.5), (-1.5, 0.0), (0.0, 1.5), (1.5, 3.0), (3.0, 4.5), (4.5, 6.0)]
    print(f"\n  {'tau_+ bin':<12} | {'Haar SU(3) (n, <|t-|>, LP, LLP, isl)':<39} | {'Sym SU(3) t-=0 (n, LP, LLP, isl)':<34} | {'SO(3) t-=0 (n, LP, LLP, isl)':<32}")
    print("  " + "-" * 126)
    for lo, hi in bins:
        s_su = [d for d in su3_data if lo <= d[0] < hi]
        s_sy = [d for d in sym_su3_data if lo <= d[0] < hi]
        s_so = [d for d in so3_data if lo <= d[0] < hi]
        def fmt_su(arr):
            if not arr: return "n=0"
            return f"n={len(arr):3d} t-={np.mean([x[1] for x in arr]):4.2f} LP={np.mean([x[2] for x in arr]):.3f} LLP={np.mean([x[3] for x in arr]):.3f} i={np.mean([x[2]<0.05 for x in arr]):.2f}"
        def fmt_0(arr):
            if not arr: return "n=0"
            return f"n={len(arr):3d} LP={np.mean([x[2] for x in arr]):.3f} LLP={np.mean([x[3] for x in arr]):.3f} i={np.mean([x[2]<0.05 for x in arr]):.2f}"
        print(f"  [{lo:+4.1f},{hi:+4.1f}) | {fmt_su(s_su):<39} | {fmt_0(s_sy):<34} | {fmt_0(s_so):<32}")

    # Within Haar SU(3) itself, stratify by |tau_-| inside the densest tau_+ bin [-1.5, +1.5]:
    mid = [d for d in su3_data if -1.5 <= d[0] < 1.5]
    print(f"\n  (2C) WITHIN HAAR SU(3) AT FIXED tau_+ in [-1.5, +1.5) (n={len(mid)}): CORRELATION OF LP LYAPUNOV WITH |tau_-|:")
    if len(mid) > 10:
        t_arr = np.array([x[1] for x in mid])
        l_arr = np.array([x[2] for x in mid])
        corr = float(np.corrcoef(t_arr, l_arr)[0, 1])
        q33, q66 = np.quantile(t_arr, [0.33, 0.67])
        lo_g = l_arr[t_arr <= q33]
        md_g = l_arr[(t_arr > q33) & (t_arr <= q66)]
        hi_g = l_arr[t_arr > q66]
        print(f"    Pearson r(|tau_-|, lam1(LP)/lf) = {corr:+.4f}")
        print(f"    Low  |tau_-| <= {q33:.2f}: mean LP/lf = {np.mean(lo_g):.4f} +/- {np.std(lo_g)/np.sqrt(len(lo_g)):.4f} (n={len(lo_g)})")
        print(f"    Mid  |tau_-| in ({q33:.2f},{q66:.2f}]: mean LP/lf = {np.mean(md_g):.4f} +/- {np.std(md_g)/np.sqrt(len(md_g)):.4f} (n={len(md_g)})")
        print(f"    High |tau_-| >  {q66:.2f}: mean LP/lf = {np.mean(hi_g):.4f} +/- {np.std(hi_g)/np.sqrt(len(hi_g)):.4f} (n={len(hi_g)})")

    # Summary statistics across all 3 ensembles
    print("\n  (2D) GLOBAL ENSEMBLE AVERAGES FOR SINGLE TICK 'LP':")
    for nm, arr in [("Haar SU(3)^2 (generic chiral)", su3_data),
                    ("Symmetric SU(3)^2 (tau_- = 0)", sym_su3_data),
                    ("Haar SO(3)^2 (tau_- = 0)", so3_data)]:
        lps = np.array([x[2] for x in arr])
        print(f"    {nm:<32}: <lam1(LP)/ln(phi)> = {np.mean(lps):.4f} (min={np.min(lps):.4f}, max={np.max(lps):.4f}, regular_frac={np.mean(lps<0.05):.4f})")

def main():
    print("=" * 92)
    print("TRACK A1: NON-ABELIAN SU(3) OPEN-HOLE DYNAMICS ACROSS THE 2D PINHOLE SIMPLEX (P-945, P-949)")
    print("=" * 92)
    verify_foundations()
    analyze_distinguished_vertices()
    run_2d_simplex_and_chirality_comparison()
    print("\n" + "=" * 92)
    print("TRACK A1 COMPLETED CLEANLY.")
    print("=" * 92)

if __name__ == "__main__":
    main()
