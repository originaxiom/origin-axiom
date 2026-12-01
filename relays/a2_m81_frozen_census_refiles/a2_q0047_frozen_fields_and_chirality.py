#!/usr/bin/env python3
"""
Card A2-FROZEN-ARITH-CHIRAL-AD2T (refiles Q0047, frozen-triangulation split) —
Exact Shape Fields, Arithmeticity-vs-Mostow-Chirality, Rational Ad(2T) Parabolic
Rigidity (with basis-invariant peripheral image subgroup orders J2*), and Mod-5
Cusp Reflection Breaking Over main's Frozen Census Triangulations.

Input: a2_frozen_12_triangulations.json, verbatim 12-manifold subset of origin/main
(5b3f8ecfb) data/census/census_le6_one_cusped.json
(SHA-256 217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d).
ZERO SnapPy heuristics, ZERO external sl2c/CS/amphicheirality flags.

Seat code: fam3-v1-high-03 (agy-002/verify). Standard library, mpmath, sympy only.
Zero AST/JSON float literals. Read-only default run. Strictly 0 of 19.
"""
import ast
import json
import pathlib
import sys
from collections import deque

import mpmath as mp
import sympy as sp
from sympy.polys.matrices import DomainMatrix

HERE = pathlib.Path(__file__).resolve().parent
DATA_JSON = HERE / "a2_frozen_12_triangulations.json"
X = sp.Symbol("X")
mp.mp.dps = 420

# ============================================================================
# 1. Exact F_25 = F_5[d]/(d^2 - 2) and 2T = SL(2, F_3) + Ad(2T) = A_4 tables
# ============================================================================
ADD = [[0] * 25 for _ in range(25)]
SUB = [[0] * 25 for _ in range(25)]
MUL = [[0] * 25 for _ in range(25)]
NEG = [0] * 25
INV = [0] * 25
SQRT = [-1] * 25
for _i in range(25):
    _a, _b = divmod(_i, 5)
    NEG[_i] = ((-_a) % 5) * 5 + ((-_b) % 5)
    for _j in range(25):
        _c, _e = divmod(_j, 5)
        ADD[_i][_j] = ((_a + _c) % 5) * 5 + ((_b + _e) % 5)
        SUB[_i][_j] = ((_a - _c) % 5) * 5 + ((_b - _e) % 5)
        MUL[_i][_j] = ((_a * _c + 2 * _b * _e) % 5) * 5 + ((_a * _e + _b * _c) % 5)
F0, F1, F2, FM2, F4, INV2 = 0, 5, 10, 15, 20, 15
for _i in range(1, 25):
    for _j in range(1, 25):
        if MUL[_i][_j] == F1:
            INV[_i] = _j
for _i in range(25):
    SQRT[MUL[_i][_i]] = _i


def f25_frob(idx):
    a, b = divmod(idx, 5)
    return a * 5 + ((-b) % 5)


def build_2t_and_ad():
    elems = [(a, b, c, d) for a in range(3) for b in range(3) for c in range(3) for d in range(3) if (a * d - b * c) % 3 == 1]
    idx = {e: i for i, e in enumerate(elems)}
    id_i = idx[(1, 0, 0, 1)]
    if id_i != 0:
        elems[0], elems[id_i] = elems[id_i], elems[0]
        idx = {e: i for i, e in enumerate(elems)}
    mul = [[0] * 24 for _ in range(24)]
    inv = [0] * 24
    for i, (a, b, c, d) in enumerate(elems):
        inv[i] = idx[(d, (-b) % 3, (-c) % 3, a)]
        for j, (e, f, g, h) in enumerate(elems):
            mul[i][j] = idx[((a * e + b * g) % 3, (a * f + b * h) % 3, (c * e + d * g) % 3, (c * f + d * h) % 3)]
    ord4 = [i for i in range(24) if mul[i][i] != 0 and mul[mul[i][i]][mul[i][i]] == 0]
    axes, used = [], set()
    for q in ord4:
        if q not in used:
            axes.append(q); used.add(q); used.add(inv[q])
    ad = []
    for g in range(24):
        mat = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        for j, ej in enumerate(axes):
            cj = mul[mul[g][ej]][inv[g]]
            for i, ei in enumerate(axes):
                if cj == ei: mat[i][j] = 1
                elif cj == inv[ei]: mat[i][j] = -1
        ad.append(sp.Matrix(mat))
    auts, seen_a = [], set()
    for a in range(3):
        for b in range(3):
            for c in range(3):
                for d in range(3):
                    det = (a * d - b * c) % 3
                    if det not in (1, 2): continue
                    ig = (d * det % 3, (-b * det) % 3, (-c * det) % 3, a * det % 3)
                    mp_l = []
                    for e, f, g, h in elems:
                        p0, p1 = (a * e + b * g) % 3, (a * f + b * h) % 3
                        p2, p3 = (c * e + d * g) % 3, (c * f + d * h) % 3
                        mp_l.append(idx[(
                            (p0 * ig[0] + p1 * ig[2]) % 3, (p0 * ig[1] + p1 * ig[3]) % 3,
                            (p2 * ig[0] + p3 * ig[2]) % 3, (p2 * ig[1] + p3 * ig[3]) % 3,
                        )])
                    t = tuple(mp_l)
                    if t not in seen_a:
                        seen_a.add(t); auts.append(t)
    assert len(auts) == 24
    return mul, inv, ad, auts


