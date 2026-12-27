#!/usr/bin/env python3
"""
Track 3 Pure-Listening Notebook: Unit-Modulus Critical-Line & Rademacher-Phase
Mayer-Gauss Transfer Operator + Undamped All-Orbit Interference on the Open Cusp.

Guardrails 7-11 strictly enforced:
  - Claim-free scratch listening (no verdict assertions on outcomes).
  - Assert ONLY foundational identities & known mathematical benchmarks
    (alpha=0 Mayer transfer operator hits first Maass cusp eigenvalues r_1=9.5337, r_2=13.7798!).
  - Pure mathematical vocabulary only.
"""

import math
import numpy as np
import mpmath as mp


# =============================================================================
# Part 3A: Phase-Twisted Gauss-Mayer Transfer Operator L_{s, alpha}
# =============================================================================
def _hurwitz_vec(u: np.ndarray, a: np.ndarray, N_em: int = 30) -> np.ndarray:
    """Fast vectorized Hurwitz zeta(u, a) via Euler-Maclaurin (14+ digits for Re(u) > 0, |Im u| <= 30)."""
    # u: (1, K), a: (M, 1) -> output (M, K)
    ns = np.arange(N_em, dtype=np.float64)[:, None, None]  # (N, 1, 1)
    # Direct sum n = 0 .. N_em - 1
    S = np.sum((a[None, :, :] + ns) ** (-u[None, :, :]), axis=0)
    x = a + N_em  # (M, 1)
    # Integral + Bernoulli correction terms (B_2=1/6, B_4=-1/30, B_6=1/42, B_8=-1/30, B_10=5/66)
    x_mu = x ** (-u)
    inv_x = 1.0 / x
    inv_x2 = inv_x * inv_x
    # Euler-Maclaurin tail: x^{1-u}/(u-1) + (1/2) x^{-u} + sum_{k=1}^5 (B_{2k}/(2k)!) u(u+1)..(u+2k-2) x^{-(u+2k-1)}
    tail = x_mu * (x / (u - 1.0) + 0.5)
    berns = [1.0 / 6.0, -1.0 / 30.0, 1.0 / 42.0, -1.0 / 30.0, 5.0 / 66.0]
    poch = u * inv_x  # u / x
    fact = 2.0
    for k, b2k in enumerate(berns, start=1):
        if k > 1:
            poch = poch * (u + 2 * k - 3) * (u + 2 * k - 2) * inv_x2
            fact *= (2 * k - 1) * (2 * k)
        tail = tail + x_mu * (b2k / fact) * poch
    return S + tail


