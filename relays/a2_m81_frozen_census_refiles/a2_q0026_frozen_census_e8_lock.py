#!/usr/bin/env python3
"""
Card A2-FROZEN-CENSUS-E8-LOCK (Q0026 census split over M81 frozen census) —
Exhaustive D_5 / BD_5 / C_4, Thurston F_25 Gluing, and Triangulation-Independent
Fricke SL(2, F_25) Two-Register Lock Census Across All 1,199 Orientable 1-Cusped
Hyperbolic Census Manifolds (<= 6 Tetrahedra).

Input: a2_frozen_census_1199_proj.json, exact zero-float projection of origin/main
(5b3f8ecfb) data/census/census_le6_one_cusped.json
(SHA-256 217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d).

Seat code: fam3-v1-high-03 (agy-002/verify). Standard library only.
Zero AST/JSON float literals. Read-only default run. Strictly 0 of 19.
"""
import ast
import itertools
import json
import pathlib
import sys
from collections import Counter, deque

HERE = pathlib.Path(__file__).resolve().parent
DATA_JSON = HERE / "a2_frozen_census_1199_proj.json"

# ============================================================================
# 1. Exact F_25 = F_5[d]/(d^2 - 2), BD_5 (order 20), D_5 (order 10), 2T (order 24)
# ============================================================================
ADD = [[0] * 25 for _ in range(25)]
SUB = [[0] * 25 for _ in range(25)]
MUL = [[0] * 25 for _ in range(25)]
NEG = [0] * 25
INV = [0] * 25
SQRT = [-1] * 25
OMZ = [0] * 25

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
    OMZ[_i] = SUB[F1][_i]

_PRIM_G = -1
for _cand in range(1, 25):
    _cur, _o = _cand, 1
    while _cur != F1:
        _cur = MUL[_cur][_cand]
        _o += 1
    if _o == 24:
        _PRIM_G = _cand
        break
DLOG = [-1] * 25
_cur = F1
for _e in range(24):
    DLOG[_cur] = _e
    _cur = MUL[_cur][_PRIM_G]

BD_MUL = [[0] * 20 for _ in range(20)]
BD_INV = [0] * 20
BD_ORD = [0] * 20
for _x in range(20):
    _a, _k = divmod(_x, 4)
    _sgn = 1 if (_k % 2 == 0) else -1
    BD_INV[_x] = (((-_sgn * _a) % 5) * 4) + ((-_k) % 4)
    for _y in range(20):
        _b, _l = divmod(_y, 4)
        BD_MUL[_x][_y] = (((_a + _sgn * _b) % 5) * 4) + ((_k + _l) % 4)
for _x in range(20):
    _c, _o = _x, 1
    while _c != 0:
        _c = BD_MUL[_c][_x]
        _o += 1
    BD_ORD[_x] = _o

BD_CONJ_REPS = []
_seen = set()
for _x in range(20):
    if _x not in _seen:
        _cls = {BD_MUL[BD_MUL[_g][_x]][BD_INV[_g]] for _g in range(20)}
        BD_CONJ_REPS.append((_x, len(_cls)))
        _seen.update(_cls)

D5_MUL = [[0] * 10 for _ in range(10)]
D5_INV = [0] * 10
for _x in range(10):
    _a, _e = divmod(_x, 2)
    _sgn = 1 if _e == 0 else -1
    D5_INV[_x] = (((-_sgn * _a) % 5) * 2) + _e
    for _y in range(10):
        _b, _f = divmod(_y, 2)
        D5_MUL[_x][_y] = (((_a + _sgn * _b) % 5) * 2) + ((_e + _f) % 2)

D5_CONJ_REPS = []
_seen = set()
for _x in range(10):
    if _x not in _seen:
        _cls = {D5_MUL[D5_MUL[_g][_x]][D5_INV[_g]] for _g in range(10)}
        D5_CONJ_REPS.append((_x, len(_cls)))
        _seen.update(_cls)


def build_sl2_f3():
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
    conj, seen = [], set()
    for x in range(24):
        if x not in seen:
            cls = {mul[mul[g][x]][inv[g]] for g in range(24)}
            conj.append((x, len(cls)))
            seen.update(cls)
    return mul, inv, conj


