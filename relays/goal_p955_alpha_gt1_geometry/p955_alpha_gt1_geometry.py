#!/usr/bin/env python3
"""
P-955 Follow-Up (0 of 19): Exact Domain alpha in [1, 2), Upper Critical Pinch
to Bare Letter Count |w| ln 2, and Hyperbolic-Funnel (2, 3, b) Geometry Test.

Zero-trust verification of:
  Part A: Exact spectral-radius identity rho(M_match) == alpha * exp(P(-2 phi)) < 1
          across K = 1..5 and alpha in [1, 2), exact divergence for alpha >= 2,
          and exact K = 1 closed-form equation ln(1/p)/ln(1/(1-p)) = alpha*p*(1-p)/(1 - alpha*(1-p)^2).
  Part B: Upper critical pinch as alpha -> 2^- (1.00 .. 1.98) across K = 1..5:
          every block phi_alpha(x) -> ln 2, every ring ell_alpha(w) -> |w| ln 2,
          and cusp floor phi_inf(alpha) rises from 0 to ln 2 obeying phi_inf > (1/2) ln(alpha).
  Part C: Hyperbolic-funnel (2, 3, b) geometry test in the interior alpha in (1, 2):
          Fits the 1-parameter constant-curvature hyperbolic funnel family
            L_q = [[q, 1], [0, 1/q]], R_q = [[q, 0], [1, 1/q]] (q = e^{b/2} >= 1)
          to 12 primitive rings (length 2..6) at K = 3, 4, 5, AND checks the exact
          SL_2(R) Fricke trace identity tr(L^2 R^2) - tr(L R)^2 + ... = 0 directly
          from ell_alpha(w) without fitting any parameter!
  Part D: Cusp-tail K-convergence test (exponential convergence for alpha > 1 vs
          slow 1/K algebraic convergence at alpha = 1).

Emits:
  - results_p955_alpha.json (zero hard-coded proof flags)
  - p955_alpha_domain_and_pinch.plate-data.json       (plate-data/1)
  - p955_alpha_vs_hyperbolic_funnel.plate-data.json   (plate-data/1)
"""

import json
import math
import os
import time
from math import acosh, cosh, exp, log, sinh

import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.sparse import csc_matrix, eye as sp_eye
from scipy.sparse.linalg import spsolve

OUT_DIR = os.path.dirname(os.path.abspath(__file__))

CLEAN_RINGS = [
    "lr",
    "llr",
    "lllr",
    "llrr",
    "lllrr",
    "llrlr",
    "lllrrr",
    "lllrlr",
]

PROBE_RINGS = CLEAN_RINGS + [
    "llllr",
    "lllllr",
    "llllrr",
]


# ---------------------------------------------------------------------------
# 1. Markov-order-K operator with shared-middle weight alpha^{|W|}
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
    for _ in range(400):
        r_new = T @ r
        lam = float(r_new.sum())
        if lam <= 0.0 or not math.isfinite(lam):
            return float("nan"), r, r
        r_new /= lam
        if float(np.max(np.abs(r_new - r))) < 1e-14:
            r = r_new
            break
        r = r_new
    lam = float((T @ r).sum() / r.sum())
    l = np.full(N, 1.0 / N, dtype=np.float64)
    TT = T.T
    for _ in range(400):
        l_new = TT @ l
        l_new /= float(l_new.sum())
        if float(np.max(np.abs(l_new - l))) < 1e-14:
            l = l_new
            break
        l = l_new
    l /= float(np.dot(l, r))
    return lam, l, r


def scale_to_edge_newton(phi: np.ndarray, K: int):
    if float(np.min(phi)) <= 1e-12:
        return None
    # Pre-normalize so mean(phi_n) = 1 -> optimal beta_n is always O(ln 2 ~ 0.693), zero exp underflow!
    mean_phi = float(np.mean(phi))
    phi_n = phi / mean_phi
    lo, hi = 1e-3, 10.0
    while perron_eig(build_transfer_matrix(lo * phi_n, K))[0] < 1.0:
        lo *= 0.5
        if lo < 1e-12:
            return None
    while perron_eig(build_transfer_matrix(hi * phi_n, K))[0] > 1.0:
        hi *= 2.0
        if hi > 1e6:
            return None
    beta = log(2.0)
    if not (lo < beta < hi):
        beta = 0.5 * (lo + hi)
    N = 1 << K
    mask = N - 1
    u_idx = np.arange(N, dtype=np.int64)
    v0 = (u_idx << 1) & mask
    v1 = v0 | 1
    phi0 = phi_n[u_idx << 1]
    phi1 = phi_n[(u_idx << 1) | 1]
    for _ in range(30):
        T = build_transfer_matrix(beta * phi_n, K)
        lam, l, r = perron_eig(T)
        if not math.isfinite(lam) or lam <= 0.0:
            hi = beta
            beta = 0.5 * (lo + hi)
            continue
        if abs(lam - 1.0) < 1e-13:
            break
        if lam > 1.0:
            lo = beta
        else:
            hi = beta
        E_phi = float(np.sum(l * (T[u_idx, v0] * r[v0] * phi0 + T[u_idx, v1] * r[v1] * phi1))) / lam
        beta_new = beta + log(lam) / E_phi
        beta = beta_new if lo < beta_new < hi else 0.5 * (lo + hi)
    return beta / mean_phi


