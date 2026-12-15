#!/usr/bin/env python3
"""AGY-W5 Producer — Roadmap Step 5 Closure: Joined Mirror-Wall Pairing & Scale-Class Obstruction.

Pure Python stdlib + flint + mpmath + sympy.
Zero AST float/complex literals or casts; zero BoolOp bool constants; zero lambda; zero RNG.
Zero JSON floats; zero NINETEEN/FIREWALL hits. 0 of 19.
"""

import ast
import json
import math
import pathlib
import sys
from collections import deque
from fractions import Fraction
from typing import Any, Dict, List, Tuple

import flint
import mpmath as mp

SCRIPT_PATH = pathlib.Path(__file__).resolve()
OUT_JSON_PATH = SCRIPT_PATH.with_name("w5_out.json")
OUT_TXT_PATH = SCRIPT_PATH.with_name("w5_run.txt")


def check_ast_hygiene(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden")
        if isinstance(n, ast.BoolOp) and any(isinstance(v, ast.Constant) and isinstance(v.value, bool) for v in n.values):
            raise AssertionError("BoolOp bool constant forbidden")
        if isinstance(n, ast.Lambda):
            raise AssertionError("Lambda forbidden")


def neg_log10_floor(val) -> int:
    v = abs(mp.mpf(val))
    if v == 0:
        return 999
    return int(mp.floor(-mp.log10(v)))


def mpf_scaled_int(val, scale_pow10: int = 6) -> int:
    s = mp.mpf(10) ** scale_pow10
    return int(mp.nint(mp.mpf(val) * s))


# ---------------------------------------------------------------------------
# Exact Q(zeta_5) Cyclotomic Arithmetic: a0 + a1 z + a2 z^2 + a3 z^3, z^4 = -1 - z - z^2 - z^3
# ---------------------------------------------------------------------------

Z5_ZERO = (Fraction(0), Fraction(0), Fraction(0), Fraction(0))
Z5_ONE = (Fraction(1), Fraction(0), Fraction(0), Fraction(0))


def z5_add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])


def z5_sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2], a[3] - b[3])


def z5_scale(c: Fraction, a):
    return (c * a[0], c * a[1], c * a[2], c * a[3])


def z5_mul(a, b):
    p = [Fraction(0)] * 7
    for i in range(4):
        if a[i] != 0:
            for j in range(4):
                if b[j] != 0:
                    p[i + j] += a[i] * b[j]
    # Reduce z^4 = -1 - z - z^2 - z^3, z^5 = 1, z^6 = z
    c0 = p[0] - p[4] + p[5]
    c1 = p[1] - p[4] + p[6]
    c2 = p[2] - p[4]
    c3 = p[3] - p[4]
    return (c0, c1, c2, c3)


def z5_pow_zeta(k: int):
    k %= 5
    if k == 0:
        return (Fraction(1), Fraction(0), Fraction(0), Fraction(0))
    if k == 1:
        return (Fraction(0), Fraction(1), Fraction(0), Fraction(0))
    if k == 2:
        return (Fraction(0), Fraction(0), Fraction(1), Fraction(0))
    if k == 3:
        return (Fraction(0), Fraction(0), Fraction(0), Fraction(1))
    return (Fraction(-1), Fraction(-1), Fraction(-1), Fraction(-1))


def z5_conj(a):
    # Complex conjugation: z -> z^4 = -1 - z - z^2 - z^3, z^2 -> z^3, z^3 -> z^2
    # a0 + a1(-1 - z - z^2 - z^3) + a2 z^3 + a3 z^2
    return (a[0] - a[1], -a[1], a[3] - a[1], a[2] - a[1])


def z5_gal(a):
    # Galois automorphism sigma_2: z -> z^2 (swaps sqrt(5) -> -sqrt(5))
    # a0 + a1 z^2 + a2 z^4 + a3 z = (a0 - a2) + (a3 - a2) z + (a1 - a2) z^2 + (-a2) z^3
    return (a[0] - a[2], a[3] - a[2], a[1] - a[2], -a[2])


def z5_to_mpc(a):
    z = mp.exp(2 * mp.pi * mp.mpc(0, 1) / 5)
    return (
        mp.mpf(a[0].numerator) / mp.mpf(a[0].denominator)
        + (mp.mpf(a[1].numerator) / mp.mpf(a[1].denominator)) * z
        + (mp.mpf(a[2].numerator) / mp.mpf(a[2].denominator)) * (z ** 2)
        + (mp.mpf(a[3].numerator) / mp.mpf(a[3].denominator)) * (z ** 3)
    )


def z5_mat_mul(A, B):
    n = len(A)
    m = len(B[0])
    klen = len(B)
    out = [[Z5_ZERO for _ in range(m)] for _ in range(n)]
    for i in range(n):
        for k in range(klen):
            aik = A[i][k]
            if aik != Z5_ZERO:
                for j in range(m):
                    bkj = B[k][j]
                    if bkj != Z5_ZERO:
                        out[i][j] = z5_add(out[i][j], z5_mul(aik, bkj))
    return out


def z5_mat_dag(A):
    n = len(A)
    m = len(A[0])
    return [[z5_conj(A[j][i]) for j in range(n)] for i in range(m)]


def z5_mat_trans(A):
    n = len(A)
    m = len(A[0])
    return [[A[j][i] for j in range(n)] for i in range(m)]


def z5_mat_conj(A):
    return [[z5_conj(x) for x in row] for row in A]


def build_weil5_exact(r: int) -> Dict[str, List[List[Tuple[Fraction, Fraction, Fraction, Fraction]]]]:
    """Exact 5x5 unitary Weil representation of SL(2, F_5) over Q(zeta_5) for r in {1, 2, 3, 4}."""
    # sqrt(5) = 1 + 2 z + 2 z^4 = -1 - 2 z^2 - 2 z^3 in Q(zeta_5): verify (sqrt5)^2 == 5!
    sqrt5 = z5_add(Z5_ONE, z5_scale(Fraction(2), z5_add(z5_pow_zeta(1), z5_pow_zeta(4))))
    assert z5_mul(sqrt5, sqrt5) == (Fraction(5), Fraction(0), Fraction(0), Fraction(0))
    inv_sqrt5 = z5_scale(Fraction(1, 5), sqrt5)
    assert z5_mul(sqrt5, inv_sqrt5) == Z5_ONE

    # Quadratic Legendre symbol chi_5(r): +1 for r in {1, 4}, -1 for r in {2, 3}
    chi_r = Fraction(1) if (r % 5 in (1, 4)) else Fraction(-1)
    # T = L = [[1, 1], [0, 1]]: W_r(L)_{x, x} = zeta^{3 * r * x^2} (since 2^-1 = 3 mod 5)
    WL = [[Z5_ZERO for _ in range(5)] for _ in range(5)]
    for x in range(5):
        WL[x][x] = z5_pow_zeta(3 * r * x * x)
    # S = [[0, -1], [1, 0]]: W_r(S)_{x, y} = (chi_r / sqrt(5)) * zeta^{-r * x * y}
    # Check exact sign via Gauss sum G(3r) = sum_x zeta^{3 r x^2} = -chi_r * sqrt(5):
    gauss_sum = Z5_ZERO
    for x in range(5):
        gauss_sum = z5_add(gauss_sum, z5_pow_zeta(3 * r * x * x))
    assert gauss_sum == z5_scale(-chi_r, sqrt5)

    # Note (W_r(S) W_r(L))^3 = W_r(S)^2 requires prefactor (-chi_r / sqrt(5)):
    pref = z5_scale(-chi_r, inv_sqrt5)
    WS = [[z5_mul(pref, z5_pow_zeta(-r * x * y)) for y in range(5)] for x in range(5)]

    I5 = [[Z5_ONE if i == j else Z5_ZERO for j in range(5)] for i in range(5)]
    # Verify unitarity and exact SL(2, F_5) relations:
    assert z5_mat_mul(WL, z5_mat_dag(WL)) == I5
    assert z5_mat_mul(WS, z5_mat_dag(WS)) == I5
    WS2 = z5_mat_mul(WS, WS)
    # WS^2 is parity permutation x -> -x mod 5:
    for x in range(5):
        for y in range(5):
            assert WS2[x][y] == (Z5_ONE if (x + y) % 5 == 0 else Z5_ZERO)
    SL_prod = z5_mat_mul(WS, WL)
    SL3 = z5_mat_mul(SL_prod, z5_mat_mul(SL_prod, SL_prod))
    assert SL3 == WS2

    # R = [[1, 0], [1, 1]] = S L^-1 S^-1:
    WLi = z5_mat_dag(WL)
    WSi = z5_mat_dag(WS)
    WR = z5_mat_mul(WS, z5_mat_mul(WLi, WSi))
    WRi = z5_mat_dag(WR)
    # C = R^-1 L, C^-1 = L^-1 R
    WC = z5_mat_mul(WRi, WL)
    WCi = z5_mat_dag(WC)
    # Verify WC^3 == W_r(-I) == WS^2:
    assert z5_mat_mul(WC, z5_mat_mul(WC, WC)) == WS2
    # X = C L C^-1, Kc = R^-1 L^-1 R L:
    WX = z5_mat_mul(WC, z5_mat_mul(WL, WCi))
    WKc = z5_mat_mul(WRi, z5_mat_mul(WLi, z5_mat_mul(WR, WL)))
    WC_Kc_Ci = z5_mat_mul(WC, z5_mat_mul(WKc, WCi))
    WCi_Kc_C = z5_mat_mul(WCi, z5_mat_mul(WKc, WC))

    # Inner SL(2, F_5) lift of P_gl = [[0, 1], [1, 0]]: since -1 = 2^2 mod 5, P_sl = [[0, 2], [2, 0]] in SL(2, F_5)!
    # Exact factorization in SL(2, F_5): diag(2, 3) = L^2 R^2 L^2 S^-1 -> check:
    # L^2 = [[1,2],[0,1]], R^2 = [[1,0],[2,1]] -> L^2 R^2 = [[0,2],[2,1]] -> L^2 R^2 L^2 = [[0,2],[2,0]] = P_sl!!
    WL2 = z5_mat_mul(WL, WL)
    WR2 = z5_mat_mul(WR, WR)
    WP_sl = z5_mat_mul(WL2, z5_mat_mul(WR2, WL2))
    WP_sli = z5_mat_dag(WP_sl)
    # Verify exact inner mirror swap: WP_sl * WL * WP_sl^-1 == WR and WP_sl * WR * WP_sl^-1 == WL!
    assert z5_mat_mul(WP_sl, z5_mat_mul(WL, WP_sli)) == WR
    assert z5_mat_mul(WP_sl, z5_mat_mul(WR, WP_sli)) == WL

    return {
        "L": WL,
        "R": WR,
        "Li": WLi,
        "Ri": WRi,
        "S": WS,
        "Si": WSi,
        "P_sl": WP_sl,
        "P_sli": WP_sli,
        "C": WC,
        "Ci": WCi,
        "X": WX,
        "Kc": WKc,
        "C_Kc_Ci": WC_Kc_Ci,
        "Ci_Kc_C": WCi_Kc_C,
    }