T2_MUL, T2_INV, T2_CONJ = build_sl2_f3()


def compile_word(word, gens):
    gidx = {g: i for i, g in enumerate(gens)}
    return tuple((gidx[ch.lower()], ch.isupper()) for ch in word)


def eval_tab(comp, vals, inv_tab, mul_tab):
    cur = 0
    for idx, is_inv in comp:
        g = vals[idx]
        cur = mul_tab[cur][inv_tab[g] if is_inv else g]
    return cur


def subgroup_set(gens, inv_tab, mul_tab):
    seen = {0}
    q = deque([0])
    while q:
        u = q.popleft()
        for g in gens:
            for h in (g, inv_tab[g]):
                v = mul_tab[u][h]
                if v not in seen:
                    seen.add(v)
                    q.append(v)
    return seen


def bd5_abelian_type(h1, h2):
    sub = subgroup_set((h1, h2), BD_INV, BD_MUL)
    n = len(sub)
    if n == 1: return "C1"
    if n == 2: return "C2"
    if n == 4: return "C4"
    if n == 5: return "C5"
    if n == 10: return "C10" if all(BD_MUL[x][y] == BD_MUL[y][x] for x in sub for y in sub) else "D5_nonab"
    return f"ord_{n}"


def analyze_d5_bd5(m):
    gens = m["generators"]
    ng = len(gens)
    rels_c = [compile_word(r, gens) for r in m["relators"]]
    m_c = compile_word(m["meridian"], gens)
    l_c = compile_word(m["longitude"], gens)

    d5_surj = 0
    if ng == 2:
        for g0 in range(10):
            for g1 in range(10):
                if (g0 % 2 == 0 and g1 % 2 == 0) or g0 == g1 or g0 == 0 or g1 == 0:
                    continue
                vals = (g0, g1)
                if all(eval_tab(rc, vals, D5_INV, D5_MUL) == 0 for rc in rels_c):
                    if len(subgroup_set(vals, D5_INV, D5_MUL)) == 10:
                        d5_surj += 1
    else:
        for g0, mult in D5_CONJ_REPS:
            for g1 in range(10):
                for g2 in range(10):
                    if g0 % 2 == 0 and g1 % 2 == 0 and g2 % 2 == 0:
                        continue
                    vals = (g0, g1, g2)
                    if all(eval_tab(rc, vals, D5_INV, D5_MUL) == 0 for rc in rels_c):
                        if len(subgroup_set(vals, D5_INV, D5_MUL)) == 10:
                            d5_surj += mult

    bd5_surj = 0
    hper_types = set()
    c4_betas = set()
    if d5_surj > 0:
        if ng == 2:
            for g0 in range(20):
                for g1 in range(20):
                    if ((g0 & 1) == 0) and ((g1 & 1) == 0):
                        continue
                    vals = (g0, g1)
                    if all(eval_tab(rc, vals, BD_INV, BD_MUL) == 0 for rc in rels_c):
                        if len(subgroup_set(vals, BD_INV, BD_MUL)) == 20:
                            bd5_surj += 1
                            hm = eval_tab(m_c, vals, BD_INV, BD_MUL)
                            hl = eval_tab(l_c, vals, BD_INV, BD_MUL)
                            ht = bd5_abelian_type(hm, hl)
                            hper_types.add(ht)
                            if ht == "C4":
                                c4_betas.add((1 if BD_ORD[hm] == 4 else 0, 1 if BD_ORD[hl] == 4 else 0))
        else:
            for g0, mult in BD_CONJ_REPS:
                for g1 in range(20):
                    for g2 in range(20):
                        if ((g0 & 1) == 0) and ((g1 & 1) == 0) and ((g2 & 1) == 0):
                            continue
                        vals = (g0, g1, g2)
                        if all(eval_tab(rc, vals, BD_INV, BD_MUL) == 0 for rc in rels_c):
                            if len(subgroup_set(vals, BD_INV, BD_MUL)) == 20:
                                bd5_surj += mult
                                hm = eval_tab(m_c, vals, BD_INV, BD_MUL)
                                hl = eval_tab(l_c, vals, BD_INV, BD_MUL)
                                ht = bd5_abelian_type(hm, hl)
                                hper_types.add(ht)
                                if ht == "C4":
                                    c4_betas.add((1 if BD_ORD[hm] == 4 else 0, 1 if BD_ORD[hl] == 4 else 0))
    return {"d5_surj": d5_surj, "bd5_surj": bd5_surj, "hper_types": hper_types, "c4_betas": c4_betas}


