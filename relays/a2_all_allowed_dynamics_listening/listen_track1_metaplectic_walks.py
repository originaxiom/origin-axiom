#!/usr/bin/env python3
"""
Track 1 Pure-Listening Notebook: All-Allowed Word Path Sums & Metaplectic
Phase-Space Quantum Walks on (L, R) in SL(2, Z).

Guardrails 7-11 strictly enforced:
  - Claim-free scratch listening (no verdict assertions on outcomes).
  - Assert ONLY foundational identities (group laws, unitarity, Haar invariance).
  - Pure mathematical vocabulary only; whole-family tables across all primes
    p <= 13 (Cayley) and all odd N <= 29 (metaplectic Weil quantization).
"""

import math
import numpy as np


def mean_level_spacing_ratio(angles: np.ndarray) -> float:
    """Adjacent gap ratio <r> for eigenangles on the circle [0, 2pi)
    (after removing exact degeneracies < 1e-10).
    Baselines: Poisson = 0.3863, COE = 0.5307, CUE = 0.5996.
    """
    ang = np.sort(np.mod(angles, 2.0 * math.pi))
    # Deduplicate exact degeneracies
    uniq = [ang[0]]
    for a in ang[1:]:
        if a - uniq[-1] > 1e-9:
            uniq.append(a)
    if len(uniq) > 1 and (2.0 * math.pi - uniq[-1] + uniq[0]) < 1e-9:
        uniq.pop()
    if len(uniq) < 4:
        return float('nan')
    u = np.array(uniq)
    gaps = np.diff(np.append(u, u[0] + 2.0 * math.pi))
    r_vals = []
    for i in range(len(gaps)):
        g1 = gaps[i]
        g2 = gaps[(i + 1) % len(gaps)]
        if max(g1, g2) > 1e-12:
            r_vals.append(min(g1, g2) / max(g1, g2))
    return float(np.mean(r_vals))


# =============================================================================
# Part 1A: Finite-Quotient Cayley Transfer Operators on PSL(2, F_p)
# =============================================================================
def build_psl2_fp(p: int):
    """Build exact element list and left-multiplication permutations for L, R in PSL(2, F_p)."""
    elems = []
    idx = {}
    for a in range(p):
        for b in range(p):
            for c in range(p):
                for d in range(p):
                    if (a * d - b * c) % p == 1:
                        # Canonical representative in PSL_2: first nonzero entry < p/2 (or >0 for p=2)
                        m = (a, b, c, d)
                        neg = ((-a) % p, (-b) % p, (-c) % p, (-d) % p)
                        canon = min(m, neg)
                        if canon not in idx:
                            idx[canon] = len(elems)
                            elems.append(canon)
    n = len(elems)
    expected = 6 if p == 2 else (p * (p * p - 1)) // 2
    assert n == expected

    def mul_canon(X, Y):
        a = (X[0] * Y[0] + X[1] * Y[2]) % p
        b = (X[0] * Y[1] + X[1] * Y[3]) % p
        c = (X[2] * Y[0] + X[3] * Y[2]) % p
        d = (X[2] * Y[1] + X[3] * Y[3]) % p
        m = (a, b, c, d)
        neg = ((-a) % p, (-b) % p, (-c) % p, (-d) % p)
        return min(m, neg)

    L_g = (1, 1 % p, 0, 1)
    R_g = (1, 0, 1 % p, 1)
    perm_L = np.array([idx[mul_canon(L_g, g)] for g in elems], dtype=int)
    perm_R = np.array([idx[mul_canon(R_g, g)] for g in elems], dtype=int)
    return n, perm_L, perm_R