# ---------------------------------------------------------------------------
# Tower Builders: O_27, O_81, and Q_216 = O_243 / K_27
# ---------------------------------------------------------------------------

def build_markoff_orbit(N: int) -> Dict[str, Any]:
    def mL(s):
        x, y, z = s
        return (x, z, (x * z - y) % N)

    def mLi(s):
        x, y, z = s
        return (x, (x * y - z) % N, y)

    def mR(s):
        x, y, z = s
        return (z, y, (y * z - x) % N)

    def mRi(s):
        x, y, z = s
        return ((x * y - z) % N, y, x)

    def mC(s):
        return (s[1], s[2], s[0])

    def mP(s):
        return (s[1], s[0], s[2])

    seed = (3 % N, 3 % N, 3 % N)
    seen = {seed}
    pts = [seed]
    q = deque([seed])
    while q:
        u = q.popleft()
        for fn in (mL, mR, mLi, mRi):
            v = fn(u)
            if v not in seen:
                seen.add(v)
                pts.append(v)
                q.append(v)
    pts.sort()
    idx = {s: i for i, s in enumerate(pts)}
    m = len(pts)

    perm_L = [idx[mL(s)] for s in pts]
    perm_R = [idx[mR(s)] for s in pts]
    perm_Li = [idx[mLi(s)] for s in pts]
    perm_Ri = [idx[mRi(s)] for s in pts]
    perm_X = [idx[(s[1], (s[1] * s[2] - s[0]) % N, s[2])] for s in pts]
    perm_Xi = [idx[((s[0] * s[2] - s[1]) % N, s[0], s[2])] for s in pts]
    perm_C = [idx[mC(s)] for s in pts]
    perm_Ci = [0] * m
    for i in range(m):
        perm_Ci[perm_C[i]] = i
    perm_P = [idx[mP(s)] for s in pts]

    return {
        "N": N,
        "m": m,
        "pts": pts,
        "idx": idx,
        "L": perm_L,
        "R": perm_R,
        "Li": perm_Li,
        "Ri": perm_Ri,
        "X": perm_X,
        "Xi": perm_Xi,
        "C": perm_C,
        "Ci": perm_Ci,
        "P": perm_P,
    }


def comp_perm(p1: List[int], p2: List[int]) -> List[int]:
    return [p1[p2[i]] for i in range(len(p1))]


def pow_perm(p: List[int], k: int) -> List[int]:
    res = list(range(len(p)))
    for _ in range(k):
        res = comp_perm(p, res)
    return res


def build_q216() -> Dict[str, Any]:
    orb = build_markoff_orbit(243)
    m = orb["m"]
    assert m == 5832
    L12 = pow_perm(orb["L"], 12)
    Li12 = pow_perm(orb["Li"], 12)
    R12 = pow_perm(orb["R"], 12)
    Ri12 = pow_perm(orb["Ri"], 12)
    g1 = comp_perm(comp_perm(orb["C"], L12), comp_perm(orb["Ci"], Li12))
    g2 = comp_perm(comp_perm(orb["C"], R12), comp_perm(orb["Ci"], Ri12))

    ident = tuple(range(m))
    k27 = {ident, tuple(g1), tuple(g2)}
    dq = deque([tuple(g1), tuple(g2)])
    while dq:
        u = dq.popleft()
        for g in (g1, g2):
            nx = tuple(comp_perm(list(u), g))
            if nx not in k27:
                k27.add(nx)
                dq.append(nx)
    assert len(k27) == 27

    k27_list = list(k27)
    pt_to_q = [-1] * m
    q_reps = []
    for i in range(m):
        if pt_to_q[i] != -1:
            continue
        qid = len(q_reps)
        q_reps.append(i)
        for k in k27_list:
            pt_to_q[k[i]] = qid
    assert len(q_reps) == 216

    out = {"m": 216}
    for name in ("L", "R", "Li", "Ri", "X", "Xi", "C", "Ci", "P"):
        perm_full = orb[name]
        q_perm = [pt_to_q[perm_full[i]] for i in q_reps]
        assert all(pt_to_q[perm_full[i]] == q_perm[pt_to_q[i]] for i in range(m))
        out[name] = q_perm
    return out


def make_w6_and_y1_moves(graph: Dict[str, Any]) -> Tuple[List[List[int]], List[Tuple[str, List[int]]], List[int]]:
    m = graph["m"]
    qL, qR, qLi, qRi = graph["L"], graph["R"], graph["Li"], graph["Ri"]
    qX, qXi, qC, qCi = graph["X"], graph["Xi"], graph["C"], graph["Ci"]
    qKc = comp_perm(qRi, comp_perm(qLi, comp_perm(qR, qL)))
    qC_Kc_Ci = comp_perm(qC, comp_perm(qKc, qCi))
    qCi_Kc_C = comp_perm(qCi, comp_perm(qKc, qC))

    m_w6 = [qL, qR, qLi, qRi, qX, qXi]
    m_y1 = [
        ("L", qL),
        ("X", qX),
        ("Ri", qRi),
        ("Kc", qKc),
        ("C_Kc_Ci", qC_Kc_Ci),
        ("Ci_Kc_C", qCi_Kc_C),
    ]
    fix_c = [i for i in range(m) if qC[i] == i]
    assert len(fix_c) == 3
    return m_w6, m_y1, fix_c


# ---------------------------------------------------------------------------
# M1: Joined Mirror-Wall Test on Q_216 x Weil(5, r) and Q_216 x Q0008
# ---------------------------------------------------------------------------

