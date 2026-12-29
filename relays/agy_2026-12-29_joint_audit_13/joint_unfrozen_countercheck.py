"""Independent zero-trust countercheck for joint_unfrozen_grid.json (P-977).

Zero shared imports with joint_unfrozen_grid.py. Independently recomputes EVERY field:
1. Grid 1: all power-sum vanishing conditions via exact rational Taylor series of
   sinh/cosh generating functions (never summing over subsets), full fail-count
   histograms, multiplet-sign tables, u(5)_0 sums, and exact compatible N >= 2 counts.
2. Grid 2: Cl(0, 3) own-spin eps_own directly from matrices, alternate dense Kronecker-
   product Clifford matrices (D <= 10), pure algebraic Bott periodicity (all D = 2..16,
   t = 0..3), genuine independent Mezzadri Haar basis-scrambling checks, and every row
   field plus separate_real_even_Ns_by_t equality flags.
3. Grid 3: r-state singlets via explicit root-product Weyl expansion (N = 3, 5) and
   programmatic Schur dual-irrep exterior pairing (N = 7, zero hardcoded literals),
   all four exact rational P-981 crossovers, c = 1/2 tie set, and independent predicate-
   driven Rule 5 Level 0 / Level 1 / Level 2 / Level 1 + B2130 evaluation.
4. Adversarial planted-fault self-test (--self-test) with genuine injected pipeline faults.

Data-free. 0 of 19.
"""
from __future__ import annotations

import copy
import itertools
import json
import math
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

import numpy as np


JSON_PATH = Path(__file__).resolve().parent / "joint_unfrozen_grid.json"
CC_OUT_PATH = Path(__file__).resolve().parent / "joint_unfrozen_countercheck.json"


def _is_fin(val: object) -> bool:
    return isinstance(val, (int, float)) and not isinstance(val, bool) and math.isfinite(val)