def listen_1a():
    print("=" * 80)
    print("TRACK 1A: ALL-ALLOWED CAYLEY TRANSFER OPERATORS ON PSL(2, F_p) (p = 2..11)")
    print("=" * 80)
    thetas = [0.0, math.pi / 4, math.pi / 3, math.pi / 2, 2 * math.pi / 3, math.pi]
    print("  Table 1A.1: Non-trivial spectral radius rho(T_theta) and ker dim of T_theta = (L + e^{i theta} R)/2")
    hdr = "  p  | |G|  | " + " | ".join(f"th={th/math.pi:.2f}pi (rho,ker)" for th in thetas)
    print(hdr)
    for p in (2, 3, 5, 7, 11):
        n, pL, pR = build_psl2_fp(p)
        ML = np.zeros((n, n), dtype=np.complex128)
        MR = np.zeros((n, n), dtype=np.complex128)
        ML[pL, np.arange(n)] = 1.0
        MR[pR, np.arange(n)] = 1.0
        # Sanity: unitarity & L^p = I, R^p = I
        assert np.allclose(ML @ ML.conj().T, np.eye(n))
        assert np.allclose(np.linalg.matrix_power(ML, p), np.eye(n))
        # Project out trivial constant vector v0 = (1,...,1)/sqrt(n)
        row_cells = []
        for th in thetas:
            T = 0.5 * (ML + np.exp(1j * th) * MR)
            # Eigenvalues
            ev = np.linalg.eigvals(T)
            # Remove the 1 trivial eigenvalue (1 + e^{i th})/2
            triv = 0.5 * (1.0 + np.exp(1j * th))
            i_triv = int(np.argmin(np.abs(ev - triv)))
            ev_nt = np.delete(ev, i_triv)
            rho = float(np.max(np.abs(ev_nt)))
            kdim = int(np.sum(np.abs(ev) < 1e-9))
            row_cells.append(f"{rho:.4f}, k={kdim:3d}")
        print(f"  {p:2d} | {n:4d} | " + " | ".join(f"{c:>18s}" for c in row_cells))

    print("\n  Table 1A.2: Reversible Hermitian W_theta = (L + L^-1 + e^{i th} R + e^{-i th} R^-1)/4 on PSL(2, F_p)")
    for p in (2, 3, 5, 7, 11):
        n, pL, pR = build_psl2_fp(p)
        ML = np.zeros((n, n), dtype=np.complex128)
        MR = np.zeros((n, n), dtype=np.complex128)
        ML[pL, np.arange(n)] = 1.0
        MR[pR, np.arange(n)] = 1.0
        cells = []
        for th in (0.0, math.pi / 3, math.pi / 2, math.pi):
            W = 0.25 * (ML + ML.conj().T + np.exp(1j * th) * MR + np.exp(-1j * th) * MR.conj().T)
            assert np.allclose(W, W.conj().T)
            ev = np.linalg.eigvalsh(W)
            triv = 0.5 * (1.0 + math.cos(th))
            i_triv = int(np.argmin(np.abs(ev - triv)))
            ev_nt = np.delete(ev, i_triv)
            rho = float(np.max(np.abs(ev_nt)))
            kdim = int(np.sum(np.abs(ev) < 1e-9))
            cells.append(f"th={th/math.pi:.2f}pi: rho={rho:.4f}, k={kdim:3d}")
        print(f"  p={p:2d} (|G|={n:4d}): " + " | ".join(cells))


# =============================================================================
# Part 1B: Canonical Weil / Metaplectic Quantization on Phase Space T^2_N
# =============================================================================
def build_weil_ul_ur(N: int):
    """Canonical zero-parameter Weil unitary representation of SL(2, Z/NZ) for odd N >= 3."""
    assert N % 2 == 1 and N >= 3
    w = np.exp(2j * math.pi / N)
    inv2 = (N + 1) // 2
    j = np.arange(N)
    US = (w ** np.outer(j, j)) / math.sqrt(N)
    UT = np.diag(w ** ((inv2 * (j * j)) % N))
    # Foundational sanity assertions (unitarity, S^2 = parity P, (S T)^3 = phase * I)
    P = np.zeros((N, N), dtype=np.complex128)
    for k in range(N):
        P[(-k) % N, k] = 1.0
    assert np.allclose(US @ US.conj().T, np.eye(N), atol=1e-13)
    assert np.allclose(UT @ UT.conj().T, np.eye(N), atol=1e-13)
    assert np.allclose(US @ US, P, atol=1e-13)
    ST3 = np.linalg.matrix_power(US @ UT, 3)
    phase = ST3[0, 0]
    assert abs(abs(phase) - 1.0) < 1e-13 and np.allclose(ST3, phase * np.eye(N), atol=1e-12)
    UL = UT
    UR = US.conj().T @ UT.conj().T @ US
    return UL, UR, US, P