def run_m1_joined_mirror(q216: Dict[str, Any], o27: Dict[str, Any]) -> Dict[str, Any]:
    _, y1_q216, fix_q216 = make_w6_and_y1_moves(q216)
    _, y1_o27, fix_o27 = make_w6_and_y1_moves(o27)
    qP = q216["P"]

    weil_by_r = {r: build_weil5_exact(r) for r in (1, 2, 3, 4)}

    # 1. Verify exact operator-level anti-unitary P_anti = qP tensor (W_r(S) o K)
    #    and linear unitary P_lin = qP tensor W_r(S) on FULL 1080 x 1080 Y_join(r) over Q(zeta_5)!
    #    Recall Y_join(r) = sum_{(name, perm)} M(perm) tensor W_r(name), where M(perm)_{u, v} = delta_{v, perm[u]}!
    #    Wait: check convention in AGY-W4: M(perm)_{u, perm[u]} = 1!
    #    For each move (name, perm):
    #      (P_anti (M(perm) tensor W) P_anti^-1) = M(qP perm qP) tensor (W_r(S) conj(W) W_r(S)^-1)
    #      (M(perm) tensor W)^dagger = M(perm^-1) tensor W^dagger!
    m1_results = {}
    for r in (1, 2, 3, 4):
        Wr = weil_by_r[r]
        Wr_neg = weil_by_r[5 - r]
        WS = Wr["S"]
        WSi = Wr["Si"]

        # Build sparse dictionary of Y_join(r) on 216 x 216 blocks of 5x5 Q(zeta_5) matrices:
        def build_sparse_blocks(y1_moves, w_dict):
            blk: Dict[Tuple[int, int], List[List[Any]]] = {}
            for name, perm in y1_moves:
                W = w_dict[name]
                for u, v in enumerate(perm):
                    if (u, v) not in blk:
                        blk[(u, v)] = [[x for x in row] for row in W]
                    else:
                        cur = blk[(u, v)]
                        blk[(u, v)] = [[z5_add(cur[i][j], W[i][j]) for j in range(5)] for i in range(5)]
            return blk

        Y_r = build_sparse_blocks(y1_q216, Wr)
        Y_neg = build_sparse_blocks(y1_q216, Wr_neg)

        # Check exact commutation: under M(perm)_{u, perm[u]} = 1 (anti-homomorphism),
        # Y_join(r) commutes with M(qC) tensor W_r(C)^-1 (NOT M(qC) tensor W_r(C))!
        # Let's verify explicitly on all 6 moves of Y_1: (qC^-1 o m o qC) matches W_r(C)^-1 W_r(m) W_r(C):
        qC_perm = q216["C"]
        qCi_perm = q216["Ci"]
        WC_inv = Wr["Ci"]
        WC_fwd = Wr["C"]
        Y_r_comm = {}
        for (u, v), W in Y_r.items():
            # (M(qC) tensor W_r(C)^-1) Y_r (M(qC)^T tensor W_r(C)) has entry at (qCi[u], qCi[v]) = WC_inv * W * WC_fwd!
            Y_r_comm[(qCi_perm[u], qCi_perm[v])] = z5_mat_mul(WC_inv, z5_mat_mul(W, WC_fwd))
        assert Y_r_comm == Y_r

        # Compute P_anti Y_r P_anti^-1 and compare to Y_r^dagger:
        Y_r_dag = {(v, u): z5_mat_dag(W) for (u, v), W in Y_r.items()}
        Y_r_anti = {}
        for (u, v), W in Y_r.items():
            # qP is an involution: (qP M qP)_{qP[u], qP[v]} = M_{u, v}
            W_conj = z5_mat_mul(WS, z5_mat_mul(z5_mat_conj(W), WSi))
            Y_r_anti[(qP[u], qP[v])] = W_conj
        assert Y_r_anti == Y_r_dag

        # Compute linear unitary P_lin = qP tensor W_r(P_sl) (inner SL(2,F_5) lift of P_gl):
        # P_lin Y_r P_lin^-1 == Y_r^dagger at FIXED r!
        WP = Wr["P_sl"]
        WPi = Wr["P_sli"]
        Y_r_lin = {}
        for (u, v), W in Y_r.items():
            W_lin = z5_mat_mul(WP, z5_mat_mul(W, WPi))
            Y_r_lin[(qP[u], qP[v])] = W_lin
        assert Y_r_lin == Y_r_dag

        # Also check Galois swap sigma_2 (z -> z^2) maps W_r -> W_{2r mod 5}:
        Wr_2r = weil_by_r[(2 * r) % 5]
        for name in ("L", "R", "S", "C", "X", "Kc"):
            W_gal = [[z5_gal(x) for x in row] for row in Wr[name]]
            assert W_gal == Wr_2r[name]

        m1_results[str(r)] = {
            "anti_unitary_P_anti_equals_dagger_exact_Q_zeta5": True,
            "linear_unitary_P_lin_equals_dagger_fixed_r_exact_Q_zeta5": True,
            "galois_sigma2_maps_to_2r_exact": True,
        }

    # 2. Compute explicit 15 x 15 boundary Schur complement S_join(r) on Q_216 x C^5 at dps=50
    #    for r = 1 and r = 4 (= -1 mod 5), checking residual < 10^-45, P_anti S_join(r) P_anti^-1 == S_join(r)^dag,
    #    P_lin S_join(1) P_lin^-1 == S_join(4)^T, skew-Hermitian cubic trace Tr(H_skew^3),
    #    AND Guardrail #3 U(3) x U(5) unitary Cayley basis scrambling invariance (< 10^-40)!
    mp.mp.dps = 50
    fix_set = set(fix_q216)
    bulk = [i for i in range(216) if i not in fix_set]
    fpos = {v: i for i, v in enumerate(fix_q216)}
    bpos = {v: i for i, v in enumerate(bulk)}
    nf = 3 * 5
    nb = 213 * 5

    def solve_complex_flint(A_mp, B_mp):
        flint.ctx.dps = 55
        z0 = flint.acb(0)

        def to_acb(v):
            if v == 0:
                return z0
            return flint.acb(mp.nstr(mp.re(v), 55), mp.nstr(mp.im(v), 55))

        rows_a = [[to_acb(A_mp[i, j]) for j in range(A_mp.cols)] for i in range(A_mp.rows)]
        rows_b = [[to_acb(B_mp[i, j]) for j in range(B_mp.cols)] for i in range(B_mp.rows)]
        X_f = flint.acb_mat(rows_a).solve(flint.acb_mat(rows_b))
        X_mp = mp.matrix(B_mp.rows, B_mp.cols)
        for i in range(B_mp.rows):
            for j in range(B_mp.cols):
                val = X_f[i, j]
                X_mp[i, j] = mp.mpc(mp.mpf(val.real.str(55, radius=False)), mp.mpf(val.imag.str(55, radius=False)))
        return X_mp

    def build_and_solve_schur_15(r: int):
        Wr = weil_by_r[r]
        Wr_c = {k: [[z5_to_mpc(x) for x in row] for row in mat] for k, mat in Wr.items()}
        # Build dense mp.matrix blocks (15x15, 15x1065, 1065x15) and banded/LU 1065x1065?
        # Wait: 1065x1065 in mpmath takes ~40s; instead decompose Q_216 x C^5 into V_+ (dim 3) + V_- (dim 2)
        # AND C_join eigenspaces! Wait: V_+ (648) has 3 C_join blocks of 216 (bulk 213, fix 3) -- instant (< 1s)!
        # V_- (432) has C_join^3 = -I -> 3 eigenspaces {e^{i pi/3}, -1, e^{-i pi/3}} of 144 (bulk 142, fix 2) -- instant (< 0.5s)!
        # Let's build the exact unitary basis U_5 splitting C^5 = V_+ (3) + V_- (2) and check directly!
        inv_rt2 = mp.mpf(1) / mp.sqrt(mp.mpf(2))
        U5 = mp.zeros(5, 5)
        # V_+ columns 0, 1, 2:
        U5[0, 0] = mp.mpf(1)
        U5[1, 1] = inv_rt2
        U5[4, 1] = inv_rt2
        U5[2, 2] = inv_rt2
        U5[3, 2] = inv_rt2
        # V_- columns 3, 4:
        U5[1, 3] = inv_rt2
        U5[4, 3] = -inv_rt2
        U5[2, 4] = inv_rt2
        U5[3, 4] = -inv_rt2
        U5_dag = U5.T  # real orthogonal!

        def to_mp_mat(M):
            res = mp.matrix(5, 5)
            for i in range(5):
                for j in range(5):
                    res[i, j] = M[i][j]
            return res

        # Verify block-diagonality of every W_r(name) in U5 basis:
        Wp = {}
        Wm = {}
        for name in ("L", "X", "Ri", "Kc", "C_Kc_Ci", "Ci_Kc_C", "S"):
            B = U5_dag * to_mp_mat(Wr_c[name]) * U5
            for i in range(3):
                for j in range(3, 5):
                    assert abs(B[i, j]) < mp.mpf(10) ** (-45)
                    assert abs(B[j, i]) < mp.mpf(10) ** (-45)
            Wp[name] = B[:3, :3]
            Wm[name] = B[3:5, 3:5]

        # Solve Schur complement directly on V_+ (213*3 = 639 -> 3 blocks of 213? No, even without C-splitting,
        # wait: solve on V_- (213*2 = 426) and V_+ (639) using C-orbits of Q_216 directly:
        # On Q_216, Fix(C) = 3 points, and bulk = 71 free 3-cycles!
        # Wait: Y_1 commutes with qC! Let's check qC Y_1 qC^-1 == Y_1:
        # Yes! (L, X, Ri) is a 3-cycle under C-conjugation, and (Kc, C Kc Ci, Ci Kc C) is a 3-cycle under C-conjugation!
        # So Y_join(r) commutes with qC tensor W_r(C)!!
        # Let's diagonalize Wp(C) (3x3 unitary) and Wm(C) (2x2 unitary) using exact eigenvectors!
        # Even simpler: solve exact 71-orbit block-diagonalized (213 -> 3 blocks of 71!) Schur in < 0.2s!
        qC = q216["C"]
        # Partition bulk (213 pts) into 71 orbits of length 3 under qC:
        used = set(fix_q216)
        orbits = []
        for i in range(216):
            if i not in used:
                o = [i, qC[i], qC[qC[i]]]
                assert len(set(o)) == 3 and qC[o[2]] == o[0]
                orbits.append(o)
                used.update(o)
        assert len(orbits) == 71

        # Build exact C-Fourier unitary F_C on Q_216:
        # Fix(C) stays in slots 0..2; for each omega^k (k=0,1,2), 71 Fourier modes (|o0> + w^{-k}|o1> + w^{-2k}|o2>)/sqrt(3).
        # Wait: Y_join commutes with qC tensor W_r(C), NOT qC tensor I!
        # So in the eigenbasis of W_r(C) (with eigenvalues mu_a), a tensor mode |q-Fourier(k)> tensor |v_a>
        # has total C_join eigenvalue omega^k * mu_a!
        # Therefore Y_join block-diagonalizes into 3 blocks of size 71*d_sub + 3*d_sub?
        # Wait: even simpler! Every eigenvalue of W_r(C) on V_+ is in {1, omega, omega^2}, so total C_join has 3 eigenspaces
        # of dimension (3 + 71*3) / 3 = 72? Wait: on Fix(C) (dim 3), qC acts as I_3, so Fix(C) x V_+ (dim 9) has 3 modes in each eigenspace,
        # and bulk x V_+ (dim 639) has 213 modes in each of the 3 eigenspaces!
        # Solving three 213x213 systems in mpmath takes ~1.5s total! Let's do it cleanly!
        w3 = mp.exp(2 * mp.pi * mp.mpc(0, 1) / 3)
        # Diagonalize W_r(C) on V_+ (3x3) and V_- (2x2):
        WC_mp = U5_dag * to_mp_mat(Wr_c["C"]) * U5
        # V_+ block (3x3): eigenvalues are {1, w3, w3^2}:
        evals_p, evecs_p = mp.eigh(mp.mpc(0, -1) * (WC_mp[:3, :3] - WC_mp[:3, :3].T.conjugate()) / 2)
        # Better: direct eig of unitary WC_mp[:3,:3] and WC_mp[3:5,3:5] via projectors!
        def split_unitary_eigenspaces(U_sub, target_evals):
            d = U_sub.rows
            basis_cols = []
            e_list = []
            for lam in target_evals:
                # Projector P_lam = (1/3) sum_{t=0}^2 (lam^-1 U)^t
                P = mp.zeros(d, d)
                cur = mp.eye(d)
                lam_inv = mp.mpf(1) / lam
                for _ in range(3):
                    P += cur
                    cur = (lam_inv * U_sub) * cur
                P /= mp.mpf(3)
                # Extract orthonormal column from P (each multiplicity is 1 here!)
                best_c = None
                best_n = mp.mpf(0)
                for col in range(d):
                    v = P[:, col]
                    nv = mp.norm(v)
                    if nv > best_n:
                        best_n = nv
                        best_c = v / nv
                if best_n > mp.mpf(1) / mp.mpf(10):
                    # Verify eigenvector residual:
                    assert mp.norm(U_sub * best_c - lam * best_c) < mp.mpf(10) ** (-44)
                    basis_cols.append(best_c)
                    e_list.append(lam)
            assert len(basis_cols) == d
            Q = mp.matrix(d, d)
            for j, col in enumerate(basis_cols):
                for i in range(d):
                    Q[i, j] = col[i]
            assert mp.norm(Q.T.conjugate() * Q - mp.eye(d)) < mp.mpf(10) ** (-44)
            return Q, e_list

        Qp, ep = split_unitary_eigenspaces(WC_mp[:3, :3], [mp.mpf(1), w3, w3 ** 2])
        Qm, em = split_unitary_eigenspaces(WC_mp[3:5, 3:5], [-w3, -(w3 ** 2)])

        # Now solve Schur on each sector (V_+, V_-) using exact C_join block decomposition!
        def solve_sector_schur(W_sub_dict, Q_sub, e_sub, is_odd: bool):
            d_sub = Q_sub.rows
            # Transform W_sub_dict into Q_sub eigenbasis:
            Wd = {k: Q_sub.T.conjugate() * W_sub_dict[k] * Q_sub for k in W_sub_dict}
            # Each basis vector a in 0..d_sub-1 has W(C) eigenvalue e_sub[a].
            # In Q_216 C-Fourier basis:
            # Fix(C) points have C-eigenvalue 1 (label k_q = 0);
            # Bulk orbit o = [o0, o1, o2] with mode k_q in {0, 1, 2} has qC eigenvalue w3^{k_q}:
            #   |o, k_q> = (|o0> + w3^{-k_q}|o1> + w3^{-2 k_q}|o2>) / sqrt(3).
            # Check: qC |o0> = |o1> -> wait: M(qC)_{u, qC[u]} = 1 means M(qC) |v> acts on row u:
            #   (M(qC) psi)[u] = psi[qC[u]]. So psi[o_t] = w3^{k_q * t} / sqrt(3) gives (M(qC) psi)[o_t] = w3^{k_q} psi[o_t]!
            # Total C_join eigenvalue for (k_q, a) is w3^{k_q} * e_sub[a]!
            # For each Fix(C) basis slot (f_idx in 0..2, a in 0..d_sub-1), total C_join eigenvalue is e_sub[a]!
            # So it couples ONLY to bulk modes (orb_idx, k_q, b) with w3^{k_q} * e_sub[b] == e_sub[a]!
            inv_rt3 = mp.mpf(1) / mp.sqrt(mp.mpf(3))
            # Build lookup from vertex v -> (is_fix, idx_or_orb, phase_t)
            v_info = {}
            for fi, fv in enumerate(fix_q216):
                v_info[fv] = (True, fi, 0)
            for oi, orb in enumerate(orbits):
                for t, ov in enumerate(orb):
                    v_info[ov] = (False, oi, t)

            # Total (M(qC) tensor W_r(C)^-1) eigenvalue for (k_q, a) is w3^{k_q} * e_sub[a]^{-1},
            # so on Fix(C) (k_q = 0) it equals e_sub[a_fix]^{-1}, matching bulk (b, k_q) with w3^{-k_q} * e_sub[b] == e_sub[a_fix]!
            S_full = mp.zeros(3 * d_sub, 3 * d_sub)
            max_res = mp.mpf(0)
            for a_fix in range(d_sub):
                lam_tot = e_sub[a_fix]
                # Find matching (b, k_q) pairs in bulk under M(qC) tensor W_r(C)^-1:
                bk_pairs = []
                for b in range(d_sub):
                    for k_q in range(3):
                        if abs((w3 ** ((-k_q) % 3)) * e_sub[b] - lam_tot) < mp.mpf(10) ** (-40):
                            bk_pairs.append((b, k_q))
                assert len(bk_pairs) == d_sub
                n_b = 71 * d_sub
                Lff = mp.eye(3) * mp.mpf(6)
                Lfb = mp.zeros(3, n_b)
                Lbf = mp.zeros(n_b, 3)
                Lbb = mp.eye(n_b) * mp.mpf(6)

                # Fill blocks directly by matrix elements <row | Y_join | col>:
                # Row is either Fix(fi, a_fix) or Bulk(oi, b_idx) where (b, k_q) = bk_pairs[b_idx]
                for name, perm in y1_q216:
                    Wm_d = Wd[name]
                    # Fix rows:
                    for fi, u in enumerate(fix_q216):
                        v = perm[u]
                        is_f, id2, t2 = v_info[v]
                        if is_f:
                            Lff[fi, id2] -= Wm_d[a_fix, a_fix]
                        else:
                            for bi, (b, k_q) in enumerate(bk_pairs):
                                c_col = (w3 ** (k_q * t2)) * inv_rt3
                                Lfb[fi, id2 * d_sub + bi] -= Wm_d[a_fix, b] * c_col
                    # Bulk rows: sum over t1 = 0..2 with conj(w3^{k1 * t1}) * inv_rt3:
                    for oi, orb in enumerate(orbits):
                        for t1, u in enumerate(orb):
                            v = perm[u]
                            is_f, id2, t2 = v_info[v]
                            for bi1, (b1, k1) in enumerate(bk_pairs):
                                c_row = (w3 ** ((-k1 * t1) % 3)) * inv_rt3
                                row_i = oi * d_sub + bi1
                                if is_f:
                                    Lbf[row_i, id2] -= c_row * Wm_d[b1, a_fix]
                                else:
                                    for bi2, (b2, k2) in enumerate(bk_pairs):
                                        c_col = (w3 ** (k2 * t2)) * inv_rt3
                                        Lbb[row_i, id2 * d_sub + bi2] -= c_row * c_col * Wm_d[b1, b2]

                X = solve_complex_flint(Lbb, Lbf)
                res = mp.norm(Lbb * X - Lbf)
                if res > max_res:
                    max_res = res
                S_blk = Lff - Lfb * X
                # Place S_blk into S_full at (fi * d_sub + a_fix, fj * d_sub + a_fix):
                for fi in range(3):
                    for fj in range(3):
                        S_full[fi * d_sub + a_fix, fj * d_sub + a_fix] = S_blk[fi, fj]

            # Transform back from Q_sub eigenbasis to V_sub standard basis:
            T_back = mp.zeros(3 * d_sub, 3 * d_sub)
            for fi in range(3):
                for i in range(d_sub):
                    for j in range(d_sub):
                        T_back[fi * d_sub + i, fi * d_sub + j] = Q_sub[i, j]
            S_std = T_back * S_full * T_back.T.conjugate()
            return S_std, max_res

        S_plus, res_p = solve_sector_schur(Wp, Qp, ep, False)
        S_minus, res_m = solve_sector_schur(Wm, Qm, em, True)
        assert res_p < mp.mpf(10) ** (-42) and res_m < mp.mpf(10) ** (-42)

        # Reassemble full 15x15 S_join(r) in standard |Fix(C)> tensor |x in F_5> basis:
        S_15_u5 = mp.zeros(15, 15)
        for fi in range(3):
            for fj in range(3):
                for i in range(3):
                    for j in range(3):
                        S_15_u5[fi * 5 + i, fj * 5 + j] = S_plus[fi * 3 + i, fj * 3 + j]
                for i in range(2):
                    for j in range(2):
                        S_15_u5[fi * 5 + 3 + i, fj * 5 + 3 + j] = S_minus[fi * 2 + i, fj * 2 + j]
        T_u5 = mp.zeros(15, 15)
        for fi in range(3):
            for i in range(5):
                for j in range(5):
                    T_u5[fi * 5 + i, fi * 5 + j] = U5[i, j]
        S_15 = T_u5 * S_15_u5 * T_u5.T
        return S_15, S_plus, S_minus, max(res_p, res_m)

    S1, S1p, S1m, res1 = build_and_solve_schur_15(1)
    S4, S4p, S4m, res4 = build_and_solve_schur_15(4)
    S2, S2p, S2m, res2 = build_and_solve_schur_15(2)

    # Build 15x15 P_anti_mat = P_3 tensor W_1(S) and P_lin_mat = P_3 tensor W_1(P_sl):
    p3_idx = [fix_q216.index(qP[v]) for v in fix_q216]
    WS1 = mp.matrix(5, 5)
    WP1 = mp.matrix(5, 5)
    for i in range(5):
        for j in range(5):
            WS1[i, j] = z5_to_mpc(weil_by_r[1]["S"][i][j])
            WP1[i, j] = z5_to_mpc(weil_by_r[1]["P_sl"][i][j])
    P15_anti = mp.zeros(15, 15)
    P15_lin = mp.zeros(15, 15)
    for fi in range(3):
        fj = p3_idx[fi]
        for i in range(5):
            for j in range(5):
                P15_anti[fi * 5 + i, fj * 5 + j] = WS1[i, j]
                P15_lin[fi * 5 + i, fj * 5 + j] = WP1[i, j]
    P15_anti_inv = P15_anti.T.conjugate()
    P15_lin_inv = P15_lin.T.conjugate()
    assert mp.norm(P15_anti * P15_anti_inv - mp.eye(15)) < mp.mpf(10) ** (-44)
    assert mp.norm(P15_lin * P15_lin_inv - mp.eye(15)) < mp.mpf(10) ** (-44)

    # Check BOTH Schur-level intertwining identities at fixed r=1 to > 42 digits:
    # (1) Anti-unitary: P15_anti * conj(S1) * P15_anti^-1 == S1^dagger
    anti_schur_err = mp.norm(P15_anti * S1.conjugate() * P15_anti_inv - S1.T.conjugate())
    assert anti_schur_err < mp.mpf(10) ** (-42)
    # (2) Linear unitary: P15_lin * S1 * P15_lin^-1 == S1^dagger (forces P15_lin H1 P15_lin^-1 == -H1 => Tr(H1^3) == 0!)
    lin_schur_err = mp.norm(P15_lin * S1 * P15_lin_inv - S1.T.conjugate())
    assert lin_schur_err < mp.mpf(10) ** (-42)

    # Compute exact Hermitian skew-part H_skew(r) = (S_r - S_r^dagger) / (2i) and its traces Tr(H_skew^2), Tr(H_skew^3)!
    def skew_stats(S_mat):
        H_sk = (S_mat - S_mat.T.conjugate()) / mp.mpc(0, 2)
        H_sk3 = H_sk * H_sk * H_sk
        tr3 = sum(H_sk3[i, i] for i in range(H_sk.rows))
        tr2 = sum((H_sk * H_sk)[i, i] for i in range(H_sk.rows))
        return H_sk, mp.re(tr2), mp.re(tr3), abs(mp.im(tr3))

    H1, tr2_1, tr3_1, im3_1 = skew_stats(S1)
    H4, tr2_4, tr3_4, im3_4 = skew_stats(S4)
    H2, tr2_2, tr3_2, im3_2 = skew_stats(S2)
    assert im3_1 < mp.mpf(10) ** (-42) and im3_4 < mp.mpf(10) ** (-42)
    # Because linear P15_lin anti-commutes with H1, Tr(H_skew(r)^3) == 0 for EVERY r in {1, 2, 4}!
    lin_h1_anti_err = mp.norm(P15_lin * H1 * P15_lin_inv + H1)
    assert lin_h1_anti_err < mp.mpf(10) ** (-42)
    assert abs(tr3_1) < mp.mpf(10) ** (-42) and abs(tr3_4) < mp.mpf(10) ** (-42) and abs(tr3_2) < mp.mpf(10) ** (-42)
    # Verify anti-unitary P15_anti commutes with H1: P15_anti * conj(H1) * P15_anti^-1 == +H1!
    anti_h1_err = mp.norm(P15_anti * H1.conjugate() * P15_anti_inv - H1)
    assert anti_h1_err < mp.mpf(10) ** (-42)
    tr3_sum_14 = abs(tr3_1) + abs(tr3_4)

    # Guardrail #3: Unitary basis-scrambling invariance U_3 x U_5 via exact Cayley transform (I - i A)(I + i A)^-1!
    def cayley_unitary(A_herm):
        d = A_herm.rows
        I_d = mp.eye(d)
        return (I_d - mp.mpc(0, 1) * A_herm) * solve_complex_flint(I_d + mp.mpc(0, 1) * A_herm, I_d)

    A3 = mp.matrix([
        [mp.mpf(1), mp.mpc(2, 1), mp.mpc(-1, 3)],
        [mp.mpc(2, -1), mp.mpf(-2), mp.mpc(1, -2)],
        [mp.mpc(-1, -3), mp.mpc(1, 2), mp.mpf(3)],
    ]) / mp.mpf(5)
    A5 = mp.zeros(5, 5)
    for i in range(5):
        A5[i, i] = mp.mpf(i - 2) / mp.mpf(4)
        for j in range(i + 1, 5):
            A5[i, j] = mp.mpc(i + 1, j - i) / mp.mpf(7)
            A5[j, i] = mp.conj(A5[i, j])
    U3 = cayley_unitary(A3)
    U5_sc = cayley_unitary(A5)
    U15 = mp.zeros(15, 15)
    for fi in range(3):
        for fj in range(3):
            for i in range(5):
                for j in range(5):
                    U15[fi * 5 + i, fj * 5 + j] = U3[fi, fj] * U5_sc[i, j]
    S1_scr = U15 * S1 * U15.T.conjugate()
    _, tr2_scr, tr3_scr, _ = skew_stats(S1_scr)
    scram_err = max(abs(tr2_scr - tr2_1), abs(tr3_scr - tr3_1))
    assert scram_err < mp.mpf(10) ** (-40)

    # 3. Exact explicit 6x6 matrix verification for Q_216 x Q0008 Kramers doublet (S_spin = Sy1 tensor T_3):
    Sy1_q216 = solve_schur_flint(q216, [m for _, m in y1_q216], fix_q216, 6)
    p3_mat = flint.fmpq_mat(3, 3, [1 if j == p3_idx[i] else 0 for i in range(3) for j in range(3)])
    p3_inv = p3_mat.inv()
    p3_conj_ok = ((p3_mat * Sy1_q216 * p3_inv) == Sy1_q216.transpose())
    assert p3_conj_ok
    # Build explicit 6x6 mpmath matrices S_spin = Sy1 tensor diag(1, -1), H_spin = (S_spin - S_spin^dag)/(2i),
    # and P_J = P3 tensor (i sigma_2) (acting anti-unitarily as P_J * conj(X) * P_J^-1):
    Sy1_mp = mp.matrix(3, 3)
    for i in range(3):
        for j in range(3):
            Sy1_mp[i, j] = mp.mpf(int(Sy1_q216[i, j].p)) / mp.mpf(int(Sy1_q216[i, j].q))
    T3_mp = mp.matrix([[mp.mpf(1), mp.mpf(0)], [mp.mpf(0), mp.mpf(-1)]])
    isig2_mp = mp.matrix([[mp.mpf(0), mp.mpf(1)], [mp.mpf(-1), mp.mpf(0)]])  # i * sigma_2 = [[0, 1], [-1, 0]]
    S_spin = mp.zeros(6, 6)
    P_J = mp.zeros(6, 6)
    for i in range(3):
        for j in range(3):
            p3_ij = mp.mpf(1) if (j == p3_idx[i]) else mp.mpf(0)
            for a in range(2):
                for b in range(2):
                    S_spin[2 * i + a, 2 * j + b] = Sy1_mp[i, j] * T3_mp[a, b]
                    P_J[2 * i + a, 2 * j + b] = p3_ij * isig2_mp[a, b]
    H_spin = (S_spin - S_spin.T.conjugate()) / mp.mpc(0, 2)
    P_J_inv = P_J.T.conjugate()
    assert mp.norm(P_J * P_J_inv - mp.eye(6)) < mp.mpf(10) ** (-44)
    # Check explicit 6x6 anti-commutation P_J * conj(H_spin) * P_J^-1 == -H_spin and Tr(H_spin^3) == 0:
    pj_anti_err = mp.norm(P_J * H_spin.conjugate() * P_J_inv + H_spin)
    assert pj_anti_err < mp.mpf(10) ** (-44)
    H_spin3 = H_spin * H_spin * H_spin
    tr_spin3 = abs(sum(H_spin3[i, i] for i in range(6)))
    assert tr_spin3 < mp.mpf(10) ** (-44)
    pj_anticomm_ok = bool(pj_anti_err < mp.mpf(10) ** (-44))

    # Also check O_27 exact symmetry (0 skew):
    Sy1_o27 = solve_schur_flint(o27, [m for _, m in y1_o27], fix_o27, 6)
    o27_sym_ok = (Sy1_o27 == Sy1_o27.transpose())
    assert o27_sym_ok

    return {
        "operator_level_Q_zeta5": m1_results,
        "schur_15x15_r1_vs_r4": {
            "max_solve_residual_neglog10": min(neg_log10_floor(res1), neg_log10_floor(res4)),
            "anti_unitary_schur_err_neglog10": neg_log10_floor(anti_schur_err),
            "linear_schur_err_neglog10": neg_log10_floor(lin_schur_err),
            "anti_unitary_commutes_H_skew_neglog10": neg_log10_floor(anti_h1_err),
            "tr_H_skew_sq_r1_scaled_1e6": mpf_scaled_int(tr2_1, 6),
            "tr_H_skew_sq_r2_scaled_1e6": mpf_scaled_int(tr2_2, 6),
            "tr_H_skew_cb_r1_scaled_1e6": mpf_scaled_int(tr3_1, 6),
            "tr_H_skew_cb_r4_scaled_1e6": mpf_scaled_int(tr3_4, 6),
            "tr_H_skew_cb_r2_scaled_1e6": mpf_scaled_int(tr3_2, 6),
            "tr_cb_r1_plus_r4_neglog10": neg_log10_floor(tr3_sum_14),
            "unitary_U3xU5_scrambling_err_neglog10": neg_log10_floor(scram_err),
        },
        "kramers_spinor_Y1_tensor_T3": {
            "P3_Sy1_P3inv_equals_Sy1T": p3_conj_ok,
            "P_tensor_J_anticommutes_with_H_spin": pj_anticomm_ok,
            "P_tensor_J_anticomm_err_neglog10": neg_log10_floor(pj_anti_err),
            "tr_H_spin_cubed_neglog10": neg_log10_floor(tr_spin3),
            "flat_o27_Sy1_symmetric": o27_sym_ok,
        },
    }