def solve_gluing_f25(gluing_rect, num_tet):
    dom = [z for z in range(1, 25) if z != F1]
    is_nf5 = [0 if (z % 5 == 0) else 1 for z in dom]
    dz = [DLOG[z] for z in dom]
    doz = [DLOG[OMZ[z]] for z in dom]
    eqs = []
    for a_row, b_row, sgn in gluing_rect:
        ra = [a_row[j] % 24 for j in range(num_tet)]
        rb = [b_row[j] % 24 for j in range(num_tet)]
        if any(ra) or any(rb):
            eqs.append((ra, rb, 0 if sgn == 1 else 12))
    m_eq = len(eqs)
    if m_eq == 0:
        return (True, True)

    nL = num_tet // 2
    best_split, best_score = None, -1
    all_vars = tuple(range(num_tet))
    for L_vars in itertools.combinations(all_vars, nL):
        L_set = set(L_vars)
        R_vars = tuple(v for v in all_vars if v not in L_set)
        lo = [i for i in range(m_eq) if all(eqs[i][0][j] == 0 and eqs[i][1][j] == 0 for j in R_vars)]
        ro = [i for i in range(m_eq) if all(eqs[i][0][j] == 0 and eqs[i][1][j] == 0 for j in L_vars)]
        if len(lo) + len(ro) > best_score:
            best_score = len(lo) + len(ro)
            best_split = (L_vars, R_vars, lo, ro)
    L_vars, R_vars, L_only, R_only = best_split
    shared = [i for i in range(m_eq) if i not in L_only and i not in R_only]
    nS, nLo, nRo, nR = len(shared), len(L_only), len(R_only), len(R_vars)

    def make_side(vlist, only_eqs, neg_sh):
        ot_all, st_all = [], []
        for j in vlist:
            ot, st = [], []
            for zi in range(23):
                d1, d2 = dz[zi], doz[zi]
                ot.append(tuple((eqs[i][0][j] * d1 + eqs[i][1][j] * d2) % 24 for i in only_eqs))
                st.append(tuple((-(eqs[i][0][j] * d1 + eqs[i][1][j] * d2) if neg_sh else (eqs[i][0][j] * d1 + eqs[i][1][j] * d2)) % 24 for i in shared))
            ot_all.append(ot); st_all.append(st)
        return ot_all, st_all

    lo_L, sh_L = make_side(L_vars, L_only, False)
    ro_R, sh_R = make_side(R_vars, R_only, True)
    rhs_Lo = tuple(eqs[i][2] for i in L_only)
    rhs_Ro = tuple(eqs[i][2] for i in R_only)
    rhs_S = tuple(eqs[i][2] for i in shared)

    left_map = {}
    if nL == 1:
        o0, s0 = lo_L[0], sh_L[0]
        for z0 in range(23):
            if nLo and o0[z0] != rhs_Lo: continue
            k = 0
            for v in s0[z0]: k = (k << 5) | v
            left_map[k] = left_map.get(k, 0) | (2 if is_nf5[z0] else 1)
    elif nL == 2:
        o0, o1 = lo_L[0], lo_L[1]; s0, s1 = sh_L[0], sh_L[1]
        for z0 in range(23):
            oz0, sz0, nf0 = o0[z0], s0[z0], is_nf5[z0]
            for z1 in range(23):
                if nLo and any((oz0[c] + o1[z1][c]) % 24 != rhs_Lo[c] for c in range(nLo)): continue
                sz1 = s1[z1]; k = 0
                for c in range(nS): k = (k << 5) | ((sz0[c] + sz1[c]) % 24)
                left_map[k] = left_map.get(k, 0) | (2 if (nf0 or is_nf5[z1]) else 1)
    else:
        o0, o1, o2 = lo_L[0], lo_L[1], lo_L[2]; s0, s1, s2 = sh_L[0], sh_L[1], sh_L[2]
        for z0 in range(23):
            oz0, sz0, nf0 = o0[z0], s0[z0], is_nf5[z0]
            for z1 in range(23):
                oz01 = [(oz0[c] + o1[z1][c]) % 24 for c in range(nLo)] if nLo else None
                sz01 = [(sz0[c] + s1[z1][c]) % 24 for c in range(nS)]
                nf01 = nf0 or is_nf5[z1]
                for z2 in range(23):
                    if nLo and any((oz01[c] + o2[z2][c]) % 24 != rhs_Lo[c] for c in range(nLo)): continue
                    sz2 = s2[z2]; k = 0
                    for c in range(nS): k = (k << 5) | ((sz01[c] + sz2[c]) % 24)
                    left_map[k] = left_map.get(k, 0) | (2 if (nf01 or is_nf5[z2]) else 1)

    if not left_map:
        return (False, False)

    has_f5, has_f25 = False, False
    if nR == 1:
        o0, s0 = ro_R[0], sh_R[0]
        for z0 in range(23):
            if nRo and o0[z0] != rhs_Ro: continue
            k = 0
            for c in range(nS): k = (k << 5) | ((rhs_S[c] + s0[z0][c]) % 24)
            mask = left_map.get(k, 0)
            if mask:
                if not is_nf5[z0] and (mask & 1): has_f5 = True
                if is_nf5[z0] or (mask & 2): has_f25 = True
                if has_f5 and has_f25: return (True, True)
    elif nR == 2:
        o0, o1 = ro_R[0], ro_R[1]; s0, s1 = sh_R[0], sh_R[1]
        for z0 in range(23):
            oz0, nf0 = o0[z0], is_nf5[z0]
            sz0 = [(rhs_S[c] + s0[z0][c]) % 24 for c in range(nS)]
            for z1 in range(23):
                if nRo and any((oz0[c] + o1[z1][c]) % 24 != rhs_Ro[c] for c in range(nRo)): continue
                sz1 = s1[z1]; k = 0
                for c in range(nS): k = (k << 5) | ((sz0[c] + sz1[c]) % 24)
                mask = left_map.get(k, 0)
                if mask:
                    nf = nf0 or is_nf5[z1]
                    if not nf and (mask & 1): has_f5 = True
                    if nf or (mask & 2): has_f25 = True
                    if has_f5 and has_f25: return (True, True)
    else:
        o0, o1, o2 = ro_R[0], ro_R[1], ro_R[2]; s0, s1, s2 = sh_R[0], sh_R[1], sh_R[2]
        for z0 in range(23):
            oz0, nf0 = o0[z0], is_nf5[z0]
            sz0 = [(rhs_S[c] + s0[z0][c]) % 24 for c in range(nS)]
            for z1 in range(23):
                oz01 = [(oz0[c] + o1[z1][c]) % 24 for c in range(nRo)] if nRo else None
                sz01 = [(sz0[c] + s1[z1][c]) % 24 for c in range(nS)]
                nf01 = nf0 or is_nf5[z1]
                for z2 in range(23):
                    if nRo and any((oz01[c] + o2[z2][c]) % 24 != rhs_Ro[c] for c in range(nRo)): continue
                    sz2 = s2[z2]; k = 0
                    for c in range(nS): k = (k << 5) | ((sz01[c] + sz2[c]) % 24)
                    mask = left_map.get(k, 0)
                    if mask:
                        nf = nf01 or is_nf5[z2]
                        if not nf and (mask & 1): has_f5 = True
                        if nf or (mask & 2): has_f25 = True
                        if has_f5 and has_f25: return (True, True)
    return (has_f5, has_f25)


