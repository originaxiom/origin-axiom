#!/usr/bin/env python3
"""Card AGY-C86 Producer (Pure-Listening Stage 1, 0 of 19):
Composite Curved-Base x Weil-5 Pure Operator Anatomy on B_{0, 1}^act (x) Weil(5, r):
1. E1: Exact cyclotomic Q(zeta_15) construction of Weil(5, r) = W_+^(3) (+) W_-^(2) (r in {1, 2, 3, 4})
   and its joint SL(2, Z) tensor action with curved mod-243 block B_{0, 1}^act ([26, 23, 23] over Q_216 = O_243 / K_27)
   versus flat O_27: tests group-ring halving of W_{6, tot} and extracts exact rational/quadratic traces and
   characteristic polynomials of directed walk-holonomy grammians H_1, H_2 and skew-commutator
   K_skew = (2 omega + 1)[H_1, H_2] across [72, 72, 72] (even parity P_inv = +1) and [46, 49, 49] (odd parity P_inv = -1).
2. E2: Exact sl_5 Weyl displacement basis {D(a, b) : (a, b) in F_5^2 minus {(0, 0)}} (24 operators), its Ad(P_inv)
   12_even (8 + 3 + 1) (+) 12_odd (6 + 6) decomposition, transitive SL(2, F_5) 24-orbit, unique LR-fixed
   antipodal-pair order-5 line {(a, 3a) : a in F_5^x} (4 points), and C_{5, r} sector decomposition.
3. E3: Inequivalent Weil classes r in {1, 4} (G_r = -sqrt(5)) vs r in {2, 3} (G_r = +sqrt(5)) under
   Gal(Q(zeta_15)/Q(omega)) (zeta_5 -> zeta_5^2), B1955's class signature tr(rho_r(L^2)) / (tr rho_r(L))^2,
   exterior-algebra Lambda^even(Weil(5, r)) (dim 16 = 1 + 10 + 5) traces, and double-tick LR invariants.
4. E4: Multi-sector U(d_q)^3 basis-scrambling invariance (< 10^(-60)) across 1 Householder + 5 seeded Haar
   pairwise-distinct unitary triples on [72, 72, 72] and [46, 49, 49].

Standalone execution: python3 <path> [optional_output_json]
Zero Standard Model scaffolding, zero float/complex literals, strictly 0 of 19.
"""

import ast
from collections import deque
import json
import pathlib
import random
import sys

import flint
import mpmath as mp
import numpy as np
import scipy.linalg as sla
import sympy as sp


Z3_EIS = ((1, 0), (0, 1), (-1, -1))


def verify_ast_no_floats():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Disallowed float/complex literal in AST")


