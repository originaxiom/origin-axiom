#!/usr/bin/env python3
"""
Stage 4 (Probe C):
  Part 4A: Intrinsic P-980 Equilibrium Uniqueness & Exact Relaxation Gap
           via Mayer-Ruelle Transfer Operator L_1 (Zero Hand-Inserted Rules)
  Part 4B: Exact Two-Touch Order-Memory Kernel M_{A,B}(n) on L_1
           + Independent Ulam-Cylinder Check + Detailed-Balance Negative Control
  Part 4C: Emergent 3+1 Lorentzian Metric & Krein-Rutman Causal Rest Frame
           Across ALL 21 Primitive 3D Hyperbolic Bundles (n = 2..6) in SO^+(3,1)
           + GL_4(R) Frame-Scrambling Invariance + Flat Pbca Negative Control

Completely standalone (zero imports from other relays). Strictly 0 of 19.
"""

import cmath
import math
import numpy as np
import mpmath as mp
from scipy.optimize import root

mp.mp.dps = 65
np.set_printoptions(precision=6, suppress=True)


# =============================================================================
# PART 4A & 4B: Mayer-Ruelle Transfer Operator L_1 & Two-Touch Order Memory
# =============================================================================

def build_mayer_matrix(K, s=1):
    """Exact K x K Taylor representation of Mayer's Ruelle transfer operator L_s
    on disk D_1 = {|z - 1| < 3/2} in basis e_k(z) = (z - 1)^k, computed at 50 dps
    to avoid alternating binomial cancellation, then returned as float64 + mp.matrix."""
    s_mp = mp.mpf(s)
    # Precompute zeta(2s + p) - 1 for p = 0 .. 2K
    zvals = [mp.zeta(2 * s_mp + p) - 1 for p in range(2 * K + 2)]
    # Precompute factorials & binomials
    fact = [mp.factorial(i) for i in range(2 * K + 2)]
    L_mp = mp.matrix(K, K)
    for m in range(K):
        sgn_m = mp.mpf(-1) ** m
        inv_m_fact = mp.mpf(1) / fact[m]
        for k in range(K):
            acc = mp.mpf(0)
            for r in range(k + 1):
                binom_kr = fact[k] / (fact[r] * fact[k - r])
                sgn_kr = mp.mpf(-1) ** (k - r)
                # Pochhammer (2s + r)_m = (2s + r + m - 1)! / (2s + r - 1)! (for integer 2s)
                a = int(2 * s) + r
                poch = fact[a + m - 1] / fact[a - 1]
                acc += binom_kr * sgn_kr * poch * zvals[r + m]
            L_mp[m, k] = sgn_m * inv_m_fact * acc
    L_np = np.array([[float(L_mp[i, j]) for j in range(K)] for i in range(K)], dtype=float)
    return L_np, L_mp


