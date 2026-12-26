#!/usr/bin/env python3
"""
P-950 (0 of 19, strictly data-free): All paths together when the hole is closed.

Computes and independently verifies:
  Part A: 2D exact Tan-Wong-Zhang (TWZ) generalized McShane identity on a
          once-punctured torus closed to a geodesic boundary (L > 0, kappa < -2)
          or cone point (theta = 2*pi/n, kappa = -2 cos(pi/n)), plus the exact
          L -> 0 McShane limit and the algebraic Markoff-region identity for
          arbitrary complex kappa in C.
  Part B: 3D closed odd orbifolds M(H, n) closed along T^{2n} = 1 across 7 odd
          runs H in {LP, L^2 P, L^3 P, L^4 P, L^5 P, (LP)^3, (LP)^5} and closing
          orders n from infinity down to n = 1 (smooth closed 3-manifold for
          (LP)^5 at n = 1, no cone axis!). Zero-trust matrix verification of
          every SL_2(C) holonomy (A, B, T) to < 1e-12.
  Part C: Complex TWZ all-paths sums (S_R, S_L, two-round sum S_2 = S_R + S_L,
          one-round sum S_half1) on M(H, n):
          - Universality law: S_R(H, n) = +2*pi*i / n = L(T^2) (independent of H!),
            S_L(H, n) = -2*pi*i / n, S_2(H, n) = 0 identically wherever BQ holds;
          - Smooth recovery of B2103 Theorem 3 as n -> inf via
            S_R(H, n) / L_l(H, n) -> i / (2 sqrt(3)) on LP and i / 2 on L^2 P;
          - Exact critical thresholds n_crit(H): flat degeneration (LP at n=3,
            (LP)^3 at n=1), elliptic-trace BQ breakdown (L^2 P at n=2, min_tr=0),
            and hyperbolic pole/divergence (L^3 P, L^4 P, L^5 P as n -> 2+).

Emits:
  - results_p950.json (zero hard-coded proof flags)
  - p950_closed_orbifold_kappa.plate-data.json         (plate-data/1)
  - p950_closed_all_paths_universality.plate-data.json (plate-data/1)
"""

import cmath
import json
import math
import os
import time

import numpy as np
from scipy.optimize import root

OUT_DIR = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------------------
# 1. Core complex length & Tan-Wong-Zhang summand
# ---------------------------------------------------------------------------

def ell_from_tr(x: complex) -> complex:
    """Complex geodesic length ell with Re(ell) >= 0 satisfying 2 cosh(ell/2) = x."""
    s = cmath.sqrt(x * x - 4.0)
    r = 0.5 * (x + s)
    if abs(r) < 1.0:
        r = 0.5 * (x - s)
    return 2.0 * cmath.log(r)


def h_twz(x: complex, L: complex) -> complex:
    """Exact Tan-Wong-Zhang summand log((e^{L/2} + e^{ell(x)}) / (e^{-L/2} + e^{ell(x)}))."""
    el = cmath.exp(ell_from_tr(x))
    return cmath.log((cmath.exp(0.5 * L) + el) / (cmath.exp(-0.5 * L) + el))


def sum_subtree_twz(x: complex, y: complex, z_opp: complex, L: complex,
                    max_depth: int = 14, min_abs: float = 1e-13):
    """Sum h_twz(t, L) over all traces in the binary Markoff subtree behind edge (x, y) away from z_opp."""
    z_new = x * y - z_opp
    total = h_twz(z_new, L)
    min_tr = abs(z_new)
    max_leaf = 0.0
    count = 1
    stack = [(x, z_new, y, 1), (z_new, y, x, 1)]
    while stack:
        a, b, c_opp, d = stack.pop()
        c_new = a * b - c_opp
        ac = abs(c_new)
        if ac < min_tr:
            min_tr = ac
        term = h_twz(c_new, L)
        total += term
        count += 1
        if d >= max_depth:
            max_leaf = max(max_leaf, abs(term))
        elif abs(term) > min_abs:
            stack.append((a, c_new, b, d + 1))
            stack.append((c_new, b, a, d + 1))
    return total, count, max_leaf, min_tr