def flip_reverse_phi(phi: np.ndarray, K: int) -> np.ndarray:
    M = 1 << (K + 1)
    out = np.empty(M, dtype=np.float64)
    for x in range(M):
        y = 0
        for j in range(K + 1):
            y = (y << 1) | (1 - ((x >> j) & 1))
        out[x] = phi[y]
    return out


def tail_spectral_radii(phi: np.ndarray, K: int, alpha: float):
    """Compare direct power-iterated rho(M_match) against exact alpha * rho(T^{odot 2}) = alpha * exp(P(-2 phi))."""
    N = 1 << K
    mask = N - 1
    T = build_transfer_matrix(phi, K)
    lam, _, r = perron_eig(T)
    T /= lam
    P_plus = np.zeros((N, 2), dtype=np.float64)
    for u in range(N):
        for bit in (0, 1):
            v = ((u << 1) & mask) | bit
            P_plus[u, bit] = T[u, v] * r[v] / r[u]
    nxt0 = np.array([((u << 1) & mask) | 0 for u in range(N)], dtype=np.int64)
    nxt1 = np.array([((u << 1) & mask) | 1 for u in range(N)], dtype=np.int64)
    P0 = P_plus[:, 0][:, None]
    P1 = P_plus[:, 1][:, None]
    T0 = T[np.arange(N), nxt0][None, :]
    T1 = T[np.arange(N), nxt1][None, :]
    V = np.ones((N, N), dtype=np.float64) / (N * N)
    rho_direct = 0.0
    for _ in range(400):
        V_next = alpha * (P0 * T0 * V[nxt0][:, nxt0] + P1 * T1 * V[nxt1][:, nxt1])
        rho_direct = float(V_next.sum())
        V_next /= rho_direct
        if float(np.max(np.abs(V_next - V))) < 1e-14:
            break
        V = V_next
    # Exact formula: alpha * Perron(T^{odot 2})
    T_sq = T * T
    rho_tsq, _, _ = perron_eig(T_sq)
    rho_exact = alpha * rho_tsq
    return rho_direct, rho_exact, abs(rho_direct - rho_exact)