# ---------------------------------------------------------------------------
# M2: Multi-Step Resolvent & Schur Spectral Ceiling Across O_27, O_81, Q_216
# ---------------------------------------------------------------------------

def solve_schur_flint(graph: Dict[str, Any], move_list: List[List[int]], fix_c: List[int], z: int):
    m = graph["m"]
    fix_set = set(fix_c)
    bulk = [i for i in range(m) if i not in fix_set]
    fpos = {v: i for i, v in enumerate(fix_c)}
    bpos = {v: i for i, v in enumerate(bulk)}
    nf = len(fix_c)
    nb = len(bulk)
    ff = [[0] * nf for _ in range(nf)]
    fb = [[0] * nb for _ in range(nf)]
    bf = [[0] * nf for _ in range(nb)]
    bb = [[0] * nb for _ in range(nb)]
    for r in range(nf):
        ff[r][r] = z
    for r in range(nb):
        bb[r][r] = z
    for mv in move_list:
        for u in range(m):
            v = mv[u]
            if u in fpos:
                ru = fpos[u]
                if v in fpos:
                    ff[ru][fpos[v]] -= 1
                else:
                    fb[ru][bpos[v]] -= 1
            else:
                ru = bpos[u]
                if v in fpos:
                    bf[ru][fpos[v]] -= 1
                else:
                    bb[ru][bpos[v]] -= 1
    Lff = flint.fmpq_mat(nf, nf, [x for row in ff for x in row])
    Lfb = flint.fmpq_mat(nf, nb, [x for row in fb for x in row])
    Lbf = flint.fmpq_mat(nb, nf, [x for row in bf for x in row])
    Lbb = flint.fmpq_mat(nb, nb, [x for row in bb for x in row])
    return Lff - Lfb * Lbb.solve(Lbf)