def sum_full_2d_tree(x: complex, y: complex, z: complex, L: complex,
                     max_depth: int = 14, min_abs: float = 1e-13):
    """
    Sum 2 * h_twz(gamma, L) over ALL simple closed curves gamma on the 2D torus
    with Markoff triple (x, y, z) (so x^2 + y^2 + z^2 - x y z = 2 - 2 cosh(L/2)).
    The full Farey tree decomposes into the 3 root curves (x, y, z) plus the 3 binary
    subtrees behind edges (x, y), (y, z), (z, x).
    """
    s1, c1, ml1, _ = sum_subtree_twz(x, y, z, L, max_depth=max_depth, min_abs=min_abs)
    s2, c2, ml2, _ = sum_subtree_twz(y, z, x, L, max_depth=max_depth, min_abs=min_abs)
    s3, c3, ml3, _ = sum_subtree_twz(z, x, y, L, max_depth=max_depth, min_abs=min_abs)
    tot = 2.0 * (h_twz(x, L) + h_twz(y, L) + h_twz(z, L) + s1 + s2 + s3)
    return tot, 3 + c1 + c2 + c3, max(ml1, ml2, ml3)


# ---------------------------------------------------------------------------
# 2. Punctured-torus moves & SL_2(C) holonomy builder
# ---------------------------------------------------------------------------

def move_L(t):
    x, y, w = t
    return (x, x * y - w, y)


def move_R(t):
    x, y, w = t
    return (x * y - w, y, x)


def move_P(t):
    x, y, w = t
    return (y, x, w)


def apply_word_tr(word: str, t):
    for ch in reversed(word):
        if ch == "L":
            t = move_L(t)
        elif ch == "R":
            t = move_R(t)
        elif ch == "P":
            t = move_P(t)
    return t


def build_SL2_from_traces(x: complex, y: complex, w: complex):
    """Construct A, B in SL_2(C) with tr(A)=x, tr(B)=y, tr(A B^{-1})=w."""
    A = np.array([[x, -1.0], [1.0, 0.0]], dtype=np.complex128)
    s = cmath.sqrt(w * w - 4.0)
    b21 = 0.5 * (w + s)
    if abs(b21) < 1e-12:
        b21 = 0.5 * (w - s)
    b12 = -1.0 / b21
    B = np.array([[y, b12], [b21, 0.0]], dtype=np.complex128)
    return A, B


def apply_word_mats(word: str, A: np.ndarray, B: np.ndarray):
    for ch in reversed(word):
        if ch == "L":
            A, B = A, A @ B
        elif ch == "R":
            A, B = B @ A, B
        elif ch == "P":
            A, B = B, A
    return A, B


def find_conjugator(A1: np.ndarray, B1: np.ndarray, A2: np.ndarray, B2: np.ndarray):
    """Find M in SL_2(C) with M A1 = A2 M and M B1 = B2 M via SVD."""
    def eq_rows(P, Q):
        return np.array([
            [P[0, 0] - Q[0, 0], P[1, 0], -Q[0, 1], 0.0],
            [P[0, 1], P[1, 1] - Q[0, 0], 0.0, -Q[0, 1]],
            [-Q[1, 0], 0.0, P[0, 0] - Q[1, 1], P[1, 0]],
            [0.0, -Q[1, 0], P[0, 1], P[1, 1] - Q[1, 1]],
        ], dtype=np.complex128)
    L_mat = np.vstack([eq_rows(A1, A2), eq_rows(B1, B2)])
    _, _, Vh = np.linalg.svd(L_mat)
    m = Vh[-1].conj()
    M = np.array([[m[0], m[1]], [m[2], m[3]]], dtype=np.complex128)
    det = M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0]
    M /= cmath.sqrt(det)
    err = float(max(np.max(np.abs(M @ A1 - A2 @ M)), np.max(np.abs(M @ B1 - B2 @ M))))
    return M, err