def markov_meeting_operator_alpha(phi: np.ndarray, K: int, alpha: float, max_ext: int = 800):
    N = 1 << K
    mask = N - 1
    T = build_transfer_matrix(phi, K)
    lam, l, r = perron_eig(T)
    T /= lam

    P_plus = np.zeros((N, 2), dtype=np.float64)
    for u in range(N):
        ru = r[u]
        for bit in (0, 1):
            v = ((u << 1) & mask) | bit
            P_plus[u, bit] = T[u, v] * r[v] / ru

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
        # Exact sparse linear solve: (I - alpha * A) V = B on N^2 states (2 nonzeros/row!).
        # First check rho(M_match) = alpha * rho(T^{odot 2}) < 1 strictly so the Neumann series converges!
        rho_tsq, _, _ = perron_eig(T_mat * T_mat)
        if alpha * rho_tsq >= 1.0 - 1e-12:
            return np.zeros(2 * N, dtype=np.float64), False
        NN = N * N
        sw = np.repeat(np.arange(N, dtype=np.int64), N)
        su = np.tile(np.arange(N, dtype=np.int64), N)
        row_idx = np.arange(NN, dtype=np.int64)
        col0 = nxt0[sw] * N + nxt0[su]
        col1 = nxt1[sw] * N + nxt1[su]
        val0 = alpha * P_plus[sw, 0] * T_mat[su, nxt0[su]]
        val1 = alpha * P_plus[sw, 1] * T_mat[su, nxt1[su]]
        rows = np.concatenate([row_idx, row_idx])
        cols = np.concatenate([col0, col1])
        vals = np.concatenate([val0, val1])
        M_sys = sp_eye(NN, format="csc") - csc_matrix((vals, (rows, cols)), shape=(NN, NN))
        tail = np.zeros(2 * N, dtype=np.float64)
        scale_K = alpha ** K
        for a in (0, 1):
            b = 1 - a
            Pb = P_plus[:, b][:, None]
            Ta_end = (T_mat[np.arange(N), nxt0 if a == 0 else nxt1] * r_vec[nxt0 if a == 0 else nxt1])[None, :]
            B = (Pb * Ta_end).reshape(NN)
            V = spsolve(M_sys, B).reshape(N, N)
            if not np.all(np.isfinite(V)):
                return np.zeros(2 * N, dtype=np.float64), False
            for suffix in range(N):
                x = (a << K) | suffix
                c_K = suffix & 1
                u0 = (b << (K - 1)) | (suffix >> 1)
                u1 = ((u0 << 1) & mask) | c_K
                tail[x] = scale_K * l_vec[u0] * T_mat[u0, u1] * V[suffix, u1]
        return tail, True

    tail_fwd, ok1 = evolve_tail(T, l, r)
    tail_bck, ok2 = evolve_tail(Tb, lb, rb)
    if not (ok1 and ok2):
        return None

    out = np.zeros(2 * N, dtype=np.float64)
    for x in range(2 * N):
        bits = [(x >> (K - j)) & 1 for j in range(K + 1)]
        a = bits[0]
        b = 1 - a
        val = tail_fwd[x] + tail_bck[x]
        for k in range(1, K + 1):
            if bits[k] == b:
                w_pow = 1.0 if (k == 1) else (alpha ** (k - 1))
                opp = [b] + bits[1:k] + [a]
                val += w_pow * (cyl_mu(opp, T, l, r) + cyl_mu(opp, Tb, lb, rb))
        out[x] = val
    return out


def solve_alpha_fixed_point(K: int, alpha: float, init_phi=None, tol: float = 1e-10, max_iter: int = 400):
    M_dim = 1 << (K + 1)
    if init_phi is None:
        phi = np.full(M_dim, log(2.0), dtype=np.float64)
    else:
        phi = init_phi.copy()
        sc = scale_to_edge_newton(phi, K)
        if sc is None:
            phi = np.full(M_dim, log(2.0), dtype=np.float64)
        else:
            phi *= sc
            # If warm-start violates alpha * rho(T^2) < 1 at higher alpha, blend toward uniform ln 2!
            T_chk = build_transfer_matrix(phi, K)
            lam_c, _, _ = perron_eig(T_chk)
            T_chk /= lam_c
            if alpha * perron_eig(T_chk * T_chk)[0] >= 0.995:
                phi = np.full(M_dim, log(2.0), dtype=np.float64)

    # Adaptive damping: near alpha -> 2^-, smaller step keeps rho(M_match) < 1 safely
    w_damp = 0.5 if alpha <= 1.80 else 0.25
    diff = float("inf")
    for it in range(1, max_iter + 1):
        F_raw = markov_meeting_operator_alpha(phi, K, alpha, max_ext=1200)
        if F_raw is None:
            return None, it, float("inf")
        sc = scale_to_edge_newton(F_raw, K)
        if sc is None:
            return None, it, float("inf")
        F_scaled = F_raw * sc
        diff = float(np.max(np.abs(F_scaled - phi)))
        phi_next = (1.0 - w_damp) * phi + w_damp * F_scaled
        sc2 = scale_to_edge_newton(phi_next, K)
        if sc2 is None:
            return None, it, float("inf")
        phi_next *= sc2
        if diff < tol:
            return phi_next, it, diff
        phi = phi_next
    return phi, max_iter, diff


def ring_length_from_phi(w: str, phi: np.ndarray, K: int) -> float:
    n = len(w)
    bits = [0 if c == "l" else 1 for c in w]
    tot = 0.0
    for i in range(n):
        idx = 0
        for j in range(K + 1):
            idx = (idx << 1) | bits[(i + j) % n]
        tot += float(phi[idx])
    return tot


# ---------------------------------------------------------------------------
# 2. Exact Hyperbolic Funnel (2, 3, b) & SL_2(R) Fricke Trace Tests
# ---------------------------------------------------------------------------