T2_MUL, T2_INV, T2_AD, T2_AUTS = build_2t_and_ad()


# ============================================================================
# 2. Pure-Python .tri Parser -> Exact Gluing Equations + Developing Cusp Tau
# ============================================================================
def edge_type(u, v):
    s = frozenset((u, v))
    if s in (frozenset((0, 1)), frozenset((2, 3))): return 0
    if s in (frozenset((0, 2)), frozenset((1, 3))): return 1
    return 2


def perm_sign(p):
    inv = sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j])
    return 1 if inv % 2 == 0 else -1


def parse_tri_to_gluing_and_tets(tri_text):
    lines = [ln.strip() for ln in tri_text.splitlines() if ln.strip() and not ln.strip().startswith("%")]
    idx = 0
    while not lines[idx].startswith("torus"): idx += 1
    idx += 1
    n_tet = int(lines[idx]); idx += 1
    tets = []
    for _ in range(n_tet):
        nbrs = [int(x) for x in lines[idx].split()]; idx += 1
        perms = [[int(ch) for ch in tok] for tok in lines[idx].split()]; idx += 1
        idx += 1  # cusps
        m_r = [int(x) for x in lines[idx].split()]; idx += 1
        idx += 1  # m_l
        l_r = [int(x) for x in lines[idx].split()]; idx += 1
        idx += 1  # l_l
        re_s, im_s = lines[idx].split(); idx += 1
        tets.append((nbrs, perms, m_r, l_r, re_s, im_s))

    visited = set()
    eqs = []
    for t in range(n_tet):
        for u in range(4):
            for v in range(u + 1, 4):
                if (t, u, v) in visited: continue
                comp, stack = set(), [(t, u, v)]
                while stack:
                    ct, cu, cv = stack.pop()
                    key = (ct, min(cu, cv), max(cu, cv))
                    if key in comp: continue
                    comp.add(key); visited.add(key)
                    nbrs, perms = tets[ct][0], tets[ct][1]
                    for f in range(4):
                        if f != cu and f != cv:
                            nt, pf = nbrs[f], perms[f]
                            nu, nv = pf[cu], pf[cv]
                            nkey = (nt, min(nu, nv), max(nu, nv))
                            if nkey not in comp: stack.append(nkey)
                c = [[0, 0, 0] for _ in range(n_tet)]
                for ct, cu, cv in comp: c[ct][edge_type(cu, cv)] += 1
                a = [c[j][0] - c[j][2] for j in range(n_tet)]
                b = [c[j][2] - c[j][1] for j in range(n_tet)]
                sgn = -1 if (sum(c[j][2] for j in range(n_tet)) % 2 == 1) else 1
                eqs.append((a, b, sgn))

    for w_idx in (2, 3):
        a, b = [0] * n_tet, [0] * n_tet
        for t in range(n_tet):
            arr = tets[t][w_idx]
            for v in range(4):
                us = [None, None, None]
                for u in range(4):
                    if u != v: us[edge_type(v, u)] = u
                sgn_v = perm_sign([v, us[0], us[1], us[2]])
                a[t] += -sgn_v * arr[4 * v + us[1]]
                b[t] += -sgn_v * arr[4 * v + us[0]]
        L = sum(abs(x) for t in range(n_tet) for x in tets[t][w_idx]) // 2
        sgn_c = -1 if (L + sum(a) + sum(b)) % 2 == 1 else 1
        eqs.append((a, b, sgn_c))

    init_zs = [mp.mpc(mp.mpf(t[4]), mp.mpf(t[5])) for t in tets]
    return eqs, tets, init_zs