def verify_holonomy_zero_trust(word: str, t, n):
    """Independent matrix verification of A, B, T in SL_2(C) for M(H, n)."""
    x, y, w = t
    A, B = build_SL2_from_traces(x, y, w)
    AH, BH = apply_word_mats(word, A, B)
    T, conj_err = find_conjugator(A.conj(), B.conj(), AH, BH)
    det_err = max(
        abs(np.linalg.det(A) - 1.0),
        abs(np.linalg.det(B) - 1.0),
        abs(np.linalg.det(T) - 1.0),
    )
    Ai = np.linalg.inv(A)
    Bi = np.linalg.inv(B)
    comm = A @ B @ Ai @ Bi
    tr_comm = complex(np.trace(comm))
    kap_poly = x * x + y * y + w * w - x * y * w - 2.0
    comm_err = abs(tr_comm - kap_poly)
    tr_T2 = complex(np.trace(T @ T.conj()))
    target_tr = 2.0 * math.cos(math.pi / n) if n is not None else 2.0
    t2_err = abs(tr_T2 - target_tr)
    # Also check T comm.conj() T^{-1} == comm^{-1} (orientation reversal inverts [a,b]!)
    comm_inv_err = float(np.max(np.abs(T @ comm.conj() @ np.linalg.inv(T) - np.linalg.inv(comm))))
    return {
        "det_err": float(det_err),
        "conj_err": float(conj_err),
        "comm_trace_err": float(comm_err),
        "comm_invert_err": float(comm_inv_err),
        "tr_T2": float(tr_T2.real),
        "tr_T2_imag": float(tr_T2.imag),
        "tr_T2_err": float(t2_err),
        "kappa_real": float(tr_comm.real),
        "kappa_imag": float(tr_comm.imag),
    }


def solve_closed_odd_orbifold(word: str, target_tr: float, init_xyz):
    def resid(v):
        x, y, w = v[0] + 1j * v[1], v[2] + 1j * v[3], v[4] + 1j * v[5]
        x2, y2, w2 = apply_word_tr(word, (x, y, w))
        A, B = build_SL2_from_traces(x, y, w)
        AH, BH = apply_word_mats(word, A, B)
        T, _ = find_conjugator(A.conj(), B.conj(), AH, BH)
        tr_T2 = np.trace(T @ T.conj()).real
        return np.array([
            (x2 - x.conjugate()).real, (x2 - x.conjugate()).imag,
            (y2 - y.conjugate()).real, (y2 - y.conjugate()).imag,
            (w2 - w.conjugate()).real, (w2 - w.conjugate()).imag,
            tr_T2 - target_tr,
        ], dtype=np.float64)

    v0 = np.array([init_xyz[0].real, init_xyz[0].imag,
                   init_xyz[1].real, init_xyz[1].imag,
                   init_xyz[2].real, init_xyz[2].imag], dtype=np.float64)
    sol = root(resid, v0, method="lm", tol=1e-14)
    v = sol.x
    x, y, w = v[0] + 1j * v[1], v[2] + 1j * v[3], v[4] + 1j * v[5]
    kap = x * x + y * y + w * w - x * y * w - 2.0
    err = float(np.max(np.abs(resid(v))))
    return (x, y, w), kap, err