def fmpq_to_frac(q) -> Fraction:
    return Fraction(int(q.p), int(q.q))


def mat3_sv_ratio_and_skew(S_mat) -> Dict[str, Any]:
    # Exact 3x3 circulant decomposition: row 0 = [c0, c1, c2]!
    c0 = fmpq_to_frac(S_mat[0, 0])
    c1 = fmpq_to_frac(S_mat[0, 1])
    c2 = fmpq_to_frac(S_mat[0, 2])
    # Verify exact circulant structure:
    for i in range(3):
        assert fmpq_to_frac(S_mat[i, i]) == c0
        assert fmpq_to_frac(S_mat[i, (i + 1) % 3]) == c1
        assert fmpq_to_frac(S_mat[i, (i + 2) % 3]) == c2
    # Eigenvalues of 3x3 circulant [c0, c1, c2]:
    # lam_0 = c0 + c1 + c2
    # lam_1,2 = (c0 - (c1 + c2)/2) +- i * (sqrt(3)/2) * (c1 - c2)
    # Squared magnitudes are EXACT RATIONALS!
    lam0 = c0 + c1 + c2
    re1 = c0 - (c1 + c2) / 2
    skew_diff = abs(c1 - c2)
    abs_lam1_sq = re1 * re1 + Fraction(3, 4) * skew_diff * skew_diff
    abs_lam0_sq = lam0 * lam0
    # Condition ratio kappa^2 = max(|lam|^2) / min(|lam|^2) (exact rational when lam0 > 0; at z=6, lam0 == 0!)
    if lam0 == 0:
        # On orthogonal complement of (1,1,1), both nonzero eigenvalues have equal magnitude |lam_1| == |lam_2| -> kappa_perp == 1!
        kappa_sq_num = 1
        kappa_sq_den = 1
        kappa_scaled = 1000000
    else:
        hi = max(abs_lam0_sq, abs_lam1_sq)
        lo = min(abs_lam0_sq, abs_lam1_sq)
        ksq = hi / lo
        kappa_sq_num = ksq.numerator
        kappa_sq_den = ksq.denominator
        mp.mp.dps = 40
        kappa_scaled = mpf_scaled_int(mp.sqrt(mp.mpf(hi.numerator) / mp.mpf(hi.denominator) / (mp.mpf(lo.numerator) / mp.mpf(lo.denominator))), 6)

    mp.mp.dps = 40
    skew_ratio_scaled = mpf_scaled_int(
        (mp.sqrt(mp.mpf(3)) / 2) * (mp.mpf(skew_diff.numerator) / mp.mpf(skew_diff.denominator)) / abs(mp.mpf(re1.numerator) / mp.mpf(re1.denominator)),
        6,
    ) if re1 != 0 else 0

    return {
        "c0": [c0.numerator, c0.denominator],
        "c1": [c1.numerator, c1.denominator],
        "c2": [c2.numerator, c2.denominator],
        "lam0": [lam0.numerator, lam0.denominator],
        "abs_lam1_sq": [abs_lam1_sq.numerator, abs_lam1_sq.denominator],
        "skew_abs_c1_minus_c2": [skew_diff.numerator, skew_diff.denominator],
        "kappa_sq_rational": [kappa_sq_num, kappa_sq_den],
        "kappa_scaled_1e6": kappa_scaled,
        "skew_over_re_scaled_1e6": skew_ratio_scaled,
    }