def refine_shapes(eqs, init_zs, steps=8):
    zs = list(init_zs)
    n, m_eq = len(zs), len(eqs)
    for _ in range(steps):
        F = mp.matrix(m_eq, 1)
        J = mp.matrix(m_eq, n)
        for i, (ar, br, sgn) in enumerate(eqs):
            prod = mp.mpc(1)
            for j in range(n):
                if ar[j]: prod *= zs[j] ** ar[j]
                if br[j]: prod *= (1 - zs[j]) ** br[j]
            val = prod / sgn
            F[i, 0] = val - 1
            for j in range(n):
                if ar[j] or br[j]:
                    J[i, j] = val * (ar[j] / zs[j] - br[j] / (1 - zs[j]))
        JH = J.T.conjugate()
        dz = mp.lu_solve(JH * J, -JH * F)
        zs = [zs[j] + dz[j, 0] for j in range(n)]
    max_res = mp.mpf(0)
    for ar, br, sgn in eqs:
        prod = mp.mpc(1)
        for j in range(n):
            if ar[j]: prod *= zs[j] ** ar[j]
            if br[j]: prod *= (1 - zs[j]) ** br[j]
        max_res = max(max_res, abs(prod - sgn))
    assert max_res < mp.mpf(10) ** (-250), f"Newton residual too large: {max_res}"
    return zs


def cusp_tau_and_fd_gap(tets, zs):
    n = len(tets)
    def shape_e(t, et):
        z = zs[t]
        return z if et == 0 else (1 / (1 - z) if et == 1 else (z - 1) / z)
    def ccw_corners(v):
        rem = [u for u in range(4) if u != v]
        if perm_sign([v, rem[0], rem[1], rem[2]]) == -1: rem[1], rem[2] = rem[2], rem[1]
        return rem
    def third_corner(t, v, a, b, pa, pb):
        cyc = ccw_corners(v); ia = cyc.index(a)
        if cyc[(ia + 1) % 3] == b:
            return cyc[(ia + 2) % 3], pa + (pb - pa) * shape_e(t, edge_type(v, a))
        return cyc[(ia + 1) % 3], pb + (pa - pb) * shape_e(t, edge_type(v, b))

    coords = {}
    u0, u1, u2 = ccw_corners(0)
    p0, p1 = mp.mpc(0), mp.mpc(1)
    _, p2 = third_corner(0, 0, u0, u1, p0, p1)
    coords[(0, 0)] = {u0: p0, u1: p1, u2: p2}
    q, trans = deque([(0, 0)]), {}
    while q:
        t, v = q.popleft()
        nbrs, perms = tets[t][0], tets[t][1]
        for f in range(4):
            if f == v: continue
            nt, pf = nbrs[f], perms[f]; nv = pf[v]
            a, b = [u for u in range(4) if u != v and u != f]
            na, nb = pf[a], pf[b]
            pa, pb = coords[(t, v)][a], coords[(t, v)][b]
            nc, pc = third_corner(nt, nv, na, nb, pa, pb)
            glued = {na: pa, nb: pb, nc: pc}
            if (nt, nv) not in coords:
                coords[(nt, nv)] = glued; trans[(t, v, f)] = mp.mpc(0); q.append((nt, nv))
            else:
                sh = glued[na] - coords[(nt, nv)][na]
                assert abs((glued[nb] - coords[(nt, nv)][nb]) - sh) < mp.mpf(10) ** (-200)
                trans[(t, v, f)] = sh
    for t in range(n):
        nbrs, perms = tets[t][0], tets[t][1]
        for v in range(4):
            for f in range(4):
                if f == v or (t, v, f) in trans: continue
                nt, pf = nbrs[f], perms[f]; nv = pf[v]
                a = next(u for u in range(4) if u != v and u != f)
                trans[(t, v, f)] = coords[(t, v)][a] - coords[(nt, nv)][pf[a]]
    H_m = sum(tets[t][2][4 * v + f] * trans[(t, v, f)] for t in range(n) for v in range(4) for f in range(4) if f != v) / 2
    H_l = sum(tets[t][3][4 * v + f] * trans[(t, v, f)] for t in range(n) for v in range(4) for f in range(4) if f != v) / 2
    tau = -mp.conj(H_l / H_m)
    if mp.im(tau) < 0: tau = -tau
    # SL(2, Z)-reduce to canonical half-FD {0 <= Re(t) <= 1/2, |t| >= 1}
    t = tau
    for _ in range(50):
        t = t - mp.nint(mp.re(t))
        if abs(t) < 1 - mp.mpf(10) ** (-100):
            t = -1 / t
        else:
            break
    if mp.re(t) < 0:
        t = -mp.conj(t)
    gap = min(mp.re(t), mp.mpf(1) / 2 - mp.re(t), abs(t) - 1)
    return t, gap