def build_all_irred_sl2_f25():
    out = []
    for x in range(25):
        xx = MUL[x][x]
        for y in range(25):
            yy = MUL[y][y]
            xy = MUL[x][y]
            for z in range(25):
                D = SUB[ADD[ADD[xx][yy]][MUL[z][z]]][ADD[MUL[xy][z]][F4]]
                if D == F0:
                    continue
                for p in range(25):
                    ymp = SUB[y][p]
                    w = SUB[z][MUL[x][ymp]]
                    u = SUB[MUL[p][ymp]][F1]
                    s = SQRT[ADD[MUL[w][w]][MUL[F4][u]]]
                    if s != -1:
                        r = MUL[ADD[NEG[w]][s]][INV2]
                        q = MUL[ADD[w][s]][INV2]
                        out.append((x, y, z, (F0, NEG[F1], F1, x), (p, q, r, ymp), (x, F1, NEG[F1], F0), (ymp, NEG[q], NEG[r], p)))
                        break
    return out


def sl2_mul(M, N):
    return (
        ADD[MUL[M[0]][N[0]]][MUL[M[1]][N[2]]],
        ADD[MUL[M[0]][N[1]]][MUL[M[1]][N[3]]],
        ADD[MUL[M[2]][N[0]]][MUL[M[3]][N[2]]],
        ADD[MUL[M[2]][N[1]]][MUL[M[3]][N[3]]],
    )