def run_part_4a_4b():
    print("=" * 84)
    print("PART 4A: Intrinsic P-980 Equilibrium & Spectral Gap (Mayer-Ruelle L_1, Zero Knobs)")
    print("=" * 84)

    K_ladder = [8, 12, 16, 20, 24, 30, 40]
    print(f"  {'K':>3} | {'lambda_1':>16} | {'lambda_2 (Wirsing)':>18} | {'lambda_3':>14} | {'gap 1-|lam2|':>14} | {'||rho-Gauss||':>13}")
    print("  " + "-" * 92)

    lam2_by_K = {}
    L_store = {}
    rho_store = {}
    for K in K_ladder:
        L_np, L_mp = build_mayer_matrix(K, s=1)
        # Diagonal similarity scaling S_k = (1.5)^k keeps matrix entries O(1) in float64 eig
        sc = np.array([1.5 ** k for k in range(K)], dtype=float)
        L_bal = (L_np * sc[None, :]) / sc[:, None]
        evals, evecs_bal = np.linalg.eig(L_bal)
        idx = np.argsort(-np.abs(evals))
        evals = evals[idx]
        evecs_bal = evecs_bal[:, idx]
        l1 = evals[0].real
        l2 = evals[1].real
        l3 = evals[2].real
        # Functional ell_1(u^m) = int_0^1 (x - 1)^m dx = (-1)^m / (m + 1)
        ell1 = np.array([((-1.0) ** m) / (m + 1.0) for m in range(K)])
        v1 = (evecs_bal[:, 0].real) * sc
        v1 = v1 / float(ell1 @ v1)
        # Exact Gauss invariant density rho_Gauss(1+u) = 1/(ln 2 * (2 + u)) = (1/(2 ln 2)) sum (-1/2)^m u^m
        rho_exact = np.array([((-0.5) ** m) / (2.0 * math.log(2.0)) for m in range(K)])
        rho_err = float(np.linalg.norm(v1 - rho_exact))
        gap = 1.0 - abs(l2)
        lam2_by_K[K] = l2
        L_store[K] = L_np
        rho_store[K] = v1
        print(f"  {K:>3d} | {l1:16.13f} | {l2:+18.14f} | {l3:+14.10f} | {gap:14.11f} | {rho_err:13.3e}")

    # Verify convergence & strict non-normality at K = 40
    K_top = 40
    L_top = L_store[K_top]
    # Compute non-normality in balanced Hardy norm (sc = 1.5^k) so entries are O(1)
    sc_top = np.array([1.5 ** k for k in range(K_top)], dtype=float)
    L_top_bal = (L_top * sc_top[None, :]) / sc_top[:, None]
    non_norm = float(np.linalg.norm(L_top_bal @ L_top_bal.T - L_top_bal.T @ L_top_bal))
    lam2_diff_30_40 = abs(lam2_by_K[40] - lam2_by_K[30])
    assert abs(lam2_by_K[40] - (-0.30366300289873266)) < 1e-12
    assert lam2_diff_30_40 < 1e-9

    # Check direct decay of an arbitrary zero-mean perturbation delta_rho under L_1^n
    K = K_top
    ell1 = np.array([((-1.0) ** m) / (m + 1.0) for m in range(K)])
    rho_eq = rho_store[K]
    # Perturbation: x - <x>_eq -> (1+u) - c_0
    p0 = np.zeros(K)
    p0[0], p0[1] = 1.0, 1.0
    p0 -= float(ell1 @ p0) * rho_eq
    assert abs(float(ell1 @ p0)) < 1e-14
    ratios_pert = []
    v = p0.copy()
    prev_n = np.linalg.norm(v)
    for step in range(1, 13):
        v = L_top @ v
        cur_n = np.linalg.norm(v)
        ratios_pert.append(cur_n / prev_n)
        prev_n = cur_n
    print(f"\n  Non-normality ||[L_1, L_1^T]||_F (Hardy R=3/2, K=40) = {non_norm:.6f} > 0 (strictly non-normal)")
    print(f"  Zero-mean perturbation decay norm ratios (n=9..12): {[float(round(r, 9)) for r in ratios_pert[8:12]]}")
    print(f"  Exact |lambda_2| = {abs(lam2_by_K[40]):.9f} (match err = {abs(ratios_pert[-1] - abs(lam2_by_K[40])):.2e})")

    # Negative Control NC-4A: Pure irrational circle rotation T_alpha(x) = x + alpha (mod 1)
    alpha = (math.sqrt(5.0) - 1.0) / 2.0
    evals_nc4a = np.array([cmath.exp(2j * math.pi * k * alpha) for k in range(-15, 16)])
    gap_nc4a = 1.0 - float(np.max(np.abs(evals_nc4a[np.arange(len(evals_nc4a)) != 15])))
    print(f"  NC-4A (Irrational circle rotation, K=0): max |lam_k| (k!=0) = {1.0 - gap_nc4a:.12f}, spectral gap = {gap_nc4a:.2e}")
    assert abs(gap_nc4a) < 1e-14

    # -------------------------------------------------------------------------
    # PART 4B: Exact Two-Touch Order-Memory Kernel M_{A,B}(n) on L_1
    # -------------------------------------------------------------------------
    print("\n" + "=" * 84)
    print("PART 4B: Exact Two-Touch Order-Memory Kernel M_{A,B}(n) (Zero Hand-Inserted Rules)")
    print("=" * 84)

    # Exact multiplication matrix M_x on basis e_k = u^k where x = 1 + u: (1+u)u^k = u^k + u^{k+1}
    def make_Mx(K):
        Mx = np.eye(K)
        for k in range(K - 1):
            Mx[k + 1, k] = 1.0
        return Mx

    def compute_M_ab(K, n_max=16):
        L = L_store[K]
        rho = rho_store[K]
        ell = np.array([((-1.0) ** m) / (m + 1.0) for m in range(K)])
        # True left eigenvector u1 of truncated L_K (u1^T L_K = lam1 u1^T, u1^T rho = 1)
        # converges to ell as O(2^-K) and eliminates the exact O(2^-K) static floor in L_K^n!
        sc = np.array([1.5 ** k for k in range(K)], dtype=float)
        L_bal = (L * sc[None, :]) / sc[:, None]
        evL, vecL = np.linalg.eig(L_bal.T)
        i0 = int(np.argmax(np.abs(evL)))
        u1 = (vecL[:, i0].real) / sc
        u1 = u1 / float(u1 @ rho)

        Mx = make_Mx(K)
        Mx2 = Mx @ Mx
        vA = Mx @ rho
        vA = vA - float(u1 @ vA) * rho
        vB = Mx2 @ rho
        vB = vB - float(u1 @ vB) * rho
        vals = []
        wA = vA.copy()
        wB = vB.copy()
        for n in range(n_max + 1):
            m_val = float(u1 @ (Mx2 @ wA - Mx @ wB))
            vals.append(m_val)
            wA = L @ wA
            wB = L @ wB
        return vals

    M_ladder = {K: compute_M_ab(K, 16) for K in [12, 16, 20, 24, 30, 40]}
    M40 = M_ladder[40]

    # Independent direct 1D piecewise quadrature for n = 1:
    # M_{x, x^2}(1) = int_0^1 (T(x)^2 * x - T(x) * x^2) * dx / (ln 2 * (1 + x))
    # Sum over intervals I_k = [1/(k+1), 1/k] where T(x) = 1/x - k!
    # Use substitution x = 1/(k + t), t in [0, 1], dx = -dt/(k+t)^2, T(x) = t!
    # Integrand on [0,1]: (t^2/(k+t) - t/(k+t)^2) / (ln 2 * (1 + 1/(k+t)) * (k+t)^2)
    #                   = (t^2 (k+t) - t) / (ln 2 * (k+t+1) * (k+t)^3)
    # Wait: sum over k = 1..5000 + asymptotic tail! Better: exact partial fractions in t!
    # Actually direct mpmath quad over t in [0, 1] for k=1..2000 plus Euler-Maclaurin/tail check!
    # Even better: sum k=1..5000 in numpy Gauss-Legendre 32-pt on [0, 1] + exact analytic tail!
    gl_x, gl_w = np.polynomial.legendre.leggauss(32)
    t_pts = 0.5 * (gl_x + 1.0)
    w_pts = 0.5 * gl_w
    ks = np.arange(1, 20001, dtype=float)[:, None]
    denom = (ks + t_pts + 1.0) * ((ks + t_pts) ** 3)
    num = (t_pts ** 2) * (ks + t_pts) - t_pts
    # Note: num / denom ~ t^2 / k^3 as k -> inf! Sum_{k>20000} t^2 / k^3 ~ t^2 / (2 * 20000^2) ~ 4e-10
    tail = float(np.sum(w_pts * (t_pts ** 2)) / (2.0 * 20000.0 ** 2) / math.log(2.0))
    M1_direct = float(np.sum((num / denom) @ w_pts) / math.log(2.0)) + tail

    print("1. Exact Two-Touch Order-Memory Kernel M_{x, x^2}(n) = <x^2(n) x(0) - x(n) x^2(0)>_eq:")
    print(f"   Direct 1D piecewise quadrature at n=1: {M1_direct:+.12f}")
    print(f"   Mayer L_1 matrix (K=40)        at n=1: {M40[1]:+.12f}  (diff = {abs(M40[1] - M1_direct):.2e})")
    assert abs(M40[1] - M1_direct) < 1e-8

    print(f"\n   {'n':>2} | {'M(n) [K=24]':>16} | {'M(n) [K=40]':>16} | {'|K40-K30|':>10} | {'Ratio M(n)/M(n-1)':>18}")
    print("   " + "-" * 74)
    for n in range(16):
        rat_s = f"{M40[n] / M40[n - 1]:+18.12f}" if n >= 2 else f"{'—':>18}"
        diff30 = abs(M40[n] - M_ladder[30][n])
        print(f"   {n:>2d} | {M_ladder[24][n]:+16.12f} | {M40[n]:+16.12f} | {diff30:10.2e} | {rat_s}")

    asymp_ratio = M40[15] / M40[14]
    print(f"\n   Asymptotic ratio M(15)/M(14) = {asymp_ratio:+.12f}")
    print(f"   Exact Wirsing lambda_2       = {lam2_by_K[40]:+.12f}  (diff = {abs(asymp_ratio - lam2_by_K[40]):.2e})")
    assert abs(M40[0]) < 1e-15
    assert abs(asymp_ratio - lam2_by_K[40]) < 1e-6

    # 2. Independent EXACT Analytical Ulam Finite-Bin Approximation (M = 64..512):
    #    P_{i, j} = M * sum_{k=1}^inf Leb(I_j cap [1/(k + e_{i+1}), 1/(k + e_i)])
    #    Zero aliasing near x -> 0! Cross-checks:
    #      (a) lam_2(Ulam) -> exact Wirsing -0.303663...
    #      (b) continuous pokes (x, x^2) -> reproduces Mayer L_1 M(1) = +0.00853032...
    #      (c) 1-digit cylinder pokes (a_1=1 vs a_1=2) -> vanishes (digit-reversal symmetry!)
    #      (d) 2-digit vs 1-digit poke (a_1=1,a_2=2 vs a_1=2) -> O(1) intrinsic order memory!
    print("\n2. Independent Exact-Analytical Ulam Refinement (M = 64..512; zero aliasing at x->0):")
    print(f"   {'M_bins':>6} | {'lam_2(Ulam)':>12} | {'M_{x,x2}(1)':>13} | {'M_{x,x2}(2)':>13} | {'M_1dig(1)':>11} | {'M_2vs1(1)':>11}")
    print("   " + "-" * 80)
    for M_bins in [64, 128, 256, 512]:
        edges = np.linspace(0.0, 1.0, M_bins + 1)
        P = np.zeros((M_bins, M_bins), dtype=float)
        # For each bin j = [e_j, e_{j+1}], determine which integer branches k = floor(1/x) overlap I_j:
        # For j >= 1: k ranges from max(1, floor(1/e_{j+1})) to ceil(1/e_j)
        # For j == 0 ([0, 1/M]): exact sum k = M .. M + 400 + uniform residual tail (1/(M+401)) distributed uniformly
        for j in range(M_bins):
            a_j, b_j = edges[j], edges[j + 1]
            if j > 0:
                k_min = max(1, int(math.floor(1.0 / b_j)))
                k_max = int(math.ceil(1.0 / a_j))
                ks = range(k_min, k_max + 1)
            else:
                k_min = M_bins
                k_max = M_bins + 400
                ks = range(k_min, k_max + 1)
            for k in ks:
                # Preimage of bin i = [e_i, e_{i+1}] under branch k is [1/(k + e_{i+1}), 1/(k + e_i)]
                # Overlap with [a_j, b_j]: find active i range cleanly
                lo_x = max(a_j, 1.0 / (k + 1.0))
                hi_x = min(b_j, 1.0 / k)
                if hi_x <= lo_x:
                    continue
                # T(x) = 1/x - k maps [lo_x, hi_x] strictly onto [1/hi_x - k, 1/lo_x - k]
                t_lo = max(0.0, 1.0 / hi_x - k)
                t_hi = min(1.0, 1.0 / lo_x - k)
                i_lo = max(0, int(math.floor(t_lo * M_bins)))
                i_hi = min(M_bins - 1, int(math.floor(t_hi * M_bins)))
                for i in range(i_lo, i_hi + 1):
                    p_lo = max(lo_x, 1.0 / (k + edges[i + 1]))
                    p_hi = min(hi_x, 1.0 / (k + edges[i]))
                    if p_hi > p_lo:
                        P[i, j] += (p_hi - p_lo) * M_bins
            if j == 0:
                # Exact remaining mass [0, 1/(k_max + 1)] has measure M_bins / (k_max + 1), distributed uniformly
                rem = 1.0 - float(np.sum(P[:, 0]))
                if rem > 0:
                    P[:, 0] += rem / M_bins
        ev_u, vec_u = np.linalg.eig(P)
        iu = np.argsort(-np.abs(ev_u))
        ev_u = ev_u[iu]
        pi_u = vec_u[:, iu[0]].real
        pi_u /= np.sum(pi_u)
        mids = 0.5 * (edges[:-1] + edges[1:])
        # (b) continuous pokes x, x^2
        Ax, Bx = mids, mids ** 2
        m_x1 = float(np.sum(Bx * (P @ (Ax * pi_u)) - Ax * (P @ (Bx * pi_u))))
        m_x2 = float(np.sum(Bx * (P @ (P @ (Ax * pi_u))) - Ax * (P @ (P @ (Bx * pi_u)))))
        # (c) 1-digit cylinder pokes a_1=1 ([1/2, 1]) vs a_1=2 ([1/3, 1/2])
        A1 = (mids >= 0.5).astype(float)
        B1 = ((mids >= 1.0 / 3.0) & (mids < 0.5)).astype(float)
        m_1d = float(np.sum(B1 * (P @ (A1 * pi_u)) - A1 * (P @ (B1 * pi_u))))
        # (d) 2-digit cylinder (a_1=1, a_2=2) = [2/3, 3/4] vs 1-digit (a_1=2) = [1/3, 1/2]
        A2 = ((mids >= 2.0 / 3.0) & (mids < 0.75)).astype(float)
        m_21 = float(np.sum(B1 * (P @ (A2 * pi_u)) - A2 * (P @ (B1 * pi_u))))
        print(f"   {M_bins:>6d} | {ev_u[1].real:+12.6f} | {m_x1:+13.8f} | {m_x2:+13.8f} | {m_1d:+11.6f} | {m_21:+11.6f}")

    # 3. Negative Control NC-4B: Time-Reversible Markov Chain (Exact Detailed Balance pi_i P_{ji} = pi_j P_{ij})
    M_nc = 64
    rng = np.random.default_rng(420042)
    W_sym = rng.uniform(0.1, 1.0, (M_nc, M_nc))
    W_sym = 0.5 * (W_sym + W_sym.T)  # symmetric conductance matrix -> exact detailed balance!
    col_sums = W_sym.sum(axis=0)
    P_rev = W_sym / col_sums[None, :]  # column-stochastic: P_rev[:, j] sums to 1
    pi_rev = col_sums / np.sum(col_sums)
    assert np.linalg.norm(P_rev @ pi_rev - pi_rev) < 1e-14
    # Verify detailed balance P_rev[i, j] * pi_rev[j] == P_rev[j, i] * pi_rev[i]
    db_err = np.linalg.norm(P_rev * pi_rev[None, :] - (P_rev * pi_rev[None, :]).T)
    assert db_err < 1e-14
    mids_nc = (np.arange(M_nc) + 0.5) / M_nc
    A_nc = mids_nc
    B_nc = mids_nc ** 2
    vA, vB = A_nc * pi_rev, B_nc * pi_rev
    max_M_rev = 0.0
    for n in range(10):
        max_M_rev = max(max_M_rev, abs(float(np.sum(B_nc * vA - A_nc * vB))))
        vA = P_rev @ vA
        vB = P_rev @ vB
    print(f"\n   NC-4B (Reversible detailed-balance chain, db_err={db_err:.1e}): max |M_{{x,x^2}}(0..9)| = {max_M_rev:.2e}")
    assert max_M_rev < 1e-14