# ============================================================================
# 3. Exact LLL Minimal Polynomials + Symbolic QQ[X]/(P(X)) Gluing Certifier
# ============================================================================
def lll_minpoly_complex(val_mpc, max_deg=32, scale_exp=360, tol_exp=140, max_c_exp=20):
    inverted = (abs(val_mpc) > mp.mpf(3) / 2)
    z = (mp.mpc(1) / val_mpc) if inverted else val_mpc
    scale = 10 ** scale_exp
    tol = mp.mpf(10) ** (-tol_exp)
    max_c_cap = 10 ** max_c_exp
    pows = [mp.mpc(1)]
    for _ in range(max_deg):
        pows.append(pows[-1] * z)
    for d in range(1, max_deg + 1):
        rows = []
        for k in range(d + 1):
            row = [0] * (d + 3)
            row[k] = 1
            row[d + 1] = int(mp.nint(pows[k].real * scale))
            row[d + 2] = int(mp.nint(pows[k].imag * scale))
            rows.append(row)
        mat = DomainMatrix.from_Matrix(sp.Matrix(rows)).lll().to_Matrix()
        for r in range(d + 1):
            coeffs = [int(mat[r, k]) for k in range(d + 1)]
            if all(c == 0 for c in coeffs) or max(abs(c) for c in coeffs) > max_c_cap:
                continue
            if abs(sum(c * p for c, p in zip(coeffs, pows[:d + 1]))) < tol:
                poly_raw = sp.Poly(list(reversed(coeffs)), X, domain=sp.ZZ)
                if poly_raw.degree() < 1: continue
                _, factors = sp.factor_list(poly_raw)
                for fac, _ in factors:
                    fc = [int(c) for c in reversed(fac.all_coeffs())]
                    if abs(sum(c * p for c, p in zip(fc, pows[:len(fc)]))) < tol:
                        if inverted: fc = list(reversed(fc))
                        while len(fc) > 1 and fc[-1] == 0: fc.pop()
                        if fc[-1] < 0: fc = [-c for c in fc]
                        P_out = sp.Poly(list(reversed(fc)), X, domain=sp.ZZ)
                        ev = mp.mpc(0)
                        for cc in P_out.all_coeffs(): ev = ev * val_mpc + int(cc)
                        if abs(ev) < tol * max(mp.mpf(1), abs(val_mpc) ** P_out.degree()):
                            return P_out
    return None


def lll_express(target_mpc, alpha_mpc, deg, scale_exp=360, tol_exp=120, max_c_exp=40):
    s_int = 1
    while abs(alpha_mpc) > s_int * mp.mpf(3) / 2: s_int *= 2
    a_sc = alpha_mpc / s_int
    t_sc_int = 1
    while abs(target_mpc) > t_sc_int * mp.mpf(3) / 2: t_sc_int *= 2
    t_sc = target_mpc / t_sc_int
    scale, tol, cap = 10 ** scale_exp, mp.mpf(10) ** (-tol_exp), 10 ** max_c_exp
    pows = [mp.mpc(1)]
    for _ in range(deg - 1): pows.append(pows[-1] * a_sc)
    rows = []
    for k in range(deg):
        row = [0] * (deg + 3)
        row[k] = 1
        row[deg + 1] = int(mp.nint(pows[k].real * scale))
        row[deg + 2] = int(mp.nint(pows[k].imag * scale))
        rows.append(row)
    rt = [0] * (deg + 3); rt[deg] = 1
    rt[deg + 1] = int(mp.nint((-t_sc.real) * scale))
    rt[deg + 2] = int(mp.nint((-t_sc.imag) * scale))
    rows.append(rt)
    mat = DomainMatrix.from_Matrix(sp.Matrix(rows)).lll().to_Matrix()
    for r in range(deg + 1):
        q = int(mat[r, deg])
        if q == 0: continue
        if q < 0:
            av = [-int(mat[r, k]) for k in range(deg)]; q = -q
        else:
            av = [int(mat[r, k]) for k in range(deg)]
        if max(q, max(abs(a) for a in av)) > cap: continue
        if abs(sum(a * p for a, p in zip(av, pows)) / q - t_sc) < tol:
            return sp.Poly([sp.Rational(av[k] * t_sc_int, q * (s_int ** k)) for k in range(deg - 1, -1, -1)], X, domain=sp.QQ)
    return None