def sl2_eval_2gen(comp, A, B, Ai, Bi):
    _ADD, _MUL = ADD, MUL
    c0, c1, c2, c3 = F1, F0, F0, F1
    for idx, is_inv in comp:
        g0, g1, g2, g3 = (Ai if is_inv else A) if idx == 0 else (Bi if is_inv else B)
        c0, c1, c2, c3 = (
            _ADD[_MUL[c0][g0]][_MUL[c1][g2]],
            _ADD[_MUL[c0][g1]][_MUL[c1][g3]],
            _ADD[_MUL[c2][g0]][_MUL[c3][g2]],
            _ADD[_MUL[c2][g1]][_MUL[c3][g3]],
        )
    return (c0, c1, c2, c3)


def sl2_exceeds_240(A, B, Ai, Bi):
    I2 = (F1, F0, F0, F1)
    seen = {I2}
    q = deque([I2])
    for_g = (A, B, Ai, Bi)
    while q:
        u = q.popleft()
        for g in for_g:
            v = sl2_mul(u, g)
            if v not in seen:
                seen.add(v)
                if len(seen) > 240:
                    return True
                q.append(v)
    return False


def _fast_tr_kind(w):
    if w in ("a", "A"): return 0
    if w in ("b", "B"): return 1
    if w in ("ab", "ba", "BA", "AB"): return 2
    return -1


def analyze_sl2_f25_2gen(m, irred_ab):
    gens = m["generators"]
    rels_c = sorted([compile_word(r, gens) for r in m["relators"]], key=len)
    m_str, l_str = m["meridian"], m["longitude"]
    m_c = compile_word(m_str, gens)
    l_c = compile_word(l_str, gens)
    mk, lk = _fast_tr_kind(m_str), _fast_tr_kind(l_str)
    I2 = (F1, F0, F0, F1)
    MI2 = (NEG[F1], F0, F0, NEG[F1])
    check_m_first = (len(m_c) <= len(l_c))
    hits = []
    for x, y, z, A, B, Ai, Bi in irred_ab:
        if mk != -1:
            tv = x if mk == 0 else (y if mk == 1 else z)
            if tv != F2 and tv != FM2: continue
        if lk != -1:
            tv = x if lk == 0 else (y if lk == 1 else z)
            if tv != F2 and tv != FM2: continue
        if check_m_first:
            M = sl2_eval_2gen(m_c, A, B, Ai, Bi)
            trM = ADD[M[0]][M[3]]
            if trM != F2 and trM != FM2: continue
            L = sl2_eval_2gen(l_c, A, B, Ai, Bi)
            trL = ADD[L[0]][L[3]]
            if trL != F2 and trL != FM2: continue
        else:
            L = sl2_eval_2gen(l_c, A, B, Ai, Bi)
            trL = ADD[L[0]][L[3]]
            if trL != F2 and trL != FM2: continue
            M = sl2_eval_2gen(m_c, A, B, Ai, Bi)
            trM = ADD[M[0]][M[3]]
            if trM != F2 and trM != FM2: continue
        if (M == I2 or M == MI2) and (L == I2 or L == MI2): continue
        if not all(sl2_eval_2gen(rc, A, B, Ai, Bi) == I2 for rc in rels_c): continue
        sm = 1 if trM == F2 else -1
        sl = 1 if trL == F2 else -1
        nm = [SUB[M[0] if sm == 1 else NEG[M[0]]][F1], M[1] if sm == 1 else NEG[M[1]],
              M[2] if sm == 1 else NEG[M[2]], SUB[M[3] if sm == 1 else NEG[M[3]]][F1]]
        nl = [SUB[L[0] if sl == 1 else NEG[L[0]]][F1], L[1] if sl == 1 else NEG[L[1]],
              L[2] if sl == 1 else NEG[L[2]], SUB[L[3] if sl == 1 else NEG[L[3]]][F1]]
        if not any(v != F0 for v in nm) or not any(v != F0 for v in nl): continue
        k0 = next(k for k in range(4) if nm[k] != F0)
        tau = MUL[nl[k0]][INV[nm[k0]]]
        if (tau % 5) != 0 and all(nl[k] == MUL[tau][nm[k]] for k in range(4)):
            assert sl2_exceeds_240(A, B, Ai, Bi)
            hits.append((sm, sl, tau))
    return hits