def listen_1b():
    print("\n" + "=" * 80)
    print("TRACK 1B: METAPLECTIC / WEIL PHASE-SPACE ENSEMBLE ON T^2_N (ALL ODD N = 3..29)")
    print("=" * 80)
    Ns = [3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 29]

    # Guardrail 3: Haar unitary basis-scrambling check on N = 11
    rng = np.random.default_rng(20261227)
    UL11, UR11, _, _ = build_weil_ul_ur(11)
    Z = rng.standard_normal((11, 11)) + 1j * rng.standard_normal((11, 11))
    U_h, _ = np.linalg.qr(Z)
    sv1 = np.linalg.svd(UL11 @ UR11 - UR11 @ UL11, compute_uv=False)
    sv2 = np.linalg.svd(U_h @ (UL11 @ UR11 - UR11 @ UL11) @ U_h.conj().T, compute_uv=False)
    assert float(np.max(np.abs(sv1 - sv2))) < 1e-13

    # 1. Equal-weight path-sum operator A(alpha) = (e^{i a} U_L + e^{-i a} U_R)/2 & commutator [U_L, U_R]
    print("\n  Table 1B.1: Path-sum A(alpha) persistent modes (|lam|=1, ker) & commutator [U_L, U_R] across odd N")
    print(f"  {'N':>3s} | {'rho(a=0)':>8s} {'#u(0)':>5s} {'k(0)':>4s} | {'rho(pi/4)':>9s} {'#u':>3s} {'k':>3s} | {'rho(pi/2)':>9s} {'#u':>3s} {'k':>3s} | {'ker[L,R]':>8s} {'min_sv':>8s} {'max_sv':>8s}")
    for N in Ns:
        UL, UR, _, _ = build_weil_ul_ur(N)
        stats = []
        for a in (0.0, math.pi / 4, math.pi / 2):
            A = 0.5 * (np.exp(1j * a) * UL + np.exp(-1j * a) * UR)
            ev = np.linalg.eigvals(A)
            rho = float(np.max(np.abs(ev)))
            n_unit = int(np.sum(np.abs(np.abs(ev) - 1.0) < 1e-9))
            n_ker = int(np.sum(np.abs(ev) < 1e-9))
            stats.append((rho, n_unit, n_ker))
        comm = UL @ UR - UR @ UL
        sv = np.linalg.svd(comm, compute_uv=False)
        k_comm = int(np.sum(sv < 1e-10))
        min_nz = float(sv[sv >= 1e-10][-1]) if np.any(sv >= 1e-10) else 0.0
        print(f"  {N:3d} | {stats[0][0]:8.5f} {stats[0][1]:5d} {stats[0][2]:4d} | "
              f"{stats[1][0]:9.5f} {stats[1][1]:3d} {stats[1][2]:3d} | "
              f"{stats[2][0]:9.5f} {stats[2][1]:3d} {stats[2][2]:3d} | "
              f"{k_comm:8d} {min_nz:8.5f} {float(sv[0]):8.5f}")

    # 2. Strictly Unitary Coin Quantum Walks Q_0 (Hadamard) and Q_{pi/2} (Symmetric phase coin)
    print("\n  Table 1B.2: Strictly Unitary Quantum Walks Q_0 (Hadamard) & Q_{pi/2} (Symmetric) in U(2N)")
    print("  (Baselines: Poisson <r>=0.3863, COE=0.5307, CUE=0.5996; Haar IPR ~ 2/(2N))")
    print(f"  {'N':>3s} | {'Q0: #uniq':>9s} {'<r>(P+)':>8s} {'<r>(P-)':>8s} {'meanIPR*2N':>10s} | {'Qpi/2: #uniq':>12s} {'<r>(P+)':>8s} {'<r>(P-)':>8s} {'meanIPR*2N':>10s}")
    C0 = np.array([[1., 1.], [1., -1.]], dtype=np.complex128) / math.sqrt(2.0)
    Cp = np.array([[1., 1j], [1j, 1.]], dtype=np.complex128) / math.sqrt(2.0)
    for N in Ns:
        UL, UR, _, P = build_weil_ul_ur(N)
        # Note P commutes with both UL and UR! Split into P = +1 (dim (N+1)/2) and P = -1 (dim (N-1)/2) sectors!
        assert np.allclose(P @ UL, UL @ P) and np.allclose(P @ UR, UR @ P)
        # Build orthonormal parity basis:
        v_plus = []
        v_minus = []
        e0 = np.zeros(N, dtype=np.complex128); e0[0] = 1.0
        v_plus.append(e0)
        for k in range(1, (N + 1) // 2):
            ep = np.zeros(N, dtype=np.complex128); ep[k] = ep[N - k] = 1.0 / math.sqrt(2.0)
            em = np.zeros(N, dtype=np.complex128); em[k] = 1.0 / math.sqrt(2.0); em[N - k] = -1.0 / math.sqrt(2.0)
            v_plus.append(ep)
            v_minus.append(em)
        Vp = np.column_stack(v_plus)   # N x (N+1)/2
        Vm = np.column_stack(v_minus)  # N x (N-1)/2
        ULp, URp = Vp.conj().T @ UL @ Vp, Vp.conj().T @ UR @ Vp
        ULm, URm = Vm.conj().T @ UL @ Vm, Vm.conj().T @ UR @ Vm

        out_pair = []
        for C in (C0, Cp):
            S_full = np.block([[UL, np.zeros((N, N))], [np.zeros((N, N)), UR]])
            Q = np.kron(C, np.eye(N)) @ S_full
            assert np.allclose(Q @ Q.conj().T, np.eye(2 * N), atol=1e-12)
            ev, vec = np.linalg.eig(Q)
            angs = np.angle(ev)
            uniq = len(np.unique(np.round(np.mod(angs, 2 * math.pi), 7)))
            ipr_scaled = float(np.mean(np.sum(np.abs(vec) ** 4, axis=0)) * (2 * N))

            # Parity blocks:
            np_dim, nm_dim = Vp.shape[1], Vm.shape[1]
            Qp = np.kron(C, np.eye(np_dim)) @ np.block([[ULp, np.zeros((np_dim, np_dim))], [np.zeros((np_dim, np_dim)), URp]])
            Qm = np.kron(C, np.eye(nm_dim)) @ np.block([[ULm, np.zeros((nm_dim, nm_dim))], [np.zeros((nm_dim, nm_dim)), URm]])
            rp = mean_level_spacing_ratio(np.angle(np.linalg.eigvals(Qp)))
            rm = mean_level_spacing_ratio(np.angle(np.linalg.eigvals(Qm)))
            out_pair.append((uniq, rp, rm, ipr_scaled))
        (u0, rp0, rm0, ip0), (u1, rp1, rm1, ip1) = out_pair
        print(f"  {N:3d} | {u0:9d} {rp0:8.4f} {rm0:8.4f} {ip0:10.3f} | {u1:12d} {rp1:8.4f} {rm1:8.4f} {ip1:10.3f}")

    # 3. Also check spectral radius of A(alpha) over a fine alpha scan for N = 5, 7, 11, 13!
    print("\n  Table 1B.3: Exact unit-circle / zero-mode scan of A(alpha) = (e^{i a} U_L + e^{-i a} U_R)/2")
    for N in (3, 5, 7, 9, 11, 13, 15, 17, 19):
        UL, UR, _, _ = build_weil_ul_ur(N)
        # Note: A(alpha) has an eigenvalue on unit circle |lam|=1 iff U_L v = e^{i(phi - alpha)} v and U_R v = e^{i(phi + alpha)} v
        # i.e. U_L^{-1} U_R v = e^{2 i alpha} v... wait: A(alpha) v = lam v with |lam|=1 iff U_L v and e^{-2 i alpha} U_R v are EQUAL!
        # i.e. (U_L^dag U_R) v = e^{2 i alpha} v!! (Exact unitary eigenvalue problem!)
        # WAIT: Check ALL eigenvalues of U_L^dag U_R!!
        # That is LITERALLY B2121's "undo L, then do R" = U_L^{-1} U_R!!
        ev_lr = np.linalg.eigvals(UL.conj().T @ UR)
        angs = np.sort(np.mod(np.angle(ev_lr) / (2.0 * math.pi), 1.0))
        # Check order of U_L^dag U_R:
        ord_lr = None
        Mpow = np.eye(N, dtype=np.complex128)
        LR = UL.conj().T @ UR
        for k in range(1, 25):
            Mpow = Mpow @ LR
            ph = Mpow[0, 0]
            if abs(abs(ph) - 1.0) < 1e-10 and np.allclose(Mpow, ph * np.eye(N), atol=1e-10):
                ord_lr = k
                break
        # Check exact eigenvalues of U_L^dag U_R:
        tr_lr = np.trace(LR)
        print(f"  N={N:2d}: proj_order(U_L^-1 U_R)={str(ord_lr):>4s}, |tr(U_L^-1 U_R)|={abs(tr_lr):7.4f}, "
              f"distinct_ang_fracs={np.round(np.unique(np.round(angs, 6)), 4)[:8]}")


if __name__ == '__main__':
    listen_1a()
    listen_1b()
    print("\nTRACK 1 PURE LISTENING COMPLETE.")