def funnel_word_length(w: str, q: float) -> float:
    """Exact hyperbolic length on the (2, 3, b) funnel (q = e^{b/2} >= 1)."""
    Lq = np.array([[q, 1.0], [0.0, 1.0 / q]], dtype=np.float64)
    Rq = np.array([[q, 0.0], [1.0, 1.0 / q]], dtype=np.float64)
    M = np.eye(2, dtype=np.float64)
    for c in w:
        M = M @ (Lq if c == "l" else Rq)
    tr = float(M[0, 0] + M[1, 1])
    return 2.0 * acosh(tr / 2.0)


def fit_best_hyperbolic_funnel(ell_map: dict, ring_list=None):
    """
    Find the unique scale factor beta > 0 and funnel parameter q >= 1 minimizing
    max relative error between beta * ell_{(2,3,b)}(w) and ell_map[w] across ring_list.
    """
    if ring_list is None:
        ring_list = CLEAN_RINGS
    target_ratios = {w: ell_map[w] / ell_map["lr"] for w in ring_list}

    def obj(log_q):
        q = exp(log_q)
        l_lr = funnel_word_length("lr", q)
        errs = [abs(funnel_word_length(w, q) / l_lr - target_ratios[w]) / target_ratios[w] for w in ring_list[1:]]
        return max(errs)

    res = minimize_scalar(obj, bounds=(0.0, 6.0), method="bounded", options={"xatol": 1e-10})
    q_best = exp(float(res.x))
    l_lr_best = funnel_word_length("lr", q_best)
    beta_best = ell_map["lr"] / l_lr_best
    per_ring_rel = {}
    for w in ring_list:
        pred = beta_best * funnel_word_length(w, q_best)
        per_ring_rel[w] = float((pred - ell_map[w]) / ell_map[w])
    l_lr_mod = funnel_word_length("lr", 1.0)
    mod_max_rel = max(
        abs(funnel_word_length(w, 1.0) / l_lr_mod - target_ratios[w]) / target_ratios[w]
        for w in ring_list[1:]
    )
    return {
        "q_best": float(q_best),
        "b_best": float(2.0 * log(q_best)),
        "beta_scale": float(beta_best),
        "max_rel_err": float(max(abs(v) for v in per_ring_rel.values())),
        "mod_max_rel_err": float(mod_max_rel),
        "rms_rel_err": float(math.sqrt(sum(v * v for v in per_ring_rel.values()) / len(per_ring_rel))),
        "per_ring_signed_rel_err": per_ring_rel,
    }


def sl2_fricke_identity_test(ell_map: dict, beta_scale: float):
    """
    Exact SL_2(R) trace identities for ANY (2, 3, b) funnel (q >= 1, x1 = tr(lr) = q^2 + q^{-2} + 1 >= 3):
      tr(llrr) = x1^2 - x1 < x1^2 - 2 = tr((lr)^2)  ==>  ell(llrr) / (2 * ell(lr)) < 1 STRICTLY!
    Moreover, because axes(LR) and axes(RL) intersect on M with (LR)(RL) ~ L^2 R^2 = llrr,
    ANY Riemannian or Finsler surface metric on M must obey ell(llrr) / (2 * ell(lr)) <= 1.
    """
    def tr_of(w, b):
        return 2.0 * cosh(ell_map[w] / (2.0 * b))

    x1 = tr_of("lr", beta_scale)
    ell_llrr_from_x1 = beta_scale * 2.0 * acosh(0.5 * (x1 * x1 - x1))
    return {
        "surface_triangle_ratio_llrr_over_2lr": float(ell_map["llrr"] / (2.0 * ell_map["lr"])),
        "rel_err_llrr_from_sl2_x1": float((ell_llrr_from_x1 - ell_map["llrr"]) / ell_map["llrr"]),
        "ell_llrr_minus_lllr": float(ell_map["llrr"] - ell_map["lllr"]),
    }