def count_2t_orbits(m):
    gens = m["generators"]
    rels_c = [compile_word(r, gens) for r in m["relators"]]
    cnt = 0
    for g0 in range(24):
        for g1 in range(24):
            vals = (g0, g1)
            if all(eval_tab(rc, vals, T2_INV, T2_MUL) == 0 for rc in rels_c):
                if len(subgroup_set(vals, T2_INV, T2_MUL)) == 24:
                    cnt += 1
    assert cnt % 24 == 0
    return cnt // 24


def count_ast_floats(path: pathlib.Path) -> int:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)))


def run_control():
    """Failing control: corrupted m004 relator breaks both BD_5 and SL(2, F_25); exits 1 with 0 stderr."""
    irred_ab = build_all_irred_sl2_f25()
    bad_m004 = {
        "name": "bad_m004", "generators": ["a", "b"], "relators": ["aaaaabABBAb"],
        "meridian": "ab", "longitude": "aBAbABab",
    }
    r_bd = analyze_d5_bd5(bad_m004)["bd5_surj"]
    r_sl = len(analyze_sl2_f25_2gen(bad_m004, irred_ab))
    ok_planted = (r_bd == 40 and r_sl == 4)
    print("CONTROL_FAIL: corrupted_m004 bd5=%d sl2_f25=%d ok=%s" % (r_bd, r_sl, ok_planted))
    return 0 if ok_planted else 1