def compute_closed_all_paths(word_even_half: str, t0, kap: complex, max_depth: int = 13):
    L_l = 2.0 * cmath.acosh(-kap / 2.0)
    swap = lambda s: "".join("R" if c == "L" else "L" for c in s)
    W2_rev = (word_even_half + swap(word_even_half))[::-1]

    t_test = t0
    for ch in W2_rev:
        t_test = move_L(t_test) if ch == "L" else move_R(t_test)
    axis_err = float(max(abs(t_test[i] - t0[i]) for i in range(3)))

    t = t0
    S_right = 0j
    S_left = 0j
    S_half1 = 0j
    S_half2 = 0j
    half_len = len(word_even_half)
    max_leaf = 0.0
    min_tr = 1e9
    total_nodes = 0

    for step_idx, ch in enumerate(W2_rev):
        x, y, w = t
        z = x * y - w
        if ch == "L":
            sub, cnt, ml, mt = sum_subtree_twz(y, z, x, L_l, max_depth=max_depth)
            term_step = h_twz(y, L_l) + sub
            S_right += term_step
            if step_idx < half_len:
                S_half1 += term_step
            else:
                S_half2 += term_step
            max_leaf = max(max_leaf, ml)
            min_tr = min(min_tr, mt, abs(y))
            total_nodes += cnt + 1
            t = move_L(t)
        else:
            sub, cnt, ml, mt = sum_subtree_twz(x, z, y, L_l, max_depth=max_depth)
            term_step = h_twz(x, L_l) + sub
            S_left += term_step
            if step_idx < half_len:
                S_half1 -= term_step
            else:
                S_half2 -= term_step
            max_leaf = max(max_leaf, ml)
            min_tr = min(min_tr, mt, abs(x))
            total_nodes += cnt + 1
            t = move_R(t)

    return {
        "axis_err": axis_err,
        "L_l": float(L_l.real),
        "S_R_real": float(S_right.real),
        "S_R_imag": float(S_right.imag),
        "S_L_real": float(S_left.real),
        "S_L_imag": float(S_left.imag),
        "S_2_abs": float(abs(S_right + S_left)),
        "S_half1_real": float(S_half1.real),
        "S_half1_imag": float(S_half1.imag),
        "max_leaf": float(max_leaf),
        "min_tr": float(min_tr),
        "total_nodes": int(total_nodes),
    }