def _comp(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def _invp(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def _ppow(p, e):
    res = tuple(range(len(p)))
    base = p if e >= 0 else _invp(p)
    rem = abs(e)
    while rem:
        if rem & 1:
            res = _comp(res, base)
        base = _comp(base, base)
        rem >>= 1
    return res


def _comm(a, b):
    return _comp(a, _comp(b, _comp(_invp(a), _invp(b))))


def _build_cusp_orbit(mod):
    seed = (3 % mod, 3 % mod, 3 % mod)
    pts = [seed]
    idx = {seed: 0}
    dq = deque([seed])
    while dq:
        x, y, z = dq.popleft()
        for w in (
            (x, z, (x * z - y) % mod),
            (z, y, (y * z - x) % mod),
            (x, (x * y - z) % mod, y),
            ((x * y - z) % mod, y, x),
        ):
            if w not in idx:
                idx[w] = len(pts)
                pts.append(w)
                dq.append(w)
    pts.sort()
    idx = {w: i for i, w in enumerate(pts)}
    perms = {
        "L": tuple(idx[(x, z, (x * z - y) % mod)] for (x, y, z) in pts),
        "R": tuple(idx[(z, y, (y * z - x) % mod)] for (x, y, z) in pts),
        "Linv": tuple(idx[(x, (x * y - z) % mod, y)] for (x, y, z) in pts),
        "Rinv": tuple(idx[((x * y - z) % mod, y, x)] for (x, y, z) in pts),
        "X": tuple(idx[(y, (y * z - x) % mod, z)] for (x, y, z) in pts),
        "Xinv": tuple(idx[((x * z - y) % mod, x, z)] for (x, y, z) in pts),
        "C": tuple(idx[(y, z, x)] for (x, y, z) in pts),
        "sigma": tuple(idx[(y, x, (x * y - z) % mod)] for (x, y, z) in pts),
    }
    return pts, idx, perms


def build_q216_holonomy_table():
    pts3, idx3, P3 = _build_cusp_orbit(27)
    pts5, idx5, P5 = _build_cusp_orbit(243)
    _, _, P2 = _build_cusp_orbit(9)
    id2 = tuple(range(len(P2["L"])))
    ord_L9 = next(r for r in range(1, 25) if _ppow(P2["L"], r) == id2)

    i0_5, i1_5 = idx5[(3, 3, 3)], idx5[(3, 3, 6)]
    K_cusp5 = _comm(P5["Rinv"], P5["Linv"])
    L4_5 = _ppow(P5["L"], ord_L9)
    R4_5 = _ppow(P5["R"], ord_L9)
    comm_L4R4 = _comm(L4_5, R4_5)
    exp_kc = next(r for r in range(1, 10) if _ppow(K_cusp5, -r) == comm_L4R4)
    l4_ri4 = _comp(L4_5, _invp(R4_5))
    exp_lr = next(r for r in range(1, 28) if _comp(_ppow(K_cusp5, -exp_kc), _ppow(l4_ri4, r))[i0_5] == i0_5)
    Kp5 = _comp(_ppow(K_cusp5, -exp_kc), _ppow(l4_ri4, exp_lr))

    step_keys = ("L", "R", "Linv", "Rinv")
    inv_map = {"L": "Linv", "Linv": "L", "R": "Rinv", "Rinv": "R"}
    id3 = tuple(range(len(pts3)))
    words3 = {id3: ()}
    dq = deque([id3])
    sws = []
    while dq:
        u3 = dq.popleft()
        w = words3[u3]
        for k in step_keys:
            v3 = _comp(P3[k], u3)
            if v3 not in words3:
                words3[v3] = w + (k,)
                dq.append(v3)
            else:
                sws.append(w + (k,) + tuple(inv_map[x] for x in reversed(words3[v3])))

    def eval_pts(w, bp):
        cur = list(bp)
        for k in w:
            pk = P5[k]
            cur = [pk[x] for x in cur]
        return tuple(cur)

    def eval_full(w):
        res = tuple(range(len(pts5)))
        for k in w:
            res = _comp(P5[k], res)
        return res

    A_pair = {(i0_5, i1_5): ()}
    A_wg = []
    for sw in sws:
        p2 = eval_pts(sw, (i0_5, i1_5))
        if p2 not in A_pair:
            A_wg.append(sw)
            dq = deque(list(A_pair.items()))
            while dq:
                pu, wu = dq.popleft()
                for gw in A_wg:
                    pv = eval_pts(gw, pu)
                    if pv not in A_pair:
                        A_pair[pv] = wu + gw
                        dq.append((pv, wu + gw))

    A5_gens = [eval_full(w) for w in A_wg]
    id5 = tuple(range(len(pts5)))
    A243 = [id5]
    A243_s = {id5}
    dq = deque([id5])
    while dq:
        u = dq.popleft()
        for g in A5_gens:
            w = _comp(g, u)
            if w not in A243_s:
                A243_s.add(w)
                A243.append(w)
                dq.append(w)

    C5 = P5["C"]
    C5i = _invp(C5)
    comm_c = [_comp(C5, _comp(g, _comp(C5i, _invp(g)))) for g in A5_gens]
    K27 = {id5}
    dq = deque([id5])
    while dq:
        u = dq.popleft()
        for cg in comm_c:
            w = _comp(cg, u)
            if w not in K27:
                K27.add(w)
                dq.append(w)

    seen_k = set()
    A_qr = []
    for g in A243:
        if g not in seen_k:
            A_qr.append(g)
            for ke in K27:
                seen_k.add(_comp(g, ke))
    g2_A = next(g for g in A_qr if all(_comp(g, _invp(_ppow(Kp5, r))) not in K27 for r in range(3)))

    ab_lk = {}
    for bp in range(3):
        Kb = _ppow(Kp5, bp)
        for dp in range(3):
            Kbd = _comp(Kb, _ppow(g2_A, dp))
            for ap in range(3):
                KbdC = _comp(Kbd, _ppow(C5, ap))
                for ke in K27:
                    tot = _comp(ke, KbdC)
                    ab_lk[(tot[i0_5], tot[i1_5])] = (ap, bp, dp)

    i0_3 = idx3[(3, 3, 3)]
    proj5to3 = tuple(idx3[(x % 27, y % 27, z % 27)] for (x, y, z) in pts5)
    t3 = {i0_3: id5}
    dq = deque([i0_3])
    while dq:
        u3 = dq.popleft()
        pu = t3[u3]
        for k in step_keys:
            np_u = _comp(P5[k], pu)
            v3 = proj5to3[np_u[i0_5]]
            if v3 not in t3:
                t3[v3] = np_u
                dq.append(v3)
    t3_inv = {u3: _invp(pu) for u3, pu in t3.items()}

    ops = {
        "L": P5["L"], "R": P5["R"], "Linv": P5["Linv"], "Rinv": P5["Rinv"],
        "X": P5["X"], "Xinv": P5["Xinv"], "C": P5["C"], "sigma": P5["sigma"], "Kc": K_cusp5,
    }
    hol_72 = {}
    for ok, gp in ops.items():
        hl = []
        for uc in range(72):
            gt = _comp(gp, t3[uc])
            vr = proj5to3[gt[i0_5]]
            hol = _comp(t3_inv[vr], gt)
            hl.append((vr,) + ab_lk[(hol[i0_5], hol[i1_5])])
        hol_72[ok] = hl
    return hol_72


# ---------------------------------------------------------------------------
# Exact Q(omega, zeta_5) = Z[omega, zeta_5] / denom flint.fmpz_mat Algebra
# Element = (A, B) representing A + omega*B, where A, B are 4-tuples of
# flint.fmpz_mat representing M_0 + z*M_1 + z^2*M_2 + z^3*M_3 (z^4 = -1-z-z^2-z^3).
# ---------------------------------------------------------------------------

def z5_zero(n):
    z0 = flint.fmpz_mat(n, n)
    return (z0, z0, z0, z0)


def z5_eye(n):
    z0 = flint.fmpz_mat(n, n)
    eye = flint.fmpz_mat(n, n)
    for i in range(n):
        eye[i, i] = 1
    return (eye, z0, z0, z0)


def z5_add(X, Y):
    return (X[0] + Y[0], X[1] + Y[1], X[2] + Y[2], X[3] + Y[3])


def z5_sub(X, Y):
    return (X[0] - Y[0], X[1] - Y[1], X[2] - Y[2], X[3] - Y[3])


def z5_neg(X):
    return (-X[0], -X[1], -X[2], -X[3])


def z5_scale(X, s):
    si = int(s)
    return (X[0] * si, X[1] * si, X[2] * si, X[3] * si)


def z5_mul(X, Y):
    p0 = X[0] * Y[0]
    p1 = X[0] * Y[1] + X[1] * Y[0]
    p2 = X[0] * Y[2] + X[1] * Y[1] + X[2] * Y[0]
    p3 = X[0] * Y[3] + X[1] * Y[2] + X[2] * Y[1] + X[3] * Y[0]
    p4 = X[1] * Y[3] + X[2] * Y[2] + X[3] * Y[1]
    p5 = X[2] * Y[3] + X[3] * Y[2]
    p6 = X[3] * Y[3]
    return (p0 + p5 - p4, p1 + p6 - p4, p2 - p4, p3 - p4)


def z5_conj_T(X):
    m0t = X[0].transpose()
    m1t = X[1].transpose()
    m2t = X[2].transpose()
    m3t = X[3].transpose()
    return (m0t - m1t, -m1t, m3t - m1t, m2t - m1t)


def q15_eye(n):
    return (z5_eye(n), z5_zero(n))


def q15_add(X, Y):
    return (z5_add(X[0], Y[0]), z5_add(X[1], Y[1]))


def q15_sub(X, Y):
    return (z5_sub(X[0], Y[0]), z5_sub(X[1], Y[1]))


def q15_scale(X, s):
    return (z5_scale(X[0], s), z5_scale(X[1], s))


def q15_scale_w(X, r):
    r3 = r % 3
    if r3 == 0:
        return X
    if r3 == 1:
        return (z5_neg(X[1]), z5_sub(X[0], X[1]))
    return (z5_sub(X[1], X[0]), z5_neg(X[0]))


def q15_mul_i_sqrt3(X):
    w1 = q15_scale_w(X, 1)
    return q15_add(X, q15_add(w1, w1))


def q15_mul(X, Y):
    ac = z5_mul(X[0], Y[0])
    bd = z5_mul(X[1], Y[1])
    abcd = z5_mul(z5_add(X[0], X[1]), z5_add(Y[0], Y[1]))
    real_p = z5_sub(ac, bd)
    imag_p = z5_sub(abcd, z5_add(ac, z5_add(bd, bd)))
    return (real_p, imag_p)


def q15_conj_T(X):
    at = z5_conj_T(X[0])
    bt = z5_conj_T(X[1])
    return (z5_sub(at, bt), z5_neg(bt))


def q15_div_exact(M, d_int):
    di = int(d_int)

    def d_part(part):
        out = []
        for fm in part:
            q_fm = flint.fmpz_mat(fm.nrows(), fm.ncols(), [int(x) // di for x in fm.entries()])
            assert q_fm * di == fm
            out.append(q_fm)
        return tuple(out)

    return (d_part(M[0]), d_part(M[1]))


def q15_trace(X, n):
    """Return 8-tuple (a0, a1, a2, a3, b0, b1, b2, b3) in Z^8 of tr(X)."""
    out = []
    for part in (X[0], X[1]):
        for comp in part:
            out.append(sum(int(comp[i, i]) for i in range(n)))
    return tuple(out)


def z5_tuple_to_qsqrt5(tup4, denom):
    a0, a1, a2, a3 = tup4
    if a1 != 0 or a2 != a3:
        return None
    u_rat = sp.Rational(2 * a0 - a2, 2 * denom)
    v_rat = sp.Rational(-a2, 2 * denom)
    return (u_rat, v_rat)


# ---------------------------------------------------------------------------
# Build Weil(5, r) Matrices Scaled by 5 in Z[zeta_5]^(5x5) & Spinorial Lift
# ---------------------------------------------------------------------------

def build_weil5_ops(r_val):
    """Return exact SymPy matrices over Q[z]/<Phi_5> AND 5-scaled C-equivariant SL(2, Z) lift for Weil(5, r)."""
    z = sp.Symbol("z")
    phi5 = 1 + z + z ** 2 + z ** 3 + z ** 4
    G_r = sum(z ** ((-3 * r_val * b * b) % 5) for b in range(5))
    g_sq = sp.rem(sp.expand(G_r * G_r), phi5, z)
    assert g_sq == 5

    def red(expr):
        return sp.rem(sp.expand(expr), phi5, z)

    def mat_mul_5(A, B):
        return sp.Matrix(5, 5, lambda i, j: red(sum(A[i, k] * B[k, j] for k in range(5))))

    # L5 = rho_r([[1, 1], [0, 1]]), S5_s = 5 * rho_r([[0, 1], [-1, 0]]), Sinv5_s = 5 * rho_r([[0, -1], [1, 0]])
    L5 = sp.diag(*[red(z ** ((3 * r_val * j * j) % 5)) for j in range(5)])
    Linv5 = sp.diag(*[red(z ** ((-3 * r_val * j * j) % 5)) for j in range(5)])
    S5_s = sp.Matrix(5, 5, lambda a, c: red(G_r * (z ** ((r_val * a * c) % 5))))
    Sinv5_s = sp.Matrix(5, 5, lambda a, c: red(G_r * (z ** ((-r_val * a * c) % 5))))
    P_inv = mat_mul_5(S5_s, S5_s) / 25  # exact integer permutation j -> -j mod 5

    # Exact C-equivariant unipotent SL(2, Z) lift:
    # L_fib = [[1, 1], [0, 1]], R_fib = [[1, 0], [1, 1]], C_fib = L_fib^(-1) * S = [[-1, -1], [1, 0]] (C_fib^3 = +I_5)
    # X_fib = C_fib * L_fib * C_fib^(-1) = [[2, 1], [-1, 0]], satisfying C_fib*(L, X, R^(-1))*C_fib^(-1) == (X, R^(-1), L)
    # AND spinorial 2I cocycle X_fib * R_fib^(-1) == P_inv * C_fib (+C_fib on W_+^(3), -C_fib on W_-^(2))!
    C5_s = mat_mul_5(Linv5, Sinv5_s)
    C5_sq_s = mat_mul_5(C5_s, C5_s) / 5
    C5_cu = mat_mul_5(C5_sq_s, C5_s) / 25
    assert C5_cu == sp.eye(5)

    L_f_s = 5 * L5
    Linv_f_s = 5 * Linv5
    R_f_s = mat_mul_5(S5_s, mat_mul_5(Linv5, Sinv5_s)) / 5
    Rinv_f_s = mat_mul_5(S5_s, mat_mul_5(L5, Sinv5_s)) / 5
    X_f_s = mat_mul_5(C5_s, mat_mul_5(L_f_s, C5_sq_s)) / 25
    Xinv_f_s = mat_mul_5(C5_s, mat_mul_5(Linv_f_s, C5_sq_s)) / 25
    Kc_f_s = mat_mul_5(Rinv_f_s, mat_mul_5(Linv_f_s, mat_mul_5(R_f_s, L_f_s))) / 125

    assert mat_mul_5(R_f_s, Rinv_f_s) / 25 == sp.eye(5)
    assert mat_mul_5(L_f_s, Linv_f_s) / 25 == sp.eye(5)
    assert mat_mul_5(X_f_s, Xinv_f_s) / 25 == sp.eye(5)
    # Verify exact sign-free C-conjugation on all of C^5:
    assert mat_mul_5(C5_s, mat_mul_5(X_f_s, C5_sq_s)) / 25 == Rinv_f_s
    assert mat_mul_5(C5_s, mat_mul_5(Rinv_f_s, C5_sq_s)) / 25 == L_f_s
    # Verify spinorial 2I cocycle X_fib * R_fib^(-1) == P_inv * C_fib:
    assert mat_mul_5(X_f_s, Rinv_f_s) / 5 == mat_mul_5(P_inv, C5_s)

    fib_5s = {
        "L": L_f_s, "R": R_f_s, "Linv": Linv_f_s, "Rinv": Rinv_f_s,
        "X": X_f_s, "Xinv": Xinv_f_s, "C": C5_s, "sigma": S5_s, "Kc": Kc_f_s,
    }
    for k_name, mat_s in fib_5s.items():
        for i in range(5):
            for j in range(5):
                p_ij = sp.Poly(red(mat_s[i, j]), z, domain="QQ")
                assert all(c.q == 1 for c in p_ij.all_coeffs()), f"Non-integer in 5*rho({k_name})"

    return z, phi5, G_r, P_inv, L5, S5_s, fib_5s


def poly_z_to_coeffs4(expr, z):
    phi5 = 1 + z + z ** 2 + z ** 3 + z ** 4
    r = sp.rem(sp.expand(expr), phi5, z)
    p = sp.Poly(r, z, domain="ZZ")
    return tuple(int(p.nth(k)) for k in range(4))


def verify_sl2_f5_spinorial_cocycle_obstruction():
    """Verify over all 120 elements of SL(2, F_5) that every C-equivariant triple with X*R^(-1) == +C
    generates a subgroup of order <= 6, whereas faithful |<L, R>| == 120 lifts satisfy X*R^(-1) == -C."""
    f5 = range(5)
    sl2 = [(a, b, c, d) for a in f5 for b in f5 for c in f5 for d in f5 if (a * d - b * c) % 5 == 1]

    def mm2(A, B):
        return (
            (A[0] * B[0] + A[1] * B[2]) % 5,
            (A[0] * B[1] + A[1] * B[3]) % 5,
            (A[2] * B[0] + A[3] * B[2]) % 5,
            (A[2] * B[1] + A[3] * B[3]) % 5,
        )

    def inv2(A):
        return (A[3] % 5, (-A[1]) % 5, (-A[2]) % 5, A[0] % 5)

    i2 = (1, 0, 0, 1)
    mi2 = (4, 0, 0, 4)
    c_cands = [g for g in sl2 if g != i2 and mm2(g, mm2(g, g)) == i2]
    max_ord_plus = 0
    faithful_minus_count = 0
    for lm in sl2:
        if lm in (i2, mi2):
            continue
        for cm in c_cands:
            cmi = inv2(cm)
            xm = mm2(cm, mm2(lm, cmi))
            rinvm = mm2(cm, mm2(xm, cmi))
            if mm2(cm, mm2(rinvm, cmi)) != lm:
                continue
            rm = inv2(rinvm)
            xr = mm2(xm, rinvm)
            if xr not in (cm, mm2(mi2, cm)):
                continue
            sub = {i2}
            dq = deque([i2])
            while dq:
                u = dq.popleft()
                for g in (lm, rm, inv2(lm), rinvm):
                    v = mm2(g, u)
                    if v not in sub:
                        sub.add(v)
                        dq.append(v)
            if xr == cm:
                max_ord_plus = max(max_ord_plus, len(sub))
            elif len(sub) == 120:
                faithful_minus_count += 1
    return {
        "sl2_f5_order": len(sl2),
        "max_subgroup_order_for_bosonic_XRinv_eq_plus_C": max_ord_plus,
        "faithful_120_lifts_with_spinorial_XRinv_eq_minus_C": faithful_minus_count,
        "spinorial_2I_cocycle_obstruction_ok": bool(len(sl2) == 120 and max_ord_plus == 6 and faithful_minus_count > 0),
    }


# ---------------------------------------------------------------------------
# E1: Parity-Block Halving & Skew-Commutator Split on B_{0, 1}^act x Weil(5, r)
# ---------------------------------------------------------------------------

def build_parity_bundle_ops(hol_72, m_val, c2_val, r_val, parity_sign):
    """Build 10-scaled Q(omega, zeta_5) operators on 216-dim (parity +1) or 144-dim (parity -1) block."""
    z, _, _, _, _, _, fib_5s = build_weil5_ops(r_val)
    if parity_sign == 1:
        B = sp.Matrix([[1, 0, 0], [0, 1, 0], [0, 0, 1], [0, 0, 1], [0, 1, 0]])
        G_inv = sp.diag(1, sp.Rational(1, 2), sp.Rational(1, 2))
        d_fib = 3
    else:
        B = sp.Matrix([[0, 0], [1, 0], [0, 1], [0, -1], [-1, 0]])
        G_inv = sp.diag(sp.Rational(1, 2), sp.Rational(1, 2))
        d_fib = 2

    dim_tot = 72 * d_fib

    def restrict_10s(mat_5s):
        m_10 = 2 * G_inv * B.T * mat_5s * B
        return [[poly_z_to_coeffs4(m_10[a, b], z) for b in range(d_fib)] for a in range(d_fib)]

    def tensor_op_10s(ok):
        f_10 = restrict_10s(fib_5s[ok])
        re_fm = [flint.fmpz_mat(dim_tot, dim_tot) for _ in range(4)]
        im_fm = [flint.fmpz_mat(dim_tot, dim_tot) for _ in range(4)]
        for uc, (vr, ap, bp, dp) in enumerate(hol_72[ok]):
            u0, u1 = Z3_EIS[(m_val * bp + c2_val * dp) % 3]
            r_base = vr * d_fib
            c_base = uc * d_fib
            for a in range(d_fib):
                ra = r_base + a
                for b in range(d_fib):
                    cb = c_base + b
                    c0, c1, c2, c3 = f_10[a][b]
                    if u0:
                        if c0: re_fm[0][ra, cb] = u0 * c0
                        if c1: re_fm[1][ra, cb] = u0 * c1
                        if c2: re_fm[2][ra, cb] = u0 * c2
                        if c3: re_fm[3][ra, cb] = u0 * c3
                    if u1:
                        if c0: im_fm[0][ra, cb] = u1 * c0
                        if c1: im_fm[1][ra, cb] = u1 * c1
                        if c2: im_fm[2][ra, cb] = u1 * c2
                        if c3: im_fm[3][ra, cb] = u1 * c3
        return (tuple(re_fm), tuple(im_fm))

    def hilbert_adj_10s(X):
        """True Hilbert-space adjoint G_tot^(-1) X^dag G_tot (exact integer for 10-scaled operators)."""
        xd = q15_conj_T(X)
        if parity_sign == -1:
            return xd
        d_left = flint.fmpz_mat(dim_tot, dim_tot)
        d_right = flint.fmpz_mat(dim_tot, dim_tot)
        for uc in range(72):
            r0 = 3 * uc
            d_left[r0, r0] = 2
            d_left[r0 + 1, r0 + 1] = 1
            d_left[r0 + 2, r0 + 2] = 1
            d_right[r0, r0] = 1
            d_right[r0 + 1, r0 + 1] = 2
            d_right[r0 + 2, r0 + 2] = 2
        # D_left * X^dag * D_right == 2 * G_+^(-1) * X^dag * G_+ -> divide exact by 2!
        scaled = (
            tuple(d_left * fm * d_right for fm in xd[0]),
            tuple(d_left * fm * d_right for fm in xd[1]),
        )
        return q15_div_exact(scaled, 2)

    L_t = tensor_op_10s("L")
    R_t = tensor_op_10s("R")
    Li_t = tensor_op_10s("Linv")
    Ri_t = tensor_op_10s("Rinv")
    X_t = tensor_op_10s("X")
    Xi_t = tensor_op_10s("Xinv")
    C_t = tensor_op_10s("C")
    Kc_t = tensor_op_10s("Kc")

    C2_t = q15_div_exact(q15_mul(C_t, C_t), 10)
    I_10 = q15_scale(q15_eye(dim_tot), 10)
    Pi15_list = [
        q15_div_exact(q15_add(I_10, q15_add(q15_scale_w(C_t, -q), q15_scale_w(C2_t, -2 * q))), 2)
        for q in (0, 1, 2)
    ]

    Wp_10 = q15_add(L_t, q15_add(X_t, Ri_t))
    Wm_10 = q15_add(R_t, q15_add(Li_t, Xi_t))
    W6_10 = q15_add(Wp_10, Wm_10)

    KcC_10 = q15_add(
        Kc_t,
        q15_div_exact(q15_add(q15_mul(C_t, q15_mul(Kc_t, C2_t)), q15_mul(C2_t, q15_mul(Kc_t, C_t))), 100),
    )
    Y1_10 = q15_add(Wp_10, KcC_10)
    Y2_10 = q15_add(Wm_10, KcC_10)

    # Verify exact C_tot-commutation [Y_a, C_tot] == 0 on BOTH even and odd parity blocks!
    z0_mat = flint.fmpz_mat(dim_tot, dim_tot)
    zero_q15 = ((z0_mat, z0_mat, z0_mat, z0_mat), (z0_mat, z0_mat, z0_mat, z0_mat))
    assert q15_sub(q15_mul(Y1_10, C_t), q15_mul(C_t, Y1_10)) == zero_q15
    assert q15_sub(q15_mul(Y2_10, C_t), q15_mul(C_t, Y2_10)) == zero_q15

    H1_10 = q15_div_exact(q15_mul(Y1_10, hilbert_adj_10s(Y1_10)), 10)
    H2_10 = q15_div_exact(q15_mul(Y2_10, hilbert_adj_10s(Y2_10)), 10)
    Ksk_10 = q15_div_exact(q15_mul_i_sqrt3(q15_sub(q15_mul(H1_10, H2_10), q15_mul(H2_10, H1_10))), 10)

    dims = []
    for q in (0, 1, 2):
        tr_pi = q15_trace(Pi15_list[q], dim_tot)
        assert tr_pi[1:] == (0, 0, 0, 0, 0, 0, 0) and tr_pi[0] % 15 == 0
        dims.append(tr_pi[0] // 15)

    return {
        "dim_tot": dim_tot,
        "dims": dims,
        "Pi15_list": Pi15_list,
        "W6_10": W6_10,
        "Y1_10": Y1_10,
        "Y2_10": Y2_10,
        "H1_10": H1_10,
        "H2_10": H2_10,
        "Ksk_10": Ksk_10,
    }


def sector_power_traces(bundle, op_key, max_pow):
    """Compute exact Q(sqrt(5)) sector power traces tr(Pi_q * Op^k) for k = 1..max_pow."""
    dim_tot = bundle["dim_tot"]
    Op_10 = bundle[op_key]
    res = []
    for q in (0, 1, 2):
        Pi15 = bundle["Pi15_list"][q]
        M1 = q15_div_exact(q15_mul(Pi15, Op_10), 10)
        cur = M1
        q_pows = []
        for k in range(1, max_pow + 1):
            if k > 1:
                cur = q15_mul(cur, M1)
            tr8 = q15_trace(cur, dim_tot)
            assert tr8[4:] == (0, 0, 0, 0), f"Non-real trace on {op_key}: {tr8}"
            uv = z5_tuple_to_qsqrt5(tr8[:4], 15 ** k)
            assert uv is not None, f"Trace outside Q(sqrt(5)): {tr8[:4]}"
            q_pows.append([str(uv[0]), str(uv[1])])
        res.append(q_pows)
    return res


def verify_unentangled_factors_commute(hol_72):
    """Verify [H_1, H_2] == 0 on BOTH unentangled factors: O_27 (x) 1_triv AND 1_pt (x) Weil(5, 1)."""
    # Factor 1: O_27 (x) 1_triv (72 x 72)
    def perm_fm(ok):
        m = flint.fmpz_mat(72, 72)
        for uc, (vr, _, _, _) in enumerate(hol_72[ok]):
            m[vr, uc] = 1
        return m

    Wp_b = perm_fm("L") + perm_fm("X") + perm_fm("Rinv")
    Wm_b = perm_fm("R") + perm_fm("Linv") + perm_fm("Xinv")
    C_b = perm_fm("C")
    C2_b = C_b * C_b
    Kc_b = perm_fm("Kc")
    KcC_b = Kc_b + C_b * Kc_b * C2_b + C2_b * Kc_b * C_b
    Y1_b = Wp_b + KcC_b
    Y2_b = Wm_b + KcC_b
    H1_b = Y1_b * Y1_b.transpose()
    H2_b = Y2_b * Y2_b.transpose()
    base_zero = (H1_b * H2_b == H2_b * H1_b)

    # Factor 2: 1_pt (x) Weil(5, 1) (5 x 5 over Q(zeta_5))
    z, phi5, _, _, _, _, fib_5s = build_weil5_ops(1)

    def red(e):
        return sp.rem(sp.expand(e), phi5, z)

    def mm5(A, B):
        return sp.Matrix(5, 5, lambda i, j: red(sum(A[i, k] * B[k, j] for k in range(5))))

    def conj_T_5(A):
        return sp.Matrix(5, 5, lambda i, j: red(A[j, i].subs(z, z ** 4)))

    C5 = fib_5s["C"]
    C52 = mm5(C5, C5) / 5
    Kc5 = fib_5s["Kc"]
    KcC5 = Kc5 + mm5(C5, mm5(Kc5, C52)) / 25 + mm5(C52, mm5(Kc5, C5)) / 25
    Y1_f = (fib_5s["L"] + fib_5s["X"] + fib_5s["Rinv"] + KcC5) / 5
    Y2_f = (fib_5s["R"] + fib_5s["Linv"] + fib_5s["Xinv"] + KcC5) / 5
    H1_f = mm5(Y1_f, conj_T_5(Y1_f))
    H2_f = mm5(Y2_f, conj_T_5(Y2_f))
    fib_zero = (mm5(H1_f, H2_f) == mm5(H2_f, H1_f))
    return bool(base_zero and fib_zero)


def run_e1_parity_blocks(hol_72):
    cocycle_obs = verify_sl2_f5_spinorial_cocycle_obstruction()
    unentangled_zero_ok = verify_unentangled_factors_commute(hol_72)

    act_c2 = next(
        c2 for c2 in (0, 1, 2)
        if build_parity_bundle_ops(hol_72, 1, c2, 1, 1)["dims"] == [72, 72, 72]
        and build_parity_bundle_ops(hol_72, 1, c2, 1, -1)["dims"] == [46, 49, 49]
    )

    # Flat m = 0 tensor bundles O_27 (x) Weil(5, 1) on both parity blocks:
    flat_pos = build_parity_bundle_ops(hol_72, 0, 0, 1, 1)
    flat_neg = build_parity_bundle_ops(hol_72, 0, 0, 1, -1)
    flat_pos_ksk = sector_power_traces(flat_pos, "Ksk_10", 3)
    flat_neg_ksk = sector_power_traces(flat_neg, "Ksk_10", 3)
    flat_entangled_nonzero_ok = any(
        pair != ["0", "0"]
        for blk in (flat_pos_ksk, flat_neg_ksk)
        for q_list in blk
        for pair in q_list
    )

    # Curved active m = 1 on W_+^(3) and W_-^(2) for BOTH Weil classes r = 1 and r = 2!
    curv_pos_r1 = build_parity_bundle_ops(hol_72, 1, act_c2, 1, 1)
    curv_neg_r1 = build_parity_bundle_ops(hol_72, 1, act_c2, 1, -1)
    curv_pos_r2 = build_parity_bundle_ops(hol_72, 1, act_c2, 2, 1)
    curv_neg_r2 = build_parity_bundle_ops(hol_72, 1, act_c2, 2, -1)

    w6_pos_r1 = sector_power_traces(curv_pos_r1, "W6_10", 6)
    w6_neg_r1 = sector_power_traces(curv_neg_r1, "W6_10", 6)
    w6_flat_pos = sector_power_traces(flat_pos, "W6_10", 6)
    w6_flat_neg = sector_power_traces(flat_neg, "W6_10", 6)

    def check_halving_pows(w6_pows):
        ok_01 = True
        ok_12 = True
        for k in range(1, 7):
            u0 = sp.Rational(w6_pows[0][k - 1][0]) / (2 ** k)
            v0 = sp.Rational(w6_pows[0][k - 1][1]) / (2 ** k)
            u1, v1 = sp.Rational(w6_pows[1][k - 1][0]), sp.Rational(w6_pows[1][k - 1][1])
            u2, v2 = sp.Rational(w6_pows[2][k - 1][0]), sp.Rational(w6_pows[2][k - 1][1])
            if (u0, v0) != (u1, v1):
                ok_01 = False
            if (u1, v1) != (u2, v2):
                ok_12 = False
        return ok_01, ok_12

    flat_pos_halv_01, flat_pos_halv_12 = check_halving_pows(w6_flat_pos)
    flat_neg_halv_01, flat_neg_halv_12 = check_halving_pows(w6_flat_neg)
    curv_pos_halv_01, curv_pos_halv_12 = check_halving_pows(w6_pos_r1)
    curv_neg_halv_01, curv_neg_halv_12 = check_halving_pows(w6_neg_r1)

    h1_pos_r1 = sector_power_traces(curv_pos_r1, "H1_10", 3)
    h2_pos_r1 = sector_power_traces(curv_pos_r1, "H2_10", 3)
    h1_neg_r1 = sector_power_traces(curv_neg_r1, "H1_10", 3)
    h2_neg_r1 = sector_power_traces(curv_neg_r1, "H2_10", 3)

    ksk_pos_r1 = sector_power_traces(curv_pos_r1, "Ksk_10", 3)
    ksk_neg_r1 = sector_power_traces(curv_neg_r1, "Ksk_10", 3)
    ksk_pos_r2 = sector_power_traces(curv_pos_r2, "Ksk_10", 3)
    ksk_neg_r2 = sector_power_traces(curv_neg_r2, "Ksk_10", 3)

    # Every commutator sector trace tr(Pi_q K_skew) (k=1) MUST vanish identically on BOTH parity blocks!
    ksk_tr1_zero_ok = all(
        blk[q][0] == ["0", "0"]
        for blk in (ksk_pos_r1, ksk_neg_r1, ksk_pos_r2, ksk_neg_r2, flat_pos_ksk, flat_neg_ksk)
        for q in range(3)
    )

    galois_conj_ok = True
    for blk1, blk2 in ((ksk_pos_r1, ksk_pos_r2), (ksk_neg_r1, ksk_neg_r2)):
        for q in range(3):
            for k in range(3):
                u1, v1 = sp.Rational(blk1[q][k][0]), sp.Rational(blk1[q][k][1])
                u2, v2 = sp.Rational(blk2[q][k][0]), sp.Rational(blk2[q][k][1])
                if (u1, -v1) != (u2, v2):
                    galois_conj_ok = False

    def net_tr3(ksk_blk):
        u_sum = sum(sp.Rational(ksk_blk[q][2][0]) for q in range(3))
        v_sum = sum(sp.Rational(ksk_blk[q][2][1]) for q in range(3))
        return [str(u_sum), str(v_sum)]

    return {
        "active_c2_index": act_c2,
        "even_block_dims": curv_pos_r1["dims"],
        "odd_block_dims": curv_neg_r1["dims"],
        "spinorial_2I_cocycle": cocycle_obs,
        "unentangled_factors_kskew_zero_ok": bool(unentangled_zero_ok),
        "flat_m0_entangled_kskew_nonzero_ok": bool(flat_entangled_nonzero_ok),
        "kskew_linear_sector_traces_all_zero_ok": bool(ksk_tr1_zero_ok),
        "w6_halving_flags": {
            "flat_even_01_and_12": [bool(flat_pos_halv_01), bool(flat_pos_halv_12)],
            "flat_odd_01_and_12": [bool(flat_neg_halv_01), bool(flat_neg_halv_12)],
            "curved_even_01_and_12": [bool(curv_pos_halv_01), bool(curv_pos_halv_12)],
            "curved_odd_01_and_12": [bool(curv_neg_halv_01), bool(curv_neg_halv_12)],
        },
        "w6_flat_even_pows_1_to_6": w6_flat_pos,
        "w6_curved_even_pows_1_to_6": w6_pos_r1,
        "w6_curved_odd_pows_1_to_6": w6_neg_r1,
        "h1_curved_even_pows_1_to_3": h1_pos_r1,
        "h2_curved_even_pows_1_to_3": h2_pos_r1,
        "h1_curved_odd_pows_1_to_3": h1_neg_r1,
        "h2_curved_odd_pows_1_to_3": h2_neg_r1,
        "kskew_flat_even_r1_pows_1_to_3": flat_pos_ksk,
        "kskew_flat_odd_r1_pows_1_to_3": flat_neg_ksk,
        "kskew_curved_even_r1_pows_1_to_3": ksk_pos_r1,
        "kskew_curved_odd_r1_pows_1_to_3": ksk_neg_r1,
        "kskew_curved_even_r2_pows_1_to_3": ksk_pos_r2,
        "kskew_curved_odd_r2_pows_1_to_3": ksk_neg_r2,
        "kskew_net_tr3_flat_even_r1": net_tr3(flat_pos_ksk),
        "kskew_net_tr3_flat_odd_r1": net_tr3(flat_neg_ksk),
        "kskew_net_tr3_even_r1": net_tr3(ksk_pos_r1),
        "kskew_net_tr3_odd_r1": net_tr3(ksk_neg_r1),
        "galois_sqrt5_conjugacy_r1_vs_r2_ok": bool(galois_conj_ok),
        "_bundles_r1": (curv_pos_r1, curv_neg_r1),
    }


# ---------------------------------------------------------------------------
# E2: 24 Weyl Displacement Operators D(a, b) on C^5 & LR Fixed-Line Anatomy
# ---------------------------------------------------------------------------

def run_e2_weyl24_displacement_anatomy():
    z, phi5, _, P_inv, L5, S5_s, fib_5s = build_weil5_ops(1)

    def red(expr):
        return sp.rem(sp.expand(expr), phi5, z)

    def mat_mul_5(A, B):
        return sp.Matrix(5, 5, lambda i, j: red(sum(A[i, k] * B[k, j] for k in range(5))))

    # Shift X_sh |j> = |j + 1 mod 5>, clock Z_cl |j> = z^j |j>, D(a, b) = z^(3 a b) X_sh^a Z_cl^b (3 == 2^-1 mod 5)
    X_sh = sp.Matrix(5, 5, lambda i, j: 1 if (i - j) % 5 == 1 else 0)
    Z_cl = sp.diag(*[z ** j for j in range(5)])

    def mat_pow_5(M, e):
        res = sp.eye(5)
        for _ in range(e % 5):
            res = mat_mul_5(res, M)
        return res

    pts_24 = [(a, b) for a in range(5) for b in range(5) if (a, b) != (0, 0)]
    D_map = {}
    traceless_ok = True
    parity_flip_ok = True
    tr_DP_all_one = True
    for a, b in pts_24:
        D_ab = sp.Matrix(5, 5, lambda i, j: red((z ** ((3 * a * b) % 5)) * mat_mul_5(mat_pow_5(X_sh, a), mat_pow_5(Z_cl, b))[i, j]))
        D_map[(a, b)] = D_ab
        if red(sp.trace(D_ab)) != 0:
            traceless_ok = False
        if red(sp.trace(mat_mul_5(D_ab, P_inv))) != 1:
            tr_DP_all_one = False

    for a, b in pts_24:
        if mat_mul_5(P_inv, mat_mul_5(D_map[(a, b)], P_inv)) != D_map[((-a) % 5, (-b) % 5)]:
            parity_flip_ok = False

    # Check sum_{v != 0} D(v) == -(I_5 - 5 * P_inv)? Wait: tr(sum D(v) * P_inv) = 24, and tr((I_5 - 5*P_inv)*P_inv) = 1 - 25 = -24!
    sum_D = sp.zeros(5, 5)
    for v in pts_24:
        sum_D += D_map[v]
    sum_D = sp.Matrix(5, 5, lambda i, j: red(sum_D[i, j]))
    comm_op = sp.eye(5) - 5 * P_inv  # eigenvalues -4 on W_+^(3) and +6 on W_-^(2) (scaled by 1/2 gives -2 and +3)
    sum_D_identity_ok = (sum_D == -comm_op)

    # Check Clifford covariance under standard SL(2, F_5) generators L_1 = [[1,1],[0,1]], S = [[0,1],[-1,0]], R_1 = [[1,0],[1,1]]
    # Note L5 = diag(z^(3 j^2)); check L5 * D(a, b) * L5^(-1) and S5 * D(a, b) * S5^(-1)!
    Linv5 = sp.diag(*[z ** ((-3 * j * j) % 5) for j in range(5)])
    Sinv5_s = sp.Matrix(5, 5, lambda a, c: red(sum(z ** ((-3 * bb * bb) % 5) for bb in range(5)) * (z ** ((-a * c) % 5))))
    perm_L = {}
    perm_S = {}
    clifford_exact_no_phase_ok = True
    for v in pts_24:
        conj_L = mat_mul_5(L5, mat_mul_5(D_map[v], Linv5))
        conj_S = mat_mul_5(S5_s, mat_mul_5(D_map[v], Sinv5_s)) / 25
        hit_L = [w for w in pts_24 if D_map[w] == conj_L]
        hit_S = [w for w in pts_24 if D_map[w] == conj_S]
        if len(hit_L) != 1 or len(hit_S) != 1:
            clifford_exact_no_phase_ok = False
        else:
            perm_L[v] = hit_L[0]
            perm_S[v] = hit_S[0]

    # R_1 = S * L_1^(-1) * S^(-1); double tick T_tick = L_1 * R_1 on F_5^2 \ {0}:
    inv_perm_L = {w: v for v, w in perm_L.items()}
    inv_perm_S = {w: v for v, w in perm_S.items()}
    perm_R = {v: perm_S[inv_perm_L[inv_perm_S[v]]] for v in pts_24}
    perm_LR = {v: perm_L[perm_R[v]] for v in pts_24}

    # Transitive orbit size on F_5^2 \ {0} and antipodal +-1 fixed lines of LR:
    orb = {(1, 0)}
    dq = deque([(1, 0)])
    while dq:
        u = dq.popleft()
        for nxt in (perm_L[u], perm_S[u]):
            if nxt not in orb:
                orb.add(nxt)
                dq.append(nxt)
    lr_fixed_pts = sorted(v for v in pts_24 if perm_LR[v] == v)
    lr_neg_fixed_pts = sorted(v for v in pts_24 if perm_LR[v] == ((-v[0]) % 5, (-v[1]) % 5))

    # Ad(C_{5, 1}) action on the 12 even (D(v)+D(-v)) and 12 odd (D(v)-D(-v)) subspaces:
    C5_s = fib_5s["C"]
    C5i_s = mat_mul_5(C5_s, C5_s) / 5
    perm_C = {}
    for v in pts_24:
        conj_C = mat_mul_5(C5_s, mat_mul_5(D_map[v], C5i_s)) / 25
        hit_C = [w for w in pts_24 if D_map[w] == conj_C]
        assert len(hit_C) == 1
        perm_C[v] = hit_C[0]

    rep_12 = []
    seen_pm = set()
    for v in pts_24:
        mv = ((-v[0]) % 5, (-v[1]) % 5)
        if v not in seen_pm:
            rep_12.append(v)
            seen_pm.add(v)
            seen_pm.add(mv)

    # Trace of Ad(C) on 12_even and 12_odd:
    tr_C_even = 0
    tr_C_odd = 0
    for v in rep_12:
        mv = ((-v[0]) % 5, (-v[1]) % 5)
        cv = perm_C[v]
        if cv == v:
            tr_C_even += 1
            tr_C_odd += 1
        elif cv == mv:
            tr_C_even += 1
            tr_C_odd -= 1
    d_even_C = [(12 + 2 * tr_C_even) // 3, (12 - tr_C_even) // 3, (12 - tr_C_even) // 3]
    d_odd_C = [(12 + 2 * tr_C_odd) // 3, (12 - tr_C_odd) // 3, (12 - tr_C_odd) // 3]

    return {
        "sl5_weyl24_traceless_and_parity_ok": bool(traceless_ok and parity_flip_ok and tr_DP_all_one and sum_D_identity_ok),
        "clifford_phase_free_permutation_ok": bool(clifford_exact_no_phase_ok),
        "sl2_f5_orbit_size_on_24": len(orb),
        "lr_strict_fixed_points": [list(v) for v in lr_fixed_pts],
        "lr_antipodal_fixed_line_points": [list(v) for v in lr_neg_fixed_pts],
        "ad_even12_C_sector_dims": d_even_C,
        "ad_odd12_C_sector_dims": d_odd_C,
    }


# ---------------------------------------------------------------------------
# E3: Inequivalent Weil Classes r in {1, 4} vs {2, 3} & Exterior Algebra
# ---------------------------------------------------------------------------

def run_e3_weil_classes_and_exterior():
    class_rows = {}
    for r_val in (1, 2, 3, 4):
        z, phi5, G_r, P_inv, L5, S5_s, fib_5s = build_weil5_ops(r_val)

        def red(expr):
            return sp.rem(sp.expand(expr), phi5, z)

        def mat_mul_5(A, B):
            return sp.Matrix(5, 5, lambda i, j: red(sum(A[i, k] * B[k, j] for k in range(5))))

        # Express G_r in Q(sqrt(5)):
        g_uv = z5_tuple_to_qsqrt5(poly_z_to_coeffs4(G_r, z), 1)
        assert g_uv is not None

        # B1955 class signature: tr(rho_r(L^2)) / (tr(rho_r(L)))^2 AND parity-block traces of rho_r(L) and rho_r(LR)!
        L5_sq = mat_mul_5(L5, L5)
        tr_L = red(sp.trace(L5))
        tr_L2 = red(sp.trace(L5_sq))
        # Note tr_L = G_{-r} = G_r (since (-1/5) = +1!), so (tr_L)^2 == 5 and tr_L2 / (tr_L)^2 == tr_L2 / 5!
        sig_ratio = z5_tuple_to_qsqrt5(poly_z_to_coeffs4(tr_L2, z), 5)

        Pi_pos = (sp.eye(5) + P_inv) / 2
        Pi_neg = (sp.eye(5) - P_inv) / 2
        tr_L_pos = z5_tuple_to_qsqrt5(poly_z_to_coeffs4(2 * sp.trace(Pi_pos * L5), z), 2)
        tr_L_neg = z5_tuple_to_qsqrt5(poly_z_to_coeffs4(2 * sp.trace(Pi_neg * L5), z), 2)

        # Standard SL(2, Z) double tick T_std = L_1 * R_1 where R_1 = S * L_1^(-1) * S^(-1):
        Linv5 = sp.diag(*[z ** ((-3 * r_val * j * j) % 5) for j in range(5)])
        Sinv5_s = sp.Matrix(5, 5, lambda a, c: red(G_r * (z ** ((-r_val * a * c) % 5))))
        R1_5 = mat_mul_5(S5_s, mat_mul_5(Linv5, Sinv5_s)) / 25
        LR_5 = mat_mul_5(L5, R1_5)
        tr_LR_pos = z5_tuple_to_qsqrt5(poly_z_to_coeffs4(2 * sp.trace(Pi_pos * LR_5), z), 2)
        tr_LR_neg = z5_tuple_to_qsqrt5(poly_z_to_coeffs4(2 * sp.trace(Pi_neg * LR_5), z), 2)

        # Even exterior algebra Lambda^even(Weil(5, r)) = Lambda^0 (+) Lambda^2 (+) Lambda^4 (dim 1 + 10 + 5 = 16):
        # For any 5x5 matrix M with tr(M) = t1, tr(M^2) = t2, det(M) = 1:
        # tr_{Lambda^0}(M) = 1, tr_{Lambda^2}(M) = (t1^2 - t2)/2, tr_{Lambda^4}(M) = tr(M^(-1)) = conj(t1)!
        t1_L = tr_L
        t2_L = tr_L2
        tr_lam2_L = red(t1_L * t1_L - t2_L) / 2
        tr_lam4_L = red(sp.trace(Linv5))
        tr_lam_even_L = z5_tuple_to_qsqrt5(poly_z_to_coeffs4(1 + tr_lam2_L + tr_lam4_L, z), 1)

        t1_LR = red(sp.trace(LR_5))
        t2_LR = red(sp.trace(mat_mul_5(LR_5, LR_5)))
        LR_inv = mat_mul_5(mat_mul_5(S5_s, mat_mul_5(L5, Sinv5_s)) / 25, Linv5)
        tr_lam2_LR = red(t1_LR * t1_LR - t2_LR) / 2
        tr_lam4_LR = red(sp.trace(LR_inv))
        tr_lam_even_LR = z5_tuple_to_qsqrt5(poly_z_to_coeffs4(1 + tr_lam2_LR + tr_lam4_LR, z), 1)

        class_rows[str(r_val)] = {
            "gauss_sum_u_plus_v_sqrt5": [str(g_uv[0]), str(g_uv[1])],
            "tr_L2_over_tr_L_sq": [str(sig_ratio[0]), str(sig_ratio[1])],
            "tr_L_on_Wpos3": [str(tr_L_pos[0]), str(tr_L_pos[1])],
            "tr_L_on_Wneg2": [str(tr_L_neg[0]), str(tr_L_neg[1])],
            "tr_LR_on_Wpos3": [str(tr_LR_pos[0]), str(tr_LR_pos[1])],
            "tr_LR_on_Wneg2": [str(tr_LR_neg[0]), str(tr_LR_neg[1])],
            "tr_L_on_Lambda_even_16": [str(tr_lam_even_L[0]), str(tr_lam_even_L[1])],
            "tr_LR_on_Lambda_even_16": [str(tr_lam_even_LR[0]), str(tr_lam_even_LR[1])],
        }

    two_classes_split_ok = (
        class_rows["1"] == class_rows["4"]
        and class_rows["2"] == class_rows["3"]
        and class_rows["1"]["gauss_sum_u_plus_v_sqrt5"] != class_rows["2"]["gauss_sum_u_plus_v_sqrt5"]
        and class_rows["1"]["tr_L_on_Wpos3"] != class_rows["2"]["tr_L_on_Wpos3"]
    )
    return {
        "weil_classes_14_vs_23_split_ok": bool(two_classes_split_ok),
        "class_invariants_by_r": class_rows,
    }


# ---------------------------------------------------------------------------
# E4: Multi-Sector U(d_q)^3 Basis-Scrambling Invariance (< 10^(-60), 80 dps)
# ---------------------------------------------------------------------------

def _ll_conj_T(M):
    c_fn = mp.conj
    return [[c_fn(M[r][c]) for r in range(len(M))] for c in range(len(M[0]))]


def _ll_mul(A, B, shift_bits=260):
    m = len(A)
    k = len(A[0])
    n = len(B[0])
    ld = mp.ldexp
    ni = mp.nint
    Ar = flint.fmpz_mat(m, k, [int(ni(ld(x.real, shift_bits))) for row in A for x in row])
    Ai = flint.fmpz_mat(m, k, [int(ni(ld(x.imag, shift_bits))) for row in A for x in row])
    Br = flint.fmpz_mat(k, n, [int(ni(ld(x.real, shift_bits))) for row in B for x in row])
    Bi = flint.fmpz_mat(k, n, [int(ni(ld(x.imag, shift_bits))) for row in B for x in row])
    P1 = Ar * Br
    P2 = Ai * Bi
    P3 = (Ar + Ai) * (Br + Bi)
    Cr = P1 - P2
    Ci = P3 - P1 - P2
    s2 = -2 * shift_bits
    j = mp.j
    return [[ld(int(Cr[r, c]), s2) + j * ld(int(Ci[r, c]), s2) for c in range(n)] for r in range(m)]


def _gs_orthonormal_cols_flint(cand_cols, target_rank, dim_vec, thresh, shift_bits=260):
    """Twice-reorthogonalized Gram-Schmidt accelerated via exact 260-bit FLINT matrix-vector products."""
    ld = mp.ldexp
    ni = mp.nint
    s2 = -2 * shift_bits
    cols = []
    B_r_rows = []
    B_i_rows = []
    for v0 in cand_cols:
        if len(cols) == target_rank:
            break
        v = list(v0)
        if not any(v):
            continue
        k_b = len(cols)
        if k_b > 0:
            Br_m = flint.fmpz_mat(k_b, dim_vec, [x for row in B_r_rows for x in row])
            Bi_m = flint.fmpz_mat(k_b, dim_vec, [x for row in B_i_rows for x in row])
            for _ in range(2):
                vr = flint.fmpz_mat(dim_vec, 1, [int(ni(ld(x.real, shift_bits))) for x in v])
                vi = flint.fmpz_mat(dim_vec, 1, [int(ni(ld(x.imag, shift_bits))) for x in v])
                dr_m = Br_m * vr - Bi_m * vi
                di_m = Br_m * vi + Bi_m * vr
                dots_r = [int(ni(ld(int(dr_m[u, 0]), -shift_bits))) for u in range(k_b)]
                dots_i = [int(ni(ld(int(di_m[u, 0]), -shift_bits))) for u in range(k_b)]
                dr_c = flint.fmpz_mat(k_b, 1, dots_r)
                di_c = flint.fmpz_mat(k_b, 1, dots_i)
                sub_r = Br_m.transpose() * dr_c + Bi_m.transpose() * di_c
                sub_i = Br_m.transpose() * di_c - Bi_m.transpose() * dr_c
                v = [v[i] - (ld(int(sub_r[i, 0]), s2) + mp.j * ld(int(sub_i[i, 0]), s2)) for i in range(dim_vec)]
        nrm = mp.sqrt(sum(abs(x) ** 2 for x in v))
        if nrm > thresh:
            inv_n = mp.mpf(1) / nrm
            vn = [x * inv_n for x in v]
            cols.append(vn)
            B_r_rows.append([int(ni(ld(x.real, shift_bits))) for x in vn])
            B_i_rows.append([int(ni(ld(-x.imag, shift_bits))) for x in vn])
    assert len(cols) == target_rank
    return cols


def q15_to_mp_orthonormal_sectors(bundle, parity_sign):
    """Embed 10-scaled Q(omega, zeta_5) bundle operators into orthonormal sector blocks in 75-digit mpmath."""
    mp.mp.dps = 75
    pi_mp = mp.pi
    w_mp = mp.exp(2 * mp.j * pi_mp / 3)
    z_mp = mp.exp(2 * mp.j * pi_mp / 5)
    z_pows = [mp.mpf(1), z_mp, z_mp ** 2, z_mp ** 3]
    dim_tot = bundle["dim_tot"]

    s2 = mp.sqrt(2)
    diag_s = [mp.mpf(1), s2, s2] if parity_sign == 1 else [mp.mpf(1), mp.mpf(1)]
    d_fib = len(diag_s)
    s_vec = [diag_s[i % d_fib] for i in range(dim_tot)]

    def to_sparse_rows(M_10, scale_div):
        r_lists = [fm.tolist() for fm in M_10[0]]
        i_lists = [fm.tolist() for fm in M_10[1]]
        inv_sc = mp.mpf(1) / mp.mpf(scale_div)
        sp_rows = [[] for _ in range(dim_tot)]
        for r in range(dim_tot):
            sr = s_vec[r]
            row_nz = sp_rows[r]
            r0, r1, r2, r3 = r_lists[0][r], r_lists[1][r], r_lists[2][r], r_lists[3][r]
            i0, i1, i2, i3 = i_lists[0][r], i_lists[1][r], i_lists[2][r], i_lists[3][r]
            for c in range(dim_tot):
                vr0, vr1, vr2, vr3 = int(r0[c]), int(r1[c]), int(r2[c]), int(r3[c])
                vi0, vi1, vi2, vi3 = int(i0[c]), int(i1[c]), int(i2[c]), int(i3[c])
                if vr0 or vr1 or vr2 or vr3 or vi0 or vi1 or vi2 or vi3:
                    re_v = vr0 * z_pows[0] + vr1 * z_pows[1] + vr2 * z_pows[2] + vr3 * z_pows[3]
                    im_v = vi0 * z_pows[0] + vi1 * z_pows[1] + vi2 * z_pows[2] + vi3 * z_pows[3]
                    row_nz.append((c, (re_v + w_mp * im_v) * (sr / s_vec[c]) * inv_sc))
        return sp_rows

    def to_dense_cols(M_10, scale_div):
        sp_rows = to_sparse_rows(M_10, scale_div)
        zero = mp.mpf(0)
        cols = [[zero] * dim_tot for _ in range(dim_tot)]
        for r, row_nz in enumerate(sp_rows):
            for c, val in row_nz:
                cols[c][r] = val
        return cols

    Y1_sp = to_sparse_rows(bundle["Y1_10"], 10)
    Y2_sp = to_sparse_rows(bundle["Y2_10"], 10)
    Pi_cols_list = [to_dense_cols(bundle["Pi15_list"][q], 15) for q in (0, 1, 2)]

    def proj_sparse(Q_cols, Y_sp, d_q):
        YQ = [
            [sum(val * Q_cols[c_q][col_idx] for col_idx, val in Y_sp[r]) for c_q in range(d_q)]
            for r in range(dim_tot)
        ]
        Q_dag = [[mp.conj(Q_cols[r_q][c_i]) for c_i in range(dim_tot)] for r_q in range(d_q)]
        return _ll_mul(Q_dag, YQ)

    sectors = []
    thresh = mp.mpf(10) ** (-25)
    for q in (0, 1, 2):
        d_q = bundle["dims"][q]
        cols = _gs_orthonormal_cols_flint(Pi_cols_list[q], d_q, dim_tot, thresh)
        sectors.append((d_q, proj_sparse(cols, Y1_sp, d_q), proj_sparse(cols, Y2_sp, d_q)))
    return sectors


def random_haar_unitary(d, rng):
    denom = mp.mpf(10 ** 12)
    raw_cols = [
        [
            mp.mpf(rng.randint(-10 ** 12, 10 ** 12)) / denom
            + mp.j * (mp.mpf(rng.randint(-10 ** 12, 10 ** 12)) / denom)
            for _ in range(d)
        ]
        for _ in range(d)
    ]
    cols = _gs_orthonormal_cols_flint(raw_cols, d, d, mp.mpf(10) ** (-30))
    return [list(row) for row in zip(*cols)]


def householder_unitary(d, phase_seed):
    v = [mp.exp(mp.j * mp.mpf((k + 1) * phase_seed) / mp.mpf(7)) / mp.mpf(k + 2) for k in range(d)]
    inv_nrm2 = mp.mpf(2) / sum(abs(x) ** 2 for x in v)
    vc = [mp.conj(x) * inv_nrm2 for x in v]
    one = mp.mpf(1)
    zero = mp.mpf(0)
    return [[(one if r == c else zero) - v[r] * vc[c] for c in range(d)] for r in range(d)]


def krylov_distinct_sigs(H_ll, d, shift_bits=260):
    """FLINT-accelerated twice-reorthogonalized Hermitian Lanczos + 75-dps Sturm-Newton root polishing."""
    ld = mp.ldexp
    ni = mp.nint
    Hr = flint.fmpz_mat(d, d, [int(ni(ld(x.real, shift_bits))) for row in H_ll for x in row])
    Hi = flint.fmpz_mat(d, d, [int(ni(ld(x.imag, shift_bits))) for row in H_ll for x in row])
    s2 = -2 * shift_bits
    v = [mp.mpf(1) / mp.mpf(i + 2) + mp.j * mp.mpf((i % 5) + 1) / mp.mpf(i + 3) for i in range(d)]
    inv_n = mp.mpf(1) / mp.sqrt(sum(abs(x) ** 2 for x in v))
    v = [x * inv_n for x in v]
    basis = [v]
    B_r_rows = [[int(ni(ld(x.real, shift_bits))) for x in v]]
    B_i_rows = [[int(ni(ld(-x.imag, shift_bits))) for x in v]]
    alphas, betas = [], []
    stop_tol = mp.mpf(10) ** (-42)
    for step in range(d):
        cur_v = basis[-1]
        vr = flint.fmpz_mat(d, 1, [int(ni(ld(x.real, shift_bits))) for x in cur_v])
        vi = flint.fmpz_mat(d, 1, [int(ni(ld(x.imag, shift_bits))) for x in cur_v])
        wr_m = Hr * vr - Hi * vi
        wi_m = Hr * vi + Hi * vr
        w = [ld(int(wr_m[i, 0]), s2) + mp.j * ld(int(wi_m[i, 0]), s2) for i in range(d)]
        if step > 0:
            b_prev = betas[-1]
            prev_v = basis[-2]
            w = [w_i - b_prev * p_i for w_i, p_i in zip(w, prev_v)]
        a_cur = sum(mp.conj(v_i) * w_i for v_i, w_i in zip(cur_v, w)).real
        alphas.append(a_cur)
        w = [w_i - a_cur * v_i for w_i, v_i in zip(w, cur_v)]
        k_b = len(basis)
        Br_m = flint.fmpz_mat(k_b, d, [x for row in B_r_rows for x in row])
        Bi_m = flint.fmpz_mat(k_b, d, [x for row in B_i_rows for x in row])
        for _ in range(2):
            wr_v = flint.fmpz_mat(d, 1, [int(ni(ld(x.real, shift_bits))) for x in w])
            wi_v = flint.fmpz_mat(d, 1, [int(ni(ld(x.imag, shift_bits))) for x in w])
            dr_m = Br_m * wr_v - Bi_m * wi_v
            di_m = Br_m * wi_v + Bi_m * wr_v
            dots_r = [int(ni(ld(int(dr_m[u, 0]), -shift_bits))) for u in range(k_b)]
            dots_i = [int(ni(ld(int(di_m[u, 0]), -shift_bits))) for u in range(k_b)]
            dr_c = flint.fmpz_mat(k_b, 1, dots_r)
            di_c = flint.fmpz_mat(k_b, 1, dots_i)
            sub_r = Br_m.transpose() * dr_c + Bi_m.transpose() * di_c
            sub_i = Br_m.transpose() * di_c - Bi_m.transpose() * dr_c
            w = [w[i] - (ld(int(sub_r[i, 0]), s2) + mp.j * ld(int(sub_i[i, 0]), s2)) for i in range(d)]
        b_next = mp.sqrt(sum(abs(x) ** 2 for x in w))
        if b_next < stop_tol or step == d - 1:
            break
        betas.append(b_next)
        inv_b = mp.mpf(1) / b_next
        vn = [x * inv_b for x in w]
        basis.append(vn)
        B_r_rows.append([int(ni(ld(x.real, shift_bits))) for x in vn])
        B_i_rows.append([int(ni(ld(-x.imag, shift_bits))) for x in vn])

    m = len(alphas)
    if m <= 2:
        T = mp.matrix(m, m)
        for i in range(m):
            T[i, i] = alphas[i]
            if i + 1 < m:
                T[i, i + 1] = betas[i]
                T[i + 1, i] = betas[i]
        eigs = list(mp.eigsy(T, eigvals_only=True))
    else:
        d_np = np.array([mp.nstr(x, 17) for x in alphas], dtype=np.float64)
        e_np = np.array([mp.nstr(x, 17) for x in betas], dtype=np.float64)
        seeds = sla.eigh_tridiagonal(d_np, e_np, eigvals_only=True)
        b2 = [b * b for b in betas]
        eigs = []
        fallback = False
        for s0 in seeds:
            x = mp.mpf(str(s0))
            dx = mp.mpf(1)
            for _ in range(8):
                p_prev = mp.mpf(0)
                p_cur = mp.mpf(1)
                dp_prev = mp.mpf(0)
                dp_cur = mp.mpf(0)
                for k in range(m):
                    ak = x - alphas[k]
                    if k == 0:
                        p_nxt = ak * p_cur
                        dp_nxt = p_cur + ak * dp_cur
                    else:
                        bk2 = b2[k - 1]
                        p_nxt = ak * p_cur - bk2 * p_prev
                        dp_nxt = p_cur + ak * dp_cur - bk2 * dp_prev
                    p_prev, p_cur = p_cur, p_nxt
                    dp_prev, dp_cur = dp_cur, dp_nxt
                    sc = abs(p_cur) + abs(p_prev)
                    if sc > mp.mpf(10) ** 30 or (sc > 0 and sc < mp.mpf(10) ** (-30)):
                        inv_sc = mp.mpf(1) / sc
                        p_prev *= inv_sc
                        p_cur *= inv_sc
                        dp_prev *= inv_sc
                        dp_cur *= inv_sc
                if dp_cur == 0:
                    fallback = True
                    break
                dx = p_cur / dp_cur
                x -= dx
                if abs(dx) < mp.mpf(10) ** (-70):
                    break
            if fallback or abs(dx) >= mp.mpf(10) ** (-55):
                fallback = True
                break
            eigs.append(x)
        if fallback:
            T = mp.matrix(m, m)
            for i in range(m):
                T[i, i] = alphas[i]
                if i + 1 < m:
                    T[i, i + 1] = betas[i]
                    T[i + 1, i] = betas[i]
            eigs = list(mp.eigsy(T, eigvals_only=True))

    sigs = sorted(mp.sqrt(max(mp.mpf(0), ev)) for ev in eigs)
    dedup = []
    for s in sigs:
        if not dedup or abs(s - dedup[-1]) > mp.mpf(10) ** (-35):
            dedup.append(s)
    return dedup


def _herm_ksk_and_traces(Y1, Y2, d_q, js3):
    H1 = _ll_mul(Y1, _ll_conj_T(Y1))
    H2 = _ll_mul(Y2, _ll_conj_T(Y2))
    H12 = _ll_mul(H1, H2)
    Ksk = [[js3 * (H12[r][c] - mp.conj(H12[c][r])) for c in range(d_q)] for r in range(d_q)]
    tr_h1 = sum(H1[i][i] for i in range(d_q)).real
    tr_h2 = sum(H2[i][i] for i in range(d_q)).real
    tr_k2 = sum(abs(Ksk[r][c]) ** 2 for r in range(d_q) for c in range(d_q))
    Ksk2 = _ll_mul(Ksk, Ksk)
    # Since Ksk is Hermitian, tr(Ksk^3) = sum_{r, c} Ksk2[r][c] * Ksk[c][r] = sum_{r, c} Ksk2[r][c] * conj(Ksk[r][c])
    tr_k3 = sum(Ksk2[r][c] * mp.conj(Ksk[r][c]) for r in range(d_q) for c in range(d_q)).real
    return H1, H2, [tr_h1, tr_h2, tr_k2, tr_k3]


def run_e4_scrambling(curv_pos_r1, curv_neg_r1):
    mp.mp.dps = 75
    rng = random.Random(2026112986)
    max_drift = mp.mpf(0)
    total_triples = 0
    js3 = mp.j * mp.sqrt(3)
    sig_counts = {1: [], -1: []}

    for p_sign, bnd in ((1, curv_pos_r1), (-1, curv_neg_r1)):
        secs = q15_to_mp_orthonormal_sectors(bnd, p_sign)
        for q_idx, (d_q, Y1, Y2) in enumerate(secs):
            H1, H2, base_tr = _herm_ksk_and_traces(Y1, Y2, d_q, js3)
            base_s1 = krylov_distinct_sigs(H1, d_q)
            base_s2 = krylov_distinct_sigs(H2, d_q)
            sig_counts[p_sign].append(len(base_s1))

            triples = [(
                householder_unitary(d_q, 3 + q_idx),
                householder_unitary(d_q, 5 + q_idx),
                householder_unitary(d_q, 11 + q_idx),
            )]
            for _ in range(5):
                triples.append((
                    random_haar_unitary(d_q, rng),
                    random_haar_unitary(d_q, rng),
                    random_haar_unitary(d_q, rng),
                ))

            for UL, UR1, UR2 in triples:
                d12 = mp.sqrt(sum(abs(UL[r][c] - UR1[r][c]) ** 2 for r in range(d_q) for c in range(d_q)))
                d23 = mp.sqrt(sum(abs(UR1[r][c] - UR2[r][c]) ** 2 for r in range(d_q) for c in range(d_q)))
                assert d12 > mp.mpf(1) / mp.mpf(10) and d23 > mp.mpf(1) / mp.mpf(10)

                Y1_s = _ll_mul(_ll_mul(UL, Y1), _ll_conj_T(UR1))
                Y2_s = _ll_mul(_ll_mul(UL, Y2), _ll_conj_T(UR2))
                H1_s, H2_s, tr_s = _herm_ksk_and_traces(Y1_s, Y2_s, d_q, js3)
                s1_s = krylov_distinct_sigs(H1_s, d_q)
                s2_s = krylov_distinct_sigs(H2_s, d_q)
                assert len(s1_s) == len(base_s1) and len(s2_s) == len(base_s2)
                for a, b in zip(base_s1, s1_s):
                    max_drift = max(max_drift, abs(a - b))
                for a, b in zip(base_s2, s2_s):
                    max_drift = max(max_drift, abs(a - b))
                for a, b in zip(base_tr, tr_s):
                    max_drift = max(max_drift, abs(a - b) / max(mp.mpf(1), abs(a)))
                total_triples += 1

    scram_ok = bool(max_drift < mp.mpf(10) ** (-60))
    return {
        "scrambling_invariance_ok": scram_ok,
        "total_sector_triples_tested": total_triples,
        "distinct_sig_counts_even_q012": sig_counts[1],
        "distinct_sig_counts_odd_q012": sig_counts[-1],
    }


def main():
    verify_ast_no_floats()
    hol_72 = build_q216_holonomy_table()
    e1 = run_e1_parity_blocks(hol_72)
    curv_pos_r1, curv_neg_r1 = e1.pop("_bundles_r1")
    e2 = run_e2_weyl24_displacement_anatomy()
    e3 = run_e3_weil_classes_and_exterior()
    e4 = run_e4_scrambling(curv_pos_r1, curv_neg_r1)

    controls_ok = (
        e1["spinorial_2I_cocycle"]["spinorial_2I_cocycle_obstruction_ok"]
        and e1["unentangled_factors_kskew_zero_ok"]
        and e1["flat_m0_entangled_kskew_nonzero_ok"]
        and e1["kskew_linear_sector_traces_all_zero_ok"]
        and e1["galois_sqrt5_conjugacy_r1_vs_r2_ok"]
        and e2["sl5_weyl24_traceless_and_parity_ok"]
        and e2["clifford_phase_free_permutation_ok"]
        and e3["weil_classes_14_vs_23_split_ok"]
        and e4["scrambling_invariance_ok"]
    )
    if not controls_ok:
        raise AssertionError("One or more internal controls failed")

    payload = {
        "card": "AGY-C86",
        "stage": "Stage 1 Pure-Listening Q_216 x Weil(5, r) Operator Anatomy",
        "zero_of_nineteen": True,
        "e1_parity_blocks": e1,
        "e2_weyl24_anatomy": e2,
        "e3_weil_classes": e3,
        "e4_scrambling": e4,
        "all_controls_passed": bool(controls_ok),
    }

    if len(sys.argv) > 1:
        out_p = pathlib.Path(sys.argv[1])
        out_p.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        f"DECISIVE: E1 Q_216 x Weil(5) parity blocks: dims_even={e1['even_block_dims']} "
        f"dims_odd={e1['odd_block_dims']} halv_flat_curv=[{e1['w6_halving_flags']['flat_even_01_and_12']}, "
        f"{e1['w6_halving_flags']['curved_even_01_and_12']}] net_tr3_even={e1['kskew_net_tr3_even_r1']} "
        f"net_tr3_odd={e1['kskew_net_tr3_odd_r1']}"
    )
    print(
        f"DECISIVE: E2 sl_5 Weyl-24 & LR fixed line: sl5_ok={e2['sl5_weyl24_traceless_and_parity_ok']} "
        f"orb={e2['sl2_f5_orbit_size_on_24']} lr_antipodal={len(e2['lr_antipodal_fixed_line_points'])} "
        f"ad_C_dims=[{e2['ad_even12_C_sector_dims']}, {e2['ad_odd12_C_sector_dims']}]"
    )
    print(
        f"DECISIVE: E3 Weil(5, r) classes {{1,4}} vs {{2,3}}: split_ok={e3['weil_classes_14_vs_23_split_ok']} "
        f"G_1={e3['class_invariants_by_r']['1']['gauss_sum_u_plus_v_sqrt5']} "
        f"G_2={e3['class_invariants_by_r']['2']['gauss_sum_u_plus_v_sqrt5']} "
        f"galois_kskew_ok={e1['galois_sqrt5_conjugacy_r1_vs_r2_ok']}"
    )
    print(
        f"DECISIVE: E4 multi-sector U(d_q)^3 scrambling: scram_ok={e4['scrambling_invariance_ok']} "
        f"triples={e4['total_sector_triples_tested']} sig_counts=[{e4['distinct_sig_counts_even_q012']}, "
        f"{e4['distinct_sig_counts_odd_q012']}]"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
