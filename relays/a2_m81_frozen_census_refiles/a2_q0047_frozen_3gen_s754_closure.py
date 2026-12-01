#!/usr/bin/env python3
"""
Card A2-FROZEN-3GEN-S754-CLOSURE (Q0047 3-gen split over M81 frozen census) —
Exhaustive Presentation-Level SL(2, F_25) Full-2D Parabolic Closure Across All 18
3-Generator BD_5 C_4 Manifolds (<= 6 Tetrahedra), Proving s573: 0, s890: 0, s754: 4
(kills_128 = kills_248 = True, mod-5 reflection-broken cusp spectrum {2 +- d}).

Input: a2_frozen_18_3gen_presentations.json, verbatim 18-manifold subset of origin/main
(5b3f8ecfb) data/census/census_le6_one_cusped.json
(SHA-256 217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d).

Seat code: fam3-v1-high-03 (agy-002/verify). Standard library only.
Zero AST/JSON float literals. Read-only default run. Strictly 0 of 19.
"""
import ast
import json
import pathlib
import sys
from collections import deque

HERE = pathlib.Path(__file__).resolve().parent
DATA_JSON = HERE / "a2_frozen_18_3gen_presentations.json"

# ============================================================================
# 1. Exact F_25 = F_5[d]/(d^2 - 2), BD_5 (order 20), 2T (order 24) tables
# ============================================================================
ADD = [[0] * 25 for _ in range(25)]
SUB = [[0] * 25 for _ in range(25)]
MUL = [[0] * 25 for _ in range(25)]
NEG = [0] * 25
INV = [0] * 25
for _i in range(25):
    _a, _b = divmod(_i, 5)
    NEG[_i] = ((-_a) % 5) * 5 + ((-_b) % 5)
    for _j in range(25):
        _c, _e = divmod(_j, 5)
        ADD[_i][_j] = ((_a + _c) % 5) * 5 + ((_b + _e) % 5)
        SUB[_i][_j] = ((_a - _c) % 5) * 5 + ((_b - _e) % 5)
        MUL[_i][_j] = ((_a * _c + 2 * _b * _e) % 5) * 5 + ((_a * _e + _b * _c) % 5)
F0, F1, F2 = 0, 5, 10
for _i in range(1, 25):
    for _j in range(1, 25):
        if MUL[_i][_j] == F1:
            INV[_i] = _j


def f25_frob(idx):
    a, b = divmod(idx, 5)
    return a * 5 + ((-b) % 5)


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
        _c = BD_MUL[_c][_x]; _o += 1
    BD_ORD[_x] = _o

BD_CONJ = []
_seen = set()
for _x in range(20):
    if _x not in _seen:
        _cls = {BD_MUL[BD_MUL[_g][_x]][BD_INV[_g]] for _g in range(20)}
        BD_CONJ.append((_x, len(_cls))); _seen.update(_cls)


def build_2t():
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
            conj.append((x, len(cls))); seen.update(cls)
    return mul, inv, conj


T2_MUL, T2_INV, T2_CONJ = build_2t()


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


def bd5_c4_pairs_3gen(m):
    gens = m["generators"]
    rels_c = [compile_word(r, gens) for r in m["relators"]]
    m_c, l_c = compile_word(m["meridian"], gens), compile_word(m["longitude"], gens)
    c4_pairs = set()
    for g0, _ in BD_CONJ:
        for g1 in range(20):
            for g2 in range(20):
                if (g0 & 1) == 0 and (g1 & 1) == 0 and (g2 & 1) == 0: continue
                vals = (g0, g1, g2)
                if all(eval_tab(rc, vals, BD_INV, BD_MUL) == 0 for rc in rels_c):
                    if subgroup_size(vals, BD_INV, BD_MUL) == 20:
                        hm, hl = eval_tab(m_c, vals, BD_INV, BD_MUL), eval_tab(l_c, vals, BD_INV, BD_MUL)
                        if BD_ORD[hm] == 4 or BD_ORD[hl] == 4:
                            c4_pairs.add((BD_ORD[hm], BD_ORD[hl]))
    return sorted(c4_pairs)