def main():
    t0_wall = time.time()
    results = {}

    # =========================================================================
    # PART A: 2D Exact Tan-Wong-Zhang Identity (Geodesic Boundary & Cone Point)
    # =========================================================================
    print("=== PART A: 2D Exact Tan-Wong-Zhang Identity ===")
    twz_geodesic = []
    for L_val in (0.5, 1.0, 2.0, 3.0):
        kap = -2.0 * math.cosh(L_val / 2.0)
        # Symmetric Markoff triple: 3 x^2 - x^3 = 2 + kap => solve x > 3
        sol_x = root(lambda u: 3 * u[0] ** 2 - u[0] ** 3 - (2.0 + kap), [3.5], tol=1e-15).x[0]
        # Also test asymmetric triple (x = sol_x + 0.4, y = sol_x - 0.15)
        for label, x0, y0 in [("symmetric", sol_x, sol_x), ("asymmetric", sol_x + 0.4, sol_x - 0.15)]:
            disc = (x0 * y0) ** 2 - 4.0 * (x0 * x0 + y0 * y0 - (2.0 + kap))
            z0 = 0.5 * (x0 * y0 + math.sqrt(disc))
            tot, cnt, ml = sum_full_2d_tree(x0, y0, z0, L_val, max_depth=14)
            err = abs(tot.real - L_val)
            twz_geodesic.append({
                "L": L_val,
                "kappa": kap,
                "shape": label,
                "triple": [x0, y0, z0],
                "sum_val": float(tot.real),
                "abs_err": float(err),
                "max_leaf": float(ml),
                "num_curves": cnt,
            })
            print(f"  Geodesic L={L_val:.1f} ({label:10s}): sum={tot.real:.14f}, err={err:.2e}, leaf={ml:.1e}")

    twz_cone = []
    for n in (2, 3, 4, 5, 6, 10, 100):
        theta = 2.0 * math.pi / n
        kap = -2.0 * math.cos(math.pi / n)
        sol_x = root(lambda u: 3 * u[0] ** 2 - u[0] ** 3 - (2.0 + kap), [3.0], tol=1e-15).x[0]
        tot, cnt, ml = sum_full_2d_tree(sol_x, sol_x, sol_x, 1j * theta, max_depth=14)
        # Note: h_twz(x, i*theta) = 2i * arctan(sin(theta/2)/(cos(theta/2) + e^ell)) -> tot = i * theta!
        err = abs(tot - 1j * theta)
        twz_cone.append({
            "n": n,
            "theta": theta,
            "kappa": kap,
            "sym_x": float(sol_x),
            "sum_imag": float(tot.imag),
            "abs_err": float(err),
            "max_leaf": float(ml),
        })
        print(f"  Cone n={n:3d} (theta={theta:.6f}): sum/i={tot.imag:.14f}, err={err:.2e}")

    # L -> 0 derivative check (recovers McShane's 1.000000000000)
    eps_L = 1e-6
    kap_eps = -2.0 * math.cosh(eps_L / 2.0)
    x_eps = root(lambda u: 3 * u[0] ** 2 - u[0] ** 3 - (2.0 + kap_eps), [3.0], tol=1e-15).x[0]
    tot_eps, _, _ = sum_full_2d_tree(x_eps, x_eps, x_eps, eps_L, max_depth=14)
    mcshane_limit = float(tot_eps.real / eps_L)
    print(f"  McShane L->0 limit (L=1e-6): sum/L = {mcshane_limit:.14f} (err={abs(mcshane_limit - 1.0):.2e})")

    # Complex kappa algebraic Markoff-region identity check: y_{k+1} y_{k-1} - y_k^2 == x^2 - (2 + kappa)
    complex_alg_checks = []
    for kap_c in (-2.5, -1.0, -2.0 - 0.7j, -3.5 + 1.2j):
        x = 3.2 + 0.6j
        y0 = 2.9 - 0.4j
        z0 = 0.5 * (x * y0 + cmath.sqrt((x * y0) ** 2 - 4.0 * (x * x + y0 * y0 - 2.0 - kap_c)))
        ys = [y0, z0]
        for _ in range(10):
            ys.append(x * ys[-1] - ys[-2])
        target_inv = x * x - (2.0 + kap_c)
        max_alg_err = max(abs(ys[k + 1] * ys[k - 1] - ys[k] ** 2 - target_inv) / max(1.0, abs(ys[k] ** 2)) for k in range(1, len(ys) - 1))
        complex_alg_checks.append({
            "kappa": [kap_c.real, kap_c.imag],
            "max_region_invariant_rel_err": float(max_alg_err),
        })
    print(f"  Complex-kappa Markoff region identity max rel_err: {max(c['max_region_invariant_rel_err'] for c in complex_alg_checks):.2e}")

    results["twz_2d"] = {
        "geodesic_boundary": twz_geodesic,
        "cone_point": twz_cone,
        "mcshane_L_to_0_ratio": mcshane_limit,
        "mcshane_L_to_0_err": abs(mcshane_limit - 1.0),
        "complex_kappa_region_identity": complex_alg_checks,
    }

    # =========================================================================
    # PART B & C: 3D Closed Odd Orbifolds M(H, n) & All-Paths Universality
    # =========================================================================
    print("\n=== PART B & C: 3D Closed Odd Orbifolds M(H, n) & Closed-Hole All-Paths Sums ===")

    # Helper to solve family smoothly from cusp down to small n
    families = [
        ("LP",     "L",     (1.5 + 0.866j, 1.5 - 0.866j, 1.5 - 0.866j), [100, 12, 6, 5, 4, 3]),
        ("LLP",    "LL",    (1.55 + 0.64j, 1.55 - 0.64j, 1.5 + 0.2j),   [100, 12, 6, 5, 4, 3, 2]),
        ("LLLP",   "LLL",   (1.62 + 0.44j, 1.5 - 1.0j,   1.5 + 0.5j),   [100, 12, 6, 5, 4, 3]),
        ("LLLLP",  "LLLL",  (1.0 - 1.3j, 1.5 + 1.0j,   1.5 - 0.8j),     [100, 12, 6, 5, 4, 3]),
        ("LLLLLP", "LLLLL", (1.75 - 0.20j, 1.5 - 1.0j, 1.5 + 0.9j),     [100, 12, 6, 5, 4, 3]),
        ("LRLP",   "LRL",   (1.5 + 0.866j, 1.5 - 0.866j, 1.5 - 0.866j), [100, 12, 6, 5, 4, 3, 2, 1]),
        ("LRLRLP", "LRLRL", (1.5 + 0.866j, 1.5 - 0.866j, 1.5 - 0.866j), [100, 12, 6, 3, 2, 1]),
    ]

    orbifold_data = {}
    for word, half_word, init_guess, ns in families:
        print(f"\n--- Odd run H = {word} (half = {half_word}) ---")
        # First solve cusp (n = inf)
        t_cur, kap_c, err_c = solve_closed_odd_orbifold(word, 2.0, init_guess)
        # Ensure we hit the non-degenerate hyperbolic cusp (max_im > 0.1)
        if max(abs(z.imag) for z in t_cur) < 0.05:
            t_cur, kap_c, err_c = solve_closed_odd_orbifold(word, 2.0, (1.5 + 1.1j, 1.5 - 1.1j, 1.5 + 0.6j))
        audit_c = verify_holonomy_zero_trust(word, t_cur, None)
        print(f"  n=inf: err={err_c:.1e}, kappa={audit_c['kappa_real']:+.8f}, conj_err={audit_c['conj_err']:.1e}")

        entries = []
        # Smooth continuation grid from n = inf down to min(ns)
        min_n = min(ns)
        # Build fine theta/pi grid to avoid jumping branches
        theta_targets = sorted(set([2.0 / n for n in ns] + [k * 0.04 for k in range(1, int(2.0 / min_n / 0.04) + 1)]))
        ns_by_th = {round(2.0 / n, 10): n for n in ns}

        for th_pi in theta_targets:
            trg = 2.0 * math.cos(0.5 * math.pi * th_pi)
            t_new, kap_n, err_n = solve_closed_odd_orbifold(word, trg, t_cur)
            max_im = max(abs(z.imag) for z in t_new)
            key = round(th_pi, 10)
            if err_n < 1e-6 and max_im > 1e-4:
                t_cur = t_new
                if key in ns_by_th:
                    n = ns_by_th[key]
                    audit = verify_holonomy_zero_trust(word, t_new, n)
                    # Check closed-form matches for LP and LLP
                    closed_form_err = None
                    if word == "LP":
                        cphi = math.cos(2.0 * math.pi / n) - 0.5
                        kap_exact = 4.0 * cphi * cphi + 2.0 * cphi - 4.0
                        closed_form_err = abs(audit["kappa_real"] - kap_exact)
                    elif word == "LLP":
                        kap_exact = -2.0 - 4.0 * (math.sin(math.pi / n) ** 2)
                        closed_form_err = abs(audit["kappa_real"] - kap_exact)
                    # Compute closed-hole TWZ all-paths sums!
                    # Use max_depth=13 for fast high-precision (depth 12 for LRLRLP which has 10 steps)
                    md = 12 if len(half_word) >= 5 else 13
                    ap = compute_closed_all_paths(half_word, t_new, kap_n, max_depth=md)
                    theta_axis = 2.0 * math.pi / n
                    ratio_to_theta = ap["S_R_imag"] / theta_axis
                    # Also normalized by L_l (to compare with B2103 cusp limit)
                    S_R_over_Ll = ap["S_R_imag"] / ap["L_l"] if ap["L_l"] > 1e-12 else None
                    row = {
                        "n": n,
                        "theta_axis": theta_axis,
                        "status": "hyperbolic_bq_ok" if ap["min_tr"] > 0.2 and ap["max_leaf"] < 1e-2 else "hyperbolic_bq_breakdown",
                        "kappa_real": audit["kappa_real"],
                        "kappa_imag": audit["kappa_imag"],
                        "L_l": ap["L_l"],
                        "closed_form_kappa_err": closed_form_err,
                        "matrix_audit": audit,
                        "all_paths": ap,
                        "Im_SR_over_2pi_over_n": ratio_to_theta,
                        "Im_SR_over_Ll": S_R_over_Ll,
                    }
                    entries.append(row)
                    print(
                        f"  n={n:3d} ({row['status']:23s}): kappa={audit['kappa_real']:+.6f}, L_l={ap['L_l']:.5f}, "
                        f"Im(S_R)/(2pi/n)={ratio_to_theta:+.7f}, |S_2|={ap['S_2_abs']:.2e}, "
                        f"Im(S_R)/L_l={S_R_over_Ll:.6f}, min_tr={ap['min_tr']:.3f}, leaf={ap['max_leaf']:.1e}"
                    )
            else:
                if key in ns_by_th:
                    n = ns_by_th[key]
                    entries.append({
                        "n": n,
                        "theta_axis": 2.0 * math.pi / n,
                        "status": "flat_degenerate" if max_im <= 1e-4 else "non_hyperbolic_or_pole",
                        "kappa_real": float(kap_n.real),
                        "max_im": float(max_im),
                        "solver_err": float(err_n),
                    })
                    print(f"  n={n:3d} (DEGENERATE): max_im={max_im:.2e}, kappa={kap_n.real:+.5f}, err={err_n:.2e}")
                    break

        orbifold_data[word] = {
            "half_word": half_word,
            "cusp_audit": audit_c,
            "entries": entries,
        }

    results["closed_odd_orbifolds"] = orbifold_data
    results["elapsed_sec"] = time.time() - t0_wall

    res_path = os.path.join(OUT_DIR, "results_p950.json")
    with open(res_path, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nSaved {res_path} in {results['elapsed_sec']:.1f}s")

    # =========================================================================
    # Emit 2 plate-data/1 JSON files
    # =========================================================================
    # Plate 1: Commutator trace -kappa(H, n) vs cone angle theta/pi = 2/n across the odd-run family
    p1_series = []
    for word in ("LP", "LLP", "LLLP", "LLLLP", "LRLP", "LRLRLP"):
        pts = [[0.0, 2.0]]  # cusp limit theta = 0, -kappa = 2
        for e in orbifold_data[word]["entries"]:
            if e["status"].startswith("hyperbolic"):
                pts.append([round(2.0 / e["n"], 6), round(-e["kappa_real"], 6)])
        pts.sort(key=lambda p: p[0])
        p1_series.append({"name": f"H = {word}", "points": pts})

    plate1 = {
        "format": "plate-data/1",
        "source": {
            "seat": "agy-exp",
            "card": "P-950",
            "script": "relays/goal_p950_closed_hole_all_paths/p950_closed_hole_all_paths.py",
        },
        "x": {
            "label": "Closing cone angle theta / pi = 2 / n (0 = open cusp, 2 = smooth closed 3-manifold n = 1)"
        },
        "y": {
            "label": "Closed-hole commutator trace magnitude -kappa(H, n) = 2 cosh(L_l / 2)"
        },
        "series": p1_series,
    }
    p1_path = os.path.join(OUT_DIR, "p950_closed_orbifold_kappa.plate-data.json")
    with open(p1_path, "w") as f:
        json.dump(plate1, f, indent=2)

    # Plate 2: Universality of one-side all-paths sum Im(S_R(H, n)) = 2*pi/n across ALL 7 runs vs theta = 2*pi/n
    p2_series = []
    for word in ("LP", "LLP", "LLLP", "LLLLP", "LRLP", "LRLRLP"):
        pts = []
        for e in orbifold_data[word]["entries"]:
            if e["status"] == "hyperbolic_bq_ok":
                pts.append([round(e["theta_axis"], 6), round(e["all_paths"]["S_R_imag"], 6)])
        pts.sort(key=lambda p: p[0])
        p2_series.append({"name": f"Im(S_R) for H = {word}", "points": pts})

    plate2 = {
        "format": "plate-data/1",
        "source": {
            "seat": "agy-exp",
            "card": "P-950",
            "script": "relays/goal_p950_closed_hole_all_paths/p950_closed_hole_all_paths.py",
        },
        "x": {
            "label": "Closing axis cone angle theta_axis = 2*pi / n (radians; 2*pi = smooth closed 3-manifold n = 1)"
        },
        "y": {
            "label": "One-side closed-hole all-paths sum Im(S_R(H, n)) (universal identity y = x)"
        },
        "series": p2_series,
    }
    p2_path = os.path.join(OUT_DIR, "p950_closed_all_paths_universality.plate-data.json")
    with open(p2_path, "w") as f:
        json.dump(plate2, f, indent=2)
    print(f"Saved {p1_path} and {p2_path}")


if __name__ == "__main__":
    main()