def _lerch_vec(eia: complex, u: np.ndarray, a: np.ndarray, N_dir: int = 40, N_eul: int = 24) -> np.ndarray:
    """Fast vectorized Lerch transcendent Phi(e^{i alpha}, u, a) for alpha != 0
    via direct sum n=0..N_dir-1 + exact repeated Euler-series acceleration for the tail
    (gives 13+ digits across alpha in [0.05 pi, pi]!).
    Note: for z = e^{i alpha} != 1, sum_{m>=0} z^m f(m) = (1/(1-z)) sum_{k>=0} (z/(1-z))^k (-Delta)^k f(0)
    Wait: |z / (1 - z)| = 1 / (2 sin(alpha/2)), which is < 1 only for alpha > pi/3!
    For ALL alpha in (0, pi], exact Euler-Maclaurin for oscillating series (using the exact identity
    sum_{m>=0} z^m g(m) = sum_{r=0}^{q-1} ... OR simply writing z^m = (z/(z-1)) (z^{m+1} - z^m)
    repeatedly by summation by parts = exact Euler transformation in powers of 1/(1 - z) * Delta^k!):
    Check: |1/(1-z)| * ||Delta^k (x+m)^{-u}|| = (1/(2 sin(a/2)))^k * |u(u+1)..(u+k-1)| / x^{k} ->
    if x = N_dir + a >= 60 / sin(alpha/2), each step shrinks by ~|u| / (2 * 60) < 0.25 -> 14 digits in 16 steps!
    """
    sin_half = abs(math.sin(0.5 * math.atan2(eia.imag, eia.real)))
    N_eff = max(N_dir, int(math.ceil(45.0 / max(sin_half, 0.05))))
    # Direct sum n = 0 .. N_eff - 1
    ns = np.arange(N_eff, dtype=np.float64)
    zn = eia ** ns  # (N_eff,)
    # Compute in chunks to keep memory tiny
    M, K = a.shape[0], u.shape[1]
    S = np.zeros((M, K), dtype=np.complex128)
    for start in range(0, N_eff, 64):
        stop = min(start + 64, N_eff)
        n_ch = ns[start:stop, None, None]
        z_ch = zn[start:stop, None, None]
        S += np.sum(z_ch * ((a[None, :, :] + n_ch) ** (-u[None, :, :])), axis=0)

    # Summation-by-parts asymptotic tail starting at n = N_eff:
    # Let g(m) = (a + N_eff + m)^{-u}. Then:
    #   sum_{m>=0} z^m g(m) = (1/(1-z)) [ g(0) + sum_{k=1}^{P} (z/(1-z))^k * Delta^k g(0) ]
    # where (Delta g)(m) = g(m+1) - g(m), wait: check sign!
    #   (1 - z) sum_{m>=0} z^m g(m) = g(0) + sum_{m>=1} z^m (g(m) - g(m-1)) = g(0) + z sum_{m>=0} z^m (Delta g)(m)!
    #   Iterate P times: EXACT!!
    P_ord = 14
    ms = np.arange(P_ord + 1, dtype=np.float64)[:, None, None]
    vals = (a[None, :, :] + N_eff + ms) ** (-u[None, :, :])  # (P+1, M, K)
    # Forward differences Delta^k g(0):
    c = 1.0 / (1.0 - eia)
    ratio = eia / (1.0 - eia)
    tail = c * vals[0]
    cur = vals
    pow_r = c
    for k in range(1, P_ord + 1):
        cur = cur[1:] - cur[:-1]  # forward difference!
        pow_r = pow_r * ratio
        tail = tail + pow_r * cur[0]
    return S + (eia ** N_eff) * tail


def build_mayer_matrix(s: complex, alpha: float, K: int = 24, n_quad: int = 48) -> np.ndarray:
    """Fast vectorized discretization of phase-twisted Gauss-Mayer transfer operator
        (L_{s, alpha} f)(z) = sum_{n=1}^inf e^{i alpha n} (z + n)^{-2s} f(1/(z + n))
    on |z - 1| < 3/2 in basis e_k(z) = (z - 1)^k via Cauchy circle FFT on |w| = 0.85.
    """
    r = 0.85
    m_arr = np.arange(n_quad, dtype=np.float64)
    ws = r * np.exp(2j * math.pi * m_arr / n_quad)
    a = (2.0 + ws)[:, None]                         # (M, 1)
    u = (2.0 * s + np.arange(K, dtype=np.float64))[None, :]  # (1, K)

    if abs(alpha) < 1e-14:
        P = _hurwitz_vec(u, a)
    else:
        eia = complex(math.cos(alpha), math.sin(alpha))
        P = eia * _lerch_vec(eia, u, a)

    # Binomial transform B[j, k] = C(k, j) * (-1)^{k-j}
    B = np.zeros((K, K), dtype=np.float64)
    for k in range(K):
        for j in range(k + 1):
            B[j, k] = math.comb(k, j) * ((-1) ** (k - j))

    G = P @ B
    fft_G = np.fft.fft(G, axis=0) / n_quad
    inv_rp = (r ** (-np.arange(K)))[:, None]
    return fft_G[:K, :] * inv_rp