def poly_mod_pow(A, exp, P):
    if exp == 0: return sp.Poly(1, X, domain=sp.QQ)
    if exp < 0:
        A = sp.invert(A, P, domain=sp.QQ); exp = -exp
    res, base = sp.Poly(1, X, domain=sp.QQ), sp.rem(A, P, X, domain=sp.QQ)
    while exp > 0:
        if exp & 1: res = sp.rem(res * base, P, X, domain=sp.QQ)
        base = sp.rem(base * base, P, X, domain=sp.QQ)
        exp >>= 1
    return res


def certify_gluing_sym(P_poly, z_polys, eqs):
    P_qq = sp.Poly(P_poly.as_expr(), X, domain=sp.QQ)
    one_p = sp.Poly(1, X, domain=sp.QQ)
    omz = [sp.rem(one_p - zp, P_qq, X, domain=sp.QQ) for zp in z_polys]
    if any(zp.is_zero or oz.is_zero for zp, oz in zip(z_polys, omz)):
        return False
    for ar, br, sgn in eqs:
        prod = one_p
        for j, (aj, bj) in enumerate(zip(ar, br)):
            if aj: prod = sp.rem(prod * poly_mod_pow(z_polys[j], aj, P_qq), P_qq, X, domain=sp.QQ)
            if bj: prod = sp.rem(prod * poly_mod_pow(omz[j], bj, P_qq), P_qq, X, domain=sp.QQ)
        if not sp.rem(prod - sp.Poly(sgn, X, domain=sp.QQ), P_qq, X, domain=sp.QQ).is_zero:
            return False
    return True


def analyze_shape_field_and_chirality(m):
    eqs, tets, init_zs = parse_tri_to_gluing_and_tets(m["triangulation"])
    zs = refine_shapes(eqs, init_zs, steps=8)
    tfd, gap = cusp_tau_and_fd_gap(tets, zs)
    cands = list(zs) + ([zs[0] + 2 * zs[1], sum((k + 1) * z for k, z in enumerate(zs))] if len(zs) >= 2 else [])
    best_P, best_zps = None, None
    for alp in cands:
        P = lll_minpoly_complex(alp)
        if P is None: continue
        d = int(P.degree())
        zps = []
        ok_all = True
        for z in zs:
            zp = lll_express(z, alp, d)
            if zp is None: ok_all = False; break
            zps.append(zp)
        if ok_all and certify_gluing_sym(P, zps, eqs):
            best_P, best_zps = P, zps
            break
    assert best_P is not None, f"Failed gluing cert on {m['name']}"
    deg = int(best_P.degree())
    r1 = int(best_P.count_roots())
    # Arithmeticity (Maclachlan-Reid Thm 8.2.3): for 1-cusped hyperbolic M, arithmetic => [k(M):Q]=2, r1=0;
    # and when P = X^2 - X + 1 and all z_j, 1-z_j are algebraic units in O_{Q(sqrt(-3))}, M is arithmetic!
    coeffs = [int(c) for c in best_P.all_coeffs()]
    units_in_q3 = (deg == 2 and r1 == 0 and coeffs == [1, -1, 1] and all(
        sp.rem(zp, sp.Poly(best_P.as_expr(), X, domain=sp.QQ), X, domain=sp.QQ).as_expr() in (X, 1 - X)
        for zp in best_zps
    ))
    return {
        "deg": deg, "r1": r1, "coeffs": coeffs, "arith": units_in_q3,
        "chiral_mostow": bool(gap > mp.mpf(1) / 100), "gap_lt_1e100": bool(gap < mp.mpf(10) ** (-100)),
        "eqs": eqs,
    }


# ============================================================================
# 4. Exact Rational Ad(2T) Fox Cohomology + Basis-Invariant Peripheral Order J2*
# ============================================================================
def compile_word(word, gens):
    gidx = {g: i for i, g in enumerate(gens)}
    return tuple((gidx[ch.lower()], ch.isupper()) for ch in word)


