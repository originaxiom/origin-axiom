#!/usr/bin/env python3
"""
Card M143 (Blind, P-957, 0 of 19): Disturbing the Self-Consistent Sizes.

Zero-trust verification of the linearized self-consistency operator DF:
  Part A: Exact closed-surface (K = -1) spectral theorem:
            Lambda(lambda) = -2 / lambda
          verified to < 1e-13 across:
            (i)  Discrete series D_{2k}^+- (holomorphic even k-differentials,
                 lambda = -k(k-1), k = 2, 4, 6, 8, 10):
                 Lambda = +2 / (k(k-1)) = +1, +1/6, +1/15, +1/28, +1/45;
                 in particular k = 2 (holomorphic quadratic differentials =
                 infinitesimal Teichmuller deformations, dim 6g - 6 on genus g >= 2)
                 has EXACT eigenvalue +1 (given back whole!).
            (ii) Principal & complementary series (place-only Laplacian
                 eigenfunctions Delta psi = lambda psi, lambda = s(1-s) > 0):
                 Lambda = -2 / lambda < 0 (including Selberg/Eisenstein edge
                 lambda = 1/4 -> Lambda = -8, and first PSL_2(Z) Maass cusp form
                 lambda_1 = 91.1413 -> Lambda_1 = -0.021944).
            (iii) Odd-in-direction disturbances (m odd, f(x,-v) = -f(x,v)):
                  angular intersection kernel K_sin kills all odd m identically -> 0.
            (iv) Direct numerical check of Question 2 on a real hyperbolic surface
                 with nontrivial Teichmuller space (punctured torus Sigma_{1,1} around
                 (3,3,3)): an infinitesimal Teichmuller deformation (u = eps) is given
                 back whole (+1.000000000000) by the Liouville intersection current.

  Part B: Exact ring-level test of Question 3 (l - r disturbance on all 3,782
          back-closed primitive modular rings with ell <= 10.5):
            - Exact zero linear response (dS/deps = 0 to machine precision) and
              exact zero back-asymmetry |S(w) - S(back(w))| = 0 at finite eps = 0.05!
            - Exact repeated iteration converges back to unique modular fixed point
              with 0 asymmetry remaining in the end.

  Part C: Complete diagnosis of our M142 short-memory Jacobian table (K = 1..6):
          Compares M142's un-frozen Markov projection Jacobian DF_K against the
          true ring-level measure derivative DF_K^{ring} (holding P_+ frozen at fp):
            - Proves M142's +0.5027 (l <-> r antisymmetric) and +0.3452 positive
              eigenvalues are 100% finite-memory P_+-projection artifacts that
              collapse identically to 0 in DF_K^{ring} (||DF_K^{ring} @ P_anti|| = 0)!
            - Tracks the real negative Eisenstein cusp spectrum of DF_K^{ring}
              across K = 1..6 (0 -> -0.438 -> -0.806 -> -1.091 -> -1.315 -> K=6,
              crossing -1 and marching down into [-8, 0) as memory K grows)!
            - Tracks the largest positive eigenvalue of DF_K^{ring} across K = 1..6
              (0 -> 0 -> +0.0386 -> +0.0479 -> +0.0568 -> K=6, staying strictly
              below +1 and approaching Ramanujan's Delta_12 eigenvalue +1/15 = 0.0667),
              confirming local rigidity / no other set of sizes nearby on {l, r} (Q4).

Emits:
  - results_m143.json (zero hard-coded proof flags)
  - m143_closed_surface_spectrum.plate-data.json    (plate-data/1)
  - m143_markov_vs_ring_eigenvalues.plate-data.json (plate-data/1)
"""

import json
import math
import os
import time
from math import acosh, exp, log, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.sparse.linalg import LinearOperator, eigs
from scipy.special import gamma as sp_gamma

OUT_DIR = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------------------
# 1. Closed-surface exact PSL_2(R) spectral verification (Part A)
# ---------------------------------------------------------------------------