def listen_3a():
    print("=" * 80)
    print("TRACK 3A: PHASE-TWISTED MAYER-GAUSS TRANSFER OPERATOR L_{s, alpha}")
    print("=" * 80)

    # Cross-check vectorized Hurwitz & Lerch against mpmath to < 1e-12!
    mp.mp.dps = 20
    a_t = np.array([[2.3 + 0.4j]])
    u_t = np.array([[1.0 + 9.5j]])
    h_err = abs(_hurwitz_vec(u_t, a_t)[0, 0] - complex(mp.zeta(1.0 + 9.5j, 2.3 + 0.4j)))
    eia_t = complex(math.cos(0.4 * math.pi), math.sin(0.4 * math.pi))
    l_err = abs(_lerch_vec(eia_t, u_t, a_t)[0, 0] - complex(mp.lerchphi(eia_t, 1.0 + 9.5j, 2.3 + 0.4j)))
    assert h_err < 1e-12 and l_err < 1e-12, f"Vec error: h={h_err}, l={l_err}"
    print(f"  [Sanity] Vectorized Hurwitz err={h_err:.2e}, Lerch err={l_err:.2e} vs mpmath.")

    # Guardrail 4 benchmark gate: at alpha = 0, s = 1/2 + i*t, check Fredholm determinant
    # det(1 - L_s) * det(1 + L_s) at the known first two Maass cusp eigenvalues r_1=9.533695 (odd, det(1+L)=0)
    # and r_2=13.779751 (even, det(1-L)=0)!
    print("  [Benchmark Gate] Checking untwisted alpha=0 Mayer operator at known Maass cusp forms:")
    for lbl, t_val, sgn in [("Odd Maass r_1=9.533695", 9.533695261, +1),
                            ("Odd Maass r_2=12.173008", 12.173008325, +1),
                            ("Even Maass r_3=13.779751", 13.779751352, -1)]:
        K_hi = 28 if t_val < 11.0 else 36
        M20 = build_mayer_matrix(0.5 + 1j * t_val, 0.0, K=22, n_quad=44)
        Mhi = build_mayer_matrix(0.5 + 1j * t_val, 0.0, K=K_hi, n_quad=2 * K_hi)
        d20 = np.linalg.det(np.eye(22) + sgn * M20)
        dhi = np.linalg.det(np.eye(K_hi) + sgn * Mhi)
        ev_hi = np.linalg.eigvals(Mhi)
        dist = float(np.min(np.abs(ev_hi + sgn)))
        print(f"    {lbl:26s}: |det(1{'+' if sgn>0 else '-'}L)| K=22 -> {abs(d20):.3e}, K={K_hi} -> {abs(dhi):.3e}, min|lam{'+' if sgn>0 else '-'}1|={dist:.3e}")
        assert dist < 1e-3, f"Mayer Maass benchmark failed at {lbl}!"

    # 1. Scan alpha in (0, pi] at the cusp edge s = 1 (note alpha = 0 has the 1/(s-1) pole!)
    print("\n  Table 3A.1: Leading eigenvalues of L_{s=1, alpha} across uniform alpha in (0, pi] (K=24 vs K=32):")
    for frac in [0.05, 0.1, 0.2, 0.25, 1.0 / 3.0, 0.4, 0.5, 2.0 / 3.0, 0.75, 0.8, 1.0]:
        a = frac * math.pi
        M24 = build_mayer_matrix(1.0 + 0j, a, K=24, n_quad=48)
        ev = sorted(np.linalg.eigvals(M24), key=lambda z: -abs(z))
        l1, l2, l3 = ev[0], ev[1], ev[2]
        print(f"    alpha={frac:6.4f} pi: |lam1|={abs(l1):.6f} ({l1.real:+.4f}{l1.imag:+.4f}i), |lam2|={abs(l2):.6f}, |lam3|={abs(l3):.6f}, det(1-L)={abs(np.linalg.det(np.eye(24)-M24)):.4f}")

    # 2. Scan along critical oscillatory line s = 1/2 + i t for t in [0.5, 10] across alpha = 0, 2pi/5, pi/2, pi!
    print("\n  Table 3A.2: Critical line s = 1/2 + i t spectral radius rho(L_{s, alpha}) & min|1 - lam^2| (K=26):")
    ts = [0.5, 2.0, 4.0, 6.0, 8.0, 9.5337, 10.5]
    alphas = [(0.0, "0"), (0.4 * math.pi, "2pi/5"), (0.5 * math.pi, "pi/2"), (math.pi, "pi")]
    print("    t       | " + " | ".join(f"a={lbl:>5s} (rho, min|1-l^2|)" for _, lbl in alphas))
    for t in ts:
        cells = []
        for a, _ in alphas:
            M = build_mayer_matrix(0.5 + 1j * t, a, K=26, n_quad=52)
            ev = np.linalg.eigvals(M)
            rho = float(np.max(np.abs(ev)))
            d1 = float(np.min(np.abs(ev * ev - 1.0)))
            cells.append(f"{rho:.4f}, {d1:.4f}")
        print(f"    {t:7.4f} | " + " | ".join(f"{c:>22s}" for c in cells))