# =============================================================================
# PART 4C: Emergent 3+1 Lorentzian Metric & Krein-Rutman Rest Frame (21 Bundles)
# =============================================================================

def is_primitive(w):
    n = len(w)
    return not any(n % d == 0 and w == w[:d] * (n // d) for d in range(1, n))


def canon_cyclic(w):
    return min(w[i:] + w[:i] for i in range(len(w)))


def apply_word_traces(word, x, y, z):
    """Apply punctured-torus trace automorphisms L: (x,y,z)->(z, y, y*z - x), R: (x,y,z)->(x, z, x*z - y)."""
    for ch in word:
        if ch == 'L':
            x, y, z = z, y, y * z - x
        else:
            x, y, z = x, z, x * z - y
    return x, y, z


def build_AB_from_markov(x, y, z):
    """Construct exact SL_2(C) pair (A, B) with tr(A)=x, tr(B)=y, tr(AB)=z, tr([A,B])=-2."""
    # Standard Markoff representation (x^2 + y^2 + z^2 = x*y*z):
    # A = [[x - y/z, x/z^2], [x, y/z]], B = [[y - x/z, -y/z^2], [-y, x/z]]?
    # Verify simpler exact Jorgensen-Bowditch parameterization:
    # A = [[x, -1], [1, 0]]? No, for general (x,y,z) with x^2+y^2+z^2=xyz:
    # Choose A upper/lower symmetric? Let A = [[a, b], [c, d]] with a+d=x, ad-bc=1.
    # Classic Bowditch/Jorgensen exact matrices for tr(A)=x, tr(B)=y, tr(AB)=z, tr([A,B])=-2:
    #   A = (1/z) * [[x*z - y, x], [x, y]]? Check det: (xyz - y^2 - x^2)/z^2 = z^2/z^2 = 1!!
    #   Wait: check tr(A) = (xz - y + y)/z = x! YES!!
    #   B = (1/z) * [[y*z - x, -y], [-y, x]]? Check det: (xyz - x^2 - y^2)/z^2 = 1!! tr(B) = y!!
    #   Check tr(A B): (1/z^2) * [(xz-y)(yz-x) - xy - xy + xy] = (1/z^2)[xyz^2 - x^2 z - y^2 z + xy - xy]
    #                = (1/z^2)[z(xyz - x^2 - y^2)] = (1/z^2)[z^3] = z!!
    #   Check tr([A, B]) = x^2 + y^2 + z^2 - xyz - 2 = -2!!
    A = np.array([[x * z - y, x], [x, y]], dtype=complex) / z
    B = np.array([[y * z - x, -y], [-y, x]], dtype=complex) / z
    return A, B


def find_intertwiner_sl2c(A, B, A2, B2):
    """Find P in SL_2(C) such that P A = A2 P and P B = B2 P."""
    M1 = np.kron(A.T, np.eye(2)) - np.kron(np.eye(2), A2)
    M2 = np.kron(B.T, np.eye(2)) - np.kron(np.eye(2), B2)
    M = np.vstack([M1, M2])
    _, sv, vh = np.linalg.svd(M)
    v = vh[-1, :].conj()
    P = v.reshape((2, 2), order='F')
    d = np.linalg.det(P)
    P = P / cmath.sqrt(d)
    err = max(np.linalg.norm(P @ A - A2 @ P), np.linalg.norm(P @ B - B2 @ P))
    return P, err


def sl2c_to_so31(g):
    """Canonical homomorphism SL_2(C) -> SO^+(3,1) via H(X) -> g H(X) g^dag."""
    paulis = [
        np.array([[1, 0], [0, 1]], dtype=complex),
        np.array([[0, 1], [1, 0]], dtype=complex),
        np.array([[0, -1j], [1j, 0]], dtype=complex),
        np.array([[1, 0], [0, -1]], dtype=complex),
    ]
    Lam = np.zeros((4, 4), dtype=float)
    for nu in range(4):
        M = g @ paulis[nu] @ g.conj().T
        for mu in range(4):
            val = 0.5 * np.trace(paulis[mu] @ M)
            assert abs(val.imag) < 1e-12
            Lam[mu, nu] = val.real
    return Lam


def spinor_to_null4(s):
    """Map spinor s in C^2 to future null vector in R^{1,3}."""
    paulis = [
        np.array([[1, 0], [0, 1]], dtype=complex),
        np.array([[0, 1], [1, 0]], dtype=complex),
        np.array([[0, -1j], [1j, 0]], dtype=complex),
        np.array([[1, 0], [0, -1]], dtype=complex),
    ]
    M = np.outer(s, s.conj())
    return np.array([0.5 * np.trace(p @ M).real for p in paulis], dtype=float)


def bloch_wigner(z):
    zc = mp.mpc(z.real, z.imag)
    return float(mp.im(mp.polylog(2, zc)) + mp.arg(1 - zc) * mp.log(abs(zc)))


def solve_geometric_bundle(word):
    """Find the unique positively oriented geometric SL_2(C) holonomy (A, B, T)
    for orientable punctured-torus bundle w in {L, R}^n."""
    rng = np.random.default_rng(1000 + sum((i + 1) * ord(c) for i, c in enumerate(word)))

    def residual(vec):
        x = complex(vec[0], vec[1])
        y = complex(vec[2], vec[3])
        # z from Markoff x^2 + y^2 + z^2 = x y z -> z = (xy + sqrt(x^2 y^2 - 4(x^2 + y^2))) / 2
        # Better: solve all 3 variables with Markoff equation + two fixed-point equations (x_w = x, y_w = y)!
        z = complex(vec[4], vec[5])
        xw, yw, zw = apply_word_traces(word, x, y, z)
        r1 = xw - x
        r2 = yw - y
        r3 = x * x + y * y + z * z - x * y * z
        return [r1.real, r1.imag, r2.real, r2.imag, r3.real, r3.imag]

    seen_xyz = []
    for trial in range(500):
        # Diverse complex seeds (focusing near typical Markoff fixed points |x|,|y|,|z| ~ 1..3)
        scale = 2.5 if trial < 250 else 4.0
        xr = rng.uniform(-scale, scale)
        xi = rng.uniform(-scale, scale)
        yr = rng.uniform(-scale, scale)
        yi = rng.uniform(-scale, scale)
        zr = rng.uniform(-scale, scale)
        zi = rng.uniform(-scale, scale)
        method = "hybr" if (trial % 2 == 0) else "lm"
        sol = root(residual, [xr, xi, yr, yi, zr, zi], method=method, tol=1e-13)
        if not sol.success or np.linalg.norm(sol.fun) > 1e-10:
            continue
        x = complex(sol.x[0], sol.x[1])
        y = complex(sol.x[2], sol.x[3])
        z = complex(sol.x[4], sol.x[5])
        if abs(x) < 1e-3 or abs(y) < 1e-3 or abs(z) < 1e-3:
            continue
        # Verify zw == z too!
        xw, yw, zw = apply_word_traces(word, x, y, z)
        if abs(zw - z) > 1e-9:
            continue
        # Deduplicate
        if any(abs(x - a) + abs(y - b) + abs(z - c) < 1e-5 for a, b, c in seen_xyz):
            continue
        seen_xyz.append((x, y, z))

        # Check geometric positive orientation across all ideal tetrahedra in the layered triangulation
        A, B = build_AB_from_markov(x, y, z)
        Am, Bm = A.copy(), B.copy()
        shapes = []
        orients = []
        ok = True
        for ch in word:
            if ch == 'L':
                An, Bn = Am @ Bm, Bm
            else:
                An, Bn = Am, Am @ Bm
            Cm = An @ Bn @ np.linalg.inv(An) @ np.linalg.inv(Bn)
            trC = np.trace(Cm)
            sgnC = 1.0 if abs(trC + 2.0) < abs(trC - 2.0) else -1.0
            _, _, vhC = np.linalg.svd(Cm + sgnC * np.eye(2))
            s0 = vhC[-1, :].conj()
            s1 = np.linalg.inv(Bn) @ s0
            s2 = np.linalg.inv(An) @ s1
            s3 = Bn @ s2

            def d2(u, v):
                return u[0] * v[1] - u[1] * v[0]

            den = d2(s0, s3) * d2(s2, s1)
            if abs(den) < 1e-12:
                ok = False
                break
            z_sh = (d2(s0, s1) * d2(s2, s3)) / den
            l0, l1, l2, l3 = [spinor_to_null4(s) for s in (s0, s1, s2, s3)]
            vol4 = float(np.linalg.det(np.vstack([l0, l1, l2, l3])))
            orients.append(1 if vol4 > 1e-9 else (-1 if vol4 < -1e-9 else 0))
            shapes.append(z_sh)
            Am, Bm = An, Bn
        if not ok:
            continue
        if len(set(orients)) == 1 and orients[0] != 0:
            if shapes[0].imag < 0:
                A, B = A.conj(), B.conj()
                Am, Bm = Am.conj(), Bm.conj()
                shapes = [s.conjugate() for s in shapes]
            assert all(s.imag > 1e-8 for s in shapes)
            vol = sum(bloch_wigner(s) for s in shapes)
            T, t_err = find_intertwiner_sl2c(A, B, Am, Bm)
            assert t_err < 1e-10, f"Intertwiner err {t_err}"
            return A, B, T, vol
    raise RuntimeError(f"Could not find geometric holonomy for {word}")


def invariant_symmetric_forms(mats):
    """Find basis of symmetric 4x4 real matrices G = G^T satisfying M^T G M = G for all M in mats.
    Solved directly on the 10-dimensional space of symmetric 4x4 matrices (zero hardcoded eta!)."""
    # Map symmetric 4x4 matrix to 10-vector
    pairs = [(i, j) for i in range(4) for j in range(i, 4)]
    basis_sym = []
    for i, j in pairs:
        E = np.zeros((4, 4), dtype=float)
        E[i, j] = 1.0
        E[j, i] = 1.0
        basis_sym.append(E)

    rows = []
    for M in mats:
        cols = []
        for E in basis_sym:
            diff = M.T @ E @ M - E
            cols.append(diff.ravel())
        rows.append(np.column_stack(cols))
    A = np.vstack(rows)
    _, sv, Vt = np.linalg.svd(A, full_matrices=True)
    tol = 1e-10 * max(1.0, sv[0])
    dim_ker = int(np.sum(sv < tol))
    forms = []
    for k in range(dim_ker):
        c = Vt[10 - dim_ker + k, :]
        G = sum(c[i] * basis_sym[i] for i in range(10))
        G = 0.5 * (G + G.T)
        forms.append(G)
    return dim_ker, forms, sv


def run_part_4c():
    print("\n" + "=" * 84)
    print("PART 4C: Emergent 3+1 Lorentzian Metric & Krein-Rutman Rest Frame (ALL 21 Bundles n=2..6)")
    print("=" * 84)

    # Enumerate ALL primitive orientable hyperbolic bundles n = 2..6 (words containing both L and R)
    words = []
    seen = set()
    for n in range(2, 7):
        for mask in range(1 << n):
            w = ''.join('L' if ((mask >> i) & 1) == 0 else 'R' for i in range(n))
            if 'L' not in w or 'R' not in w:
                continue
            if not is_primitive(w):
                continue
            cw = canon_cyclic(w)
            if cw not in seen:
                seen.add(cw)
                words.append(cw)

    assert len(words) == 21, f"Expected 21 primitive orientable bundles (n=2..6), got {len(words)}"
    rng = np.random.default_rng(20260403)
    # Random GL_4(R) frame-scrambling matrix P (Guardrail 3 coordinate-freedom test!)
    P_scr = rng.normal(size=(4, 4))
    while abs(np.linalg.det(P_scr)) < 0.5:
        P_scr = rng.normal(size=(4, 4))
    P_inv = np.linalg.inv(P_scr)

    print(f"  Solving all {len(words)} primitive hyperbolic 3-manifold bundles (n=2..6) directly in SL_2(C) -> SO^+(3,1)")
    print(f"  Applying random GL_4(R) frame scrambling (det P = {np.linalg.det(P_scr):+.3f}) to verify coordinate freedom:")
    print()
    print(f"  {'Word':<7} | {'Vol':>8} | {'dimG':>4} | {'Sig(G)':>6} | {'lam_max':>8} | {'spatial (l2, l3, l4)':>26} | {'gap 1-|l2|/lm':>13} | {'scr_err':>8}")
    print("  " + "-" * 102)

    all_dim1 = True
    all_lor = True
    all_timelike_dom = True
    all_spatial_euc = True
    max_scr_err = 0.0
    max_sa_err = 0.0
    gaps = []
    aniso_ratios = []

    for w in words:
        A, B, T, vol = solve_geometric_bundle(w)
        LA = sl2c_to_so31(A)
        LB = sl2c_to_so31(B)
        LT = sl2c_to_so31(T)
        # Scramble into arbitrary non-orthogonal GL_4(R) frame!
        LA_s = P_scr @ LA @ P_inv
        LB_s = P_scr @ LB @ P_inv
        LT_s = P_scr @ LT @ P_inv

        # 1. Solve for unique invariant symmetric bilinear form G directly in the SCRAMBLED frame!
        dimG, forms, _ = invariant_symmetric_forms([LA_s, LB_s, LT_s])
        if dimG != 1:
            all_dim1 = False
        G = forms[0]
        # Orient G so it has 1 positive and 3 negative eigenvalues (if signature is (1,3) or (3,1))
        ge = np.linalg.eigvalsh(G)
        n_pos = int(np.sum(ge > 1e-8))
        n_neg = int(np.sum(ge < -1e-8))
        if n_pos == 3 and n_neg == 1:
            G = -G
            ge = -ge[::-1]
            n_pos, n_neg = 1, 3
        sig_str = f"({n_pos},{n_neg})"
        if (n_pos, n_neg) != (1, 3):
            all_lor = False

        # 2. Canonical symmetric crowd step operator T_step = (1/6) sum_{g in {A,A^-1,B,B^-1,T,T^-1}} Lambda(g)
        T_raw = (LA + np.linalg.inv(LA) + LB + np.linalg.inv(LB) + LT + np.linalg.inv(LT)) / 6.0
        T_scr = P_scr @ T_raw @ P_inv
        # Verify exact G-self-adjointness: G T_scr == T_scr^T G
        sa_err = float(np.linalg.norm(G @ T_scr - T_scr.T @ G) / (np.linalg.norm(G) * np.linalg.norm(T_scr)))
        max_sa_err = max(max_sa_err, sa_err)

        # Compare eigenvalues between raw and GL_4(R)-scrambled frames
        ev_raw = np.linalg.eigvals(T_raw)
        ev_scr, vec_scr = np.linalg.eig(T_scr)
        # Verify all 4 eigenvalues are real
        assert np.max(np.abs(ev_scr.imag)) < 1e-10, f"Complex eigenvalue in {w}: {ev_scr}"
        ev_r = np.sort(ev_raw.real)[::-1]
        order = np.argsort(-ev_scr.real)
        ev_s = ev_scr.real[order]
        vec_s = vec_scr[:, order].real
        scr_err = float(np.linalg.norm(ev_r - ev_s))
        max_scr_err = max(max_scr_err, scr_err)

        # Check G-norm of dominant eigenvector v_max (must be strictly TIMELIKE > 0!)
        v_max = vec_s[:, 0]
        g_dom = float(v_max @ G @ v_max)
        if g_dom <= 1e-9:
            all_timelike_dom = False

        # Construct orthonormal basis of G-orthogonal complement v_max^perp (dim 3) and check induced metric signature!
        # Vector u is in v_max^perp iff (G v_max)^T u = 0
        gv = G @ v_max
        _, _, Vt_perp = np.linalg.svd(gv[None, :], full_matrices=True)
        B_perp = Vt_perp[1:, :].T  # 4 x 3
        G_perp = B_perp.T @ G @ B_perp  # 3 x 3 induced metric on v_max^perp
        gp_eigs = np.linalg.eigvalsh(G_perp)
        if not np.all(gp_eigs < -1e-9):
            all_spatial_euc = False

        lam_max = ev_s[0]
        l2, l3, l4 = ev_s[1], ev_s[2], ev_s[3]
        gap_kr = 1.0 - max(abs(l2), abs(l3), abs(l4)) / lam_max
        gaps.append(gap_kr)
        aniso_ratios.append((l2 - l4) / max(1e-12, abs(l2) + abs(l4)))

        sp_str = f"({l2:+.3f}, {l3:+.3f}, {l4:+.3f})"
        print(f"  {w:<7} | {vol:8.5f} | {dimG:>4d} | {sig_str:>6} | {lam_max:8.4f} | {sp_str:>26} | {gap_kr:13.6f} | {scr_err:8.1e}")

    # Negative Control NC-4C: Flat 3-ticks Pbca (K = 0, holonomy V_4 subset SO(3) subset SO^+(3,1))
    # Generators of V_4 inside SO(3) acting on (t, x, y, z): diag(1, 1, -1, -1), diag(1, -1, 1, -1)
    M1_flat = np.diag([1.0, 1.0, -1.0, -1.0])
    M2_flat = np.diag([1.0, -1.0, 1.0, -1.0])
    M1_fs = P_scr @ M1_flat @ P_inv
    M2_fs = P_scr @ M2_flat @ P_inv
    dimG_flat, forms_flat, _ = invariant_symmetric_forms([M1_fs, M2_fs])
    # Also check full irreducible SO(3) (all 3 spatial rotations): still leaves 2-dim space of invariant forms!
    R_x = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, math.cos(0.7), -math.sin(0.7)], [0, 0, math.sin(0.7), math.cos(0.7)]])
    R_y = np.array([[1, 0, 0, 0], [0, math.cos(1.1), 0, math.sin(1.1)], [0, 0, 1, 0], [0, -math.sin(1.1), 0, math.cos(1.1)]])
    dimG_so3, _, _ = invariant_symmetric_forms([P_scr @ R_x @ P_inv, P_scr @ R_y @ P_inv])

    print("\n  Negative Control NC-4C (Flat K=0 / Compact SO(3) Holonomy, same GL_4(R) scrambling):")
    print(f"    Flat Pbca (V_4 in SO(3)): dim{{G = G^T : M^T G M = G}} = {dimG_flat} (allows Euclidean (4,0), Lorentzian (1,3), (2,2)!)")
    print(f"    Full irreducible SO(3):   dim{{G = G^T : M^T G M = G}} = {dimG_so3} (allows BOTH Euclidean (4,0) and Lorentzian (1,3)!)")

    print("\n  SUMMARY 4C (Whole-Family 21/21 Bundles Verdict):")
    print(f"    1. Unique invariant metric dim == 1 across all 21/21 bundles:          {all_dim1} (vs NC flat={dimG_flat}, SO(3)={dimG_so3})")
    print(f"    2. Exact Lorentzian (1, 3) signature across all 21/21 bundles:         {all_lor}")
    print(f"    3. Exact G-self-adjointness of crowd step T(M_w):                      max rel err = {max_sa_err:.2e}")
    print(f"    4. GL_4(R) frame-scrambling invariance of spectrum across 21/21:       max err     = {max_scr_err:.2e}")
    print(f"    5. Unique Krein-Rutman TIMELIKE dominant rest-frame v_max (21/21):     {all_timelike_dom}")
    print(f"    6. Exact 3D EUCLIDEAN (0, 3) spacelike complement v_max^perp (21/21):  {all_spatial_euc}")
    print(f"    7. Krein-Rutman causal relaxation gap 1 - |l_2|/l_max across 21/21:    min = {min(gaps):.6f}, max = {max(gaps):.6f}")
    print(f"    8. Pure-listening spatial spectrum (l_2, l_3, l_4):                    GENERIC ANISOTROPIC (BASELINE SILENCE on isotropy;")
    print(f"       distinct bundle-dependent spatial eigenvalues, spread ratio range = [{min(aniso_ratios):.3f}, {max(aniso_ratios):.3f}])")

    assert all_dim1 and all_lor and all_timelike_dom and all_spatial_euc
    assert dimG_flat > 1 and dimG_so3 == 2
    assert max_sa_err < 1e-12 and max_scr_err < 1e-11


def main():
    run_part_4a_4b()
    run_part_4c()
    print("\nSTAGE 4 AUDIT COMPLETE — EXIT 0 (0 of 19).")


if __name__ == "__main__":
    main()