def _strict_eq(a: object, b: object) -> bool:
    if isinstance(a, bool) or isinstance(b, bool):
        return type(a) is type(b) and a == b
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(_strict_eq(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(_strict_eq(x, y) for x, y in zip(a, b))
    return type(a) is type(b) and a == b


def _poly_mul_trunc(a: list[Fraction], b: list[Fraction], deg: int) -> list[Fraction]:
    out = [Fraction(0)] * (deg + 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if i + j <= deg and bj != 0:
                out[i + j] += ai * bj
    return out


def _exp_series(c: Fraction, deg: int) -> list[Fraction]:
    out = [Fraction(0)] * (deg + 1)
    cur = Fraction(1)
    fact = 1
    for p in range(deg + 1):
        if p > 0:
            cur *= c
            fact *= p
        out[p] = cur / fact
    return out


def _sinh_cosh_pair(x_val: Fraction, deg: int) -> tuple[list[Fraction], list[Fraction]]:
    ep = _exp_series(x_val, deg)
    em = _exp_series(-x_val, deg)
    return [m - p for m, p in zip(em, ep)], [m + p for m, p in zip(em, ep)]


def _genfn_vanishes(N: int, k: int, D: int, even_half: bool, algebra: str, mult_signs: dict[int, int] | None = None) -> bool:
    """Exact generating-function Taylor series check (supports optional multiplet signs on even_half)."""
    top = D // 2 + 1
    if algebra == "su":
        if N == 1:
            vecs = [[Fraction(0)]]
        else:
            vecs = [
                [Fraction(i + 1) for i in range(N - 1)] + [Fraction(-N * (N - 1) // 2)],
                [Fraction((-3) ** (i % 4) + i) for i in range(N - 1)],
            ]
            vecs[1].append(-sum(vecs[1]))
            v3 = [Fraction(2 * i * i - 5 * i + 1) for i in range(N - 1)]
            v3.append(-sum(v3))
            vecs.append(v3)
    else:
        vecs = [
            [Fraction(1)] * N,
            [Fraction(i + 1) for i in range(N)],
            [Fraction(1 if i == 0 else (-2 if i == 1 else i)) for i in range(N)],
        ]

    for x in vecs:
        if mult_signs is not None:
            # Polynomial generating function by size r using elementary symmetric expansion in (e^{x_i}, e^{-x_i}):
            # Keep a DP table dp[r] = Taylor series of subsets of size r
            dp: list[list[Fraction]] = [[Fraction(0)] * (top + 1) for _ in range(N + 1)]
            dp[0][0] = Fraction(1)
            for i in range(N):
                em = _exp_series(-x[i], top)
                ep = _exp_series(x[i], top)
                sgn_k = Fraction(-1 if i < k else 1)
                ep_s = [sgn_k * v for v in ep]
                nxt = [[Fraction(0)] * (top + 1) for _ in range(N + 1)]
                for r in range(i + 1):
                    t_out = _poly_mul_trunc(dp[r], em, top)
                    t_in = _poly_mul_trunc(dp[r], ep_s, top)
                    for p in range(top + 1):
                        nxt[r][p] += t_out[p]
                        nxt[r + 1][p] += t_in[p]
                dp = nxt
            series = [Fraction(0)] * (top + 1)
            for r in range(0, N + 1, 2):
                ms = Fraction(mult_signs[r])
                for p in range(top + 1):
                    series[p] += ms * dp[r][p]
        else:
            p_main = [Fraction(1)] + [Fraction(0)] * top
            p_alt = [Fraction(1)] + [Fraction(0)] * top
            for i in range(N):
                if algebra == "u_0":
                    e_x = _exp_series(x[i], top)
                    minus_f = [Fraction(1 if j == 0 else 0) - e_x[j] for j in range(top + 1)]
                    plus_f = [Fraction(1 if j == 0 else 0) + e_x[j] for j in range(top + 1)]
                else:
                    minus_f, plus_f = _sinh_cosh_pair(x[i], top)
                if i < k:
                    p_main = _poly_mul_trunc(p_main, minus_f, top)
                    p_alt = _poly_mul_trunc(p_alt, plus_f, top)
                else:
                    p_main = _poly_mul_trunc(p_main, plus_f, top)
                    p_alt = _poly_mul_trunc(p_alt, minus_f, top)
            series = [(a + b) / 2 for a, b in zip(p_main, p_alt)] if even_half else p_main

        for p in range(top, -1, -2):
            if series[p] != 0:
                return False
    return True


def _independent_charged_count(
    N: int, k: int, D: int, even_half: bool, algebra: str, mult_signs: dict[int, int] | None = None
) -> int:
    if algebra == "su" and N == 1:
        return 0
    subs = [s for r in range(0, N + 1, 2 if even_half else 1) for s in itertools.combinations(range(N), r)]

    def wt(s: tuple[int, ...]) -> tuple[int, ...]:
        ss = set(s)
        if algebra == "su":
            raw = [2 * (i in ss) - 1 for i in range(N)]
            sm = sum(raw)
            return tuple(N * a - sm for a in raw)
        if algebra == "u_0":
            return tuple(1 if i in ss else 0 for i in range(N))
        return tuple(2 * (i in ss) - 1 for i in range(N))

    reps = subs if even_half else [s for s in subs if 0 not in s]
    if D % 4 == 0:
        cnts: Counter[tuple[int, ...]] = Counter()
        for s in reps:
            base_h = -1 if (sum(1 for i in s if i < k) % 2) else 1
            h = base_h * (mult_signs[len(s)] if mult_signs is not None else 1)
            q = wt(s)
            cnts[q if h > 0 else tuple(-a for a in q)] += 1
        return sum(max(0, v - cnts[tuple(-a for a in q)]) for q, v in cnts.items() if any(q))
    else:
        ph: Counter[tuple[tuple[int, ...], tuple[int, ...]]] = Counter()
        for s in reps:
            base_h = -1 if (sum(1 for i in s if i < k) % 2) else 1
            h = base_h * (mult_signs[len(s)] if mult_signs is not None else 1)
            q = wt(s)
            if not any(q):
                continue
            nq = tuple(-a for a in q)
            ph[(q, nq) if q <= nq else (nq, q)] += h
        return sum(abs(v) for v in ph.values())


def _dense_clifford_alt(D: int, t_neg: int, rng: np.random.Generator | None = None) -> tuple[int, int, int, int, float]:
    """Alternate dense Kronecker-product Clifford representation (reversed order) + optional Haar scrambling."""
    X = np.array([[0, 1], [1, 0]], dtype=complex)
    Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
    Z = np.array([[1, 0], [0, -1]], dtype=complex)
    I2 = np.eye(2, dtype=complex)
    d_tot = D + 3
    m = (d_tot - 1) // 2
    G_euc: list[np.ndarray] = []
    for k in range(m):
        for s_mat in (Y, X):
            op = np.eye(1, dtype=complex)
            for j in range(m):
                op = np.kron(op, I2 if j < k else (s_mat if j == k else Z))
            G_euc.append(op)
    op = np.eye(1, dtype=complex)
    for _ in range(m):
        op = np.kron(op, Z)
    G_euc.append(op)

    G = [1j * G_euc[a] if a < t_neg else G_euc[a] for a in range(d_tot)]
    dim = G[0].shape[0]
    I_d = np.eye(dim, dtype=complex)

    sym = [bool(np.allclose(g, g.T, atol=1e-12)) for g in G]
    C = None
    for sigma in (1, -1):
        for keep in (True, False):
            cand = I_d.copy()
            for g, fl in zip(G, sym):
                if fl == keep:
                    cand = cand @ g
            if all(np.allclose(cand @ g @ cand.conj().T, sigma * g.T, atol=1e-12) for g in G):
                C = cand
                break
        if C is not None:
            break
    assert C is not None
    y_D = 1 if np.allclose((C @ G[0]).T, C @ G[0], atol=1e-12) else -1
    T = 1j * (G[-3] @ G[-2] @ G[-1])
    t_bilin = 1 if np.allclose(T.T @ (C @ G[0]) @ T, C @ G[0], atol=1e-12) else -1

    real_f = [bool(np.allclose(g, g.conj(), atol=1e-12)) for g in G]
    B = None
    eta_found = 0
    for eta in (1, -1):
        for keep in (True, False):
            cand = I_d.copy()
            for g, fl in zip(G, real_f):
                if fl == keep:
                    cand = cand @ g
            if all(np.allclose(cand @ g.conj() @ cand.conj().T, eta * g, atol=1e-12) for g in G):
                B, eta_found = cand, eta
                break
        if B is not None:
            break
    assert B is not None
    eps_B = int(round((B @ B.conj())[0, 0].real))
    t_real = 1 if np.allclose(B @ T.conj() @ B.conj().T, T, atol=1e-12) else -1

    haar_err = 0.0
    if rng is not None:
        z = (rng.normal(size=(dim, dim)) + 1j * rng.normal(size=(dim, dim))) / math.sqrt(2.0)
        q, r = np.linalg.qr(z)
        U = q * (np.diag(r) / np.abs(np.diag(r)))[np.newaxis, :]
        G_u = [U @ g @ U.conj().T for g in G]
        B_u = U @ B @ U.T
        C_u = U.conj() @ C @ U.conj().T
        T_u = 1j * (G_u[-3] @ G_u[-2] @ G_u[-1])
        haar_err = max(
            float(np.linalg.norm(B_u @ B_u.conj() - eps_B * I_d)),
            float(max(np.linalg.norm(B_u @ g.conj() @ B_u.conj().T - eta_found * g) for g in G_u)),
            float(np.linalg.norm(B_u @ T_u.conj() @ B_u.conj().T - t_real * T_u)),
            float(np.linalg.norm((C_u @ G_u[0]).T - y_D * (C_u @ G_u[0]))),
            float(np.linalg.norm(T_u.T @ (C_u @ G_u[0]) @ T_u - t_bilin * (C_u @ G_u[0]))),
        )
    return y_D, t_bilin, eps_B, t_real, haar_err


def _bott_formulas(D: int, t_neg: int) -> tuple[int, int, int, int]:
    y_D = -1 if (D % 8 in (2, 4)) else 1
    t_bilin = 1 if (D % 4 == 2) else -1
    delta = (D + 3 - 2 * t_neg) % 8
    eps_B = 1 if delta in (1, 7) else -1
    t_real = -1 if delta in (1, 5) else 1
    return y_D, t_bilin, eps_B, t_real


def _singlets_via_root_product(N: int, r_states: int, algebra: str) -> int:
    fam = [tuple(2 * (i in s) - 1 for i in range(N)) for m in range(0, N + 1, 2) for s in itertools.combinations(range(N), m)]
    tot: Counter[tuple[int, ...]] = Counter({(0,) * N: 1})
    for _ in range(r_states):
        nxt: Counter[tuple[int, ...]] = Counter()
        for q, cnt in tot.items():
            for w in fam:
                nxt[tuple(a + b for a, b in zip(q, w))] += cnt
        tot = nxt

    pos = [(i, j, -1) for i, j in itertools.combinations(range(N), 2)]
    if algebra == "so2N":
        pos += [(i, j, 1) for i, j in itertools.combinations(range(N), 2)]

    wt: Counter[tuple[int, ...]] = Counter({(0,) * N: 1})
    for i, j, sgn in pos:
        nxt_w = Counter(wt)
        for q, cnt in wt.items():
            v = list(q)
            v[i] += 2
            v[j] += 2 * sgn
            nxt_w[tuple(v)] -= cnt
        wt = Counter({q: c for q, c in nxt_w.items() if c != 0})

    if algebra == "su":
        proj: Counter[tuple[int, ...]] = Counter()
        for q, cnt in tot.items():
            sq = sum(q)
            proj[tuple(N * a - sq for a in q)] += cnt
        return int(sum(cnt * proj[tuple(-(N * a - sum(q)) for a in q)] for q, cnt in wt.items()))
    return int(sum(cnt * tot[tuple(-a for a in q)] for q, cnt in wt.items()))


def _singlets_r1_r2_schur(N: int, algebra: str) -> list[int]:
    """Programmatic Schur dual-irrep count for r = 1, 2 on even_half = sum_{m even} Lambda^m(C^N).

    By Schur's lemma, Hom_G(1, V) counts trivial irreps in V (m in {0, N} for su(N); none with
    2m - N != 0 for u_sym/so2N), and Hom_G(1, V x V) = sum_{a, b} dim Hom_G(Lambda^a^*, Lambda^b).
    Since Lambda^a^* = Lambda^{N-a} as su(N)-irreps with opposite u_sym charge -(2a - N) = 2(N-a) - N,
    for su(N) pair (a, b) contributes 1 iff (a + b) % N == 0, while for u_sym and so(2N) pair (a, b)
    contributes 1 iff a + b == N (for so(2N), Delta_+^* = Delta_+ iff N is even, Delta_- iff N is odd).
    """
    evens = list(range(0, N + 1, 2))
    if algebra == "su":
        r1 = sum(1 for a in evens if a % N == 0)
        r2 = sum(1 for a in evens for b in evens if (a + b) % N == 0)
        return [r1, r2]
    elif algebra == "u_sym":
        r1 = sum(1 for a in evens if (2 * a - N) == 0)
        r2 = sum(1 for a in evens for b in evens if a + b == N)
        return [r1, r2]
    elif algebra == "so2N":
        # Delta_+ is irreducible of dimension 2^(N-1) > 1 (for N >= 2), self-dual iff N even
        r1 = 0
        r2 = 1 if (N % 2 == 0) else 0
        return [r1, r2]
    raise ValueError(algebra)


def _compute_reference(corrupt_grid2: bool = False) -> dict:
    ref: dict = {}

    # Grid 1 via exact rational Taylor generating functions
    eh_sound = []
    eh_l12 = []
    eh_even_N = []
    eh_fails: Counter[str] = Counter()
    web_checked = 0
    web_mismatches = 0
    so_sound = []
    so_l12 = []
    so_fails: Counter[str] = Counter()
    so_total = so_n1 = so_nge2 = so_nge2_mm = 0

    for N in range(1, 10):
        for D in range(2, 17, 2):
            y_D, t_D, _, _ = _bott_formulas(D, 0)
            mid_ok = (N % 2 == 1) or (-y_D * (1 if (N // 2) % 2 == 0 else -1) == 1)
            for k in range(N + 1):
                s_ok = _genfn_vanishes(N, k, D, True, "su")
                ch = _independent_charged_count(N, k, D, True, "su")
                if N in (3, 5, 7, 9):
                    web_checked += 1
                    u_par = k if (k % 2 == (D // 2 + 1) % 2) else (N - k)
                    if s_ok != (u_par > D // 2 + 1):
                        web_mismatches += 1
                if s_ok and ch > 0:
                    eh_sound.append([N, D, k, ch])
                    if k in (0, N):
                        eh_l12.append([N, D, k, ch])
                    if N % 2 == 0:
                        eh_even_N.append([N, D, k, ch])
                else:
                    eh_fails["empty_and_bad_sums" if (not s_ok and ch == 0) else ("bad_sums" if not s_ok else "no_charged_remainder")] += 1

                so_total += 1
                if not (mid_ok and (t_D * ((-1) ** k) == 1)):
                    so_fails["no_compatible_self_opposite_action"] += 1
                    continue
                s2_ok = _genfn_vanishes(N, k, D, False, "su")
                ch2 = _independent_charged_count(N, k, D, False, "su")
                if N == 1:
                    so_n1 += 1
                else:
                    so_nge2 += 1
                    if s2_ok != (k > D // 2 + 1):
                        so_nge2_mm += 1
                if s2_ok and ch2 > 0:
                    so_sound.append([N, D, k, ch2])
                    if k in (0, N):
                        so_l12.append([N, D, k, ch2])
                else:
                    so_fails["empty_and_bad_sums" if (not s2_ok and ch2 == 0) else ("bad_sums" if not s2_ok else "no_charged_remainder")] += 1

    alg_D4 = {}
    alg_N5 = {}
    for alg in ("su", "u_0", "u_sym", "so2N"):
        alg_D4[alg] = [
            N for N in range(1, 10)
            if _genfn_vanishes(N, 0, 4, True, alg) and _independent_charged_count(N, 0, 4, True, alg) > 0
        ]
        alg_N5[alg] = [
            [D, k, _independent_charged_count(5, k, D, True, alg)]
            for D in range(2, 11, 2)
            for k in range(6)
            if _genfn_vanishes(5, k, D, True, alg) and _independent_charged_count(5, k, D, True, alg) > 0
        ]

    # Independent u_0 sums via Taylor series of 1/2*((1+e^t)^5 + (1-e^t)^5)
    et = _exp_series(Fraction(1), 3)
    p_plus = [Fraction(1), Fraction(0), Fraction(0), Fraction(0)]
    p_minus = [Fraction(1), Fraction(0), Fraction(0), Fraction(0)]
    one_p = [Fraction(1 if j == 0 else 0) + et[j] for j in range(4)]
    one_m = [Fraction(1 if j == 0 else 0) - et[j] for j in range(4)]
    for _ in range(5):
        p_plus = _poly_mul_trunc(p_plus, one_p, 3)
        p_minus = _poly_mul_trunc(p_minus, one_m, 3)
    u0_p1 = int(((p_plus[1] + p_minus[1]) / 2) * math.factorial(1))
    u0_p3 = int(((p_plus[3] + p_minus[3]) / 2) * math.factorial(3))

    # Independent multiplet-sign check for even_half, N = 5, D in {2, 4, 6}
    mult_ref = {}
    for D in (2, 4, 6):
        hits = []
        for k in range(6):
            for s2, s4 in itertools.product((1, -1), repeat=2):
                smap = {0: 1, 2: s2, 4: s4}
                if _genfn_vanishes(5, k, D, True, "su", mult_signs=smap):
                    ch = _independent_charged_count(5, k, D, True, "su", mult_signs=smap)
                    if ch > 0:
                        hits.append([k, [1, s2, s4], ch])
        mult_ref[str(D)] = hits

    eh_l12_pairs = sorted({(r[0], r[1]) for r in eh_l12})
    so_l12_pairs = sorted({(r[0], r[1]) for r in so_l12})
    ref["g1"] = {
        "eh_sound": eh_sound,
        "eh_l12_pairs": [list(p) for p in eh_l12_pairs],
        "eh_first_N": list(eh_l12_pairs[0]),
        "eh_first_D": list(min(eh_l12_pairs, key=lambda p: (p[1], p[0]))),
        "eh_even_N": eh_even_N,
        "eh_fails": dict(sorted(eh_fails.items())),
        "eh_n5_D": sorted({r[1] for r in eh_sound if r[0] == 5}),
        "web_checked": web_checked,
        "web_mismatches": web_mismatches,
        "so_sound": so_sound,
        "so_l12_pairs": [list(p) for p in so_l12_pairs],
        "so_first_N": list(so_l12_pairs[0]),
        "so_first_D": list(min(so_l12_pairs, key=lambda p: (p[1], p[0]))),
        "so_fails": dict(sorted(so_fails.items())),
        "so_n5_D": sorted({r[1] for r in so_sound if r[0] == 5}),
        "so_total": so_total,
        "so_n1": so_n1,
        "so_nge2": so_nge2,
        "so_nge2_mm": so_nge2_mm,
        "alg_D4_full": {alg: {"D": 4, "sound_N_even_half_k0": alg_D4[alg]} for alg in ("su", "u_0", "u_sym", "so2N")},
        "alg_N5": alg_N5,
        "u0_sums": {"p1_sum_trace_dir": u0_p1, "p3_sum_trace_dir": u0_p3},
        "mult_signs": mult_ref,
    }

    # Grid 2: independent Cl(0, 3) matrix computation + dense matrices (D <= 10) + Haar scrambling + Bott formulas
    _, _, eps_own, _, _ = _dense_clifford_alt(0, 0)
    rng = np.random.default_rng(2026977)
    g2_rows_list: list[dict] = []
    sep_by_t: dict[str, dict[str, list[int]]] = {str(t): {} for t in range(4)}
    max_cc_haar_err = 0.0
    haar_checks_count = 0
    for D in range(2, 17, 2):
        for t_neg in range(min(4, D + 1)):
            bf = _bott_formulas(D, t_neg)
            if D <= 10:
                use_rng = rng if (D in (2, 4, 6) and t_neg in (0, 1, 2)) else None
                y_m, tb_m, eb_m, tr_m, h_err = _dense_clifford_alt(D, t_neg, rng=use_rng)
                assert (y_m, tb_m, eb_m, tr_m) == bf
                assert h_err < 1e-12
                if use_rng is not None:
                    haar_checks_count += 1
                    max_cc_haar_err = max(max_cc_haar_err, h_err)
            y_r, tb_r, eb_r, tr_r = bf
            if corrupt_grid2 and D == 4 and t_neg == 1:
                eb_r = -eb_r  # injected pipeline fault!
            delta = (D + 3 - 2 * t_neg) % 8
            uni_r = [N for N in range(1, 10) if ((D + 3 - 2 * t_neg + 2 * N) % 8) in (1, 7)]
            uni_own = [N for N in range(1, 10) if (((D + 3 - 2 * t_neg + 2 * N) % 8) in (1, 7)) != (eps_own == -1)]
            sep_ev = [N for N in range(2, 10, 2) if (eb_r * eps_own * ((-1) ** (N // 2))) == 1]
            sep_by_t[str(t_neg)][str(D)] = sep_ev
            g2_rows_list.append({
                "D": D,
                "t_neg": t_neg,
                "s_pos": D - t_neg + 3,
                "s_minus_t_mod8": delta,
                "y_D": y_r,
                "t_bilin": tb_r,
                "eps_B": eb_r,
                "eps_B_with_own_spin": eb_r * eps_own,
                "t_real": tr_r,
                "unified_real_Ns": uni_r,
                "unified_with_own_real_Ns": uni_own,
                "separate_real_even_Ns": sep_ev,
            })
    y_D_inv = all(len({r["y_D"] for r in g2_rows_list if r["D"] == D}) == 1 for D in range(2, 17, 2))
    t_bilin_inv = all(len({r["t_bilin"] for r in g2_rows_list if r["D"] == D}) == 1 for D in range(2, 17, 2))
    eps_B_mm = sum(1 for r in g2_rows_list if r["eps_B"] != (1 if r["s_minus_t_mod8"] in (1, 7) else -1))
    ref["g2"] = {
        "eps_own": eps_own,
        "cc_haar_max_err": max_cc_haar_err,
        "haar_checks_count": haar_checks_count,
        "y_D_inv": y_D_inv,
        "t_bilin_inv": t_bilin_inv,
        "eps_B_mm": eps_B_mm,
        "rows_list": g2_rows_list,
        "sep_by_t": sep_by_t,
        "t0_eq_t1": sep_by_t["0"] == sep_by_t["1"],
        "t1_eq_t2": sep_by_t["1"] == sep_by_t["2"],
        "t0_eq_t2": sep_by_t["0"] == sep_by_t["2"],
    }

    # Grid 3: singlets (root-product for N=3,5; programmatic Schur dual pairing for N=7)
    s_ref = {}
    for N in (3, 5):
        s_ref[str(N)] = {
            alg: [_singlets_via_root_product(N, r, alg) for r in range(1, 5)]
            for alg in ("su", "u_sym", "so2N")
        }
        # Cross-check r=1, 2 against Schur formula
        for alg in ("su", "u_sym", "so2N"):
            assert s_ref[str(N)][alg][:2] == _singlets_r1_r2_schur(N, alg)
    s_ref["7"] = {alg: _singlets_r1_r2_schur(7, alg) for alg in ("su", "u_sym", "so2N")}

    # Independent P-981 crossovers & sets from Grid 1
    def xover(a: int, b: int) -> str:
        return str(Fraction((b * b - 1) - (a * a - 1), (1 << (b - 1)) - (1 << (a - 1))))

    eh_d4 = sorted({p[0] for p in eh_l12_pairs if p[1] == 4})
    so_any = sorted({p[0] for p in so_l12_pairs})
    eh_uk = sorted({r[0] for r in eh_sound})
    ch_vals = {n: Fraction(1, 2) * (1 << (n - 1)) - (n * n - 1) for n in eh_d4}
    ch_min = min(ch_vals.values())

    # Independent Rule 5 6-column predicate table
    clauses = [
        ("L1_dims_spin", True, True, False, False, False),
        ("L2_letters", True, True, False, False, False),
        ("L3_force", True, True, False, True, False),
        ("L4_five_sums", True, True, False, False, False),
        ("L4_hand", True, True, True, False, False),
        ("L5_nothing_else", True, True, False, False, False),
        ("L11_half", True, True, False, False, False),
        ("L6_exchange", True, False, True, False, False),
        ("L7_space_still", True, False, False, False, False),
        ("L8a_closed_odd", True, False, True, False, False),
        ("L8b_order2_no_axis", True, False, False, True, False),
        ("L9_own_spin", True, False, True, False, False),
        ("L10_direction", True, False, False, False, True),
        ("L12_points_alike", True, False, False, True, False),
        ("L13_sign", True, True, False, False, False),
        ("L14_two_letters", True, True, False, False, False),
        ("P_three_copies", False, True, False, False, True),
    ]

    def build_lvl(l1: bool, l2: bool, b2130: bool) -> dict:
        o_l = [c for c, io, _, cl1, ab, _ in clauses if io and not (l1 and cl1) and not (b2130 and ab)]
        o_c1 = sum(1 for _, io, _, cl1, _, _ in clauses if io and l1 and cl1)
        o_ab = sum(1 for _, io, _, cl1, ab, _ in clauses if io and not (l1 and cl1) and b2130 and ab)
        o_l2_red = sorted(c for c, io, _, _, _, rl2 in clauses if io and l2 and rl2)
        if o_c1:
            o_l.append("ONE_not_cancel_by_twos")
        if o_ab:
            o_l.append("ONE_B2130_alike")
        if b2130:
            p_l = None
            p_l2_red = None
        else:
            p_l = [c for c, _, ip, cl1, _, _ in clauses if ip and not (l1 and cl1)]
            p_l2_red = sorted(c for c, _, ip, _, _, rl2 in clauses if ip and l2 and rl2)
            if any(ip and l1 and cl1 for _, _, ip, cl1, _, _ in clauses):
                p_l.append("ONE_not_cancel_by_twos")
        return {
            "ours_count": len(o_l),
            "plain_count": None if p_l is None else len(p_l),
            "plain_status": "refused_for_3_plain_copies_under_one_force_and_L5" if b2130 else "sound",
            "ours_collapsed_into_L1": o_c1,
            "ours_absorbed_into_B2130": o_ab,
            "ours_l2_domain_reduced_clauses": o_l2_red,
            "plain_l2_domain_reduced_clauses": p_l2_red,
            "mult_1_and_2_excluded_by_orientation": len(o_l2_red) > 0,
            "ours_lines": sorted(o_l),
            "plain_lines": None if p_l is None else sorted(p_l),
        }

    sets_ref = {"all_N": list(range(2, 10)), "even_half_D4": eh_d4, "self_opposite_any_D": so_any, "even_half_unfrozen_k": eh_uk}
    c_grid = ["1/4", "1/2", "51/100", "7/8", "1", "3/2", "3", "5"]
    p981_tbl_ref = []
    for c_str in c_grid:
        c_val = Fraction(c_str)
        p981_tbl_ref.append({
            "c": c_str,
            "best_all_N": min(sets_ref["all_N"], key=lambda n: (c_val * (1 << (n - 1)) - (n * n - 1), n)),
            "best_even_half_D4": min(sets_ref["even_half_D4"], key=lambda n: (c_val * (1 << (n - 1)) - (n * n - 1), n)),
            "best_self_opposite_any_D": min(sets_ref["self_opposite_any_D"], key=lambda n: (c_val * (1 << (n - 1)) - (n * n - 1), n)),
            "best_even_half_unfrozen_k": min(sets_ref["even_half_unfrozen_k"], key=lambda n: (c_val * (1 << (n - 1)) - (n * n - 1), n)),
        })

    ref["g3"] = {
        "singlets": s_ref,
        "sets": sets_ref,
        "x45": xover(4, 5),
        "x56": xover(5, 6),
        "x67": xover(6, 7),
        "x57": xover(5, 7),
        "ch_tied": sorted(n for n, v in ch_vals.items() if v == ch_min),
        "ch_min": str(ch_min),
        "p981_table": p981_tbl_ref,
        "r5": {
            "level_0_consistent_allows_paired": build_lvl(False, False, False),
            "level_1_pairwise_non_cancelling_B2128": build_lvl(True, False, False),
            "level_2_orientation_sensitive_ge3": build_lvl(True, True, False),
            "level_1_plus_B2130_indistinguishability": build_lvl(True, False, True),
        },
    }
    return ref


def check_all(data: dict, ref: dict) -> list[str]:
    errs: list[str] = []
    if not isinstance(data, dict):
        return ["root JSON must be a dict"]
    expected_root = {
        "grid1_unfrozen_NDk_algebra",
        "grid2_unfrozen_signature",
        "grid3_singlets_p981_rule5",
    }
    if set(data.keys()) != expected_root:
        errs.append(f"root keys mismatch: {sorted(data.keys())}")

    # Grid 1
    g1 = data.get("grid1_unfrozen_NDk_algebra")
    g1_map = (
        ("even_half_su_unfrozen_sound", "eh_sound"),
        ("even_half_su_line12_pairs", "eh_l12_pairs"),
        ("even_half_su_first_by_N", "eh_first_N"),
        ("even_half_su_first_by_D", "eh_first_D"),
        ("even_half_su_even_N_unfrozen_sound", "eh_even_N"),
        ("even_half_su_fail_counts", "eh_fails"),
        ("even_half_su_unfrozen_N5_D", "eh_n5_D"),
        ("even_half_web_rule_odd_checked", "web_checked"),
        ("even_half_web_rule_odd_mismatches", "web_mismatches"),
        ("self_opposite_su_unfrozen_sound", "so_sound"),
        ("self_opposite_su_line12_pairs", "so_l12_pairs"),
        ("self_opposite_su_first_by_N", "so_first_N"),
        ("self_opposite_su_first_by_D", "so_first_D"),
        ("self_opposite_su_fail_counts", "so_fails"),
        ("self_opposite_su_unfrozen_N5_D", "so_n5_D"),
        ("self_opposite_total_cases_scanned", "so_total"),
        ("self_opposite_compatible_N1_cases", "so_n1"),
        ("self_opposite_compatible_Nge2_tested", "so_nge2"),
        ("self_opposite_compatible_Nge2_mismatches", "so_nge2_mm"),
        ("algebra_line12_D4", "alg_D4_full"),
        ("algebra_unfrozen_N5", "alg_N5"),
        ("u0_N5_D4_sums", "u0_sums"),
        ("even_half_N5_multiplet_signs", "mult_signs"),
    )
    if not isinstance(g1, dict):
        errs.append("missing grid1_unfrozen_NDk_algebra")
    else:
        expected_g1 = {jkey for jkey, _ in g1_map}
        if set(g1.keys()) != expected_g1:
            errs.append(f"grid1 keys mismatch: {sorted(g1.keys())}")
        rg1 = ref["g1"]
        for jkey, rkey in g1_map:
            if not _strict_eq(g1.get(jkey), rg1[rkey]):
                errs.append(f"grid1.{jkey} mismatch")

    # Grid 2
    g2 = data.get("grid2_unfrozen_signature")
    expected_g2 = {
        "eps_own_spin_Cl03",
        "y_D_invariant_across_t",
        "t_bilin_invariant_across_t",
        "eps_B_mod8_mismatches",
        "haar_checks_count",
        "haar_max_err",
        "separate_real_even_Ns_by_t",
        "t0_equals_t1_table",
        "t1_equals_t2_table",
        "t0_equals_t2_table",
        "rows",
    }
    if not isinstance(g2, dict):
        errs.append("missing grid2_unfrozen_signature")
    else:
        if set(g2.keys()) != expected_g2:
            errs.append(f"grid2 keys mismatch: {sorted(g2.keys())}")
        rg2 = ref["g2"]
        for jkey, rkey in (
            ("eps_own_spin_Cl03", "eps_own"),
            ("y_D_invariant_across_t", "y_D_inv"),
            ("t_bilin_invariant_across_t", "t_bilin_inv"),
            ("eps_B_mod8_mismatches", "eps_B_mm"),
            ("haar_checks_count", "haar_checks_count"),
            ("separate_real_even_Ns_by_t", "sep_by_t"),
            ("t0_equals_t1_table", "t0_eq_t1"),
            ("t1_equals_t2_table", "t1_eq_t2"),
            ("t0_equals_t2_table", "t0_eq_t2"),
            ("rows", "rows_list"),
        ):
            if not _strict_eq(g2.get(jkey), rg2[rkey]):
                errs.append(f"grid2.{jkey} mismatch")
        if not (_is_fin(g2.get("haar_max_err")) and 0.0 <= g2["haar_max_err"] < 1e-12):
            errs.append("grid2 haar_max_err out of range")

    # Grid 3
    g3 = data.get("grid3_singlets_p981_rule5")
    g3_map = (
        ("r_state_neutral_singlets", "singlets"),
        ("p981_unfrozen_sets", "sets"),
        ("p981_crossover_4_vs_5", "x45"),
        ("p981_crossover_5_vs_6", "x56"),
        ("p981_crossover_6_vs_7", "x67"),
        ("p981_crossover_5_vs_7", "x57"),
        ("p981_c_half_tied_even_half_D4", "ch_tied"),
        ("p981_c_half_min_value", "ch_min"),
        ("p981_unfrozen_table", "p981_table"),
        ("rule5_threshold_sensitivity", "r5"),
    )
    if not isinstance(g3, dict):
        errs.append("missing grid3_singlets_p981_rule5")
    else:
        expected_g3 = {jkey for jkey, _ in g3_map}
        if set(g3.keys()) != expected_g3:
            errs.append(f"grid3 keys mismatch: {sorted(g3.keys())}")
        rg3 = ref["g3"]
        for jkey, rkey in g3_map:
            if not _strict_eq(g3.get(jkey), rg3[rkey]):
                errs.append(f"grid3.{jkey} mismatch")
    return errs


def run_self_test(base: dict, ref: dict) -> dict:
    mutations: list[tuple[str, object]] = []

    def add_mut(name: str, mut_fn) -> None:
        d = copy.deepcopy(base)
        mut_fn(d)
        mutations.append((name, d))

    # Grid 1 mutations (covering every field including fail_counts and multiplet_signs contents)
    add_mut("g1_eh_l12", lambda d: d["grid1_unfrozen_NDk_algebra"]["even_half_su_line12_pairs"].pop())
    add_mut("g1_so_l12", lambda d: d["grid1_unfrozen_NDk_algebra"]["self_opposite_su_line12_pairs"].pop(0))
    add_mut("g1_eh_first_N", lambda d: d["grid1_unfrozen_NDk_algebra"].__setitem__("even_half_su_first_by_N", [4, 2]))
    add_mut("g1_so_first_N", lambda d: d["grid1_unfrozen_NDk_algebra"].__setitem__("self_opposite_su_first_by_N", [5, 4]))
    add_mut("g1_eh_n5_D", lambda d: d["grid1_unfrozen_NDk_algebra"].__setitem__("even_half_su_unfrozen_N5_D", [4]))
    add_mut("g1_so_n5_D", lambda d: d["grid1_unfrozen_NDk_algebra"].__setitem__("self_opposite_su_unfrozen_N5_D", [4]))
    add_mut("g1_eh_even_N", lambda d: d["grid1_unfrozen_NDk_algebra"]["even_half_su_even_N_unfrozen_sound"].append([4, 2, 1, 6]))
    add_mut("g1_eh_fails", lambda d: d["grid1_unfrozen_NDk_algebra"]["even_half_su_fail_counts"].__setitem__("bad_sums", 0))
    add_mut("g1_so_fails", lambda d: d["grid1_unfrozen_NDk_algebra"]["self_opposite_su_fail_counts"].__setitem__("no_compatible_self_opposite_action", 0))
    add_mut("g1_so_unfrozen", lambda d: d["grid1_unfrozen_NDk_algebra"]["self_opposite_su_unfrozen_sound"].pop(1))
    add_mut("g1_so_nge2", lambda d: d["grid1_unfrozen_NDk_algebra"].__setitem__("self_opposite_compatible_Nge2_tested", 432))
    add_mut("g1_web_mm", lambda d: d["grid1_unfrozen_NDk_algebra"].__setitem__("even_half_web_rule_odd_mismatches", 1))
    add_mut("g1_so_mm", lambda d: d["grid1_unfrozen_NDk_algebra"].__setitem__("self_opposite_compatible_Nge2_mismatches", 1))
    add_mut("g1_u0_sums", lambda d: d["grid1_unfrozen_NDk_algebra"]["u0_N5_D4_sums"].__setitem__("p3_sum_trace_dir", 0))
    add_mut("g1_alg_u0", lambda d: d["grid1_unfrozen_NDk_algebra"]["algebra_line12_D4"]["u_0"].__setitem__("sound_N_even_half_k0", [5]))
    add_mut("g1_alg_su_D", lambda d: d["grid1_unfrozen_NDk_algebra"]["algebra_line12_D4"]["su"].__setitem__("D", 6))
    add_mut("g1_alg_usym", lambda d: d["grid1_unfrozen_NDk_algebra"]["algebra_line12_D4"]["u_sym"].__setitem__("sound_N_even_half_k0", []))
    add_mut("g1_alg_n5_so", lambda d: d["grid1_unfrozen_NDk_algebra"]["algebra_unfrozen_N5"]["so2N"].pop())
    add_mut("g1_mult_contents", lambda d: d["grid1_unfrozen_NDk_algebra"]["even_half_N5_multiplet_signs"]["4"].__setitem__(0, ["bad"]))

    # Grid 2 mutations (covering every row field & separate_real_even_Ns_by_t)
    add_mut("g2_eps_own", lambda d: d["grid2_unfrozen_signature"].__setitem__("eps_own_spin_Cl03", 1))
    add_mut("g2_y_inv", lambda d: d["grid2_unfrozen_signature"].__setitem__("y_D_invariant_across_t", False))
    add_mut("g2_tb_inv", lambda d: d["grid2_unfrozen_signature"].__setitem__("t_bilin_invariant_across_t", False))
    add_mut("g2_mod8_mm", lambda d: d["grid2_unfrozen_signature"].__setitem__("eps_B_mod8_mismatches", 1))
    add_mut("g2_haar_err", lambda d: d["grid2_unfrozen_signature"].__setitem__("haar_max_err", 1e-6))
    add_mut("g2_haar_neg", lambda d: d["grid2_unfrozen_signature"].__setitem__("haar_max_err", -1e-15))
    add_mut("g2_haar_nan", lambda d: d["grid2_unfrozen_signature"].__setitem__("haar_max_err", float("nan")))
    add_mut("g2_t0_t1", lambda d: d["grid2_unfrozen_signature"].__setitem__("t0_equals_t1_table", True))
    add_mut("g2_t1_t2", lambda d: d["grid2_unfrozen_signature"].__setitem__("t1_equals_t2_table", True))
    add_mut("g2_sep_dict", lambda d: d["grid2_unfrozen_signature"]["separate_real_even_Ns_by_t"]["1"].__setitem__("4", [2, 6]))
    add_mut("g2_row_spos", lambda d: d["grid2_unfrozen_signature"]["rows"][4].__setitem__("s_pos", 99))
    add_mut("g2_row_mod8", lambda d: d["grid2_unfrozen_signature"]["rows"][4].__setitem__("s_minus_t_mod8", 7))
    add_mut("g2_row_uni", lambda d: d["grid2_unfrozen_signature"]["rows"][4]["unified_real_Ns"].pop())
    add_mut("g2_row_uni_own", lambda d: d["grid2_unfrozen_signature"]["rows"][4]["unified_with_own_real_Ns"].pop())
    add_mut("g2_row_sep_ev", lambda d: d["grid2_unfrozen_signature"]["rows"][4].__setitem__("separate_real_even_Ns", [2, 6]))
    add_mut("g2_row_eps", lambda d: d["grid2_unfrozen_signature"]["rows"][4].__setitem__("eps_B", 1))
    add_mut("g2_row_treal", lambda d: d["grid2_unfrozen_signature"]["rows"][4].__setitem__("t_real", 1))
    add_mut("g2_row_own", lambda d: d["grid2_unfrozen_signature"]["rows"][4].__setitem__("eps_B_with_own_spin", -1))

    # Grid 3 mutations (covering N=7, all 4 crossovers, tie set, all_N, Level 2, plain_count, ours_lines)
    add_mut("g3_sing_so10", lambda d: d["grid3_singlets_p981_rule5"]["r_state_neutral_singlets"]["5"]["so2N"].__setitem__(3, 1))
    add_mut("g3_sing_su5", lambda d: d["grid3_singlets_p981_rule5"]["r_state_neutral_singlets"]["5"]["su"].__setitem__(2, 5))
    add_mut("g3_sing_usym", lambda d: d["grid3_singlets_p981_rule5"]["r_state_neutral_singlets"]["5"]["u_sym"].__setitem__(3, 21))
    add_mut("g3_sing_n7", lambda d: d["grid3_singlets_p981_rule5"]["r_state_neutral_singlets"]["7"]["so2N"].__setitem__(1, 1))
    add_mut("g3_cross_45", lambda d: d["grid3_singlets_p981_rule5"].__setitem__("p981_crossover_4_vs_5", "1"))
    add_mut("g3_cross_56", lambda d: d["grid3_singlets_p981_rule5"].__setitem__("p981_crossover_5_vs_6", "1/2"))
    add_mut("g3_cross_67", lambda d: d["grid3_singlets_p981_rule5"].__setitem__("p981_crossover_6_vs_7", "1/2"))
    add_mut("g3_cross_57", lambda d: d["grid3_singlets_p981_rule5"].__setitem__("p981_crossover_5_vs_7", "1"))
    add_mut("g3_c_half_tie", lambda d: d["grid3_singlets_p981_rule5"].__setitem__("p981_c_half_tied_even_half_D4", [5]))
    add_mut("g3_set_all", lambda d: d["grid3_singlets_p981_rule5"]["p981_unfrozen_sets"]["all_N"].pop())
    add_mut("g3_set_uk", lambda d: d["grid3_singlets_p981_rule5"]["p981_unfrozen_sets"].__setitem__("even_half_unfrozen_k", [4, 5, 7, 8, 9]))
    add_mut("g3_p981_c3", lambda d: d["grid3_singlets_p981_rule5"]["p981_unfrozen_table"][6].__setitem__("best_self_opposite_any_D", 5))
    add_mut("g3_p981_c3_uk", lambda d: d["grid3_singlets_p981_rule5"]["p981_unfrozen_table"][6].__setitem__("best_even_half_unfrozen_k", 4))
    add_mut("g3_p981_dup_c1", lambda d: d["grid3_singlets_p981_rule5"].__setitem__("p981_unfrozen_table", [copy.deepcopy(d["grid3_singlets_p981_rule5"]["p981_unfrozen_table"][4])] * 8))
    add_mut("g3_p981_bad_c", lambda d: d["grid3_singlets_p981_rule5"]["p981_unfrozen_table"][0].__setitem__("c", "not_a_fraction"))
    add_mut("g3_p981_del_c", lambda d: d["grid3_singlets_p981_rule5"]["p981_unfrozen_table"][0].pop("c"))
    add_mut("g3_r5_l0", lambda d: d["grid3_singlets_p981_rule5"]["rule5_threshold_sensitivity"]["level_0_consistent_allows_paired"].__setitem__("ours_count", 13))
    add_mut("g3_r5_l1_plain", lambda d: d["grid3_singlets_p981_rule5"]["rule5_threshold_sensitivity"]["level_1_pairwise_non_cancelling_B2128"].__setitem__("plain_count", 999))
    add_mut("g3_r5_l2_flag", lambda d: d["grid3_singlets_p981_rule5"]["rule5_threshold_sensitivity"]["level_2_orientation_sensitive_ge3"].__setitem__("mult_1_and_2_excluded_by_orientation", False))
    add_mut("g3_r5_l2_clauses", lambda d: d["grid3_singlets_p981_rule5"]["rule5_threshold_sensitivity"]["level_2_orientation_sensitive_ge3"]["ours_l2_domain_reduced_clauses"].pop())
    add_mut("g3_r5_b2130_lines", lambda d: d["grid3_singlets_p981_rule5"]["rule5_threshold_sensitivity"]["level_1_plus_B2130_indistinguishability"]["ours_lines"].pop())
    add_mut("g2_rows_none", lambda d: d["grid2_unfrozen_signature"].__setitem__("rows", None))
    add_mut("g2_row0_none", lambda d: d["grid2_unfrozen_signature"]["rows"].__setitem__(0, None))
    add_mut("g2_row0_list_D", lambda d: d["grid2_unfrozen_signature"]["rows"][0].__setitem__("D", [2]))
    add_mut("g2_rows_swap", lambda d: d["grid2_unfrozen_signature"]["rows"].__setitem__(slice(0, 2), [d["grid2_unfrozen_signature"]["rows"][1], d["grid2_unfrozen_signature"]["rows"][0]]))
    add_mut("root_extra_key", lambda d: d.__setitem__("extra_unexpected", 1))

    caught = 0
    missed: list[str] = []
    for name, mutated in mutations:
        if check_all(mutated, ref):
            caught += 1
        else:
            missed.append(name)

    # Three real injected pipeline faults routed directly through the countercheck's own functions
    pipe_caught = 0
    # Pipe 1: corrupt Grid 2 reference at (D=4, t=1) -> check_all must report discrepancy against clean base
    bad_ref = _compute_reference(corrupt_grid2=True)
    if check_all(base, bad_ref):
        pipe_caught += 1
    # Pipe 2: inject wrong multiplet sign [1, 1, -1] at N=5, D=4, k=0 into _genfn_vanishes -> must return False
    if not _genfn_vanishes(5, 0, 4, True, "su", mult_signs={0: 1, 2: 1, 4: -1}):
        pipe_caught += 1
    # Pipe 3: inject wrong algebra u_0 at N=5, D=2, k=1 into _genfn_vanishes -> must return False
    if not _genfn_vanishes(5, 1, 2, True, "u_0"):
        pipe_caught += 1

    return {
        "json_mutations_tested": len(mutations),
        "json_mutations_caught": caught,
        "json_mutations_missed": missed,
        "pipeline_faults_tested": 3,
        "pipeline_faults_caught": pipe_caught,
        "total_tested": len(mutations) + 3,
        "total_caught": caught + pipe_caught,
    }


def main() -> None:
    data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    ref = _compute_reference()
    errs = check_all(data, ref)
    out: dict = {
        "discrepancies": errs,
        "discrepancy_count": len(errs),
        "independent_haar_max_err": ref["g2"]["cc_haar_max_err"],
    }
    if "--self-test" in sys.argv:
        out["self_test"] = run_self_test(data, ref)
        if out["self_test"]["total_caught"] != out["self_test"]["total_tested"]:
            errs.append(f"missed planted faults: {out['self_test']['json_mutations_missed']}")
            out["discrepancies"] = errs
            out["discrepancy_count"] = len(errs)
    CC_OUT_PATH.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if errs:
        sys.exit(1)


if __name__ == "__main__":
    main()