def count_2t_3gen(m):
    gens = m["generators"]
    rels_c = [compile_word(r, gens) for r in m["relators"]]
    cnt = 0
    for g0, mult in T2_CONJ:
        for g1 in range(24):
            for g2 in range(24):
                vals = (g0, g1, g2)
                if all(eval_tab(rc, vals, T2_INV, T2_MUL) == 0 for rc in rels_c):
                    if subgroup_size(vals, T2_INV, T2_MUL) == 24:
                        cnt += mult
    assert cnt % 24 == 0
    return cnt // 24


def sl2_mul(M, N):
    return (
        ADD[MUL[M[0]][N[0]]][MUL[M[1]][N[2]]],
        ADD[MUL[M[0]][N[1]]][MUL[M[1]][N[3]]],
        ADD[MUL[M[2]][N[0]]][MUL[M[3]][N[2]]],
        ADD[MUL[M[2]][N[1]]][MUL[M[3]][N[3]]],
    )


def sl2_inv(M):
    return (M[3], NEG[M[1]], NEG[M[2]], M[0])


def sl2_eval(comp, mats):
    cur = (F1, F0, F0, F1)
    for idx, is_inv in comp:
        g = mats[idx]
        cur = sl2_mul(cur, sl2_inv(g) if is_inv else g)
    return cur


def sl2_exceeds_240(mats):
    I2 = (F1, F0, F0, F1)
    gens = list(mats) + [sl2_inv(g) for g in mats]
    seen, q = {I2}, deque([I2])
    while q:
        u = q.popleft()
        for g in gens:
            v = sl2_mul(u, g)
            if v not in seen:
                seen.add(v)
                if len(seen) > 240: return True
                q.append(v)
    return False


def build_sl2_helpers():
    sl2_all, sqrt_map = [], {}
    for a in range(25):
        for b in range(25):
            for c in range(25):
                if a != F0:
                    M = (a, b, c, MUL[ADD[F1][MUL[b][c]]][INV[a]])
                    sl2_all.append(M)
                    sqrt_map.setdefault(sl2_mul(M, M), []).append(M)
                elif c != F0 and MUL[b][c] == NEG[F1]:
                    for d in range(25):
                        M = (F0, b, c, d)
                        sl2_all.append(M)
                        sqrt_map.setdefault(sl2_mul(M, M), []).append(M)
    assert len(sl2_all) == 15600
    reps = []
    for c in range(1, 25):
        b = NEG[INV[c]]
        for d in range(25): reps.append((F0, b, c, d))
    for a in range(1, 25):
        if a != F1 and a != NEG[F1]: reps.append((a, F0, F0, INV[a]))
    for a in (F1, NEG[F1]):
        for b in range(25): reps.append((a, b, F0, a))
    assert len(reps) == 672
    return sl2_all, reps, sqrt_map


def find_all_conjugators(A, W):
    a0, a1, a2, a3 = A
    w0, w1, w2, w3 = W
    mat = [
        [SUB[a0][w0], NEG[w2], a1, F0],
        [NEG[w1], SUB[a0][w3], F0, a1],
        [a2, F0, SUB[a3][w0], NEG[w2]],
        [F0, a2, NEG[w1], SUB[a3][w3]],
    ]
    piv_cols, row = [], 0
    for col in range(4):
        piv = next((r for r in range(row, 4) if mat[r][col] != F0), -1)
        if piv == -1: continue
        mat[row], mat[piv] = mat[piv], mat[row]
        inv_p = INV[mat[row][col]]
        mat[row] = [MUL[v][inv_p] for v in mat[row]]
        for r in range(4):
            if r != row and mat[r][col] != F0:
                fac = mat[r][col]
                mat[r] = [SUB[mat[r][k]][MUL[fac][mat[row][k]]] for k in range(4)]
        piv_cols.append(col); row += 1
    free_cols = [c for c in range(4) if c not in piv_cols]
    basis = []
    for fc in free_cols:
        vec = [F0, F0, F0, F0]; vec[fc] = F1
        for r, pc in enumerate(piv_cols): vec[pc] = NEG[mat[r][fc]]
        basis.append(vec)
    sols = []
    if len(basis) == 1:
        v0 = basis[0]
        for t0 in range(1, 25):
            c0, c1, c2, c3 = MUL[t0][v0[0]], MUL[t0][v0[1]], MUL[t0][v0[2]], MUL[t0][v0[3]]
            if SUB[MUL[c0][c3]][MUL[c1][c2]] == F1: sols.append((c0, c1, c2, c3))
    elif len(basis) == 2:
        v0, v1 = basis[0], basis[1]
        for t0 in range(25):
            u0, u1, u2, u3 = MUL[t0][v0[0]], MUL[t0][v0[1]], MUL[t0][v0[2]], MUL[t0][v0[3]]
            for t1 in range(25):
                c0, c1 = ADD[u0][MUL[t1][v1[0]]], ADD[u1][MUL[t1][v1[1]]]
                c2, c3 = ADD[u2][MUL[t1][v1[2]]], ADD[u3][MUL[t1][v1[3]]]
                if SUB[MUL[c0][c3]][MUL[c1][c2]] == F1: sols.append((c0, c1, c2, c3))
    return sols


