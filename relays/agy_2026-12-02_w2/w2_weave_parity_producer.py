#!/usr/bin/env python3
"""AGY-W2 Producer — Parity-Resolved Weave, det = -1 Bijection Past Trace 50, and m207 Monodromy Census.

Pure Python stdlib + sympy + mpmath ONLY.
Zero AST float/complex literals or casts; zero BoolOp bool constants; zero lambda; zero RNG.
Zero JSON floats (all numeric tolerances reported as integer floor(-log10) and exact integer ratios).
0 of 19.
"""

import ast
import json
import math
import pathlib
import sys
from collections import Counter
from itertools import product
from typing import Any, Dict, List, Set, Tuple

import mpmath as mp
import sympy as sp

SCRIPT_PATH = pathlib.Path(__file__).resolve()
OUT_JSON_PATH = SCRIPT_PATH.with_name("w2_out.json")
OUT_TXT_PATH = SCRIPT_PATH.with_name("w2_run.txt")


def audit_ast_file(path: pathlib.Path) -> Dict[str, Any]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    fl = cx = casts = bool_const = lambdas = bad_imp = 0
    forb = ("numpy", "scipy", "random", "frontier")
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant):
            if isinstance(n.value, float):
                fl += 1
            elif isinstance(n.value, complex):
                cx += 1
        elif isinstance(n, ast.Call) and isinstance(n.func, ast.Name):
            if n.func.id in ("float", "complex"):
                casts += 1
        elif isinstance(n, ast.BoolOp):
            for v in n.values:
                if isinstance(v, ast.Constant) and isinstance(v.value, bool):
                    bool_const += 1
        elif isinstance(n, ast.Lambda):
            lambdas += 1
        elif isinstance(n, ast.Import):
            for a in n.names:
                if any(b in a.name for b in forb):
                    bad_imp += 1
        elif isinstance(n, ast.ImportFrom):
            mod = n.module or ""
            if any(b in mod for b in forb):
                bad_imp += 1
    clean = (fl == 0) and (cx == 0) and (casts == 0) and (bool_const == 0) and (lambdas == 0) and (bad_imp == 0)
    return {
        "float_literals": fl,
        "complex_literals": cx,
        "casts": casts,
        "boolop_constants": bool_const,
        "lambdas": lambdas,
        "bad_imports": bad_imp,
        "clean": clean,
    }


def neg_log10_floor(val) -> int:
    v = abs(mp.mpf(val))
    if v == 0:
        return 999
    return int(mp.floor(-mp.log10(v)))


def scaled_int_pair(val, scale_exp: int = 12) -> List[int]:
    scale = 10 ** scale_exp
    num = int(mp.nint(mp.re(val) * scale))
    return [num, scale]


# ---------------------------------------------------------------------------
# Part 1 & Part 2: Continued-Fraction Enumeration of PSL(2, Z) and PGL(2, Z)
# ---------------------------------------------------------------------------

def mm2(A: Tuple[Tuple[int, int], Tuple[int, int]], B: Tuple[Tuple[int, int], Tuple[int, int]]):
    return (
        (A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
        (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]),
    )