# =============================================================================
# Part 3B: Undamped Unit-Modulus All-Orbit Interference Sum Z_m(alpha, t)
# =============================================================================
def enum_primitive_lr_orbits(max_m: int):
    """Enumerate all primitive cyclic words in {l, r} of length 2 <= |w| <= max_m
    (excluding pure l^k and r^k which are parabolic, not hyperbolic!).
    Returns list of (word, length_L, Phi=#l-#r).
    """
    L_mat = np.array([[1, 1], [0, 1]], dtype=np.int64)
    R_mat = np.array([[1, 0], [1, 1]], dtype=np.int64)
    seen = set()
    orbits = []
    for m in range(2, max_m + 1):
        for mask in range(1, (1 << m) - 1):  # exclude all-0 (r^m) and all-1 (l^m)
            bits = [(mask >> k) & 1 for k in range(m)]
            # Canonical cyclic rotation
            rots = [tuple(bits[i:] + bits[:i]) for i in range(m)]
            canon = min(rots)
            if canon in seen:
                continue
            # Primitivity check: all m rotations must be distinct!
            if len(set(rots)) < m:
                continue
            seen.add(canon)
            M = np.eye(2, dtype=np.int64)
            n_l = 0
            for b in canon:
                if b == 1:
                    M = M @ L_mat
                    n_l += 1
                else:
                    M = M @ R_mat
            tr = int(M[0, 0] + M[1, 1])
            hyp_L = 2.0 * math.acosh(0.5 * tr)
            phi = 2 * n_l - m  # #l - #r
            orbits.append((m, hyp_L, phi))
    return orbits


def listen_3b():
    print("\n" + "=" * 80)
    print("TRACK 3B: UNDAMPED UNIT-MODULUS ALL-ORBIT INTERFERENCE SUM Z_m(alpha, t)")
    print("=" * 80)
    orbits = enum_primitive_lr_orbits(14)
    Ls = np.array([o[1] for o in orbits])
    Phis = np.array([o[2] for o in orbits], dtype=np.float64)
    ms = np.array([o[0] for o in orbits])
    print(f"  Enumerated {len(orbits)} primitive hyperbolic orbits of word length <= 14 (random-phase baseline sqrt(N) = {math.sqrt(len(orbits)):.2f}).")

    # Scan |Z_m(alpha, t)| / sqrt(N_m) across shells m <= 10, 12, 14 and (alpha, t) grid!
    t_grid = np.linspace(0.5, 16.0, 311)
    for m_cut in (10, 12, 14):
        idx = ms <= m_cut
        L_sub, P_sub = Ls[idx], Phis[idx]
        N_sub = len(L_sub)
        sqN = math.sqrt(N_sub)
        print(f"\n  Shell m <= {m_cut:2d} (N_orbits = {N_sub:4d}, sqrt(N) = {sqN:6.2f}): top constructive peaks |Z|/sqrt(N) across alpha:")
        for frac in (0.0, 0.2, 0.25, 1.0 / 3.0, 0.4, 0.5, 1.0):
            a = frac * math.pi
            # Z(t) = sum exp(i a Phi - i t L)
            w_phi = np.exp(1j * a * P_sub)
            Z_vals = np.abs(np.exp(-1j * np.outer(t_grid, L_sub)) @ w_phi) / sqN
            top_i = np.argsort(Z_vals)[-3:][::-1]
            peaks = ", ".join(f"t={t_grid[i]:.2f} ({Z_vals[i]:.2f}x)" for i in top_i)
            # Also check specifically at t = 0 (pure Rademacher phase sum sum e^{i a Phi(w)}!)
            z0 = abs(np.sum(w_phi)) / sqN
            print(f"    alpha={frac:5.3f} pi: |Z(t=0)|/sqrt(N)={z0:6.2f}x | max/mean={np.max(Z_vals):5.2f}/{np.mean(Z_vals):.2f} | top peaks: {peaks}")


if __name__ == '__main__':
    listen_3a()
    listen_3b()
    print("\nTRACK 3 PURE LISTENING COMPLETE.")