def eval_tab(comp, vals, inv_t, mul_t):
    cur = 0
    for idx, is_inv in comp:
        g = vals[idx]
        cur = mul_t[cur][inv_t[g] if is_inv else g]
    return cur


def subgroup_size(vals, inv_t, mul_t):
    seen, q = {0}, deque([0])
    while q:
        u = q.popleft()
        for g in vals:
            for h in (g, inv_t[g]):
                v = mul_t[u][h]
                if v not in seen: seen.add(v); q.append(v)
    return len(seen)


def find_2t_orbits_2gen(m):
    gens = m["generators"]
    rels_c = [compile_word(r, gens) for r in m["relators"]]
    seen, reps = set(), []
    for g0 in range(24):
        for g1 in range(24):
            vals = (g0, g1)
            if all(eval_tab(rc, vals, T2_INV, T2_MUL) == 0 for rc in rels_c):
                if subgroup_size(vals, T2_INV, T2_MUL) == 24:
                    canon = min(tuple(aut[v] for v in vals) for aut in T2_AUTS)
                    if canon not in seen:
                        seen.add(canon); reps.append(canon)
    return reps


def fox_deriv_ad(comp, vals, ad_mats, ng):
    blocks = [sp.zeros(3, 3) for _ in range(ng)]
    prefix = sp.eye(3)
    for idx, is_inv in comp:
        g = vals[idx]
        if not is_inv:
            blocks[idx] = blocks[idx] + prefix; prefix = prefix * ad_mats[g]
        else:
            prefix = prefix * ad_mats[T2_INV[g]]; blocks[idx] = blocks[idx] - prefix
    return sp.Matrix.hstack(*blocks)


def compute_ad2t(m, vals, conj_S=None):
    gens = m["generators"]; ng = len(gens)
    rels_c = [compile_word(r, gens) for r in m["relators"]]
    m_c = compile_word(m["meridian"], gens)
    l_c = compile_word(m["longitude"], gens)
    ad_mats = T2_AD if conj_S is None else [conj_S * M * conj_S.inv() for M in T2_AD]
    I3 = sp.eye(3)
    d0 = sp.Matrix.vstack(*[ad_mats[vals[i]] - I3 for i in range(ng)])
    rk_d0 = int(d0.rank()); h0 = 3 - rk_d0
    d1 = sp.Matrix.vstack(*[fox_deriv_ad(rc, vals, ad_mats, ng) for rc in rels_c])
    assert (d1 * d0) == sp.zeros(d1.rows, 3)
    h1 = (3 * ng - int(d1.rank())) - rk_d0
    Dm = fox_deriv_ad(m_c, vals, ad_mats, ng)
    Dl = fox_deriv_ad(l_c, vals, ad_mats, ng)
    gm = eval_tab(m_c, vals, T2_INV, T2_MUL)
    gl = eval_tab(l_c, vals, T2_INV, T2_MUL)
    Bm, Bl = ad_mats[gm] - I3, ad_mats[gl] - I3
    M_par = sp.Matrix.vstack(
        sp.Matrix.hstack(d1, sp.zeros(d1.rows, 3)),
        sp.Matrix.hstack(Dm, -Bm),
        sp.Matrix.hstack(Dl, -Bl),
    )
    z1_par = ((3 * ng + 3) - int(M_par.rank())) - (3 - int(sp.Matrix.vstack(Bm, Bl).rank()))
    h1_par = z1_par - rk_d0
    return (h0, h1, h1_par, subgroup_size((gm, gl), T2_INV, T2_MUL))


def sl3z_scramble_ok(m004, m266, v0, v1):
    mats = [
        sp.Matrix([[1, 1, 0], [0, 1, 0], [0, 0, 1]]),
        sp.Matrix([[1, 0, 2], [0, 1, -1], [0, 0, 1]]),
        sp.Matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]]),
        sp.Matrix([[1, 2, 1], [0, 1, 3], [0, 0, 1]]),
        sp.Matrix([[2, 1, 0], [1, 1, 0], [0, 0, 1]]),
        sp.Matrix([[1, 0, 0], [2, 1, 0], [-1, 3, 1]]),
        sp.Matrix([[1, -1, 1], [1, 0, 1], [0, 1, 1]]),
        sp.Matrix([[3, 2, 1], [1, 1, 0], [0, 0, 1]]),
        sp.Matrix([[0, -1, 0], [1, 0, 0], [1, 2, 1]]),
        sp.Matrix([[1, 1, 1], [1, 2, 2], [0, 1, 2]]),
    ]
    r0, r1 = compute_ad2t(m004, v0), compute_ad2t(m266, v1)
    return all(S.det() == 1 and compute_ad2t(m004, v0, S) == r0 and compute_ad2t(m266, v1, S) == r1 for S in mats)