def is_prim_cycle_all(seq: Tuple[int, ...]) -> bool:
    n = len(seq)
    for d in range(1, n):
        if n % d == 0 and seq[:d] * (n // d) == seq:
            return False
    return True


def is_prim_even_cycle(seq: Tuple[int, ...]) -> bool:
    n = len(seq)
    assert n % 2 == 0
    for d in range(2, n, 2):
        if n % d == 0 and seq[:d] * (n // d) == seq:
            return False
    return True


def canon_even_cycle(seq: Tuple[int, ...]) -> Tuple[int, ...]:
    n = len(seq)
    return min(seq[i:] + seq[:i] for i in range(0, n, 2))


def canon_all_shifts(seq: Tuple[int, ...]) -> Tuple[int, ...]:
    n = len(seq)
    return min(seq[i:] + seq[:i] for i in range(n))


def sort_cf_item(kv: Tuple[Tuple[int, ...], int]) -> Tuple[int, int, Tuple[int, ...]]:
    return (kv[1], len(kv[0]), kv[0])


def classify_v4_sector(c: Tuple[int, ...]) -> Tuple[str, bool, bool, bool]:
    c_p = canon_even_cycle(c[1:] + c[:1])
    c_inv = canon_even_cycle(c[::-1])
    c_pinv = canon_even_cycle(c[::-1][1:] + c[::-1][:1])
    p_self = (c_p == c)
    recip = (c_inv == c)
    pinv_self = (c_pinv == c)
    if p_self and recip:
        sector = "V4_full"
    elif p_self and (not recip):
        sector = "P_only"
    elif (not p_self) and recip:
        sector = "inv_only"
    elif pinv_self:
        sector = "P_inv_only"
    else:
        sector = "trivial_chiral4"
    return sector, p_self, recip, pinv_self


def enumerate_psl2_geodesics(max_trace: int = 200) -> List[Dict[str, Any]]:
    found: Dict[Tuple[int, ...], int] = {}

    def dfs(seq: List[int], M: Tuple[Tuple[int, int], Tuple[int, int]]) -> None:
        p, q = M[0]
        r, s = M[1]
        if len(seq) >= 2 and len(seq) % 2 == 0:
            tr = p + s
            if tr <= max_trace:
                tseq = tuple(seq)
                if is_prim_even_cycle(tseq):
                    c = canon_even_cycle(tseq)
                    found[c] = tr
            else:
                return
        if p > max_trace:
            return
        a = 1
        while a * p + q <= max_trace:
            M_nxt = ((a * p + q, p), (a * r + s, r))
            seq.append(a)
            dfs(seq, M_nxt)
            seq.pop()
            a += 1

    dfs([], ((1, 0), (0, 1)))
    rows: List[Dict[str, Any]] = []
    for c, tr in sorted(found.items(), key=sort_cf_item):
        sector, p_self, recip, pinv_self = classify_v4_sector(c)
        rows.append({
            "cf": list(c),
            "cf_len": len(c),
            "trace": tr,
            "disc": tr * tr - 4,
            "v4_sector": sector,
            "p_self_dual": p_self,
            "reciprocal": recip,
            "p_inv_self_dual": pinv_self,
        })
    return rows


def cf_matrix(seq: Tuple[int, ...]) -> Tuple[Tuple[int, int], Tuple[int, int]]:
    M = ((1, 0), (0, 1))
    for a in seq:
        M = mm2(M, ((a, 1), (1, 0)))
    return M


def enumerate_det_minus1_geodesics(max_abs_trace: int = 50) -> List[Dict[str, Any]]:
    found: Dict[Tuple[int, ...], int] = {}

    def dfs(seq: List[int], M: Tuple[Tuple[int, int], Tuple[int, int]]) -> None:
        p, q = M[0]
        r, s = M[1]
        if len(seq) >= 1 and len(seq) % 2 == 1:
            tr = p + s
            if tr <= max_abs_trace:
                tseq = tuple(seq)
                if is_prim_cycle_all(tseq):
                    c = canon_all_shifts(tseq)
                    found[c] = tr
            else:
                return
        if p > max_abs_trace:
            return
        a = 1
        while a * p + q <= max_abs_trace:
            M_nxt = ((a * p + q, p), (a * r + s, r))
            seq.append(a)
            dfs(seq, M_nxt)
            seq.pop()
            a += 1

    dfs([], ((1, 0), (0, 1)))
    rows: List[Dict[str, Any]] = []
    for c, tr in sorted(found.items(), key=sort_cf_item):
        c_rev = canon_all_shifts(c[::-1])
        palindromic = (c_rev == c)
        sq_tr = tr * tr + 2
        sq_cf = canon_even_cycle(c + c)
        sq_sector, sq_pself, sq_recip, _ = classify_v4_sector(sq_cf)
        assert sq_pself
        assert sq_recip == palindromic
        M = cf_matrix(c)
        # Fixed-point quadratic form [r, s - p, -q] of discriminant tr^2 + 4
        p, q = M[0]
        r, s = M[1]
        g_content = math.gcd(math.gcd(abs(r), abs(s - p)), abs(q))
        order_disc = (tr * tr + 4) // (g_content * g_content)
        fund_disc = int(sp.core.numbers.ilcm(1, 1))
        # Compute squarefree core of tr^2 + 4
        core = 1
        for pr, exp in sp.factorint(tr * tr + 4).items():
            if exp % 2 == 1:
                core *= pr
        fund_disc = core if (core % 4 == 1) else (4 * core)
        conductor = int(sp.isqrt(order_disc // fund_disc))
        rows.append({
            "cf_odd": list(c),
            "odd_len": len(c),
            "trace": tr,
            "square_trace": sq_tr,
            "square_cf_even": list(sq_cf),
            "palindromic": palindromic,
            "square_reciprocal": sq_recip,
            "square_v4_sector": sq_sector,
            "form_content_g": g_content,
            "order_disc": order_disc,
            "fundamental_disc": fund_disc,
            "conductor_f": conductor,
            "real_quad_core": core,
        })
    return rows


# ---------------------------------------------------------------------------
# Mayer Transfer Operator L_s and Parity-Resolved Euler Products
# ---------------------------------------------------------------------------

def mayer_matrix(s, N: int = 40, dps: int = 42):
    mp.mp.dps = dps
    s_c = mp.mpc(s)
    max_m = 2 * N
    zvals = [mp.zeta(2 * s_c + m) - 1 for m in range(max_m)]
    binom = [[0] * N for _ in range(N)]
    for k in range(N):
        binom[k][0] = 1
        for r in range(1, k + 1):
            binom[k][r] = binom[k - 1][r - 1] + binom[k - 1][r]
    M = mp.zeros(N, N)
    poch = [[mp.mpc(1)] * N for _ in range(N)]
    for r in range(N):
        acc = mp.mpc(1)
        for j in range(1, N):
            acc = acc * (2 * s_c + r + j - 1) / j
            poch[r][j] = acc
    for j in range(N):
        for k in range(N):
            tot = mp.mpc(0)
            for r in range(k + 1):
                term = binom[k][r] * poch[r][j] * zvals[r + j]
                tot = (tot + term) if (r % 2 == 0) else (tot - term)
            M[j, k] = tot if ((j + k) % 2 == 0) else (-tot)
    return M


def det_I_minus_sign_L(s, sign: int = 1, N: int = 40, dps: int = 42):
    M = mayer_matrix(s, N=N, dps=dps)
    A = mp.eye(N) - sign * M
    return mp.det(A)


def parity_euler_products(geos: List[Dict[str, Any]], max_tr: int, s_int: int, swap_self_dual_sign: bool = False):
    mp.mp.dps = 42
    s_val = mp.mpf(s_int)
    prod_even = mp.mpf(1)
    prod_odd = mp.mpf(1)
    seen_pairs: Set[Tuple[int, ...]] = set()
    for g in geos:
        tr = g["trace"]
        if tr > max_tr:
            continue
        c = tuple(g["cf"])
        if g["p_self_dual"]:
            # gamma = g_odd^2 => N(gamma) = N(g_odd)^2, so N(g_odd) = lambda(gamma) = (T + sqrt(T^2 - 4))/2
            T_mp = mp.mpf(tr)
            N_odd = (T_mp + mp.sqrt(T_mp * T_mp - 4)) / 2
            for m in range(25):
                term = N_odd ** (-(s_val + m))
                if term < mp.mpf(10) ** (-34):
                    break
                alt = -1 if (m % 2 == 1) else 1
                if swap_self_dual_sign:
                    alt = -alt
                prod_even *= (1 - alt * term)
                prod_odd *= (1 + alt * term)
        else:
            c_p = canon_even_cycle(c[1:] + c[:1])
            pair_rep = min(c, c_p)
            if pair_rep in seen_pairs:
                continue
            seen_pairs.add(pair_rep)
            T_mp = mp.mpf(tr)
            lam = (T_mp + mp.sqrt(T_mp * T_mp - 4)) / 2
            N_pair = lam * lam
            for m in range(25):
                term = N_pair ** (-(s_val + m))
                if term < mp.mpf(10) ** (-34):
                    break
                fac = 1 - term
                prod_even *= fac
                prod_odd *= fac
    return prod_even, prod_odd


def ratio_from_det_minus1(det_m1_rows: List[Dict[str, Any]], max_t: int, s_int: int):
    mp.mp.dps = 42
    s_val = mp.mpf(s_int)
    num = mp.mpf(1)
    den = mp.mpf(1)
    for r in det_m1_rows:
        t = r["trace"]
        if t > max_t:
            continue
        t_mp = mp.mpf(t)
        lam = (t_mp + mp.sqrt(t_mp * t_mp + 4)) / 2
        N_g = lam * lam
        for m in range(25):
            term = N_g ** (-(s_val + m))
            if term < mp.mpf(10) ** (-34):
                break
            alt = -1 if (m % 2 == 1) else 1
            num *= (1 - alt * term)
            den *= (1 + alt * term)
    return num / den


def refine_critical_zero(sign_val: int, r_lo_milli: int, r_hi_milli: int, N_use: int = 46) -> Dict[str, Any]:
    mp.mp.dps = 38
    half = mp.mpf(1) / mp.mpf(2)
    ra = mp.mpf(r_lo_milli) / mp.mpf(1000)
    rb = mp.mpf(r_hi_milli) / mp.mpf(1000)
    fa = det_I_minus_sign_L(mp.mpc(half, ra), sign=sign_val, N=N_use, dps=38)
    fb = det_I_minus_sign_L(mp.mpc(half, rb), sign=sign_val, N=N_use, dps=38)
    for _ in range(14):
        if abs(fb - fa) < mp.mpf(10) ** (-28):
            break
        rc = rb - fb * (rb - ra) / (fb - fa)
        ra, fa = rb, fb
        rb = mp.re(rc)
        fb = det_I_minus_sign_L(mp.mpc(half, rb), sign=sign_val, N=N_use, dps=38)
        if abs(fb) < mp.mpf(10) ** (-16):
            break
    f_opp = det_I_minus_sign_L(mp.mpc(half, rb), sign=-sign_val, N=N_use, dps=38)
    return {
        "sector": "P_even" if sign_val == 1 else "P_odd",
        "r_scaled_1e10": scaled_int_pair(rb, 10),
        "target_det_neg_log10": neg_log10_floor(abs(fb)),
        "opposite_det_gt_one_tenth": bool(abs(f_opp) > mp.mpf(1) / mp.mpf(10)),
        "opposite_det_scaled_1e6": scaled_int_pair(abs(f_opp), 6),
    }


# ---------------------------------------------------------------------------
# Part 3: Punctured-Torus Monodromy Family, Congruence Subgroups, 2T / 2O / 2I
# ---------------------------------------------------------------------------

def build_group_2T():
    elems = [(a, b, c, d) for a, b, c, d in product(range(3), repeat=4) if (a * d - b * c) % 3 == 1]
    ident = (1, 0, 0, 1)
    elems.remove(ident)
    elems = [ident] + elems
    idx = {e: i for i, e in enumerate(elems)}
    n = len(elems)
    assert n == 24
    mul = [
        [
            idx[(
                (a1 * a2 + b1 * c2) % 3,
                (a1 * b2 + b1 * d2) % 3,
                (c1 * a2 + d1 * c2) % 3,
                (c1 * b2 + d1 * d2) % 3,
            )]
            for (a2, b2, c2, d2) in elems
        ]
        for (a1, b1, c1, d1) in elems
    ]
    inv = [next(b for b in range(n) if mul[a][b] == 0) for a in range(n)]
    # Identify Q_8 = normal Sylow-2 subgroup (elements of order dividing 4: 1 + 1 + 6 = 8 elements)
    q8_mask = 0
    q8_set: Set[int] = set()
    for g in range(n):
        g2 = mul[g][g]
        g4 = mul[g2][g2]
        if g4 == 0:
            q8_mask |= (1 << g)
            q8_set.add(g)
    assert len(q8_set) == 8
    return n, mul, inv, q8_set


def build_group_2O():
    # Elements in (1/2) Z[sqrt(2)] quaternions: each coordinate is (p, q) representing (p + q*sqrt(2))/2
    # Add/mul in Z[sqrt(2)]
    def z2_add(u: Tuple[int, int], v: Tuple[int, int]) -> Tuple[int, int]:
        return (u[0] + v[0], u[1] + v[1])

    def z2_sub(u: Tuple[int, int], v: Tuple[int, int]) -> Tuple[int, int]:
        return (u[0] - v[0], u[1] - v[1])

    def z2_mul(u: Tuple[int, int], v: Tuple[int, int]) -> Tuple[int, int]:
        return (u[0] * v[0] + 2 * u[1] * v[1], u[0] * v[1] + u[1] * v[0])

    def z2_div2(u: Tuple[int, int]) -> Tuple[int, int]:
        assert (u[0] % 2 == 0) and (u[1] % 2 == 0)
        return (u[0] // 2, u[1] // 2)

    def q_mul(x, y):
        a1, b1, c1, d1 = x
        a2, b2, c2, d2 = y
        A = z2_sub(z2_sub(z2_sub(z2_mul(a1, a2), z2_mul(b1, b2)), z2_mul(c1, c2)), z2_mul(d1, d2))
        B = z2_add(z2_add(z2_mul(a1, b2), z2_mul(b1, a2)), z2_sub(z2_mul(c1, d2), z2_mul(d1, c2)))
        C = z2_add(z2_sub(z2_mul(a1, c2), z2_mul(b1, d2)), z2_add(z2_mul(c1, a2), z2_mul(d1, b2)))
        D = z2_add(z2_add(z2_mul(a1, d2), z2_mul(b1, c2)), z2_sub(z2_mul(d1, a2), z2_mul(c1, b2)))
        return (z2_div2(A), z2_div2(B), z2_div2(C), z2_div2(D))

    elems_set = set()
    zero = (0, 0)
    # 8 Lipschitz units: (+-2, 0) in one slot
    for pos in range(4):
        for sgn in (-2, 2):
            coords = [zero, zero, zero, zero]
            coords[pos] = (sgn, 0)
            elems_set.add(tuple(coords))
    # 16 Hurwitz units: (+-1, 0) in all 4 slots
    for s0, s1, s2, s3 in product((-1, 1), repeat=4):
        elems_set.add(((s0, 0), (s1, 0), (s2, 0), (s3, 0)))
    # 24 octahedral units: (0, +-1) in 2 of 4 slots
    for i in range(4):
        for j in range(i + 1, 4):
            for si, sj in product((-1, 1), repeat=2):
                coords = [zero, zero, zero, zero]
                coords[i] = (0, si)
                coords[j] = (0, sj)
                elems_set.add(tuple(coords))

    ident = ((2, 0), zero, zero, zero)
    elems = sorted(elems_set)
    elems.remove(ident)
    elems = [ident] + elems
    n = len(elems)
    assert n == 48
    idx = {e: i for i, e in enumerate(elems)}
    mul = [[idx[q_mul(e1, e2)] for e2 in elems] for e1 in elems]
    inv = [next(b for b in range(n) if mul[a][b] == 0) for a in range(n)]
    # Verify unique element of order 2
    ord2 = [g for g in range(1, n) if mul[g][g] == 0]
    assert len(ord2) == 1
    return n, mul, inv


def build_group_2I():
    elems = [(a, b, c, d) for a, b, c, d in product(range(5), repeat=4) if (a * d - b * c) % 5 == 1]
    ident = (1, 0, 0, 1)
    elems.remove(ident)
    elems = [ident] + elems
    n = len(elems)
    assert n == 120
    idx = {e: i for i, e in enumerate(elems)}
    mul = [
        [
            idx[(
                (a1 * a2 + b1 * c2) % 5,
                (a1 * b2 + b1 * d2) % 5,
                (c1 * a2 + d1 * c2) % 5,
                (c1 * b2 + d1 * d2) % 5,
            )]
            for (a2, b2, c2, d2) in elems
        ]
        for (a1, b1, c1, d1) in elems
    ]
    inv = [next(b for b in range(n) if mul[a][b] == 0) for a in range(n)]
    return n, mul, inv


class FastEpiCounter:
    def __init__(self, n: int, mul: List[List[int]], inv: List[int]) -> None:
        self.n = n
        self.mul = mul
        self.inv = inv
        # conj_mask[x][y] = bitmask of T in 0..n-1 with T x T^{-1} == y
        self.conj_mask = [[0] * n for _ in range(n)]
        for t in range(n):
            ti = inv[t]
            bit = 1 << t
            for x in range(n):
                y = mul[mul[t][x]][ti]
                self.conj_mask[x][y] |= bit
        self.pair_sub_size: List[List[int]] = [[0] * n for _ in range(n)]
        self.pair_sub_mask: List[List[int]] = [[0] * n for _ in range(n)]
        for a in range(n):
            for b in range(n):
                smask = 1
                stk = [0]
                cnt = 1
                while stk:
                    u = stk.pop()
                    for g in (a, b):
                        w = mul[u][g]
                        if not ((smask >> w) & 1):
                            smask |= (1 << w)
                            cnt += 1
                            stk.append(w)
                self.pair_sub_size[a][b] = cnt
                self.pair_sub_mask[a][b] = smask

    def gen_triple(self, smask_ab: int, cnt_ab: int, t: int) -> bool:
        n = self.n
        if cnt_ab == n:
            return True
        if (smask_ab >> t) & 1:
            return False
        mul = self.mul
        # Generate from smask_ab union {t}
        full_mask = (1 << n) - 1
        seen = 1
        stk = [0]
        # Extract generators from smask_ab? Even faster: just use a, b, t directly in caller!
        return False

    def count_epi(self, word: str, neg: bool) -> Dict[str, int]:
        n = self.n
        mul = self.mul
        inv = self.inv
        conj_mask = self.conj_mask
        pair_sz = self.pair_sub_size
        pair_mk = self.pair_sub_mask
        total = 0
        by_fiber_size: Counter = Counter()
        for a in range(n):
            for b in range(n):
                # Forward Nielsen action: x, y = A, B; for ch in word: L -> (x, x y), R -> (x y, y)
                x, y = a, b
                for ch in word:
                    if ch == "L":
                        x, y = x, mul[x][y]
                    else:
                        x, y = mul[x][y], y
                if neg:
                    x, y = inv[x], inv[y]
                cmask = conj_mask[a][x] & conj_mask[b][y]
                if cmask == 0:
                    continue
                fsz = pair_sz[a][b]
                if fsz == n:
                    k_t = cmask.bit_count()
                    total += k_t
                    by_fiber_size[fsz] += k_t
                    continue
                fmk = pair_mk[a][b]
                # Test each candidate t in cmask not already in <a, b>
                rem = cmask & (~fmk)
                while rem:
                    lowbit = rem & (-rem)
                    t = lowbit.bit_length() - 1
                    rem ^= lowbit
                    seen = 1
                    cnt = 1
                    stk = [0]
                    while stk:
                        u = stk.pop()
                        for g in (a, b, t):
                            w = mul[u][g]
                            if not ((seen >> w) & 1):
                                seen |= (1 << w)
                                cnt += 1
                                if cnt == n:
                                    break
                                stk.append(w)
                        if cnt == n:
                            break
                    if cnt == n:
                        total += 1
                        by_fiber_size[fsz] += 1
        return {
            "total": total,
            "by_fiber_image_order": {str(k): v for k, v in sorted(by_fiber_size.items())},
        }


def snf_2x2(M: Tuple[Tuple[int, int], Tuple[int, int]]) -> List[int]:
    a, b = M[0]
    c, d = M[1]
    g = math.gcd(math.gcd(abs(a), abs(b)), math.gcd(abs(c), abs(d)))
    det = abs(a * d - b * c)
    if g == 0:
        return [0, 0]
    d2 = det // g
    return [x for x in (g, d2) if x != 1]


def word_matrix_sl2(word: str, neg: bool) -> Tuple[Tuple[int, int], Tuple[int, int]]:
    L_M = ((1, 1), (0, 1))
    R_M = ((1, 0), (1, 1))
    M = ((1, 0), (0, 1))
    for ch in word:
        M = mm2(M, L_M if ch == "L" else R_M)
    if neg:
        M = ((-M[0][0], -M[0][1]), (-M[1][0], -M[1][1]))
    return M


def in_principal_congruence(M: Tuple[Tuple[int, int], Tuple[int, int]], level: int) -> bool:
    return (
        ((M[0][0] - 1) % level == 0)
        and (M[0][1] % level == 0)
        and (M[1][0] % level == 0)
        and ((M[1][1] - 1) % level == 0)
    )


def canon_lr_necklace(w: str) -> str:
    n = len(w)
    return min(w[i:] + w[:i] for i in range(n))


def enumerate_lr_necklaces(max_len: int = 8) -> List[str]:
    seen: Set[str] = set()
    out: List[str] = []
    for length in range(2, max_len + 1):
        for tup in product(("L", "R"), repeat=length):
            if ("L" not in tup) or ("R" not in tup):
                continue
            w = canon_lr_necklace("".join(tup))
            if w not in seen:
                seen.add(w)
                out.append(w)
    return out


def bundle_record(
    label: str,
    word: str,
    neg: bool,
    c2t: FastEpiCounter,
    c2o: FastEpiCounter,
    c2i: FastEpiCounter = None,
) -> Dict[str, Any]:
    M = word_matrix_sl2(word, neg)
    tr = M[0][0] + M[1][1]
    M_minus_I = ((M[0][0] - 1, M[0][1]), (M[1][0], M[1][1] - 1))
    tors = snf_2x2(M_minus_I)
    # dim_{F_3} H_1(M_phi; F_3) = 1 + nullity_{F_3}(M - I)
    mod3_entries = ((M[0][0] - 1) % 3, M[0][1] % 3, M[1][0] % 3, (M[1][1] - 1) % 3)
    if all(x == 0 for x in mod3_entries):
        null3 = 2
    else:
        det3 = (mod3_entries[0] * mod3_entries[3] - mod3_entries[1] * mod3_entries[2]) % 3
        null3 = 1 if det3 == 0 else 0
    dim_f3_h1 = 1 + null3
    in_g2 = in_principal_congruence(M, 2)
    in_g3 = in_principal_congruence(M, 3)
    in_g4 = in_principal_congruence(M, 4)
    in_g6 = in_principal_congruence(M, 6)
    e2t = c2t.count_epi(word, neg)
    e2o = c2o.count_epi(word, neg)
    rec: Dict[str, Any] = {
        "label": label,
        "word": word,
        "word_len": len(word),
        "negated": neg,
        "matrix": [list(M[0]), list(M[1])],
        "trace": tr,
        "abs_trace_minus_2": abs(tr - 2),
        "h1_torsion": tors,
        "dim_F3_H1": dim_f3_h1,
        "in_Gamma2": in_g2,
        "in_Gamma3": in_g3,
        "in_Gamma4": in_g4,
        "in_Gamma6": in_g6,
        "epi_2T": e2t["total"],
        "epi_2T_mod_Aut2T": e2t["total"] // 24,
        "epi_2T_by_fiber_order": e2t["by_fiber_image_order"],
        "epi_2O": e2o["total"],
        "epi_2O_mod_Aut2O": e2o["total"] // 48,
        "epi_2O_by_fiber_order": e2o["by_fiber_image_order"],
    }
    if c2i is not None:
        e2i = c2i.count_epi(word, neg)
        rec["epi_2I"] = e2i["total"]
        rec["epi_2I_mod_Aut2I"] = e2i["total"] // 120
        rec["epi_2I_by_fiber_order"] = e2i["by_fiber_image_order"]
    return rec


def run_all() -> Dict[str, Any]:
    ast_rep = audit_ast_file(SCRIPT_PATH)
    assert ast_rep["clean"], f"AST hygiene violation: {ast_rep}"

    # --- Part 1: Parity weave up to T_max = 200 ---
    geos_200 = enumerate_psl2_geodesics(200)
    det_m1_50 = enumerate_det_minus1_geodesics(50)

    shells = (25, 50, 100, 150, 200)
    shell_summaries = []
    v4_names = ("V4_full", "P_only", "inv_only", "P_inv_only", "trivial_chiral4")
    for sh in shells:
        sub = [g for g in geos_200 if g["trace"] <= sh]
        sec_counts = Counter(g["v4_sector"] for g in sub)
        n_pself = sum(1 for g in sub if g["p_self_dual"])
        n_paired = len(sub) - n_pself
        assert n_paired % 2 == 0
        shell_summaries.append({
            "max_trace": sh,
            "total_psl2_threads": len(sub),
            "p_self_dual_singletons": n_pself,
            "p_paired_threads": n_paired,
            "p_pair_count": n_paired // 2,
            "v4_sector_counts": {k: sec_counts[k] for k in v4_names},
        })

    by_len: Dict[str, Dict[str, int]] = {}
    max_cf_len = max(g["cf_len"] for g in geos_200)
    for lk in range(2, max_cf_len + 1, 2):
        sub_l = [g for g in geos_200 if g["cf_len"] == lk]
        if not sub_l:
            continue
        sc = Counter(g["v4_sector"] for g in sub_l)
        by_len[str(lk)] = {
            "total": len(sub_l),
            **{k: sc[k] for k in v4_names},
        }

    first_by_v4: Dict[str, Any] = {}
    for k in v4_names:
        first_by_v4[k] = next((g for g in geos_200 if g["v4_sector"] == k), None)

    # Separate P-even and P-odd Euler product checks at s = 2, 3, 4 across T_max = 50, 100, 200
    euler_parity_checks = []
    for s_int in (2, 3, 4):
        s_val = mp.mpf(s_int)
        d_even = mp.re(det_I_minus_sign_L(s_val, sign=1, N=40, dps=42))
        d_odd = mp.re(det_I_minus_sign_L(s_val, sign=-1, N=40, dps=42))
        cutoffs = []
        for t_cut in (50, 100, 200):
            pe, po = parity_euler_products(geos_200, t_cut, s_int, swap_self_dual_sign=False)
            rel_even = abs(d_even - pe) / abs(d_even)
            rel_odd = abs(d_odd - po) / abs(d_odd)
            rel_joint = abs(d_even * d_odd - pe * po) / abs(d_even * d_odd)
            cutoffs.append({
                "T_cutoff": t_cut,
                "even_neg_log10_rel_err": neg_log10_floor(rel_even),
                "odd_neg_log10_rel_err": neg_log10_floor(rel_odd),
                "joint_neg_log10_rel_err": neg_log10_floor(rel_joint),
            })
        ratio_mayer = d_even / d_odd
        ratio_detm1 = ratio_from_det_minus1(det_m1_50, 50, s_int)
        ratio_rel_err = abs(ratio_mayer - ratio_detm1) / abs(ratio_mayer)
        euler_parity_checks.append({
            "s": s_int,
            "det_even_scaled_1e12": scaled_int_pair(d_even, 12),
            "det_odd_scaled_1e12": scaled_int_pair(d_odd, 12),
            "cutoffs": cutoffs,
            "parity_ratio_detm1_t50_neg_log10_rel_err": neg_log10_floor(ratio_rel_err),
        })

    # Higher Maass and scattering zeros by parity
    maass_zeros = [
        refine_critical_zero(-1, 9533, 9534, N_use=44),
        refine_critical_zero(1, 13779, 13780, N_use=46),
        refine_critical_zero(-1, 12173, 12174, N_use=46),
        refine_critical_zero(-1, 14358, 14359, N_use=48),
        refine_critical_zero(1, 17738, 17739, N_use=52),
    ]
    scattering_zeros = []
    for k_zeta in (1, 2):
        rho = mp.zetazero(k_zeta)
        s_z = rho / mp.mpf(2)
        ze = abs(det_I_minus_sign_L(s_z, sign=1, N=44, dps=40))
        zo = abs(det_I_minus_sign_L(s_z, sign=-1, N=44, dps=40))
        scattering_zeros.append({
            "zeta_index": k_zeta,
            "im_s_scaled_1e10": scaled_int_pair(mp.im(s_z), 10),
            "P_even_neg_log10": neg_log10_floor(ze),
            "P_odd_gt_one_half": bool(zo > mp.mpf(1) / mp.mpf(2)),
            "P_odd_scaled_1e6": scaled_int_pair(zo, 6),
        })

    # --- Part 2: det = -1 correspondence past trace 50 ---
    psl_pself_200 = {tuple(g["cf"]) for g in geos_200 if g["p_self_dual"]}
    det_m1_sq_le_200 = [r for r in det_m1_50 if r["square_trace"] <= 200]
    sq_set_200 = {tuple(r["square_cf_even"]) for r in det_m1_sq_le_200}
    exact_bijection_T_le_200 = (sq_set_200 == psl_pself_200) and (len(det_m1_sq_le_200) == len(psl_pself_200))
    assert exact_bijection_T_le_200

    non_palindromic_det_m1 = [r for r in det_m1_50 if not r["palindromic"]]
    palindromic_det_m1 = [r for r in det_m1_50 if r["palindromic"]]

    det_m1_shells = []
    for t_sh in (6, 11, 12, 14, 20, 30, 40, 50):
        sub_t = [r for r in det_m1_50 if r["trace"] <= t_sh]
        np_cnt = sum(1 for r in sub_t if not r["palindromic"])
        det_m1_shells.append({
            "max_abs_trace_t": t_sh,
            "max_square_trace_T": t_sh * t_sh + 2,
            "total_det_minus1": len(sub_t),
            "palindromic_reciprocal_square": len(sub_t) - np_cnt,
            "non_palindromic_chiral_square": np_cnt,
        })

    # --- Part 3: m207 and the punctured-torus monodromy family ---
    n2t, mul2t, inv2t, _ = build_group_2T()
    n2o, mul2o, inv2o = build_group_2O()
    n2i, mul2i, inv2i = build_group_2I()
    c2t = FastEpiCounter(n2t, mul2t, inv2t)
    c2o = FastEpiCounter(n2o, mul2o, inv2o)
    c2i = FastEpiCounter(n2i, mul2i, inv2i)

    # (A) Full (LR)^k tower for k = 1..12, both +(LR)^k and -(LR)^k, with 2T, 2O, 2I
    lr_tower = []
    for k in range(1, 13):
        w = "LR" * k
        lr_tower.append(bundle_record(f"+(LR)^{k}", w, False, c2t, c2o, c2i))
        lr_tower.append(bundle_record(f"-(LR)^{k}", w, True, c2t, c2o, c2i))

    # (B) Exhaustive census of all 77 cyclic {L, R} necklaces of length 2..8, both +w and -w (154 bundles)
    necklaces = enumerate_lr_necklaces(8)
    assert len(necklaces) == 77
    necklace_bundles = []
    for w in necklaces:
        use_2i = c2i if len(w) <= 4 else None
        necklace_bundles.append(bundle_record(f"+{w}", w, False, c2t, c2o, use_2i))
        necklace_bundles.append(bundle_record(f"-{w}", w, True, c2t, c2o, use_2i))

    # Classify Epi(2T) across all 154 necklace bundles by congruence / F_3 homology
    epi2t_dist = Counter(b["epi_2T"] for b in necklace_bundles)
    epi2o_dist = Counter(b["epi_2O"] for b in necklace_bundles)
    gamma3_necklaces = [b for b in necklace_bundles if b["in_Gamma3"]]
    len_le4_gamma3 = [b for b in necklace_bundles if b["word_len"] <= 4 and b["in_Gamma3"]]

    # Verify exact law on all 154 necklace bundles + 24 tower bundles:
    # Examine the exact table (dim_F3_H1, in_Gamma2, in_Gamma3, mod2_nullity) -> (epi_2T, epi_2O)
    law_table_2t: Dict[str, Set[int]] = {}
    for b in necklace_bundles + lr_tower:
        M = b["matrix"]
        m2 = ((M[0][0] - 1) % 2, M[0][1] % 2, M[1][0] % 2, (M[1][1] - 1) % 2)
        if all(x == 0 for x in m2):
            null2 = 2
        else:
            det2 = (m2[0] * m2[3] - m2[1] * m2[2]) % 2
            null2 = 1 if det2 == 0 else 0
        # Also track order of M mod 3 in GL(2, F_3) / SL(2, F_3)
        M3 = ((M[0][0] % 3, M[0][1] % 3), (M[1][0] % 3, M[1][1] % 3))
        P = ((1, 0), (0, 1))
        ord3 = 0
        for step in range(1, 25):
            P = (
                ((P[0][0] * M3[0][0] + P[0][1] * M3[1][0]) % 3, (P[0][0] * M3[0][1] + P[0][1] * M3[1][1]) % 3),
                ((P[1][0] * M3[0][0] + P[1][1] * M3[1][0]) % 3, (P[1][0] * M3[0][1] + P[1][1] * M3[1][1]) % 3),
            )
            if P == ((1, 0), (0, 1)):
                ord3 = step
                break
        key = f"dimF3={b['dim_F3_H1']},nullF2={null2},ordMod3={ord3}"
        law_table_2t.setdefault(key, set()).add(b["epi_2T"])

    out = {
        "card": "AGY-W2",
        "answering": "M44",
        "firewall": "0 of 19",
        "ast_hygiene": ast_rep,
        "W1_parity_weave": {
            "max_trace": 200,
            "total_psl2_geodesics_T_le_200": len(geos_200),
            "shell_summaries": shell_summaries,
            "by_cf_even_length": by_len,
            "first_geodesic_per_v4_sector": first_by_v4,
            "separate_parity_euler_checks": euler_parity_checks,
            "maass_parity_zeros": maass_zeros,
            "scattering_parity_zeros": scattering_zeros,
        },
        "W2_det_minus1_past_trace_50": {
            "max_abs_trace_t": 50,
            "max_square_trace_T": 2502,
            "total_det_minus1_t_le_50": len(det_m1_50),
            "palindromic_count": len(palindromic_det_m1),
            "non_palindromic_count": len(non_palindromic_det_m1),
            "exact_bijection_onto_psl2_p_self_dual_T_le_200": exact_bijection_T_le_200,
            "matched_count_T_le_200": len(det_m1_sq_le_200),
            "shell_progression": det_m1_shells,
            "first_non_palindromic_pair": non_palindromic_det_m1[:2],
            "all_non_palindromic_t_le_50": non_palindromic_det_m1,
        },
        "W3_m207_and_monodromy_family": {
            "lr_power_tower_k_1_to_12": lr_tower,
            "necklace_count_len_2_to_8": len(necklaces),
            "total_necklace_bundles": len(necklace_bundles),
            "epi_2T_distribution_len_2_to_8": {str(k): v for k, v in sorted(epi2t_dist.items())},
            "epi_2O_distribution_len_2_to_8": {str(k): v for k, v in sorted(epi2o_dist.items())},
            "gamma3_bundles_len_le_4": len_le4_gamma3,
            "gamma3_bundles_len_le_8": gamma3_necklaces,
            "congruence_law_strata_epi_2T": {k: sorted(v) for k, v in sorted(law_table_2t.items())},
            "all_necklace_bundles_len_2_to_8": necklace_bundles,
        },
    }
    return out


def format_report(out: Dict[str, Any]) -> str:
    lines: List[str] = []
    lines.append("=== AGY-W2 PURE-LISTENING RUN (M44, P-887, 0 of 19) ===")
    w1 = out["W1_parity_weave"]
    lines.append(f"Total primitive PSL(2, Z) threads (T <= 200): {w1['total_psl2_geodesics_T_le_200']}")
    for sh in w1["shell_summaries"]:
        lines.append(
            f"  T <= {sh['max_trace']:3d}: total={sh['total_psl2_threads']:4d} "
            f"P_self={sh['p_self_dual_singletons']:2d} P_paired={sh['p_paired_threads']:4d} "
            f"V4={sh['v4_sector_counts']}"
        )
    lines.append("First thread in each of the 5 Klein-four V4 stabilizer sectors:")
    for sec, g in w1["first_geodesic_per_v4_sector"].items():
        lines.append(f"  {sec:16s}: T={g['trace']:3d} disc={g['disc']:5d} cf={g['cf']}")
    lines.append("Separate P-even det(1 - L_s) and P-odd det(1 + L_s) Euler product checks:")
    for ck in w1["separate_parity_euler_checks"]:
        c_str = ", ".join(
            f"T<={c['T_cutoff']}:(even=10^-{c['even_neg_log10_rel_err']}, odd=10^-{c['odd_neg_log10_rel_err']})"
            for c in ck["cutoffs"]
        )
        lines.append(
            f"  s={ck['s']}: {c_str}; pure det=-1 ratio (t<=50): 10^-{ck['parity_ratio_detm1_t50_neg_log10_rel_err']}"
        )

    w2 = out["W2_det_minus1_past_trace_50"]
    lines.append(
        f"det = -1 classes (|tr| <= 50, sq_tr <= 2502): total={w2['total_det_minus1_t_le_50']}, "
        f"palindromic={w2['palindromic_count']}, non_palindromic={w2['non_palindromic_count']}"
    )
    lines.append(
        f"Exact bijection onto P-self-dual PSL(2, Z) classes (T <= 200): "
        f"{w2['exact_bijection_onto_psl2_p_self_dual_T_le_200']} ({w2['matched_count_T_le_200']} classes)"
    )
    lines.append(f"First non-palindromic det = -1 pair: {w2['first_non_palindromic_pair']}")

    w3 = out["W3_m207_and_monodromy_family"]
    lines.append("Punctured-torus (LR)^k signed/unsigned tower (k = 1..12):")
    for b in w3["lr_power_tower_k_1_to_12"]:
        lines.append(
            f"  {b['label']:10s} tr={b['trace']:6d} H1_tors={str(b['h1_torsion']):12s} "
            f"dimF3={b['dim_F3_H1']} G2={b['in_Gamma2']} G3={b['in_Gamma3']} G6={b['in_Gamma6']} "
            f"Epi(2T)={b['epi_2T']:4d} fiber2T={b['epi_2T_by_fiber_order']} "
            f"Epi(2O)={b['epi_2O']:4d} Epi(2I)={b['epi_2I']:5d}"
        )
    lines.append(f"Necklace census (2 <= |w| <= 8, 154 bundles): Epi(2T) dist = {w3['epi_2T_distribution_len_2_to_8']}")
    lines.append(f"Necklace census (2 <= |w| <= 8, 154 bundles): Epi(2O) dist = {w3['epi_2O_distribution_len_2_to_8']}")
    lines.append(f"Gamma(3) bundles with |w| <= 4: {[b['label'] for b in w3['gamma3_bundles_len_le_4']]}")
    lines.append(f"Gamma(3) bundles with |w| <= 8: {[(b['label'], b['trace'], b['epi_2T']) for b in w3['gamma3_bundles_len_le_8']]}")
    lines.append(f"Congruence strata -> Epi(2T): {w3['congruence_law_strata_epi_2T']}")
    return "\n".join(lines) + "\n"


def check_no_json_floats(raw_json: str) -> None:
    def bad_float(s: str) -> None:
        raise ValueError(f"JSON float forbidden: {s}")

    json.loads(raw_json, parse_float=bad_float)


def main() -> int:
    out = run_all()
    raw_json = json.dumps(out, indent=2, sort_keys=True) + "\n"
    check_no_json_floats(raw_json)
    OUT_JSON_PATH.write_text(raw_json, encoding="utf-8")
    report = format_report(out)
    OUT_TXT_PATH.write_text(report, encoding="utf-8")
    sys.stdout.write(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