def solve_3gen_exhaustive(m, c4_pairs, reps_672, sqrt_map):
    name, gens = m["name"], m["generators"]
    rels_c = [compile_word(r, gens) for r in m["relators"]]
    m_c, l_c = compile_word(m["meridian"], gens), compile_word(m["longitude"], gens)
    I2, MI2 = (F1, F0, F0, F1), (NEG[F1], F0, F0, NEG[F1])
    strict_taus = [t for t in range(25) if (t % 5) != 0]
    hits, kills_128, kills_248 = 0, False, False
    tau_hits, sign_hits = set(), set()

    def _rec(mats, sm, sl, tau):
        nonlocal hits, kills_128, kills_248
        if not all(sl2_eval(rc, mats) == I2 for rc in rels_c): return
        smf, slf = (F1 if sm == 1 else NEG[F1]), (F1 if sl == 1 else NEG[F1])
        assert sl2_eval(m_c, mats) == (smf, smf, F0, smf)
        assert sl2_eval(l_c, mats) == (slf, MUL[slf][tau], F0, slf)
        if not sl2_exceeds_240(mats): return
        hits += 1; tau_hits.add(tau); sign_hits.add((sm, sl))
        if (sm, sl) != (1, 1):
            kills_128 = True
            az = (0 if sm == 1 else 1, 0 if sl == 1 else 1)
            for om, ol in c4_pairs:
                if az != (1 if om == 4 else 0, 1 if ol == 4 else 0):
                    kills_248 = True

    if name == "s573":
        assert m["meridian"] == "ba" and m["longitude"] == "bcAA"
        for sm in (1, -1):
            smf = F1 if sm == 1 else NEG[F1]; M = (smf, smf, F0, smf)
            for sl in (1, -1):
                slf = F1 if sl == 1 else NEG[F1]
                for tau in strict_taus:
                    L = (slf, MUL[slf][tau], F0, slf)
                    for a in reps_672:
                        b = sl2_mul(M, sl2_inv(a))
                        c = sl2_mul(sl2_mul(sl2_inv(b), L), sl2_mul(a, a))
                        _rec((a, b, c), sm, sl, tau)
    elif name == "s754":
        assert m["meridian"] == "Caabb" and m["longitude"] == "BBAAAAA"
        for sm in (1, -1):
            smf = F1 if sm == 1 else NEG[F1]; M = (smf, smf, F0, smf); Mi = sl2_inv(M)
            for sl in (1, -1):
                slf = F1 if sl == 1 else NEG[F1]
                for tau in strict_taus:
                    L = (slf, MUL[slf][tau], F0, slf); Li = sl2_inv(L)
                    for a in reps_672:
                        ai = sl2_inv(a); a2 = sl2_mul(a, a)
                        ai2 = sl2_mul(ai, ai); ai5 = sl2_mul(sl2_mul(ai2, ai2), ai)
                        b2 = sl2_mul(ai5, Li)
                        bs = sqrt_map.get(b2)
                        if not bs: continue
                        c = sl2_mul(sl2_mul(a2, b2), Mi)
                        for b in bs: _rec((a, b, c), sm, sl, tau)
    elif name == "s890":
        assert m["meridian"] == "B" and m["longitude"] == "AbCAcB"
        for sm in (1, -1):
            smf = F1 if sm == 1 else NEG[F1]; M = (smf, smf, F0, smf); Mi = sl2_inv(M); b = Mi
            for a in reps_672:
                A = sl2_inv(a)
                if A in (I2, MI2): continue
                trA = ADD[A[0]][A[3]]
                for sl in (1, -1):
                    slf = F1 if sl == 1 else NEG[F1]
                    for tau in strict_taus:
                        L = (slf, MUL[slf][tau], F0, slf)
                        aL = sl2_mul(a, L)
                        if ADD[aL[0]][aL[3]] != trA: continue
                        W = sl2_mul(sl2_mul(M, aL), Mi)
                        for c in find_all_conjugators(A, W): _rec((a, b, c), sm, sl, tau)
    return hits, kills_128, kills_248, sorted(sign_hits), sorted(tau_hits)