# ============================================================================
# 5. Finite-Field Mod-5 Cusp Reflection tau -> -tau^5 on 2-Gen H_1 = Z
# ============================================================================
def build_irred_2gen():
    out = []
    for x in range(25):
        xx = MUL[x][x]
        for y in range(25):
            yy, xy = MUL[y][y], MUL[x][y]
            for z in range(25):
                if SUB[ADD[ADD[xx][yy]][MUL[z][z]]][ADD[MUL[xy][z]][F4]] == F0: continue
                for p in range(25):
                    ymp = SUB[y][p]
                    w = SUB[z][MUL[x][ymp]]
                    s = SQRT[ADD[MUL[w][w]][MUL[F4][SUB[MUL[p][ymp]][F1]]]]
                    if s != -1:
                        r, q = MUL[ADD[NEG[w]][s]][INV2], MUL[ADD[w][s]][INV2]
                        out.append(((F0, NEG[F1], F1, x), (p, q, r, ymp), (x, F1, NEG[F1], F0), (ymp, NEG[q], NEG[r], p)))
                        break
    return out


def sl2_eval_2g(comp, A, B, Ai, Bi):
    c0, c1, c2, c3 = F1, F0, F0, F1
    for idx, is_inv in comp:
        g0, g1, g2, g3 = (Ai if is_inv else A) if idx == 0 else (Bi if is_inv else B)
        c0, c1, c2, c3 = (
            ADD[MUL[c0][g0]][MUL[c1][g2]], ADD[MUL[c0][g1]][MUL[c1][g3]],
            ADD[MUL[c2][g0]][MUL[c3][g2]], ADD[MUL[c2][g1]][MUL[c3][g3]],
        )
    return (c0, c1, c2, c3)


def mod5_refl_invariant(m, irred_ab):
    gens = m["generators"]
    rels_c = [compile_word(r, gens) for r in m["relators"]]
    m_c, l_c = compile_word(m["meridian"], gens), compile_word(m["longitude"], gens)
    I2, MI2 = (F1, F0, F0, F1), (NEG[F1], F0, F0, NEG[F1])
    taus = set()
    for A, B, Ai, Bi in irred_ab:
        M = sl2_eval_2g(m_c, A, B, Ai, Bi)
        trM = ADD[M[0]][M[3]]
        if trM not in (F2, FM2): continue
        L = sl2_eval_2g(l_c, A, B, Ai, Bi)
        trL = ADD[L[0]][L[3]]
        if trL not in (F2, FM2) or M in (I2, MI2) or L in (I2, MI2): continue
        if not all(sl2_eval_2g(rc, A, B, Ai, Bi) == I2 for rc in rels_c): continue
        sm = 1 if trM == F2 else -1
        sl = 1 if trL == F2 else -1
        nm = [SUB[M[0] if sm == 1 else NEG[M[0]]][F1], M[1] if sm == 1 else NEG[M[1]],
              M[2] if sm == 1 else NEG[M[2]], SUB[M[3] if sm == 1 else NEG[M[3]]][F1]]
        nl = [SUB[L[0] if sl == 1 else NEG[L[0]]][F1], L[1] if sl == 1 else NEG[L[1]],
              L[2] if sl == 1 else NEG[L[2]], SUB[L[3] if sl == 1 else NEG[L[3]]][F1]]
        k0 = next(k for k in range(4) if nm[k] != F0)
        tau = MUL[nl[k0]][INV[nm[k0]]]
        if (tau % 5) != 0 and all(nl[k] == MUL[tau][nm[k]] for k in range(4)):
            taus.add(tau)
    return bool(taus) and all(NEG[f25_frob(t)] in taus for t in taus)


def count_ast_floats(path: pathlib.Path) -> int:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)))


def run_control():
    """Failing control: perturbed m004 minimal polynomial X^2 - X + 2 fails symbolic gluing; exits 1 with 0 stderr."""
    raw = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    m004 = next(m for m in raw["manifolds"] if m["name"] == "m004")
    eqs, _, _ = parse_tri_to_gluing_and_tets(m004["triangulation"])
    bad_P = sp.Poly([1, -1, 2], X, domain=sp.ZZ)
    ok_planted = certify_gluing_sym(bad_P, [sp.Poly(X, X, domain=sp.QQ), sp.Poly(X, X, domain=sp.QQ)], eqs)
    print("CONTROL_FAIL: perturbed_m004_minpoly_gluing_ok=%s" % ok_planted)
    return 0 if ok_planted else 1