def main():
    if "--control" in sys.argv[1:]:
        sys.exit(run_control())
    af = count_ast_floats(pathlib.Path(__file__).resolve())
    raw = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    manifolds = raw["manifolds"]
    assert len(manifolds) == 1199
    by_name = {m["name"]: m for m in manifolds}

    d5_cnt = bd5_cnt = obst_cnt = 0
    obst_all_even = True
    s_bd5_c4_2g, s_bd5_c4_3g, bd5_all_2g = [], [], []
    per_q2 = {}
    for m in manifolds:
        r2 = analyze_d5_bd5(m)
        per_q2[m["name"]] = r2
        if r2["d5_surj"] > 0:
            d5_cnt += 1
            if r2["bd5_surj"] == 0:
                obst_cnt += 1
                if not any((t % 2 == 0) for t in m["h1_torsion"]):
                    obst_all_even = False
        if r2["bd5_surj"] > 0:
            bd5_cnt += 1
            if len(m["generators"]) == 2:
                bd5_all_2g.append(m)
            if "C4" in r2["hper_types"]:
                if len(m["generators"]) == 2:
                    s_bd5_c4_2g.append(m)
                else:
                    s_bd5_c4_3g.append(m)

    glue_f5 = glue_f25 = 0
    glue_f25_set = set()
    for m in manifolds:
        hf5, hf25 = solve_gluing_f25(m["gluing_rect"], m["tetrahedra"])
        if hf5: glue_f5 += 1
        if hf25:
            glue_f25 += 1
            glue_f25_set.add(m["name"])

    irred_ab = build_all_irred_sl2_f25()
    assert len(irred_ab) == 14999
    fricke_res = {m["name"]: analyze_sl2_f25_2gen(m, irred_ab) for m in bd5_all_2g}
    m003_sl2 = len(analyze_sl2_f25_2gen(by_name["m003"], irred_ab))

    lock128, lock248, cohom120 = [], [], []
    tet_248 = Counter()
    lock248_2t, lock248_h1z_2t = [], []
    all6_2t_eq_2 = True
    for m in s_bd5_c4_2g:
        nm = m["name"]
        spin_hits = [(sm, sl, tau) for (sm, sl, tau) in fricke_res[nm] if (sm, sl) != (1, 1)]
        if not spin_hits:
            continue
        lock128.append(nm)
        betas = per_q2[nm]["c4_betas"]
        can248 = any(((0 if sm == 1 else 1, 0 if sl == 1 else 1) != beta) for sm, sl, _ in spin_hits for beta in betas)
        if can248:
            lock248.append(nm)
            tet_248[m["tetrahedra"]] += 1
            t2 = count_2t_orbits(m)
            if t2 > 0:
                lock248_2t.append(nm)
                if m["h1_torsion"] == []:
                    lock248_h1z_2t.append(nm)
                    if t2 != 2:
                        all6_2t_eq_2 = False
        else:
            cohom120.append(nm)

    c4_3g_glue = sum(1 for m in s_bd5_c4_3g if m["name"] in glue_f25_set)
    exp_10 = ["m004", "m247", "m266", "s070", "s099", "s136", "s447", "s560", "s820", "s850"]
    exp_6 = ["m004", "m266", "s136", "s447", "s560", "s850"]
    tet_vec = (tet_248[2], tet_248[3], tet_248[4], tet_248[5], tet_248[6])

    # Planted controls: Z/2 torsion D_5 obstruction + F_5 subgroup <= 240
    fake_d5 = {"generators": ["a", "b"], "relators": ["aa", "bb", "ababababab"], "meridian": "ab", "longitude": "ab"}
    r_fk = analyze_d5_bd5(fake_d5)
    pf1 = (r_fk["d5_surj"] > 0 and r_fk["bd5_surj"] == 0)
    pf2 = (not sl2_exceeds_240((F1, F1, F0, F1), (F1, F0, F1, F1), (F1, NEG[F1], F0, F1), (F1, F0, NEG[F1], F1)))
    pf_caught = int(pf1) + int(pf2)

    all_ok = (
        af == 0
        and d5_cnt == 431 and bd5_cnt == 280 and obst_cnt == 151 and obst_all_even
        and len(s_bd5_c4_2g) == 145 and len(s_bd5_c4_3g) == 18
        and glue_f5 == 326 and glue_f25 == 634 and c4_3g_glue == 9
        and len(lock128) == 57 and len(lock248) == 38 and len(cohom120) == 19
        and tet_vec == (1, 0, 2, 7, 28)
        and lock248_2t == exp_10 and lock248_h1z_2t == exp_6 and all6_2t_eq_2
        and per_q2["m003"]["d5_surj"] == 0 and per_q2["m003"]["bd5_surj"] == 0 and m003_sl2 == 4
        and pf_caught == 2
    )
    print(
        "DECISIVE: FROZEN_CENSUS_BD5 total=1199 D5=%d BD5=%d obst=%d even_tor=%s C4_2g=%d C4_3g=%d m003_BD5=%d m003_sl2=%d"
        % (d5_cnt, bd5_cnt, obst_cnt, obst_all_even, len(s_bd5_c4_2g), len(s_bd5_c4_3g), per_q2["m003"]["bd5_surj"], m003_sl2)
    )
    print(
        "DECISIVE: FROZEN_CENSUS_LOCK ok=%s glueF5=%d glueF25=%d c4_3g_glue=%d lock128=%d lock248=%d cohom120=%d "
        "tet248=%s lock248_2T=%d lock248_H1Z_2T=%d all6_2Teq2=%s PF=%d/2 floats=%d"
        % (
            all_ok, glue_f5, glue_f25, c4_3g_glue, len(lock128), len(lock248), len(cohom120),
            "(%d,%d,%d,%d,%d)" % tet_vec, len(lock248_2t), len(lock248_h1z_2t), all6_2t_eq_2, pf_caught, af,
        )
    )
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