def count_ast_floats(path: pathlib.Path) -> int:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)))


def run_control():
    """Failing control: corrupted s754 presentation breaks 2T and SL(2, F_25); exits 1 with 0 stderr."""
    raw = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    s754 = dict(next(m for m in raw["manifolds"] if m["name"] == "s754"))
    s754["relators"] = [s754["relators"][0] + "a"] + s754["relators"][1:]
    n2t = count_2t_3gen(s754)
    _, reps, smap = build_sl2_helpers()
    hits, _, _, _, _ = solve_3gen_exhaustive(s754, [(4, 4)], reps, smap)
    ok_planted = (n2t > 0 and hits == 4)
    print("CONTROL_FAIL: corrupted_s754 twoT=%d sl2_hits=%d ok=%s" % (n2t, hits, ok_planted))
    return 0 if ok_planted else 1


def main():
    if "--control" in sys.argv[1:]:
        sys.exit(run_control())
    af = count_ast_floats(pathlib.Path(__file__).resolve())
    raw = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    manifolds = raw["manifolds"]
    assert len(manifolds) == 18

    sl2_all, reps_672, sqrt_map = build_sl2_helpers()
    # Self-verify linear conjugator solver against full 15,600 brute force
    tA, tC = (F0, NEG[F1], F1, F2), (F2, F1, F1, F1)
    tW = sl2_mul(sl2_mul(sl2_inv(tC), tA), tC)
    conj_self_ok = ({g for g in sl2_all if sl2_mul(tA, g) == sl2_mul(g, tW)} == set(find_all_conjugators(tA, tW)))

    all18_c4 = True
    with_2t, with_h1z, with_h1z_2t = [], [], []
    c4_map = {}
    for m in manifolds:
        nm = m["name"]
        c4p = bd5_c4_pairs_3gen(m)
        c4_map[nm] = c4p
        if not c4p: all18_c4 = False
        n2t = count_2t_3gen(m)
        h1z = (m["homology"] == "Z")
        if n2t > 0: with_2t.append(nm)
        if h1z: with_h1z.append(nm)
        if h1z and n2t > 0: with_h1z_2t.append(nm)

    res = {}
    for nm in with_h1z_2t:
        m = next(x for x in manifolds if x["name"] == nm)
        res[nm] = solve_3gen_exhaustive(m, c4_map[nm], reps_672, sqrt_map)

    h573, h890 = res["s573"][0], res["s890"][0]
    h754, k128_754, k248_754, sgns_754, taus_754 = res["s754"]
    refl_broken_754 = not all(NEG[f25_frob(t)] in taus_754 for t in taus_754)
    # 2 + d = 11, 2 + 4d = 14 in 5*a + b encoding
    taus_expected = [11, 14]

    all_ok = (
        af == 0 and conj_self_ok and all18_c4
        and with_h1z_2t == ["s573", "s754", "s890"]
        and h573 == 0 and h890 == 0 and h754 == 4
        and k128_754 and k248_754
        and sgns_754 == [(-1, -1), (1, -1)]
        and taus_754 == taus_expected and refl_broken_754
    )
    print(
        "DECISIVE: FROZEN_3GEN_CLOSURE ok=%s n18_c4=%s with2T=%d withH1Z=%d H1Z_2T=%d "
        "hits=(%d,%d,%d) s754_k248=%s s754_refl_broken=%s conj_bf=%s floats=%d"
        % (
            all_ok, all18_c4, len(with_2t), len(with_h1z), len(with_h1z_2t),
            h573, h754, h890, k248_754, refl_broken_754, conj_self_ok, af,
        )
    )
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