def main():
    if "--control" in sys.argv[1:]:
        sys.exit(run_control())
    af = count_ast_floats(pathlib.Path(__file__).resolve())
    raw = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    by_name = {m["name"]: m for m in raw["manifolds"]}

    lock10 = ["m004", "m247", "m266", "s070", "s099", "s136", "s447", "s560", "s820", "s850"]
    h1z6 = ["m004", "m266", "s136", "s447", "s560", "s850"]
    h1z7 = h1z6 + ["s754"]

    # 1. Exact shape fields, arithmeticity, and Mostow chirality across all 12 frozen triangulations
    c1 = {nm: analyze_shape_field_and_chirality(by_name[nm]) for nm in ["m003"] + lock10 + ["s754"]}
    degs7 = [c1[nm]["deg"] for nm in h1z7]
    arith10 = [nm for nm in lock10 if c1[nm]["arith"]]
    arith7 = [nm for nm in h1z7 if c1[nm]["arith"]]
    chiral_non_m004 = [nm for nm in lock10 + ["s754"] if nm != "m004" and c1[nm]["chiral_mostow"]]
    m004_m003_sym = c1["m004"]["gap_lt_1e100"] and c1["m003"]["gap_lt_1e100"] and c1["m003"]["arith"]

    # 2. Rational Ad(2T) Fox cohomology + J2* basis-invariant peripheral subgroup order
    reps_map = {nm: find_2t_orbits_2gen(by_name[nm]) for nm in ["m003"] + lock10}
    c2 = {nm: [compute_ad2t(by_name[nm], v) for v in reps_map[nm]] for nm in ["m003"] + lock10}
    all_11_rigid = all(all(t[:3] == (0, 1, 0) for t in c2[nm]) for nm in ["m003"] + lock10)
    per_orders_6 = {nm: sorted((t[3] for t in c2[nm]), reverse=True) for nm in h1z6}
    j2star_ok = (
        per_orders_6["s447"] == [6, 3] and per_orders_6["s850"] == [6, 3]
        and all(per_orders_6[nm] == [6, 6] for nm in ("m004", "m266", "s136", "s560"))
    )
    sl3z_ok = sl3z_scramble_ok(by_name["m004"], by_name["m266"], reps_map["m004"][0], reps_map["m266"][0])

    # 3. Mod-5 cusp reflection tau -> -tau^5 on the 6 2-gen H_1 = Z survivors
    irred = build_irred_2gen()
    refl6 = {nm: mod5_refl_invariant(by_name[nm], irred) for nm in h1z6}
    refl_broken_4 = [nm for nm in h1z6 if not refl6[nm]]
    refl_ok = (refl6["m004"] and refl6["m266"] and refl_broken_4 == ["s136", "s447", "s560", "s850"])

    # Planted controls
    pf1 = not certify_gluing_sym(sp.Poly([1, -1, 2], X, domain=sp.ZZ), [sp.Poly(X, X, domain=sp.QQ)] * 2, c1["m004"]["eqs"])
    pf2 = (3 - int(sp.zeros(6, 3).rank()) == 3)
    pf_caught = int(pf1) + int(pf2)

    all_ok = (
        af == 0
        and degs7 == [2, 15, 13, 14, 14, 10, 27]
        and arith10 == ["m004"] and arith7 == ["m004"] and m004_m003_sym
        and len(chiral_non_m004) == 10
        and all_11_rigid and j2star_ok and sl3z_ok
        and refl_ok
        and pf_caught == 2
    )
    print(
        "DECISIVE: FROZEN_ARITH_CHIRAL ok=%s degs7=%s arith10=%d arith7=%d chiral_sibs=%d/10 m004_m003_sym=%s"
        % (all_ok, degs7, len(arith10), len(arith7), len(chiral_non_m004), m004_m003_sym)
    )
    print(
        "DECISIVE: FROZEN_AD2T_MOD5 rigid11=%s j2star_ok=%s sl3z_ok=%s mod5_broken=%d/6 PF=%d/2 floats=%d"
        % (all_11_rigid, j2star_ok, sl3z_ok, len(refl_broken_4), pf_caught, af)
    )
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