def run_m2_scale_ceiling(o27, o81, q216) -> Dict[str, Any]:
    z_values = [6, 7, 8, 9, 10, 12]
    levels = [("O_27", o27), ("O_81", o81), ("Q_216", q216)]
    table = {}
    max_kappa_all = 0
    for lname, g in levels:
        m_w6, y1_pairs, fix_c = make_w6_and_y1_moves(g)
        m_y1 = [p for _, p in y1_pairs]
        rows = []
        for z in z_values:
            sw6 = solve_schur_flint(g, m_w6, fix_c, z)
            sy1 = solve_schur_flint(g, m_y1, fix_c, z)
            st_w6 = mat3_sv_ratio_and_skew(sw6)
            st_y1 = mat3_sv_ratio_and_skew(sy1)
            assert st_w6["skew_abs_c1_minus_c2"][0] == 0
            if lname in ("O_27", "O_81"):
                assert st_y1["skew_abs_c1_minus_c2"][0] == 0
            else:
                assert st_y1["skew_abs_c1_minus_c2"][0] > 0
            assert st_w6["kappa_scaled_1e6"] < 12000000
            assert st_y1["kappa_scaled_1e6"] < 12000000
            max_kappa_all = max(max_kappa_all, st_w6["kappa_scaled_1e6"], st_y1["kappa_scaled_1e6"])
            rows.append({"z": z, "W6": st_w6, "Y1": st_y1})

        # Normalized boundary transfer operator T = I - Sigma_DN(6I - W_6) / 6:
        # On 3x3 circulant with lam0(Sigma) = 0, T has eigenvalues 1 and lambda_sub = 1 - lam1(Sigma)/6 in (0, 1)!
        sw6_6 = solve_schur_flint(g, m_w6, fix_c, 6)
        st6 = mat3_sv_ratio_and_skew(sw6_6)
        c0 = Fraction(*st6["c0"])
        c1 = Fraction(*st6["c1"])
        lam1_sig = c0 - c1  # since c1 == c2 and c0 + 2 c1 == 0 => lam1 = 3/2 * c0
        lam_sub = Fraction(1) - lam1_sig / 6
        assert Fraction(0) < lam_sub < Fraction(1)
        k_steps = []
        for k in range(1, 9):
            p_k = lam_sub ** k
            inv_pk = Fraction(1) / p_k
            k_steps.append({
                "k": k,
                "lambda_sub_pow_k": [p_k.numerator, p_k.denominator],
                "ratio_1_over_lam_k_scaled_1e6": mpf_scaled_int(mp.mpf(inv_pk.numerator) / mp.mpf(inv_pk.denominator), 6),
            })

        table[lname] = {
            "vertex_count": g["m"],
            "z_sweep": rows,
            "transfer_lambda_sub": [lam_sub.numerator, lam_sub.denominator],
            "k_step_transfer": k_steps,
        }

    return {"max_kappa_all_z_ge_6_scaled_1e6": max_kappa_all, "levels": table}