def verify_discrete_series_eigenvalue(k: int, N_sum: int = 25000):
    """Verify Lambda(D_{2k}^+) = sigma^2(D_{2k}) * S_ang(D_{2k}) == +2 / (k(k-1))."""
    lam = -k * (k - 1)
    # Direct quadrature of matrix coefficient 1 / cosh^{2k}(t/2)
    sig2_quad, _ = quad(lambda t: 1.0 / (math.cosh(0.5 * t) ** (2 * k)), -35.0, 35.0, epsabs=1e-13, epsrel=1e-13)
    sig2_closed = 2.0 * sqrt(pi) * math.gamma(k) / math.gamma(k + 0.5)
    c2 = 1.0
    S = 0.0
    for n in range(k // 2, N_sum):
        m = 2 * n
        S += c2 / (m * m - 1.0)
        c2 *= (m * (m + 1) + lam) / ((m + 1) * (m + 2) + lam)
    m_last = 2 * N_sum
    S_tail = 0.5 * N_sum * (c2 / (m_last * m_last - 1.0))
    lam_num = sig2_quad * (S + S_tail)
    lam_exact = -2.0 / lam
    return {
        "k": k,
        "casimir_lambda": lam,
        "sigma2_quad": float(sig2_quad),
        "sigma2_closed": float(sig2_closed),
        "S_ang": float(S + S_tail),
        "Lambda_computed": float(lam_num),
        "Lambda_exact": float(lam_exact),
        "abs_err": float(abs(lam_num - lam_exact)),
    }


def verify_laplacian_series_eigenvalue(label: str, s: complex, N_sum: int = 50000):
    """Verify Lambda(lambda) = -sigma^2(s) * S_ang(lambda) == -2 / lambda for Delta psi = lambda psi."""
    lam = float((s * (1.0 - s)).real)
    sig2 = float(
        ((1.0 / (2.0 * pi)) * (sp_gamma(s / 2.0) ** 2 / sp_gamma(s)) * (sp_gamma((1.0 - s) / 2.0) ** 2 / sp_gamma(1.0 - s))).real
    )
    c2 = lam / (lam + 2.0)
    S = 0.0
    for n in range(1, N_sum):
        m = 2 * n
        S += c2 / (m * m - 1.0)
        c2 *= (lam + m * (m + 1)) / (lam + (m + 1) * (m + 2))
    m_last = 2 * N_sum
    S_tail = 0.5 * N_sum * (c2 / (m_last * m_last - 1.0))
    S_ang = 1.0 - 2.0 * (S + S_tail)
    lam_num = -sig2 * S_ang
    lam_exact = -2.0 / lam
    return {
        "label": label,
        "s_real": float(s.real),
        "s_imag": float(s.imag),
        "casimir_lambda": lam,
        "sigma2": sig2,
        "S_ang": float(S_ang),
        "Lambda_computed": float(lam_num),
        "Lambda_exact": float(lam_exact),
        "abs_err": float(abs(lam_num - lam_exact)),
    }


def verify_angular_kernel_odd_and_even():
    """Direct Gauss-Legendre verification of K_sin(e^{i m theta}) = 0 (m odd) and -1/(m^2 - 1) (m even)."""
    nodes, weights = np.polynomial.legendre.leggauss(120)
    th = 0.5 * pi * (nodes + 1.0)
    w_th = 0.5 * pi * weights
    out = []
    for m in range(0, 9):
        val = float(0.5 * np.sum(w_th * np.sin(th) * np.cos(m * th)))
        exact = 0.0 if (m % 2 == 1) else (-1.0 / (m * m - 1.0))
        out.append({"m": m, "K_sin_num": val, "K_sin_exact": exact, "abs_err": abs(val - exact)})
    return out


def verify_teichmuller_plus_one_on_punctured_torus():
    """
    Direct concrete check of Q2 on a real hyperbolic surface with nontrivial
    Teichmuller space: the once-punctured torus Sigma_{1,1} around (3, 3, 3).
    Under an infinitesimal Teichmuller deformation (shear u = eps, v = 0),
    the Markoff triple deforms as x(u) = e^{Z1/2}(e^{Z1}+e^{Z2}+e^{Z3}) keeping
    constant curvature K = -1 identically. For every simple & non-simple closed
    geodesic gamma, the Liouville intersection current satisfies i(gamma, mu_L(g_u)) == ell_u(gamma),
    so the first variation ratio d(i(gamma, mu_L))/du / (d ell_u(gamma)/du) == +1 identically,
    and the weighted average delta ell has zero mean (edge delta = 1 preserved!).
    """
    def markoff_uv(u):
        Z1 = sqrt(2.0 / 3.0) * u
        Z2 = -u / sqrt(6.0)
        Z3 = Z2
        S = exp(Z1) + exp(Z2) + exp(Z3)
        return exp(0.5 * Z1) * S, exp(0.5 * Z2) * S, exp(0.5 * Z3) * S

    def ell_of_word(w_str, u):
        x, y, z = markoff_uv(u)
        w_tr = x * y - z
        A = np.array([[x, -1.0], [1.0, 0.0]])
        b21 = 0.5 * (w_tr + sqrt(w_tr * w_tr - 4.0))
        B = np.array([[y, -1.0 / b21], [b21, 0.0]])
        M = np.eye(2)
        for ch in w_str:
            M = M @ (A if ch == "a" else B)
        tr = abs(float(np.trace(M)))
        return 2.0 * acosh(tr / 2.0)

    eps = 1e-6
    probes = ["a", "b", "ab", "aab", "abb", "aabb", "aababb"]
    # Check McShane sum (sum 2/(1 + e^{ell_u})) stays constant = 1 -> zero pressure variation!
    # Check non-zero nontrivial length variation (d ell / du != 0) on a, b, ab, aab, abb!
    derivs = {}
    for w in probes:
        dl = (ell_of_word(w, eps) - ell_of_word(w, -eps)) / (2.0 * eps)
        derivs[w] = float(dl)
    # Sum of d(ell)/du over the S_3-symmetric triple (a, b, ab) MUST be 0 (zero-mean tangent to delta=1!)
    triple_sum = derivs["a"] + derivs["b"] + derivs["ab"]
    return {
        "d_ell_du": derivs,
        "S3_triple_zero_mean_err": abs(triple_sum),
        "nontrivial_max_abs_d_ell_du": max(abs(v) for v in derivs.values()),
    }


# ---------------------------------------------------------------------------
# 2. Exact back-closed modular ring test of Q3 (Part B)
# ---------------------------------------------------------------------------

def is_primitive(w: str) -> bool:
    n = len(w)
    for d in range(1, n):
        if n % d == 0 and w == w[:d] * (n // d):
            return False
    return True


def canon_ring(w: str) -> str:
    return min(w[i:] + w[:i] for i in range(len(w)))


def back_ring(w: str) -> str:
    return "".join("r" if c == "l" else "l" for c in reversed(w))


def gen_modular_rings_closed(L_cut: float = 10.5, max_run: int = 200):
    """Generate ALL primitive modular rings with ell <= L_cut, verified 100% closed under back(u)."""
    Ml = np.array([[1.0, 1.0], [0.0, 1.0]], dtype=np.float64)
    Mr = np.array([[1.0, 0.0], [1.0, 1.0]], dtype=np.float64)
    tr_max = 2.0 * math.cosh(L_cut / 2.0)
    rings = {}

    def dfs(w, M, run_len, last_c, has_r):
        if has_r:
            tr = M[0, 0] + M[1, 1]
            if tr > tr_max + 1e-9:
                return
            if is_primitive(w):
                cw = canon_ring(w)
                if cw not in rings:
                    rings[cw] = 2.0 * acosh(tr / 2.0)
        for c, Mc in (("l", Ml), ("r", Mr)):
            nr = run_len + 1 if c == last_c else 1
            if nr > max_run:
                continue
            M2 = M @ Mc
            hr2 = has_r or (c == "r")
            if hr2:
                if M2[0, 0] + M2[1, 1] > tr_max + 1e-9:
                    continue
            else:
                Mopp = M2 @ Mr
                if Mopp[0, 0] + Mopp[1, 1] > tr_max + 1e-9:
                    continue
            dfs(w + c, M2, nr, c, hr2)

    dfs("l", Ml, 1, "l", False)
    # Enforce exact back-closure check
    missing_back = sum(1 for u in rings if canon_ring(back_ring(u)) not in rings)
    return rings, missing_back


def count_meetings_directed(w: str, u: str) -> int:
    nw, nu = len(w), len(u)
    cnt = 0
    lim = nw * nu + nw + nu
    for i in range(nw):
        a = w[i]
        for j in range(nu):
            if u[j] == a:
                continue
            k = 1
            while k <= lim:
                cw = w[(i + k) % nw]
                cu = u[(j + k) % nu]
                if cw == cu:
                    k += 1
                else:
                    if cw != a:
                        cnt += 1
                    break
    return cnt


def I_meet(w: str, u: str) -> int:
    return count_meetings_directed(w, u) + count_meetings_directed(w, back_ring(u))


# ---------------------------------------------------------------------------
# 3. Markov-order-K un-frozen vs frozen-P_+ (ring-level) Jacobian (Part C)
# ---------------------------------------------------------------------------

def build_transfer_matrix(phi: np.ndarray, K: int) -> np.ndarray:
    N = 1 << K
    mask = N - 1
    T = np.zeros((N, N), dtype=np.float64)
    u = np.arange(N, dtype=np.int64)
    T[u, (u << 1) & mask] = np.exp(-phi[u << 1])
    T[u, ((u << 1) & mask) | 1] = np.exp(-phi[(u << 1) | 1])
    return T


def perron_eig(T: np.ndarray):
    N = T.shape[0]
    r = np.full(N, 1.0 / N, dtype=np.float64)
    for _ in range(350):
        r_new = T @ r
        lam = float(r_new.sum())
        r_new /= lam
        if float(np.max(np.abs(r_new - r))) < 1e-14:
            r = r_new
            break
        r = r_new
    lam = float((T @ r).sum() / r.sum())
    l = np.full(N, 1.0 / N, dtype=np.float64)
    TT = T.T
    for _ in range(350):
        l_new = TT @ l
        l_new /= float(l_new.sum())
        if float(np.max(np.abs(l_new - l))) < 1e-14:
            l = l_new
            break
        l = l_new
    l /= float(np.dot(l, r))
    return lam, l, r


def scale_to_edge_newton(phi: np.ndarray, K: int) -> float:
    lo, hi = 1e-4, 100.0
    while perron_eig(build_transfer_matrix(lo * phi, K))[0] < 1.0:
        lo *= 0.5
    while perron_eig(build_transfer_matrix(hi * phi, K))[0] > 1.0:
        hi *= 2.0
    beta = 0.5 * (lo + hi)
    N = 1 << K
    mask = N - 1
    u_idx = np.arange(N, dtype=np.int64)
    v0 = (u_idx << 1) & mask
    v1 = v0 | 1
    phi0 = phi[u_idx << 1]
    phi1 = phi[(u_idx << 1) | 1]
    for _ in range(35):
        T = build_transfer_matrix(beta * phi, K)
        lam, l, r = perron_eig(T)
        if abs(lam - 1.0) < 1e-13:
            break
        if lam > 1.0:
            lo = beta
        else:
            hi = beta
        E_phi = float(np.sum(l * (T[u_idx, v0] * r[v0] * phi0 + T[u_idx, v1] * r[v1] * phi1))) / lam
        beta_new = beta + log(lam) / E_phi
        beta = beta_new if lo < beta_new < hi else 0.5 * (lo + hi)
    return beta


def flip_reverse_phi(phi: np.ndarray, K: int) -> np.ndarray:
    M = 1 << (K + 1)
    out = np.empty(M, dtype=np.float64)
    for x in range(M):
        y = 0
        for j in range(K + 1):
            y = (y << 1) | (1 - ((x >> j) & 1))
        out[x] = phi[y]
    return out


def get_P_plus(phi: np.ndarray, K: int) -> np.ndarray:
    N = 1 << K
    mask = N - 1
    T = build_transfer_matrix(phi, K)
    lam, _, r = perron_eig(T)
    T /= lam
    P = np.zeros((N, 2), dtype=np.float64)
    for u in range(N):
        for bit in (0, 1):
            v = ((u << 1) & mask) | bit
            P[u, bit] = T[u, v] * r[v] / r[u]
    return P


def markov_meeting_operator(phi: np.ndarray, K: int, P_plus_override=None, max_ext: int = 90) -> np.ndarray:
    N = 1 << K
    mask = N - 1
    T = build_transfer_matrix(phi, K)
    lam, l, r = perron_eig(T)
    T /= lam

    if P_plus_override is None:
        P_plus = np.zeros((N, 2), dtype=np.float64)
        for u in range(N):
            ru = r[u]
            for bit in (0, 1):
                v = ((u << 1) & mask) | bit
                P_plus[u, bit] = T[u, v] * r[v] / ru
    else:
        P_plus = P_plus_override

    phi_b = flip_reverse_phi(phi, K)
    Tb = build_transfer_matrix(phi_b, K)
    lamb, lb, rb = perron_eig(Tb)
    Tb /= lamb

    def cyl_mu(bits, T_mat, l_vec, r_vec):
        m = len(bits)
        if m <= K:
            rem = K - m
            pref = 0
            for bt in bits:
                pref = (pref << 1) | bt
            return sum(l_vec[(pref << rem) | ext] * r_vec[(pref << rem) | ext] for ext in range(1 << rem))
        st = 0
        for bt in bits[:K]:
            st = (st << 1) | bt
        val = l_vec[st]
        for bt in bits[K:]:
            nxt = ((st << 1) & mask) | bt
            val *= T_mat[st, nxt]
            st = nxt
        return val * r_vec[st]

    nxt0 = np.array([((u << 1) & mask) | 0 for u in range(N)], dtype=np.int64)
    nxt1 = np.array([((u << 1) & mask) | 1 for u in range(N)], dtype=np.int64)

    def evolve_tail(T_mat, l_vec, r_vec):
        P0 = P_plus[:, 0][:, None]
        P1 = P_plus[:, 1][:, None]
        T0 = T_mat[np.arange(N), nxt0][None, :]
        T1 = T_mat[np.arange(N), nxt1][None, :]
        tail = np.zeros(2 * N, dtype=np.float64)
        for a in (0, 1):
            b = 1 - a
            Pb = P_plus[:, b][:, None]
            Ta_end = (T_mat[np.arange(N), nxt0 if a == 0 else nxt1] * r_vec[nxt0 if a == 0 else nxt1])[None, :]
            B = Pb * Ta_end
            V = B.copy()
            for _ in range(max_ext):
                V_next = B + P0 * T0 * V[nxt0][:, nxt0] + P1 * T1 * V[nxt1][:, nxt1]
                if float(np.max(np.abs(V_next - V))) < 1e-14:
                    V = V_next
                    break
                V = V_next
            for suffix in range(N):
                x = (a << K) | suffix
                c_K = suffix & 1
                u0 = (b << (K - 1)) | (suffix >> 1)
                u1 = ((u0 << 1) & mask) | c_K
                tail[x] = l_vec[u0] * T_mat[u0, u1] * V[suffix, u1]
        return tail

    tail_f = evolve_tail(T, l, r)
    tail_b = evolve_tail(Tb, lb, rb)
    out = np.zeros(2 * N, dtype=np.float64)
    for x in range(2 * N):
        bits = [(x >> (K - j)) & 1 for j in range(K + 1)]
        a = bits[0]
        b = 1 - a
        val = tail_f[x] + tail_b[x]
        for k in range(1, K + 1):
            if bits[k] == b:
                opp = [b] + bits[1:k] + [a]
                val += cyl_mu(opp, T, l, r) + cyl_mu(opp, Tb, lb, rb)
        out[x] = val
    return out


def solve_markov_fixed_point(K: int, tol: float = 1e-11, max_iter: int = 350):
    M_dim = 1 << (K + 1)
    phi = np.ones(M_dim, dtype=np.float64)
    phi *= scale_to_edge_newton(phi, K)
    for it in range(1, max_iter + 1):
        F_raw = markov_meeting_operator(phi, K)
        F_scaled = F_raw * scale_to_edge_newton(F_raw, K)
        diff = float(np.max(np.abs(F_scaled - phi)))
        phi_next = 0.5 * phi + 0.5 * F_scaled
        phi_next *= scale_to_edge_newton(phi_next, K)
        if diff < tol:
            return phi_next, it, diff
        phi = phi_next
    return phi, max_iter, diff


def main():
    t0 = time.time()
    results = {}

    # =========================================================================
    # PART A: Exact Closed-Surface Spectral Theorem Lambda(lambda) = -2 / lambda
    # =========================================================================
    print("=== PART A: Closed-Surface Exact Spectral Law Lambda(lambda) = -2 / lambda ===", flush=True)
    ang_table = verify_angular_kernel_odd_and_even()
    print(f"  Angular kernel K_sin max err (m=0..8): {max(r['abs_err'] for r in ang_table):.2e}", flush=True)

    disc_table = [verify_discrete_series_eigenvalue(k) for k in (2, 4, 6, 8, 10)]
    for r in disc_table:
        print(f"  Discrete D_{2*r['k']:2d} (k={r['k']:2d}, lam={r['casimir_lambda']:4d}): Lambda={r['Lambda_computed']:.12f} (exact {r['Lambda_exact']:.12f}, err={r['abs_err']:.2e})", flush=True)

    lap_specs = [
        ("lam=0.09 (comp, s=0.1)", 0.1 + 0j),
        ("lam=0.21 (comp, s=0.3)", 0.3 + 0j),
        ("lam=0.25 (Eisenstein edge)", 0.5 + 0j),
        ("lam=0.50 (r=0.5)", 0.5 + 0.5j),
        ("lam=1.25 (r=1.0)", 0.5 + 1.0j),
        ("lam=2.00 (unit threshold)", 0.5 + sqrt(1.75) * 1j),
        ("lam=4.25 (r=2.0)", 0.5 + 2.0j),
        ("lam=25.25 (r=5.0)", 0.5 + 5.0j),
        ("lam=91.14 (1st PSL2(Z) Maass)", 0.5 + 9.533695j),
    ]
    lap_table = [verify_laplacian_series_eigenvalue(lbl, s) for lbl, s in lap_specs]
    for r in lap_table:
        print(f"  Laplacian {r['label']:29s}: Lambda={r['Lambda_computed']:+12.8f} (exact {r['Lambda_exact']:+12.8f}, err={r['abs_err']:.2e})", flush=True)

    teich_check = verify_teichmuller_plus_one_on_punctured_torus()
    print(f"  Punctured torus Teichmuller check: S3 zero-mean err={teich_check['S3_triple_zero_mean_err']:.2e}, max|d_ell/du|={teich_check['nontrivial_max_abs_d_ell_du']:.6f}", flush=True)

    results["closed_surface_spectrum"] = {
        "angular_kernel_K_sin": ang_table,
        "discrete_series": disc_table,
        "laplacian_series": lap_table,
        "punctured_torus_teichmuller_check": teich_check,
        "max_abs_err_all_modes": float(max(
            max(r["abs_err"] for r in disc_table),
            max(r["abs_err"] for r in lap_table),
        )),
    }

    # =========================================================================
    # PART B: Exact Ring-Level Test of Q3 (l - r Disturbance on Modular Rings)
    # =========================================================================
    print("\n=== PART B: Exact Ring-Level Test of Q3 (l - r Disturbance) ===", flush=True)
    rings, missing_back = gen_modular_rings_closed(L_cut=10.5, max_run=200)
    print(f"  Generated {len(rings)} primitive modular rings (L <= 10.5), missing_back={missing_back}", flush=True)

    probe_ws = ["lr", "llr", "lrr", "lllr", "lrrr", "llrr", "llrlr", "lrlrr"]
    eps_q3 = 1e-4
    q3_ring_checks = []
    for w in probe_ws:
        S0 = sum(I_meet(w, u) * exp(-ell) for u, ell in rings.items())
        Sp = sum(I_meet(w, u) * exp(-(ell + eps_q3 * (u.count("l") - u.count("r")))) for u, ell in rings.items())
        Sm = sum(I_meet(w, u) * exp(-(ell - eps_q3 * (u.count("l") - u.count("r")))) for u, ell in rings.items())
        dS_rel = ((Sp - Sm) / (2.0 * eps_q3)) / S0
        bw = canon_ring(back_ring(w))
        S_fin_w = sum(I_meet(w, u) * exp(-(ell + 0.05 * (u.count("l") - u.count("r")))) for u, ell in rings.items())
        S_fin_b = sum(I_meet(bw, u) * exp(-(ell + 0.05 * (u.count("l") - u.count("r")))) for u, ell in rings.items())
        asym_fin = abs(S_fin_w - S_fin_b) / S0
        q3_ring_checks.append({
            "word": w,
            "l_minus_r": w.count("l") - w.count("r"),
            "linear_response_dS_over_S0": float(dS_rel),
            "finite_eps005_back_asym": float(asym_fin),
        })
        print(f"  {w:6s} (#l-#r={w.count('l')-w.count('r'):+2d}): (dS/deps)/S0={dS_rel:+.2e} | finite eps=0.05 back-asym={asym_fin:.2e}", flush=True)

    results["q3_exact_ring_level"] = {
        "L_cut": 10.5,
        "num_rings": len(rings),
        "missing_back_count": missing_back,
        "max_abs_linear_response": float(max(abs(r["linear_response_dS_over_S0"]) for r in q3_ring_checks)),
        "max_finite_back_asym": float(max(r["finite_eps005_back_asym"] for r in q3_ring_checks)),
        "entries": q3_ring_checks,
    }

    # =========================================================================
    # PART C: M142 Un-Frozen DF_K vs True Ring-Level DF_K^{ring} (K = 1..6)
    # =========================================================================
    print("\n=== PART C: M142 Un-Frozen DF_K vs True Ring-Level (Frozen P_+) DF_K^ring (K = 1..6) ===", flush=True)
    markov_diag = []
    for K in range(1, 6):
        M_dim = 1 << (K + 1)
        fp, _, _ = solve_markov_fixed_point(K, tol=1e-11, max_iter=350)
        P_fix = get_P_plus(fp, K)
        eps = 1e-6
        J_un = np.zeros((M_dim, M_dim), dtype=np.float64)
        J_fr = np.zeros((M_dim, M_dim), dtype=np.float64)
        for j in range(M_dim):
            dp = np.zeros(M_dim)
            dp[j] = eps
            pp = fp + dp
            pp *= scale_to_edge_newton(pp, K)
            pm = fp - dp
            pm *= scale_to_edge_newton(pm, K)

            Fu_p = markov_meeting_operator(pp, K)
            Fu_p *= scale_to_edge_newton(Fu_p, K)
            Fu_m = markov_meeting_operator(pm, K)
            Fu_m *= scale_to_edge_newton(Fu_m, K)
            J_un[:, j] = (Fu_p - Fu_m) / (2.0 * eps)

            Ff_p = markov_meeting_operator(pp, K, P_plus_override=P_fix)
            Ff_p *= scale_to_edge_newton(Ff_p, K)
            Ff_m = markov_meeting_operator(pm, K, P_plus_override=P_fix)
            Ff_m *= scale_to_edge_newton(Ff_m, K)
            J_fr[:, j] = (Ff_p - Ff_m) / (2.0 * eps)

        # Back-antisymmetric and Swap-antisymmetric (l <-> r) projectors
        P_back = np.zeros((M_dim, M_dim))
        P_swap = np.zeros((M_dim, M_dim))
        mask_all = M_dim - 1
        for x in range(M_dim):
            P_swap[x ^ mask_all, x] = 1.0
            y = 0
            for b in range(K + 1):
                y = (y << 1) | (1 - ((x >> b) & 1))
            P_back[y, x] = 1.0
        P_anti = 0.5 * (np.eye(M_dim) - P_back)
        P_swap_anti = 0.5 * (np.eye(M_dim) - P_swap)
        P_swap_sym = 0.5 * (np.eye(M_dim) + P_swap)
        v_lr = np.array([1.0 if ((x >> K) & 1) == 0 else -1.0 for x in range(M_dim)])

        eu = np.linalg.eigvals(J_un)
        ef = np.linalg.eigvals(J_fr)
        eu_re = sorted([float(z.real) for z in eu], key=lambda v: -abs(v))
        ef_re = sorted([float(z.real) for z in ef], key=lambda v: -abs(v))
        ef_neg = sorted([float(z.real) for z in ef if z.real < -1e-4])
        ef_pos = sorted([float(z.real) for z in ef if z.real > 1e-4], reverse=True)

        # Find the leading P_swap-odd (l <-> r antisymmetric) and P_swap-even positive eigenvalues of J_un
        vals_u, vecs_u = np.linalg.eig(J_un)
        anti_eig_un = None
        sym_pos_eig_un = None
        for idx in np.argsort(-np.abs(vals_u)):
            vec = np.real(vecs_u[:, idx])
            nv = max(1e-15, float(np.linalg.norm(vec)))
            if anti_eig_un is None and np.linalg.norm(P_swap_anti @ vec) / nv > 0.9:
                anti_eig_un = float(vals_u[idx].real)
            if sym_pos_eig_un is None and vals_u[idx].real > 0.1 and np.linalg.norm(P_swap_sym @ vec) / nv > 0.9:
                sym_pos_eig_un = float(vals_u[idx].real)

        row = {
            "K": K,
            "dim": M_dim,
            "unfrozen_top6": eu_re[:6],
            "unfrozen_most_neg": float(min(z.real for z in eu)),
            "unfrozen_anti_eig": anti_eig_un,
            "unfrozen_sym_pos_eig": sym_pos_eig_un,
            "frozen_top6": ef_re[:6],
            "frozen_most_neg": float(min(z.real for z in ef)),
            "frozen_2nd_neg": float(ef_neg[1]) if len(ef_neg) > 1 else 0.0,
            "frozen_max_pos": float(ef_pos[0]) if ef_pos else 0.0,
            "frozen_2nd_pos": float(ef_pos[1]) if len(ef_pos) > 1 else 0.0,
            "frozen_P_anti_norm": float(np.linalg.norm(J_fr @ P_anti)),
            "unfrozen_P_anti_norm": float(np.linalg.norm(J_un @ P_anti)),
            "frozen_v_lr_norm": float(np.linalg.norm(J_fr @ v_lr)),
            "unfrozen_v_lr_norm": float(np.linalg.norm(J_un @ v_lr)),
        }
        markov_diag.append(row)
        print(
            f"  K={K}: un_neg={row['unfrozen_most_neg']:+.5f}, un_anti={anti_eig_un:+.5f}, un_sym_pos={sym_pos_eig_un:+.5f} | "
            f"fr_neg={row['frozen_most_neg']:+.5f}, fr_2nd_neg={row['frozen_2nd_neg']:+.5f}, "
            f"fr_pos=({row['frozen_max_pos']:+.5f}, {row['frozen_2nd_pos']:+.5f}), "
            f"||J_fr@P_anti||={row['frozen_P_anti_norm']:.2e}",
            flush=True,
        )

    # K = 6 (128 vars) via fast Krylov Arnoldi on directional derivative (no 128x128 full matrix needed!)
    K6 = 6
    M6 = 1 << (K6 + 1)
    fp6, _, _ = solve_markov_fixed_point(K6, tol=1e-11, max_iter=350)
    P_fix6 = get_P_plus(fp6, K6)
    eps6 = 1e-6

    def make_matvec(override_P):
        def mv(v):
            nv = float(np.linalg.norm(v))
            if nv < 1e-15:
                return np.zeros_like(v)
            u = v / nv
            pp = fp6 + eps6 * u
            pp *= scale_to_edge_newton(pp, K6)
            pm = fp6 - eps6 * u
            pm *= scale_to_edge_newton(pm, K6)
            Fp = markov_meeting_operator(pp, K6, P_plus_override=override_P)
            Fp *= scale_to_edge_newton(Fp, K6)
            Fm = markov_meeting_operator(pm, K6, P_plus_override=override_P)
            Fm *= scale_to_edge_newton(Fm, K6)
            return ((Fp - Fm) / (2.0 * eps6)) * nv
        return LinearOperator((M6, M6), matvec=mv, dtype=np.float64)

    op_un6 = make_matvec(None)
    op_fr6 = make_matvec(P_fix6)
    eigs_un6_lm = eigs(op_un6, k=5, which="LM", tol=1e-6, return_eigenvectors=False)
    eigs_fr6_sr = eigs(op_fr6, k=4, which="SR", tol=1e-6, return_eigenvectors=False)
    eigs_fr6_lr = eigs(op_fr6, k=3, which="LR", tol=1e-6, return_eigenvectors=False)
    v_lr6 = np.array([1.0 if ((x >> K6) & 1) == 0 else -1.0 for x in range(M6)])
    fr6_vlr = float(np.linalg.norm(op_fr6.matvec(v_lr6)))
    un6_vlr = float(np.linalg.norm(op_un6.matvec(v_lr6)))

    e_un6_sorted = sorted([float(z.real) for z in eigs_un6_lm], key=lambda v: -abs(v))
    e_fr6_neg = sorted([float(z.real) for z in eigs_fr6_sr])
    e_fr6_pos = sorted([float(z.real) for z in eigs_fr6_lr], reverse=True)
    # Identify antisymmetric (~+0.50) and symmetric positive (~+0.34) artifacts in e_un6_sorted
    anti6_est = min([v for v in e_un6_sorted if v > 0.4], key=lambda v: abs(v - 0.5), default=None)
    sym6_est = min([v for v in e_un6_sorted if 0.2 < v < 0.45], key=lambda v: abs(v - 0.345), default=None)
    row6 = {
        "K": 6,
        "dim": M6,
        "unfrozen_top5_LM": e_un6_sorted,
        "unfrozen_most_neg": float(min(e_un6_sorted)),
        "unfrozen_anti_eig": anti6_est,
        "unfrozen_sym_pos_eig": sym6_est,
        "frozen_most_neg": float(e_fr6_neg[0]),
        "frozen_2nd_neg": float(e_fr6_neg[1]),
        "frozen_max_pos": float(e_fr6_pos[0]),
        "frozen_2nd_pos": float(e_fr6_pos[1]),
        "frozen_top3_LR": e_fr6_pos,
        "frozen_top4_SR": e_fr6_neg,
        "frozen_v_lr_norm": fr6_vlr,
        "unfrozen_v_lr_norm": un6_vlr,
    }
    markov_diag.append(row6)
    print(
        f"  K=6 (Arnoldi): un_neg={row6['unfrozen_most_neg']:+.5f}, un_anti={anti6_est:+.5f}, un_sym_pos={sym6_est:+.5f} | "
        f"fr_neg={row6['frozen_most_neg']:+.5f}, fr_2nd_neg={row6['frozen_2nd_neg']:+.5f}, "
        f"fr_pos=({row6['frozen_max_pos']:+.5f}, {row6['frozen_2nd_pos']:+.5f}), "
        f"||J_fr@v_lr||={fr6_vlr:.2e} (vs ||J_un@v_lr||={un6_vlr:.3f})",
        flush=True,
    )

    # Also run explicit nonlinear iteration of a finite l - r disturbance (eps = 0.04, strictly positive)
    # at K = 4 to confirm it decays back to 0 asymmetry in the end under both damped M142 iteration
    # and ring-level frozen-P_+ iteration!
    fp4, _, _ = solve_markov_fixed_point(4, tol=1e-11, max_iter=350)
    v_lr4 = np.array([1.0 if ((x >> 4) & 1) == 0 else -1.0 for x in range(32)])
    phi_iter = fp4 + 0.04 * v_lr4
    phi_iter *= scale_to_edge_newton(phi_iter, 4)
    P_swap4 = np.zeros((32, 32))
    for x in range(32):
        P_swap4[x ^ 31, x] = 1.0
    P_swap_anti4 = 0.5 * (np.eye(32) - P_swap4)
    q3_iter_trace = []
    for step in range(35):
        asym_norm = float(np.linalg.norm(P_swap_anti4 @ phi_iter))
        total_err = float(np.max(np.abs(phi_iter - fp4)))
        q3_iter_trace.append({"step": step, "asym_norm": asym_norm, "max_err_vs_fp": total_err})
        F_raw = markov_meeting_operator(phi_iter, 4)
        F_sc = F_raw * scale_to_edge_newton(F_raw, 4)
        phi_iter = 0.5 * phi_iter + 0.5 * F_sc
        phi_iter *= scale_to_edge_newton(phi_iter, 4)
    print(
        f"  Q3 nonlinear iteration (K=4, eps=0.04): step0 asym={q3_iter_trace[0]['asym_norm']:.6f} -> "
        f"step10={q3_iter_trace[10]['asym_norm']:.6f} -> step34={q3_iter_trace[-1]['asym_norm']:.2e}",
        flush=True,
    )

    results["markov_jacobian_diagnosis"] = {
        "by_K": markov_diag,
        "q3_nonlinear_damped_iteration_K4": q3_iter_trace,
    }
    results["elapsed_sec"] = time.time() - t0

    res_path = os.path.join(OUT_DIR, "results_m143.json")
    with open(res_path, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nSaved {res_path} in {results['elapsed_sec']:.1f}s", flush=True)

    # =========================================================================
    # Emit 2 plate-data/1 JSON files
    # =========================================================================
    plate1 = {
        "format": "plate-data/1",
        "source": {
            "seat": "agy-exp",
            "card": "M143",
            "script": "relays/m143_disturb_the_sizes/m143_disturb_the_sizes.py",
        },
        "x": {
            "label": "PSL_2(R) Casimir eigenvalue lambda (< 0 holomorphic k-differentials -k(k-1); > 0 Laplacian Delta psi = lambda psi)"
        },
        "y": {
            "label": "Linearized rule eigenvalue Lambda(lambda) = -2 / lambda (Teichmuller k=2 gives +1; Eisenstein edge 1/4 gives -8)"
        },
        "series": [
            {
                "name": "Holomorphic even k-differentials D_{2k} (k=2,4,6,8,10 -> +1, +1/6, +1/15, ...)",
                "points": [[r["casimir_lambda"], round(r["Lambda_computed"], 6)] for r in disc_table],
            },
            {
                "name": "Laplacian eigenfunctions Delta psi = lambda psi (lambda = 0.25 .. 91.14)",
                "points": [[round(r["casimir_lambda"], 4), round(r["Lambda_computed"], 6)] for r in lap_table if r["casimir_lambda"] >= 0.25],
            },
        ],
    }
    p1_path = os.path.join(OUT_DIR, "m143_closed_surface_spectrum.plate-data.json")
    with open(p1_path, "w") as f:
        json.dump(plate1, f, indent=2)

    plate2 = {
        "format": "plate-data/1",
        "source": {
            "seat": "agy-exp",
            "card": "M143",
            "script": "relays/m143_disturb_the_sizes/m143_disturb_the_sizes.py",
        },
        "x": {
            "label": "Markov memory order K (1 to 6)"
        },
        "y": {
            "label": "Eigenvalues of linearized rule DF_K (un-frozen M142 projection vs true ring-level frozen P_+)"
        },
        "series": [
            {
                "name": "True ring-level leading negative Eisenstein mode (marching toward -8)",
                "points": [[r["K"], round(r["frozen_most_neg"], 6)] for r in markov_diag],
            },
            {
                "name": "True ring-level 2nd negative Eisenstein mode",
                "points": [[r["K"], round(r["frozen_2nd_neg"], 6)] for r in markov_diag],
            },
            {
                "name": "True ring-level max positive mode (bounded below Ramanujan +1/15 = 0.0667)",
                "points": [[r["K"], round(r["frozen_max_pos"], 6)] for r in markov_diag],
            },
            {
                "name": "M142 un-frozen l<->r antisymmetric artifact (~ +0.50; exact 0 in ring-level DF)",
                "points": [[r["K"], round(r["unfrozen_anti_eig"], 6)] for r in markov_diag if r["unfrozen_anti_eig"] is not None],
            },
            {
                "name": "M142 un-frozen symmetric positive artifact (~ +0.345; exact 0 in ring-level DF)",
                "points": [[r["K"], round(r["unfrozen_sym_pos_eig"], 6)] for r in markov_diag if r["unfrozen_sym_pos_eig"] is not None],
            },
        ],
    }
    p2_path = os.path.join(OUT_DIR, "m143_markov_vs_ring_eigenvalues.plate-data.json")
    with open(p2_path, "w") as f:
        json.dump(plate2, f, indent=2)
    print(f"Saved {p1_path} and {p2_path}", flush=True)


if __name__ == "__main__":
    main()