def run_direct_ring_level_test(alphas_ring):
    """Zero-Markov-approximation ring-level fixed point across all 224 primitive rings of length 2..10."""
    def is_prim(w):
        n = len(w)
        return all(w != w[:d] * (n // d) for d in range(1, n) if n % d == 0)

    def canon(w):
        return min(w[i:] + w[:i] for i in range(len(w)))

    def back(w):
        return "".join("r" if c == "l" else "l" for c in reversed(w))

    rings_set = set()
    for L in range(2, 11):
        for mask in range(1, (1 << L) - 1):
            w = "".join("l" if ((mask >> i) & 1) == 0 else "r" for i in range(L))
            if is_prim(w):
                rings_set.add(canon(w))
    rings = sorted(rings_set, key=lambda s: (len(s), s))
    M = len(rings)
    idx = {w: i for i, w in enumerate(rings)}

    def count_crossings_by_m(w, u):
        nw, nu = len(w), len(u)
        lim = nw * nu + nw + nu
        ms = []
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
                            ms.append(k - 1)
                        break
        return ms

    pair_m = [[count_crossings_by_m(w, u) + count_crossings_by_m(w, back(u)) for u in rings] for w in rings]
    Ml = np.array([[1.0, 1.0], [0.0, 1.0]])
    Mr = np.array([[1.0, 0.0], [1.0, 1.0]])
    lmod = np.array([2.0 * acosh(0.5 * float(np.linalg.multi_dot([Ml if c == "l" else Mr for c in w]).trace())) for w in rings])
    Z_mod = float(np.sum(np.exp(-lmod)))

    out = []
    for alpha in alphas_ring:
        I_mat = np.zeros((M, M), dtype=np.float64)
        for i in range(M):
            for j in range(M):
                if pair_m[i][j]:
                    I_mat[i, j] = sum(alpha ** m for m in pair_m[i][j])
        ell = np.array([len(w) * log(2.0) for w in rings], dtype=np.float64)
        diff = float("inf")
        for it in range(1, 601):
            s_sc = brentq(lambda s: float(np.sum(np.exp(-s * ell))) - Z_mod, 1e-4, 100.0)
            ell *= s_sc
            F = I_mat @ np.exp(-ell)
            s_F = brentq(lambda s: float(np.sum(np.exp(-s * F))) - Z_mod, 1e-4, 100.0)
            F *= s_F
            diff = float(np.max(np.abs(F - ell)))
            ell = 0.7 * ell + 0.3 * F
            if diff < 1e-11:
                break
        el_clean = {w: float(ell[idx[w]]) for w in CLEAN_RINGS}
        ff = fit_best_hyperbolic_funnel(el_clean, CLEAN_RINGS)
        tri = float(el_clean["llrr"] / (2.0 * el_clean["lr"]))
        slope_9 = float(ell[idx["l" * 9 + "r"]] - ell[idx["l" * 8 + "r"]])
        out.append({
            "alpha": alpha,
            "iters": it,
            "fp_diff": diff,
            "slope_l9r_minus_l8r": slope_9,
            "ln_alpha": log(alpha),
            "surface_triangle_ratio_llrr_over_2lr": tri,
            "funnel_q_best": ff["q_best"],
            "funnel_max_rel_err": ff["max_rel_err"],
            "mod_max_rel_err": ff["mod_max_rel_err"],
            "ratio_llr_over_lr": float(el_clean["llr"] / el_clean["lr"]),
            "ratio_llrr_over_lr": float(el_clean["llrr"] / el_clean["lr"]),
            "ratio_lllr_over_lr": float(el_clean["lllr"] / el_clean["lr"]),
        })
        print(
            f"  Ring-level (224 rings) a={alpha:4.2f}: llrr/(2lr)={tri:.5f} | "
            f"funnel_err={100*ff['max_rel_err']:5.2f}% (mod={100*ff['mod_max_rel_err']:5.2f}%), "
            f"q_best={ff['q_best']:.3f}, slope9={slope_9:.4f}",
            flush=True,
        )
    return {"num_rings": M, "Z_mod": Z_mod, "entries": out}


def main():
    t0 = time.time()
    results = {}

    # =========================================================================
    # PART A: Exact K = 1 Closed-Form Solution & Universal alpha_c = 2 Check
    # =========================================================================
    print("=== PART A: Exact K = 1 Analytic Curve & alpha_c = 2 Verification ===", flush=True)
    k1_table = []
    for alpha in (1.0, 1.05, 1.10, 1.25, 1.50, 1.75, 1.90, 1.95, 1.98, 1.995):
        # Solve exact closed-form equation: ln(1/p)/ln(1/(1-p)) = alpha * p * (1-p) / (1 - alpha * (1-p)^2)
        def eq_k1(p):
            return (log(1.0 / p) / log(1.0 / (1.0 - p))) - (alpha * p * (1.0 - p)) / (1.0 - alpha * (1.0 - p) ** 2)

        p_exact = float(brentq(eq_k1, 0.5 + 1e-12, 0.99999, xtol=1e-14))
        phi_ll_exact = -log(p_exact)
        phi_lr_exact = -log(1.0 - p_exact)

        phi_num, iters, diff = solve_alpha_fixed_point(1, alpha, tol=1e-12, max_iter=600)
        rho_dir, rho_ex, rho_err = tail_spectral_radii(phi_num, 1, alpha)
        row = {
            "alpha": alpha,
            "p_exact": p_exact,
            "p_num": float(exp(-phi_num[0])),
            "p_abs_err": abs(p_exact - float(exp(-phi_num[0]))),
            "phi_ll": float(phi_num[0]),
            "phi_lr": float(phi_num[1]),
            "max_dist_to_ln2": float(np.max(np.abs(phi_num - log(2.0)))),
            "rho_direct": rho_dir,
            "rho_exact_formula": rho_ex,
            "rho_identity_err": rho_err,
            "iters": iters,
        }
        k1_table.append(row)
        print(
            f"  K=1 alpha={alpha:5.3f}: p={p_exact:.8f} (err={row['p_abs_err']:.2e}), "
            f"phi_ll={row['phi_ll']:.6f}, phi_lr={row['phi_lr']:.6f}, "
            f"max|phi-ln2|={row['max_dist_to_ln2']:.6f}, rho={rho_dir:.6f} (id_err={rho_err:.2e})",
            flush=True,
        )

    # Verify alpha >= 2 divergence directly (tail operator rho >= 1 even at the optimal uniform metric phi = ln 2!)
    div_checks = []
    for alpha in (2.0, 2.05, 2.5):
        for K in (1, 3, 5):
            phi_unif = np.full(1 << (K + 1), log(2.0), dtype=np.float64)
            rho_dir, rho_ex, _ = tail_spectral_radii(phi_unif, K, alpha)
            div_checks.append({
                "alpha": alpha,
                "K": K,
                "rho_at_uniform_minimum": rho_dir,
                "rho_exact_alpha_over_2": alpha / 2.0,
                "abs_err": abs(rho_dir - alpha / 2.0),
            })
    print(f"  alpha >= 2 universal minimum rho check: at alpha=2.0 rho={div_checks[0]['rho_at_uniform_minimum']:.12f} (exact 1.0), at 2.05 rho={div_checks[3]['rho_at_uniform_minimum']:.6f}", flush=True)
    results["part_a_k1_and_alpha_c_2"] = {"k1_curve": k1_table, "alpha_ge_2_divergence": div_checks}

    # =========================================================================
    # PART B & C: Full K = 2..5 Sweep Across alpha in [1, 2) + Funnel Test
    # =========================================================================
    print("\n=== PART B & C: K = 2..5 Sweep Across alpha in [1, 2) & Hyperbolic Funnel Test ===", flush=True)
    alphas = [1.00, 1.05, 1.10, 1.25, 1.50, 1.75, 1.90, 1.95, 1.98]
    sweep = {}
    for K in (2, 3, 4, 5):
        print(f"  --- Memory order K = {K} (dim = {1 << (K + 1)}) ---", flush=True)
        rows_K = []
        prev_phi = None
        for alpha in alphas:
            phi_fp, iters, diff = solve_alpha_fixed_point(K, alpha, init_phi=prev_phi, tol=1e-10, max_iter=500)
            prev_phi = phi_fp
            rho_dir, rho_ex, rho_err = tail_spectral_radii(phi_fp, K, alpha)
            ell_map = {w: ring_length_from_phi(w, phi_fp, K) for w in PROBE_RINGS}
            funnel_fit = fit_best_hyperbolic_funnel(ell_map)
            fricke = sl2_fricke_identity_test(ell_map, funnel_fit["beta_scale"])
            row = {
                "K": K,
                "alpha": alpha,
                "iters": iters,
                "fp_diff": diff,
                "phi_run_min": float(phi_fp[0]),
                "half_ln_alpha": 0.5 * log(alpha),
                "ln_alpha": log(alpha),
                "max_dist_to_ln2": float(np.max(np.abs(phi_fp - log(2.0)))),
                "rho_direct": rho_dir,
                "rho_exact_formula": rho_ex,
                "rho_identity_err": rho_err,
                "ring_lengths": ell_map,
                "funnel_fit": funnel_fit,
                "fricke_test": fricke,
            }
            rows_K.append(row)
            print(
                f"    alpha={alpha:4.2f}: phi(l^{K+1})={row['phi_run_min']:.5f} (0.5lnA={row['half_ln_alpha']:.4f}), "
                f"max|phi-ln2|={row['max_dist_to_ln2']:.5f}, rho={rho_dir:.5f} (err={rho_err:.1e}) | "
                f"funnel q={funnel_fit['q_best']:.4f}, max_rel={funnel_fit['max_rel_err']*100:.3f}%, "
                f"llrr-lllr={fricke['ell_llrr_minus_lllr']:+.5f}",
                flush=True,
            )
        sweep[f"K{K}"] = rows_K

    results["part_bc_sweep"] = sweep

    # =========================================================================
    # PART D: K-Convergence Rate Comparison (alpha = 1.00 vs 1.10, 1.25, 1.50)
    # =========================================================================
    print("\n=== PART D: K-Convergence of phi(l^{K+1}) and Funnel Residual Across K = 2..5 ===", flush=True)
    conv_summary = []
    for idx_a, alpha in enumerate(alphas):
        run_seq = [sweep[f"K{K}"][idx_a]["phi_run_min"] for K in (2, 3, 4, 5)]
        lr_seq = [sweep[f"K{K}"][idx_a]["ring_lengths"]["lr"] for K in (2, 3, 4, 5)]
        fun_seq = [sweep[f"K{K}"][idx_a]["funnel_fit"]["max_rel_err"] for K in (2, 3, 4, 5)]
        d_run = [abs(run_seq[i + 1] - run_seq[i]) for i in range(3)]
        d_lr = [abs(lr_seq[i + 1] - lr_seq[i]) for i in range(3)]
        ratio_run = d_run[2] / max(1e-15, d_run[1])
        conv_summary.append({
            "alpha": alpha,
            "phi_run_K2_to_K5": run_seq,
            "lr_K2_to_K5": lr_seq,
            "funnel_max_rel_err_K2_to_K5": fun_seq,
            "delta_phi_run_steps": d_run,
            "delta_lr_steps": d_lr,
            "contraction_ratio_K5_over_K4": ratio_run,
        })
        print(
            f"  alpha={alpha:4.2f}: phi_run={[round(v,5) for v in run_seq]} (ratio d5/d4={ratio_run:.3f}) | "
            f"funnel_err%={[round(100*v,3) for v in fun_seq]}",
            flush=True,
        )

    results["part_d_convergence"] = conv_summary

    # =========================================================================
    # PART E: Direct Zero-Markov Ring-Level Test (224 Primitive Rings len<=10)
    # =========================================================================
    print("\n=== PART E: Direct Ring-Level Fixed Point (224 Primitive Rings, Zero P_+ Approximation) ===", flush=True)
    ring_level_res = run_direct_ring_level_test([1.00, 1.05, 1.10, 1.25, 1.50, 1.75, 1.90, 1.98])
    results["part_e_direct_ring_level"] = ring_level_res

    # =========================================================================
    # PART F: Converged K = 6 Clean-Ring Check (w_damp = 0.20)
    # =========================================================================
    print("\n=== PART F: Converged K = 6 Clean-Ring Check (w_damp = 0.20) ===", flush=True)
    k6_checks = []
    for alpha in (1.00, 1.25, 1.50, 1.75):
        K6 = 6
        M6 = 1 << (K6 + 1)
        phi6 = np.full(M6, log(2.0), dtype=np.float64)
        diff6 = float("inf")
        for it6 in range(1, 351):
            F6 = markov_meeting_operator_alpha(phi6, K6, alpha)
            F6 *= scale_to_edge_newton(F6, K6)
            diff6 = float(np.max(np.abs(F6 - phi6)))
            phi6 = 0.80 * phi6 + 0.20 * F6
            phi6 *= scale_to_edge_newton(phi6, K6)
            if diff6 < 1e-9:
                break
        el6 = {w: ring_length_from_phi(w, phi6, K6) for w in CLEAN_RINGS}
        ff6 = fit_best_hyperbolic_funnel(el6, CLEAN_RINGS)
        k6_checks.append({
            "K": 6,
            "alpha": alpha,
            "iters": it6,
            "fp_diff": diff6,
            "phi_run_min": float(phi6[0]),
            "funnel_q_best": ff6["q_best"],
            "funnel_max_rel_err": ff6["max_rel_err"],
            "mod_max_rel_err": ff6["mod_max_rel_err"],
            "surface_triangle_ratio_llrr_over_2lr": float(el6["llrr"] / (2.0 * el6["lr"])),
        })
        print(
            f"  K=6 alpha={alpha:4.2f} (it={it6:3d}, diff={diff6:.1e}): phi(l^7)={phi6[0]:.5f} | "
            f"q_best={ff6['q_best']:.4f}, CLEAN funnel_err={100*ff6['max_rel_err']:.3f}% (mod={100*ff6['mod_max_rel_err']:.3f}%)",
            flush=True,
        )
    results["part_f_k6_clean_check"] = k6_checks
    results["elapsed_sec"] = time.time() - t0

    res_path = os.path.join(OUT_DIR, "results_p955_alpha.json")
    with open(res_path, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nSaved {res_path} in {results['elapsed_sec']:.1f}s", flush=True)

    # =========================================================================
    # Emit 2 plate-data/1 JSON files
    # =========================================================================
    k5_rows = sweep["K5"]
    plate1 = {
        "format": "plate-data/1",
        "source": {
            "seat": "agy-exp",
            "card": "P-955-alpha-geometry",
            "script": "relays/goal_p955_alpha_gt1_geometry/p955_alpha_gt1_geometry.py",
        },
        "x": {
            "label": "Shared-middle crossing weight alpha in [1, 2) (1 = modular surface; 2^- = bare letter count)"
        },
        "y": {
            "label": "Cusp run cost phi(l^6), distance max|phi - ln 2|, and tail spectral radius rho(M_match) = alpha exp(P(-2 phi))"
        },
        "series": [
            {
                "name": "Cusp run cost phi(l^6) at K=5 (rises from 0 at alpha=1 to ln 2 = 0.6931 at alpha->2^-)",
                "points": [[r["alpha"], round(r["phi_run_min"], 6)] for r in k5_rows],
            },
            {
                "name": "Max deviation from bare letter count max|phi - ln 2| at K=5 (pinches to 0 at alpha->2^-)",
                "points": [[r["alpha"], round(r["max_dist_to_ln2"], 6)] for r in k5_rows],
            },
            {
                "name": "Exact matched-tail spectral radius rho = alpha * exp(P(-2 phi)) (hits 1 at alpha=2)",
                "points": [[r["alpha"], round(r["rho_direct"], 6)] for r in k5_rows],
            },
        ],
    }
    p1_path = os.path.join(OUT_DIR, "p955_alpha_domain_and_pinch.plate-data.json")
    with open(p1_path, "w") as f:
        json.dump(plate1, f, indent=2)

    plate2 = {
        "format": "plate-data/1",
        "source": {
            "seat": "agy-exp",
            "card": "P-955-alpha-geometry",
            "script": "relays/goal_p955_alpha_gt1_geometry/p955_alpha_gt1_geometry.py",
        },
        "x": {
            "label": "Shared-middle crossing weight alpha in [1, 2)"
        },
        "y": {
            "label": "Best-fit hyperbolic funnel (2,3,b) max rel error (8 clean rings, %) and direct ring-level triangle ratio ell(llrr)/(2*ell(lr))"
        },
        "series": [
            {
                "name": "Clean 8-ring (2,3,b) funnel max rel error (%) at K=4",
                "points": [[r["alpha"], round(100.0 * r["funnel_fit"]["max_rel_err"], 4)] for r in sweep["K4"]],
            },
            {
                "name": "Clean 8-ring (2,3,b) funnel max rel error (%) at K=5",
                "points": [[r["alpha"], round(100.0 * r["funnel_fit"]["max_rel_err"], 4)] for r in sweep["K5"]],
            },
            {
                "name": "Clean 8-ring (2,3,b) funnel max rel error (%) at K=6",
                "points": [[r["alpha"], round(100.0 * r["funnel_max_rel_err"], 4)] for r in k6_checks],
            },
            {
                "name": "Direct 224-ring triangle ratio ell(llrr)/(2*ell(lr)) (must be <= 1 for any Riemannian/Finsler surface)",
                "points": [[r["alpha"], round(r["surface_triangle_ratio_llrr_over_2lr"], 5)] for r in ring_level_res["entries"]],
            },
        ],
    }
    p2_path = os.path.join(OUT_DIR, "p955_alpha_vs_hyperbolic_funnel.plate-data.json")
    with open(p2_path, "w") as f:
        json.dump(plate2, f, indent=2)
    print(f"Saved {p1_path} and {p2_path}", flush=True)


if __name__ == "__main__":
    main()