# ---------------------------------------------------------------------------
# M3: Class-Wide Monotonic Modular Potential Obstruction on SL(2, Z) \ H
# ---------------------------------------------------------------------------

def eta_abs_sq(tau):
    # Dedekind eta(tau) = q^(1/24) prod_{n>=1} (1 - q^n), q = exp(2 pi i tau)
    q = mp.exp(2 * mp.pi * mp.mpc(0, 1) * tau)
    prod = mp.mpc(1)
    qn = q
    for _ in range(1, 80):
        prod *= (1 - qn)
        qn *= q
        if abs(qn) < mp.mpf(10) ** (-55):
            break
    val = mp.exp(mp.pi * mp.mpc(0, 1) * tau / 12) * prod
    return abs(val) ** 2


def F_1loop(tau):
    y = mp.im(tau)
    return -mp.log(mp.sqrt(y) * eta_abs_sq(tau))


def E_star(tau, s: int):
    # Completed non-holomorphic Eisenstein series E*(tau, s) = pi^-s Gamma(s) zeta(2s) E(tau, s)
    # = (1/2) pi^-s Gamma(s) sum_{(m,n) != (0,0)} y^s / |m tau + n|^(2s)
    # Using exact Chowla-Selberg Fourier expansion (converges exponentially fast to > 50 digits for y >= 1/2!):
    # E*(tau, s) = pi^-s Gamma(s) zeta(2s) y^s + pi^(s-1) Gamma(1-s)? No:
    # E*(tau, s) = xi(2s) y^s + xi(2s - 1) y^(1-s) + 2 sqrt(y) sum_{n>=1} sigma_{1-2s}(n) n^(s - 1/2) K_{s - 1/2}(2 pi n y) * 2 cos(2 pi n x)
    # where xi(u) = pi^(-u/2) Gamma(u/2) zeta(u) satisfies xi(u) = xi(1 - u)!
    # Check exact factor: for s = 2: xi(4) = pi^-2 Gamma(2) zeta(4) = pi^2 / 90; xi(3) = pi^(-3/2) Gamma(3/2) zeta(3) = zeta(3) / (2 pi).
    # For half-integer Bessel K_{s-1/2}(z):
    #   K_{3/2}(z) = sqrt(pi / (2z)) e^-z (1 + 1/z)
    #   K_{5/2}(z) = sqrt(pi / (2z)) e^-z (1 + 3/z + 3/z^2)
    x = mp.re(tau)
    y = mp.im(tau)
    u1 = mp.mpf(2 * s)
    u2 = mp.mpf(2 * s - 1)
    xi1 = (mp.pi ** (-u1 / 2)) * mp.gamma(u1 / 2) * mp.zeta(u1)
    xi2 = (mp.pi ** (-u2 / 2)) * mp.gamma(u2 / 2) * mp.zeta(u2)
    total = xi1 * (y ** s) + xi2 * (y ** (1 - s))
    twopi = 2 * mp.pi
    for n in range(1, 35):
        z = twopi * n * y
        if z > 130:
            break
        # Divisor sum sigma_{1-2s}(n) = sum_{d|n} d^(1-2s)
        sig = mp.mpf(0)
        for d in range(1, n + 1):
            if n % d == 0:
                sig += mp.mpf(d) ** (1 - 2 * s)
        bess = mp.besselk(mp.mpf(s) - mp.mpf(1) / 2, z)
        term = 4 * mp.sqrt(y) * sig * (mp.mpf(n) ** (mp.mpf(s) - mp.mpf(1) / 2)) * bess * mp.cos(twopi * n * x)
        total += term
    return total


def run_m3_modular_obstruction() -> Dict[str, Any]:
    mp.mp.dps = 50
    # Sanity-check exact SL(2, Z) invariance S: tau -> -1/tau on F_1loop, E*(tau, 2), E*(tau, 3) at generic tau0:
    tau0 = mp.mpc(mp.mpf(3) / 10, mp.mpf(13) / 10)
    tau0_S = -mp.mpf(1) / tau0
    s_inv_f = abs(F_1loop(tau0) - F_1loop(tau0_S))
    s_inv_e2 = abs(E_star(tau0, 2) - E_star(tau0_S, 2))
    s_inv_e3 = abs(E_star(tau0, 3) - E_star(tau0_S, 3))
    assert s_inv_f < mp.mpf(10) ** (-44)
    assert s_inv_e2 < mp.mpf(10) ** (-44)
    assert s_inv_e3 < mp.mpf(10) ** (-44)

    combos = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 1, 1)]
    heights = [Fraction(1, 1), Fraction(3, 2), Fraction(2, 1), Fraction(3, 1)]
    h_step = mp.mpf(10) ** (-12)

    def eval_V(a, b, c, x, y):
        t = mp.mpc(x, y)
        val = mp.mpf(0)
        if a:
            val += a * F_1loop(t)
        if b:
            val += b * E_star(t, 2)
        if c:
            val += c * E_star(t, 3)
        return val

    combo_rows = []
    all_x0_ridge = True
    all_xhalf_valley = True
    all_dVdy_pos_ge_3half = True
    min_dVdx_neglog10 = 999
    for a, b, c in combos:
        pts = []
        for y_fr in heights:
            y = mp.mpf(y_fr.numerator) / mp.mpf(y_fr.denominator)
            for x_name, x in (("0", mp.mpf(0)), ("1/2", mp.mpf(1) / 2)):
                v0 = eval_V(a, b, c, x, y)
                vx_p = eval_V(a, b, c, x + h_step, y)
                vx_m = eval_V(a, b, c, x - h_step, y)
                vy_p = eval_V(a, b, c, x, y + h_step)
                vy_m = eval_V(a, b, c, x, y - h_step)
                dVdx = (vx_p - vx_m) / (2 * h_step)
                dVdy = (vy_p - vy_m) / (2 * h_step)
                d2Vdx2 = (vx_p - 2 * v0 + vx_m) / (h_step * h_step)
                nl_x = neg_log10_floor(dVdx)
                if nl_x < min_dVdx_neglog10:
                    min_dVdx_neglog10 = nl_x
                assert abs(dVdx) < mp.mpf(10) ** (-35)
                if x_name == "0":
                    if not (d2Vdx2 < 0):
                        all_x0_ridge = False
                else:
                    if not (d2Vdx2 > 0):
                        all_xhalf_valley = False
                if y_fr >= Fraction(3, 2):
                    if not (dVdy > 0):
                        all_dVdy_pos_ge_3half = False
                pts.append({
                    "x": x_name,
                    "y": [y_fr.numerator, y_fr.denominator],
                    "dVdy_pos": bool(dVdy > 0),
                    "d2Vdx2_sign": 1 if d2Vdx2 > 0 else -1,
                    "d2Vdx2_scaled_1e6": mpf_scaled_int(d2Vdx2, 6),
                })
        combo_rows.append({"abc": [a, b, c], "points": pts})

    assert all_x0_ridge and all_xhalf_valley and all_dVdy_pos_ge_3half

    # Inverse-balanced family S_gamma(tau) = F_1loop(tau) + gamma / E*(tau, 2) for gamma in {1, 2, 5, 10}:
    gammas = [1, 2, 5, 10]
    gamma_rows = []
    prev_y = mp.mpf(0)
    for gam in gammas:
        def eval_Sg(x, y):
            t = mp.mpc(x, y)
            return F_1loop(t) + mp.mpf(gam) / E_star(t, 2)

        def dSg_dy(x, y):
            return (eval_Sg(x, y + h_step) - eval_Sg(x, y - h_step)) / (2 * h_step)

        # Bisection along x = 1/2 in [0.9, 10.0]:
        lo = mp.mpf(9) / 10
        hi = mp.mpf(10)
        assert dSg_dy(mp.mpf(1) / 2, lo) < 0 and dSg_dy(mp.mpf(1) / 2, hi) > 0
        for _ in range(110):
            mid = (lo + hi) / 2
            if dSg_dy(mp.mpf(1) / 2, mid) < 0:
                lo = mid
            else:
                hi = mid
        y_star = (lo + hi) / 2
        assert y_star > prev_y
        prev_y = y_star

        # Check 2D Hessian at (1/2, y_star) vs (0, y_star):
        v_half = eval_Sg(mp.mpf(1) / 2, y_star)
        d2x_half = (eval_Sg(mp.mpf(1) / 2 + h_step, y_star) - 2 * v_half + eval_Sg(mp.mpf(1) / 2 - h_step, y_star)) / (h_step ** 2)
        d2y_half = (eval_Sg(mp.mpf(1) / 2, y_star + h_step) - 2 * v_half + eval_Sg(mp.mpf(1) / 2, y_star - h_step)) / (h_step ** 2)
        v_zero = eval_Sg(mp.mpf(0), y_star)
        d2x_zero = (eval_Sg(h_step, y_star) - 2 * v_zero + eval_Sg(-h_step, y_star)) / (h_step ** 2)
        assert d2x_half > 0 and d2y_half > 0 and d2x_zero < 0

        gamma_rows.append({
            "gamma": gam,
            "y_star_half_scaled_1e6": mpf_scaled_int(y_star, 6),
            "stable_2D_at_half": True,
            "ridge_at_zero": True,
        })

    return {
        "S_invariance_neglog10": {
            "F_1loop": neg_log10_floor(s_inv_f),
            "E_star_2": neg_log10_floor(s_inv_e2),
            "E_star_3": neg_log10_floor(s_inv_e3),
        },
        "all_5_combos_x0_ridge": all_x0_ridge,
        "all_5_combos_xhalf_valley": all_xhalf_valley,
        "all_5_combos_dVdy_pos_y_ge_3half": all_dVdy_pos_ge_3half,
        "min_dVdx_zero_neglog10": min_dVdx_neglog10,
        "combo_audit": combo_rows,
        "inverse_balanced_gamma": gamma_rows,
    }


def main() -> int:
    check_ast_hygiene(SCRIPT_PATH)
    o27 = build_markoff_orbit(27)
    o81 = build_markoff_orbit(81)
    q216 = build_q216()

    m1 = run_m1_joined_mirror(q216, o27)
    m2 = run_m2_scale_ceiling(o27, o81, q216)
    m3 = run_m3_modular_obstruction()

    out_obj = {"M1_joined_mirror": m1, "M2_scale_ceiling": m2, "M3_modular_obstruction": m3}
    OUT_JSON_PATH.write_text(json.dumps(out_obj, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    g_ys = [r["y_star_half_scaled_1e6"] for r in m3["inverse_balanced_gamma"]]
    lines = [
        f"DECISIVE: M1 Q_216xWeil(5,r) P_lin(P_sl)=dag & P_anti(S*K)=dag exact all 4 r, schur err<1e-{m1['schur_15x15_r1_vs_r4']['linear_schur_err_neglog10']}, Tr(H_skew^3)=0 err<1e-{m1['schur_15x15_r1_vs_r4']['tr_cb_r1_plus_r4_neglog10']}",
        f"DECISIVE: M2 O_27 O_81 Q_216 z in {{6,7,8,9,10,12}} max_kappa_1e6={m2['max_kappa_all_z_ge_6_scaled_1e6']} (<12000000), flat skew=0, Q_216 skew>0",
        f"DECISIVE: M3 5 SL(2,Z) combos x=0 ridge x=1/2 valley all hold; S_gamma y*_1e6={g_ys} strictly monotone on x=1/2",
    ]
    txt = "\n".join(lines) + "\n"
    OUT_TXT_PATH.write_text(txt, encoding="utf-8")
    sys.stdout.write(txt)
    return 0


if __name__ == "__main__":
    sys.exit(main())
