#!/usr/bin/env python3
"""QHC-8 Probe 1: Complex U(1) State-Sum Interference & Exact Cyclotomic Unitary Modular (S, T) Matrices.

Pure-listening Notebook Room script (Guardrails 7-11, zero experimental asserts, zero JSON floats):
Part 1A:
  - Across all 14 non-trivial groups (2 <= |G| <= 8 + A_4), computes exact integer & Eisenstein Z[zeta_3]
    Dijkgraaf-Witten state sums on 2D T^2 (F_2) and 3D T^3 (F_2), RP^3 (F_2), and L(3,1) (F_3).
  - Cross-checks EVERY flat-connection term on explicit triangulated RP^3 (V=40, T=192) and L(3,1) (V=56, T=288).
Part 1B:
  - Constructs exact cyclotomic unitary modular (S, T) matrices and Verlinde fusion integers for:
      D(Z_2), D^w(Z_2) [double semion], D(Z_3), D^w(Z_3), D(S_3), D^{w3}(C2^3), and D(D_4)
    verifying S^dag S = I, T^dag T = I, (ST)^3 = S^2, S^4 = I, and exact non-negative integer fusion N_{ab}^c >= 0,
    plus exact spectral & fusion-rank equivalence between twisted D^{w3}(C2^3) and untwisted D(D_4)!
"""

import itertools
import json
import pathlib
from typing import Dict, List, Set, Tuple

OUT_PATH = pathlib.Path(__file__).resolve().parent.joinpath("probe1_raw.json")


class FiniteGroup:
    def __init__(self, name: str, mul: List[List[int]]) -> None:
        self.name = name
        self.n = len(mul)
        self.mul = mul
        self.inv = [0] * self.n
        for a in range(self.n):
            for b in range(self.n):
                if mul[a][b] == 0:
                    self.inv[a] = b
                    break


def make_cyclic(n: int, name: str) -> FiniteGroup:
    return FiniteGroup(name, [[(a + b) % n for b in range(n)] for a in range(n)])


def make_direct(g1: FiniteGroup, g2: FiniteGroup, name: str) -> FiniteGroup:
    n1, n2 = g1.n, g2.n
    n = n1 * n2
    mul = [[0] * n for _ in range(n)]
    for a1 in range(n1):
        for a2 in range(n2):
            i = a1 * n2 + a2
            for b1 in range(n1):
                for b2 in range(n2):
                    mul[i][b1 * n2 + b2] = g1.mul[a1][b1] * n2 + g2.mul[a2][b2]
    return FiniteGroup(name, mul)


def make_dihedral(m: int, name: str) -> FiniteGroup:
    n = 2 * m
    mul = [[0] * n for _ in range(n)]
    for i in range(n):
        s1, r1 = i // m, i % m
        for j in range(n):
            s2, r2 = j // m, j % m
            if s1 == 0:
                s, r = s2, (r1 + r2) % m
            else:
                s, r = 1 - s2, (r1 - r2) % m
            mul[i][j] = s * m + r
    return FiniteGroup(name, mul)


def make_q8() -> FiniteGroup:
    return FiniteGroup(
        "Q_8",
        [
            [0, 1, 2, 3, 4, 5, 6, 7],
            [1, 0, 3, 2, 5, 4, 7, 6],
            [2, 3, 1, 0, 6, 7, 5, 4],
            [3, 2, 0, 1, 7, 6, 4, 5],
            [4, 5, 7, 6, 1, 0, 2, 3],
            [5, 4, 6, 7, 0, 1, 3, 2],
            [6, 7, 4, 5, 3, 2, 1, 0],
            [7, 6, 5, 4, 2, 3, 0, 1],
        ],
    )


def make_a4() -> FiniteGroup:
    elems = sorted(
        p for p in itertools.permutations(range(4))
        if (sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j]) % 2) == 0
    )
    idx = {p: i for i, p in enumerate(elems)}
    n = len(elems)
    mul = [[idx[tuple(p[q[k]] for k in range(4))] for q in elems] for p in elems]
    return FiniteGroup("A_4", mul)


def build_14_groups() -> List[FiniteGroup]:
    z2 = make_cyclic(2, "Z_2")
    z4 = make_cyclic(4, "Z_4")
    v4 = make_direct(z2, z2, "V_4")
    return [
        z2,
        make_cyclic(3, "Z_3"),
        z4,
        v4,
        make_cyclic(5, "Z_5"),
        make_cyclic(6, "Z_6"),
        make_dihedral(3, "S_3"),
        make_cyclic(7, "Z_7"),
        make_cyclic(8, "Z_8"),
        make_direct(z4, z2, "C4xC2"),
        make_direct(v4, z2, "C2^3"),
        make_dihedral(4, "D_4"),
        make_q8(),
        make_a4(),
    ]


def rref_sparse_mod_p(rows: List[Dict[int, int]], p: int) -> Tuple[int, Dict[int, Dict[int, int]]]:
    pivots: Dict[int, Dict[int, int]] = {}
    for raw in rows:
        r = {c: v % p for c, v in raw.items() if v % p != 0}
        while r:
            lead = min(r.keys())
            if lead in pivots:
                piv = pivots[lead]
                factor = r[lead]
                for c, pv in piv.items():
                    nv = (r.get(c, 0) - factor * pv) % p
                    if nv == 0:
                        r.pop(c, None)
                    else:
                        r[c] = nv
            else:
                inv_lead = 1 if r[lead] == 1 else (p - 1)
                if inv_lead != 1:
                    r = {c: (v * inv_lead) % p for c, v in r.items()}
                pivots[lead] = r
                break
    return len(pivots), pivots


def nullspace_from_pivots_mod_p(pivots: Dict[int, Dict[int, int]], n_cols: int, p: int) -> List[List[int]]:
    for pc in sorted(pivots.keys(), reverse=True):
        prow = pivots[pc]
        for c in list(prow.keys()):
            if c > pc and c in pivots:
                factor = prow[c]
                for cc, pv in pivots[c].items():
                    nv = (prow.get(cc, 0) - factor * pv) % p
                    if nv == 0:
                        prow.pop(cc, None)
                    else:
                        prow[cc] = nv
    free_cols = [c for c in range(n_cols) if c not in pivots]
    basis: List[List[int]] = []
    for fc in free_cols:
        vec = [0] * n_cols
        vec[fc] = 1
        for pc, prow in pivots.items():
            if fc in prow:
                vec[pc] = (-prow[fc]) % p
        basis.append(vec)
    return basis


def select_indep_eval_basis(z_basis: List[List[int]], eval_vecs: List[List[int]], p: int) -> Tuple[List[List[int]], List[List[int]]]:
    pivs: Dict[int, Dict[int, int]] = {}
    sel_w: List[List[int]] = []
    sel_e: List[List[int]] = []
    for w, ev in zip(z_basis, eval_vecs):
        r = {c: v % p for c, v in enumerate(ev) if v % p != 0}
        while r:
            lead = min(r.keys())
            if lead in pivs:
                piv = pivs[lead]
                fac = r[lead]
                for c, pv in piv.items():
                    nv = (r.get(c, 0) - fac * pv) % p
                    if nv == 0:
                        r.pop(c, None)
                    else:
                        r[c] = nv
            else:
                inv_l = 1 if r[lead] == 1 else (p - 1)
                if inv_l != 1:
                    r = {c: (v * inv_l) % p for c, v in r.items()}
                pivs[lead] = r
                sel_w.append(w)
                sel_e.append(ev)
                break
    return sel_w, sel_e


def compute_h2_t2_state_sum_f2(G: FiniteGroup) -> Dict:
    n = G.n
    m = n - 1
    nc = m * m
    mul = G.mul

    def i2(a: int, b: int) -> int:
        return (a - 1) * m + (b - 1)

    z2_rows: List[Dict[int, int]] = []
    for a in range(1, n):
        for b in range(1, n):
            ab = mul[a][b]
            for c in range(1, n):
                bc = mul[b][c]
                row: Dict[int, int] = {}
                for k in (i2(b, c), i2(a, b)):
                    row[k] = (row.get(k, 0) + 1) % 2
                if ab != 0:
                    k = i2(ab, c)
                    row[k] = (row.get(k, 0) + 1) % 2
                if bc != 0:
                    k = i2(a, bc)
                    row[k] = (row.get(k, 0) + 1) % 2
                row = {kk: vv for kk, vv in row.items() if vv != 0}
                if row:
                    z2_rows.append(row)
    _, piv = rref_sparse_mod_p(z2_rows, 2)
    z2_basis = nullspace_from_pivots_mod_p(piv, nc, 2)

    comm_pairs = [(a, b) for a in range(n) for b in range(n) if mul[a][b] == mul[b][a]]
    untwisted = len(comm_pairs)
    ev2 = [[0 if (a == 0 or b == 0) else (w[i2(a, b)] ^ w[i2(b, a)]) for a, b in comm_pairs] for w in z2_basis]
    _, sel_e = select_indep_eval_basis(z2_basis, ev2, 2)
    rk = len(sel_e)
    min_twisted = untwisted
    for mask in range(1, 1 << rk):
        s = 0
        for idx_p in range(untwisted):
            ph = 0
            for bit in range(rk):
                if (mask >> bit) & 1:
                    ph ^= sel_e[bit][idx_p]
            s += -1 if ph == 1 else 1
        if s < min_twisted:
            min_twisted = s

    return {
        "untwisted_G_Z_T2": untwisted,
        "twisted_G_Z_T2": min_twisted,
        "untwisted_Z_T2": untwisted // n,
        "twisted_Z_T2": min_twisted // n,
        "dw_t2_active": 1 if rk > 0 else 0,
    }


def compute_h3_state_sums(G: FiniteGroup) -> Tuple[Dict, List[int], List[int], List[int]]:
    """Compute exact global-minimum 3D T^3 (F_2), RP^3 (F_2), and L(3,1) (F_3) state sums over full H^3(G, F_p)."""
    n = G.n
    m = n - 1
    nc = m * m * m
    mul = G.mul

    def i3(a: int, b: int, c: int) -> int:
        return ((a - 1) * m + (b - 1)) * m + (c - 1)

    def get_z3_basis(p: int) -> List[List[int]]:
        z3_rows: List[Dict[int, int]] = []
        for a in range(1, n):
            for b in range(1, n):
                ab = mul[a][b]
                for c in range(1, n):
                    bc = mul[b][c]
                    for d in range(1, n):
                        cd = mul[c][d]
                        row: Dict[int, int] = {}
                        for k, sg in ((i3(b, c, d), 1), (i3(a, b, c), 1)):
                            row[k] = (row.get(k, 0) + sg) % p
                        if ab != 0:
                            k = i3(ab, c, d)
                            row[k] = (row.get(k, 0) - 1) % p
                        if bc != 0:
                            k = i3(a, bc, d)
                            row[k] = (row.get(k, 0) + 1) % p
                        if cd != 0:
                            k = i3(a, b, cd)
                            row[k] = (row.get(k, 0) - 1) % p
                        row = {kk: vv for kk, vv in row.items() if vv != 0}
                        if row:
                            z3_rows.append(row)
        _, piv = rref_sparse_mod_p(z3_rows, p)
        return nullspace_from_pivots_mod_p(piv, nc, p)

    z3_f2 = get_z3_basis(2)
    z3_f3 = get_z3_basis(3)

    # T^3 (F_2)
    s3_perms = ((0, 1, 2), (1, 2, 0), (2, 0, 1), (0, 2, 1), (2, 1, 0), (1, 0, 2))
    comm_triples = [
        (a, b, c)
        for a in range(n)
        for b in range(n)
        if mul[a][b] == mul[b][a]
        for c in range(n)
        if mul[a][c] == mul[c][a] and mul[b][c] == mul[c][b]
    ]
    t3_untwisted = len(comm_triples)
    t3_evs = []
    for w in z3_f2:
        ev = []
        for a, b, c in comm_triples:
            if a == 0 or b == 0 or c == 0:
                ev.append(0)
            else:
                tr = (a, b, c)
                ph = 0
                for pm in s3_perms:
                    ph ^= w[i3(tr[pm[0]], tr[pm[1]], tr[pm[2]])]
                ev.append(ph)
        t3_evs.append(ev)
    sel_t3_w, sel_t3_e = select_indep_eval_basis(z3_f2, t3_evs, 2)
    t3_twisted = t3_untwisted
    best_t3_mask = 0
    for mask in range(1, 1 << len(sel_t3_e)):
        s = 0
        for idx_t in range(t3_untwisted):
            ph = 0
            for bit in range(len(sel_t3_e)):
                if (mask >> bit) & 1:
                    ph ^= sel_t3_e[bit][idx_t]
            s += -1 if ph == 1 else 1
        if s < t3_twisted:
            t3_twisted = s
            best_t3_mask = mask
    w_t3: List[int] = []
    if best_t3_mask != 0:
        w_t3 = [0] * nc
        for bit in range(len(sel_t3_w)):
            if (best_t3_mask >> bit) & 1:
                for k in range(nc):
                    w_t3[k] ^= sel_t3_w[bit][k]

    # RP^3 (F_2)
    ord2_all = [g for g in range(n) if mul[g][g] == 0]
    rp3_untwisted = len(ord2_all)
    rp3_evs = [[0 if g == 0 else w[i3(g, g, g)] for g in ord2_all] for w in z3_f2]
    sel_r_w, sel_r_e = select_indep_eval_basis(z3_f2, rp3_evs, 2)
    rp3_twisted = rp3_untwisted
    best_r_mask = 0
    for mask in range(1, 1 << len(sel_r_e)):
        s = 0
        for idx_g in range(rp3_untwisted):
            ph = 0
            for bit in range(len(sel_r_e)):
                if (mask >> bit) & 1:
                    ph ^= sel_r_e[bit][idx_g]
            s += -1 if ph == 1 else 1
        if s < rp3_twisted:
            rp3_twisted = s
            best_r_mask = mask
    w_rp3: List[int] = []
    if best_r_mask != 0:
        w_rp3 = [0] * nc
        for bit in range(len(sel_r_w)):
            if (best_r_mask >> bit) & 1:
                for k in range(nc):
                    w_rp3[k] ^= sel_r_w[bit][k]

    # L(3,1) (F_3)
    ord3_all = [g for g in range(n) if mul[mul[g][g]][g] == 0]
    l31_untwisted = [len(ord3_all), 0]
    l31_evs = [
        [0 if g == 0 else ((w[i3(g, g, g)] + w[i3(g, mul[g][g], g)]) % 3) for g in ord3_all]
        for w in z3_f3
    ]
    sel_l_w, sel_l_e = select_indep_eval_basis(z3_f3, l31_evs, 3)
    l31_twisted = list(l31_untwisted)
    norm_sq = l31_untwisted[0] * l31_untwisted[0]
    best_l_cfs: Tuple[int, ...] = ()
    for cfs in itertools.product((0, 1, 2), repeat=len(sel_l_e)):
        if all(c == 0 for c in cfs):
            continue
        ea, eb = 0, 0
        for idx_g in range(len(ord3_all)):
            ph = 0
            for bit in range(len(sel_l_e)):
                if cfs[bit] != 0:
                    ph = (ph + cfs[bit] * sel_l_e[bit][idx_g]) % 3
            if ph == 0:
                ea += 1
            elif ph == 1:
                eb += 1
            else:
                ea -= 1
                eb -= 1
        nsq = ea * ea - ea * eb + eb * eb
        if nsq < norm_sq:
            norm_sq = nsq
            l31_twisted = [ea, eb]
            best_l_cfs = cfs
    w_l31: List[int] = []
    if best_l_cfs:
        w_l31 = [0] * nc
        for bit in range(len(sel_l_w)):
            cf = best_l_cfs[bit]
            if cf != 0:
                for k in range(nc):
                    w_l31[k] = (w_l31[k] + cf * sel_l_w[bit][k]) % 3

    res = {
        "untwisted_G_Z_T3": t3_untwisted,
        "twisted_G_Z_T3": t3_twisted,
        "untwisted_Z_T3": t3_untwisted // n,
        "twisted_Z_T3": t3_twisted // n,
        "untwisted_G_Z_RP3": rp3_untwisted,
        "twisted_G_Z_RP3": rp3_twisted,
        "untwisted_G_Z_L31_eisenstein": l31_untwisted,
        "twisted_G_Z_L31_eisenstein": l31_twisted,
        "twisted_G_Z_L31_norm_sq": norm_sq,
        "twisted_L31_strictly_nonreal": 1 if l31_twisted[1] != 0 else 0,
    }
    return res, w_t3, w_rp3, w_l31


def build_rp3_triangulation() -> Tuple[List[Tuple[int, int, int, int]], Dict[Tuple[int, int], int]]:
    tets_16: List[Tuple[int, int, int, int]] = []
    for signs in itertools.product((1, -1), repeat=4):
        vs = [signs[0] * 1, signs[1] * 2, signs[2] * 3, signs[3] * 4]
        if signs[0] * signs[1] * signs[2] * signs[3] == -1:
            vs[2], vs[3] = vs[3], vs[2]
        tets_16.append((vs[0], vs[1], vs[2], vs[3]))
    raw_tets = []
    seen: Set[frozenset] = set()
    raw_hol: Dict[Tuple[Tuple[int, ...], Tuple[int, ...]], int] = {}
    for t in tets_16:
        for perm in itertools.permutations(t):
            idx = [t.index(x) for x in perm]
            inv = sum(1 for i in range(4) for j in range(i + 1, 4) if idx[i] > idx[j])
            ql = []
            rl = []
            for k in (1, 2, 3, 4):
                a = tuple(sorted(perm[:k]))
                b = tuple(sorted(-x for x in perm[:k]))
                if a < b:
                    ql.append(a)
                    rl.append(0)
                else:
                    ql.append(b)
                    rl.append(1)
            q = tuple(ql)
            rs = tuple(rl)
            if inv % 2 == 1:
                q = (q[0], q[1], q[3], q[2])
                rs = (rs[0], rs[1], rs[3], rs[2])
            if frozenset(q) not in seen:
                seen.add(frozenset(q))
                raw_tets.append(q)
                for i in range(4):
                    for j in range(4):
                        if i != j:
                            raw_hol[(q[i], q[j])] = (rs[j] - rs[i]) % 2
    vl = sorted({v for t in raw_tets for v in t})
    v2i = {v: i for i, v in enumerate(vl)}
    return (
        [(v2i[a], v2i[b], v2i[c], v2i[d]) for a, b, c, d in raw_tets],
        {(v2i[u], v2i[v]): r for (u, v), r in raw_hol.items()},
    )


def build_l31_triangulation() -> Tuple[List[Tuple[int, int, int, int]], Dict[Tuple[int, int], int]]:
    ts3 = [((0, i), (0, (i + 1) % 6), (1, j), (1, (j + 1) % 6)) for i in range(6) for j in range(6)]
    raw_tets = []
    seen: Set[frozenset] = set()
    raw_hol: Dict[Tuple[Tuple[Tuple[int, int], ...], Tuple[Tuple[int, int], ...]], int] = {}
    for t in ts3:
        for perm in itertools.permutations(t):
            idx = [t.index(x) for x in perm]
            inv = sum(1 for i in range(4) for j in range(i + 1, 4) if idx[i] > idx[j])
            ql = []
            rl = []
            for k in (1, 2, 3, 4):
                s = tuple(sorted(perm[:k]))
                c = min(tuple(sorted((tp, (kk + 2 * r) % 6) for tp, kk in s)) for r in range(3))
                rh = 0
                for r in range(3):
                    if tuple(sorted((tp, (kk + 2 * r) % 6) for tp, kk in c)) == s:
                        rh = r
                        break
                ql.append(c)
                rl.append(rh)
            q = tuple(ql)
            rs = tuple(rl)
            if inv % 2 == 1:
                q = (q[0], q[1], q[3], q[2])
                rs = (rs[0], rs[1], rs[3], rs[2])
            if frozenset(q) not in seen:
                seen.add(frozenset(q))
                raw_tets.append(q)
                for i in range(4):
                    for j in range(4):
                        if i != j:
                            raw_hol[(q[i], q[j])] = (rs[j] - rs[i]) % 3
    vl = sorted({v for t in raw_tets for v in t})
    v2i = {v: i for i, v in enumerate(vl)}
    return (
        [(v2i[a], v2i[b], v2i[c], v2i[d]) for a, b, c, d in raw_tets],
        {(v2i[u], v2i[v]): r for (u, v), r in raw_hol.items()},
    )


def eval_triangulated_dw(
    tets: List[Tuple[int, int, int, int]],
    base_hol: Dict[Tuple[int, int], int],
    G: FiniteGroup,
    gen_g: int,
    w3: List[int],
    p: int,
) -> int:
    if not w3 or gen_g == 0:
        return 0
    pows = [0]
    cur = 0
    for _ in range(p - 1):
        cur = G.mul[cur][gen_g]
        pows.append(cur)
    m = G.n - 1
    tot = 0
    for t in tets:
        prs = sorted((t[k], k) for k in range(4))
        ordk = [pr[1] for pr in prs]
        inv = sum(1 for i in range(4) for j in range(i + 1, 4) if ordk[i] > ordk[j])
        sgn = 1 if (inv % 2) == 0 else -1
        v0, v1, v2, v3 = prs[0][0], prs[1][0], prs[2][0], prs[3][0]
        g01 = pows[base_hol[(v0, v1)]]
        g12 = pows[base_hol[(v1, v2)]]
        g23 = pows[base_hol[(v2, v3)]]
        if g01 != 0 and g12 != 0 and g23 != 0:
            tot = (tot + sgn * w3[((g01 - 1) * m + (g12 - 1)) * m + (g23 - 1)]) % p
    return tot


# ==================== Part 1B: Exact Cyclotomic Arithmetic & Unitary Modular (S, T) ====================
# Represent elements of Z[zeta_m] cleanly:
#   - Z[i] (m=4): pair (a, b) = a + b*i, conj = (a, -b)
#   - Z[zeta_3] (m=3): pair (a, b) = a + b*w (w^2 = -1 - w), conj = (a - b, -b)
#   - Z[zeta_9] (m=9): 6-tuple (c0..c5) mod (z^6 + z^3 + 1 = 0), conj: z^k -> z^(9-k)

def zi_add(x: Tuple[int, int], y: Tuple[int, int]) -> Tuple[int, int]:
    return (x[0] + y[0], x[1] + y[1])


def zi_mul(x: Tuple[int, int], y: Tuple[int, int]) -> Tuple[int, int]:
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def zi_conj(x: Tuple[int, int]) -> Tuple[int, int]:
    return (x[0], -x[1])


def zi_pow(k: int) -> Tuple[int, int]:
    r = k % 4
    if r == 0:
        return (1, 0)
    if r == 1:
        return (0, 1)
    if r == 2:
        return (-1, 0)
    return (0, -1)


def z3_add(x: Tuple[int, int], y: Tuple[int, int]) -> Tuple[int, int]:
    return (x[0] + y[0], x[1] + y[1])


def z3_mul(x: Tuple[int, int], y: Tuple[int, int]) -> Tuple[int, int]:
    # (a + bw)(c + dw) = (ac - bd) + (ad + bc - bd)w
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])


def z3_conj(x: Tuple[int, int]) -> Tuple[int, int]:
    # conj(a + bw) = a + b(-1 - w) = (a - b) - bw
    return (x[0] - x[1], -x[1])


def z3_pow(k: int) -> Tuple[int, int]:
    r = k % 3
    if r == 0:
        return (1, 0)
    if r == 1:
        return (0, 1)
    return (-1, -1)


def z9_reduce(poly: List[int]) -> Tuple[int, int, int, int, int, int]:
    # Reduce mod z^6 + z^3 + 1 = 0 => z^6 = -z^3 - 1
    c = list(poly) + [0] * max(0, 6 - len(poly))
    for k in range(len(c) - 1, 5, -1):
        v = c[k]
        if v != 0:
            c[k - 3] -= v
            c[k - 6] -= v
            c[k] = 0
    return (c[0], c[1], c[2], c[3], c[4], c[5])


def z9_add(x: Tuple[int, ...], y: Tuple[int, ...]) -> Tuple[int, int, int, int, int, int]:
    return (x[0] + y[0], x[1] + y[1], x[2] + y[2], x[3] + y[3], x[4] + y[4], x[5] + y[5])


def z9_mul(x: Tuple[int, ...], y: Tuple[int, ...]) -> Tuple[int, int, int, int, int, int]:
    prod = [0] * 11
    for i in range(6):
        if x[i] != 0:
            for j in range(6):
                if y[j] != 0:
                    prod[i + j] += x[i] * y[j]
    return z9_reduce(prod)


def z9_pow(k: int) -> Tuple[int, int, int, int, int, int]:
    r = k % 9
    c = [0] * (r + 1)
    c[r] = 1
    return z9_reduce(c)


def z9_conj(x: Tuple[int, ...]) -> Tuple[int, int, int, int, int, int]:
    out = (0, 0, 0, 0, 0, 0)
    for k in range(6):
        if x[k] != 0:
            p = z9_pow((9 - k) % 9)
            out = z9_add(out, tuple(x[k] * v for v in p))
    return out


def verify_modular_data_exact(
    name: str,
    N: int,
    denom_S: int,
    S_num: List[List],
    T_diag: List,
    add_fn,
    mul_fn,
    conj_fn,
    zero,
    one,
    scale_fn,
) -> Dict:
    """Verify exact cyclotomic S^dag S = I, T^dag T = I, (ST)^3 = S^2, S^4 = I, and Verlinde N_{ab}^c in Z_{>=0}."""
    d2 = denom_S * denom_S
    d3 = d2 * denom_S

    # 1. T^dag T = I
    t_unit_err = 0
    for i in range(N):
        if mul_fn(conj_fn(T_diag[i]), T_diag[i]) != one:
            t_unit_err += 1

    # 2. S^dag S = I  <=>  (S_num^dag S_num)[i][j] == d2 * delta_{ij}
    s_unit_err = 0
    for i in range(N):
        for j in range(N):
            acc = zero
            for r in range(N):
                acc = add_fn(acc, mul_fn(conj_fn(S_num[r][i]), S_num[r][j]))
            target = scale_fn(one, d2) if i == j else zero
            if acc != target:
                s_unit_err += 1

    # 3. (ST)^3 = S^2  <=>  (S_num T)^3 == denom_S * S_num^2
    def mat_mul(A, B):
        out = [[zero] * N for _ in range(N)]
        for i in range(N):
            for k in range(N):
                aik = A[i][k]
                if aik != zero:
                    for j in range(N):
                        if B[k][j] != zero:
                            out[i][j] = add_fn(out[i][j], mul_fn(aik, B[k][j]))
        return out

    ST = [[mul_fn(S_num[i][j], T_diag[j]) for j in range(N)] for i in range(N)]
    ST2 = mat_mul(ST, ST)
    ST3 = mat_mul(ST2, ST)
    S2 = mat_mul(S_num, S_num)
    mod_st3_err = 0
    for i in range(N):
        for j in range(N):
            if ST3[i][j] != scale_fn(S2[i][j], denom_S):
                mod_st3_err += 1

    # 4. S^4 = I  <=>  S_num^4 == d2^2 * I
    S4 = mat_mul(S2, S2)
    d4 = d2 * d2
    s4_err = 0
    for i in range(N):
        for j in range(N):
            target = scale_fn(one, d4) if i == j else zero
            if S4[i][j] != target:
                s4_err += 1

    # 5. Verlinde fusion: N_{ab}^c = sum_d (S_{ad} S_{bd} conj(S_{cd})) / S_{0d}
    # Here S_{0d} = qdim[d] / denom_S with qdim[d] a positive integer!
    # Multiply through by L = lcm(qdim[d]) * d2 -> exact integer!
    qdims = [S_num[0][d][0] for d in range(N)]
    lcm_q = 1
    for q in qdims:
        a, b = lcm_q, q
        while b != 0:
            a, b = b, a % b
        lcm_q = (lcm_q // a) * q
    tot_denom = d2 * lcm_q

    ver_err = 0
    ver_min = 999999
    ver_max = 0
    nonzero_fusions = 0
    for a in range(N):
        for b in range(N):
            for c in range(N):
                acc = zero
                for d in range(N):
                    mult = lcm_q // qdims[d]
                    term = mul_fn(mul_fn(S_num[a][d], S_num[b][d]), conj_fn(S_num[c][d]))
                    acc = add_fn(acc, scale_fn(term, mult))
                # Must be purely real integer multiple of tot_denom!
                non_real = any(acc[k] != 0 for k in range(1, len(acc)))
                if non_real or (acc[0] % tot_denom) != 0:
                    ver_err += 1
                else:
                    val = acc[0] // tot_denom
                    if val < 0:
                        ver_err += 1
                    if val < ver_min:
                        ver_min = val
                    if val > ver_max:
                        ver_max = val
                    if val > 0:
                        nonzero_fusions += 1

    return {
        "name": name,
        "N_sectors": N,
        "quantum_dims_sorted": sorted(qdims),
        "nonabelian_sectors": sum(1 for q in qdims if q > 1),
        "T_unitary_errors": t_unit_err,
        "S_unitary_errors": s_unit_err,
        "SL2Z_ST3_eq_S2_errors": mod_st3_err,
        "S4_eq_I_errors": s4_err,
        "verlinde_errors": ver_err,
        "verlinde_min": ver_min,
        "verlinde_max": ver_max,
        "verlinde_nonzero_entries": nonzero_fusions,
    }


def build_part1b_modular_doubles() -> List[Dict]:
    out = []

    def zi_scale(x: Tuple[int, int], k: int) -> Tuple[int, int]:
        return (x[0] * k, x[1] * k)

    def z3_scale(x: Tuple[int, int], k: int) -> Tuple[int, int]:
        return (x[0] * k, x[1] * k)

    def z9_scale(x: Tuple[int, ...], k: int) -> Tuple[int, int, int, int, int, int]:
        return (x[0] * k, x[1] * k, x[2] * k, x[3] * k, x[4] * k, x[5] * k)

    # 1 & 2. D(Z_2) and twisted D^w(Z_2) [Double Semion] in Z[i]
    for label, k in (("D_Z2_untwisted", 0), ("D_Z2_twisted_DoubleSemion", 1)):
        objs = [(a, al) for a in range(2) for al in range(2)]
        T_diag = [zi_pow(2 * a * al + k * a * a) for a, al in objs]
        S_num = [[zi_pow(-(2 * (a * bt + b * al) + 2 * k * a * b)) for b, bt in objs] for a, al in objs]
        rec = verify_modular_data_exact(label, 4, 2, S_num, T_diag, zi_add, zi_mul, zi_conj, (0, 0), (1, 0), zi_scale)
        rec["T_strictly_complex_entries"] = sum(1 for t in T_diag if t[1] != 0)
        out.append(rec)

    # 3 & 4. D(Z_3) and twisted D^w(Z_3) in Z[zeta_9]
    for label, k in (("D_Z3_untwisted", 0), ("D_Z3_twisted_H3_F3", 1)):
        objs = [(a, al) for a in range(3) for al in range(3)]
        T_diag = [z9_pow(3 * a * al + k * a * a) for a, al in objs]
        S_num = [[z9_pow(-(3 * (a * bt + b * al) + 2 * k * a * b)) for b, bt in objs] for a, al in objs]
        rec = verify_modular_data_exact(
            label, 9, 3, S_num, T_diag, z9_add, z9_mul, z9_conj, (0, 0, 0, 0, 0, 0), (1, 0, 0, 0, 0, 0), z9_scale
        )
        # Check if any T entry is outside Z[zeta_3] (i.e. genuine 9th root of unity: coeffs 1,2,4,5 non-zero)
        rec["T_strictly_order9_entries"] = sum(1 for t in T_diag if any(t[j] != 0 for j in (1, 2, 4, 5)))
        out.append(rec)

    # 5. Non-abelian untwisted D(S_3) (N = 8 sectors) in Z[zeta_3]
    # Conjugacy classes of S_3: {e} (cent=S_3: irreps 1, sgn, 2D), {r, r^2} (cent=Z_3: irreps 1, w, w^2),
    # {s, sr, sr^2} (cent=Z_2: irreps +, -).
    s3 = make_dihedral(3, "S_3")
    # S_3 elements: 0=e, 1=r, 2=r^2, 3=s, 4=sr, 5=sr^2
    # Character table of S_3, Z_3={0,1,2}, Z_2={0,3} in Z[zeta_3]:
    def char_s3_triv(_x: int) -> Tuple[int, int]:
        return (1, 0)

    def char_s3_sgn(x: int) -> Tuple[int, int]:
        return (1, 0) if x < 3 else (-1, 0)

    def char_s3_2d(x: int) -> Tuple[int, int]:
        if x == 0:
            return (2, 0)
        if x < 3:
            return (-1, 0)
        return (0, 0)

    def make_z3_char(k: int):
        def fn(x: int) -> Tuple[int, int]:
            return z3_pow(k * x)
        return fn

    def make_z2_char(k: int):
        def fn(x: int) -> Tuple[int, int]:
            return (1, 0) if (x == 0 or k == 0) else (-1, 0)
        return fn

    # Each sector: (rep_a, conj_class_list, centralizer_set, irrep_dim, char_fn)
    s3_sectors = [
        (0, [0], {0, 1, 2, 3, 4, 5}, 1, char_s3_triv),
        (0, [0], {0, 1, 2, 3, 4, 5}, 1, char_s3_sgn),
        (0, [0], {0, 1, 2, 3, 4, 5}, 2, char_s3_2d),
        (1, [1, 2], {0, 1, 2}, 1, make_z3_char(0)),
        (1, [1, 2], {0, 1, 2}, 1, make_z3_char(1)),
        (1, [1, 2], {0, 1, 2}, 1, make_z3_char(2)),
        (3, [3, 4, 5], {0, 3}, 1, make_z2_char(0)),
        (3, [3, 4, 5], {0, 3}, 1, make_z2_char(1)),
    ]
    # General untwisted DPR formula for D(G):
    #   S_{(a,rho),(b,sig)} = (1/|G|) sum_{h in Cl(a), k in Cl(b), hk=kh} conj(chi_rho(x_h^-1 k x_h)) conj(chi_sig(y_k^-1 h y_k))
    #   where h = x_h a x_h^-1 and k = y_k b y_k^-1.
    def compute_untwisted_double_s_t(G: FiniteGroup, secs, add_fn, mul_fn, conj_fn, zero):
        N = len(secs)
        # For each rep a and each h in Cl(a), pick x_h with x_h a x_h^-1 = h
        x_map = []
        for a, cl, _, _, _ in secs:
            mp = {}
            for h in cl:
                for x in range(G.n):
                    if G.mul[G.mul[x][a]][G.inv[x]] == h:
                        mp[h] = x
                        break
            x_map.append(mp)
        T_diag = []
        for a, _, _, dim, ch in secs:
            val = ch(a)
            # T = chi(a) / dim
            T_diag.append((val[0] // dim, val[1] // dim))
        S_num = [[zero] * N for _ in range(N)]
        for i in range(N):
            _, cl_i, _, _, ch_i = secs[i]
            for j in range(N):
                _, cl_j, _, _, ch_j = secs[j]
                acc = zero
                for h in cl_i:
                    xh = x_map[i][h]
                    xh_inv = G.inv[xh]
                    for k in cl_j:
                        if G.mul[h][k] != G.mul[k][h]:
                            continue
                        yk = x_map[j][k]
                        yk_inv = G.inv[yk]
                        k_in_za = G.mul[G.mul[xh_inv][k]][xh]
                        h_in_zb = G.mul[G.mul[yk_inv][h]][yk]
                        acc = add_fn(acc, mul_fn(conj_fn(ch_i(k_in_za)), conj_fn(ch_j(h_in_zb))))
                S_num[i][j] = acc
        return S_num, T_diag

    S_s3, T_s3 = compute_untwisted_double_s_t(s3, s3_sectors, z3_add, z3_mul, z3_conj, (0, 0))
    out.append(verify_modular_data_exact("D_S3_nonabelian", 8, 6, S_s3, T_s3, z3_add, z3_mul, z3_conj, (0, 0), (1, 0), z3_scale))

    # 6. Twisted D^{w3}(C2^3) (N = 22 sectors, w3(a,b,c) = (-1)^(a0*b1*c2)) in Z[i]
    elems_c23 = [(i >> 2, (i >> 1) & 1, i & 1) for i in range(8)]
    c23_secs = []
    for r in range(8):
        rv = elems_c23[r]
        ch = {b: ((-1, 0) if ((rv[0] & b[0]) ^ (rv[1] & b[1]) ^ (rv[2] & b[2])) else (1, 0)) for b in elems_c23}
        c23_secs.append(((0, 0, 0), 1, ch))
    for a in elems_c23[1:]:
        ba = -1 if (a[0] & a[1] & a[2]) else 1
        lams = ((0, 1), (0, -1)) if ba == -1 else ((1, 0), (-1, 0))
        for lam in lams:
            ch = {
                b: ((2, 0) if b == (0, 0, 0) else (zi_scale(lam, 2) if b == a else (0, 0)))
                for b in elems_c23
            }
            c23_secs.append((a, 2, ch))
    T_c23 = [(ch[a][0] // dim, ch[a][1] // dim) for a, dim, ch in c23_secs]
    S_c23 = [[zi_mul(zi_conj(ch1[b]), zi_conj(ch2[a])) for b, _, ch2 in c23_secs] for a, _, ch1 in c23_secs]
    rec_c23 = verify_modular_data_exact("D_w3_C2_3_TypeIII", 22, 8, S_c23, T_c23, zi_add, zi_mul, zi_conj, (0, 0), (1, 0), zi_scale)
    rec_c23["T_spectrum_counts"] = {
        "+1": sum(1 for t in T_c23 if t == (1, 0)),
        "-1": sum(1 for t in T_c23 if t == (-1, 0)),
        "+i": sum(1 for t in T_c23 if t == (0, 1)),
        "-i": sum(1 for t in T_c23 if t == (0, -1)),
    }
    out.append(rec_c23)

    # 7. Untwisted D(D_4) (N = 22 sectors) in Z[i] — side-by-side comparison with D^{w3}(C2^3)!
    d4 = make_dihedral(4, "D_4")
    # D_4 elements: 0=e, 1=r, 2=r^2, 3=r^3, 4=s, 5=sr, 6=sr^2, 7=sr^3
    def d4_c(a_r: int, a_s: int):
        def fn(x: int) -> Tuple[int, int]:
            s_bit, r_val = x // 4, x % 4
            sg = (a_s * s_bit + a_r * (r_val % 2)) % 2
            return (-1, 0) if sg == 1 else (1, 0)
        return fn

    def d4_2d(x: int) -> Tuple[int, int]:
        if x == 0:
            return (2, 0)
        if x == 2:
            return (-2, 0)
        return (0, 0)

    def c4_c(k: int):
        def fn(x: int) -> Tuple[int, int]:
            return zi_pow(k * (x % 4))
        return fn

    def v4_c(a1: int, a2: int, g1: int, g2: int):
        def fn(x: int) -> Tuple[int, int]:
            if x == 0:
                return (1, 0)
            if x == g1:
                return (-1, 0) if a1 == 1 else (1, 0)
            if x == g2:
                return (-1, 0) if a2 == 1 else (1, 0)
            return (-1, 0) if ((a1 ^ a2) == 1) else (1, 0)
        return fn

    d4_all = set(range(8))
    d4_sectors = [
        (0, [0], d4_all, 1, d4_c(0, 0)),
        (0, [0], d4_all, 1, d4_c(0, 1)),
        (0, [0], d4_all, 1, d4_c(1, 0)),
        (0, [0], d4_all, 1, d4_c(1, 1)),
        (0, [0], d4_all, 2, d4_2d),
        (2, [2], d4_all, 1, d4_c(0, 0)),
        (2, [2], d4_all, 1, d4_c(0, 1)),
        (2, [2], d4_all, 1, d4_c(1, 0)),
        (2, [2], d4_all, 1, d4_c(1, 1)),
        (2, [2], d4_all, 2, d4_2d),
        (1, [1, 3], {0, 1, 2, 3}, 1, c4_c(0)),
        (1, [1, 3], {0, 1, 2, 3}, 1, c4_c(1)),
        (1, [1, 3], {0, 1, 2, 3}, 1, c4_c(2)),
        (1, [1, 3], {0, 1, 2, 3}, 1, c4_c(3)),
        (4, [4, 6], {0, 2, 4, 6}, 1, v4_c(0, 0, 2, 4)),
        (4, [4, 6], {0, 2, 4, 6}, 1, v4_c(0, 1, 2, 4)),
        (4, [4, 6], {0, 2, 4, 6}, 1, v4_c(1, 0, 2, 4)),
        (4, [4, 6], {0, 2, 4, 6}, 1, v4_c(1, 1, 2, 4)),
        (5, [5, 7], {0, 2, 5, 7}, 1, v4_c(0, 0, 2, 5)),
        (5, [5, 7], {0, 2, 5, 7}, 1, v4_c(0, 1, 2, 5)),
        (5, [5, 7], {0, 2, 5, 7}, 1, v4_c(1, 0, 2, 5)),
        (5, [5, 7], {0, 2, 5, 7}, 1, v4_c(1, 1, 2, 5)),
    ]
    S_d4, T_d4 = compute_untwisted_double_s_t(d4, d4_sectors, zi_add, zi_mul, zi_conj, (0, 0))
    rec_d4 = verify_modular_data_exact("D_D4_untwisted", 22, 8, S_d4, T_d4, zi_add, zi_mul, zi_conj, (0, 0), (1, 0), zi_scale)
    rec_d4["T_spectrum_counts"] = {
        "+1": sum(1 for t in T_d4 if t == (1, 0)),
        "-1": sum(1 for t in T_d4 if t == (-1, 0)),
        "+i": sum(1 for t in T_d4 if t == (0, 1)),
        "-i": sum(1 for t in T_d4 if t == (0, -1)),
    }
    out.append(rec_d4)
    return out


def main() -> None:
    groups = build_14_groups()
    by_name = {g.name: g for g in groups}

    rp3_tets, rp3_hol = build_rp3_triangulation()
    l31_tets, l31_hol = build_l31_triangulation()

    part1a = []
    w_rp3_map: Dict[str, List[int]] = {}
    w_l31_map: Dict[str, List[int]] = {}

    for G in groups:
        r2 = compute_h2_t2_state_sum_f2(G)
        r3, _, w_rp3, w_l31 = compute_h3_state_sums(G)
        w_rp3_map[G.name] = w_rp3
        w_l31_map[G.name] = w_l31
        rec = {"group": G.name, "order": G.n}
        rec.update(r2)
        rec.update(r3)
        part1a.append(rec)

    # Direct triangulated state-sum cross-checks on RP^3 (7 groups) and L(3,1) (4 groups)
    rp3_tri_checks = []
    for gname in ("Z_2", "V_4", "S_3", "D_4", "Q_8", "C2^3", "A_4"):
        G = by_name[gname]
        w3 = w_rp3_map[gname]
        ord2_all = [g for g in range(G.n) if G.mul[g][g] == 0]
        tri_sum = sum(1 if eval_triangulated_dw(rp3_tets, rp3_hol, G, g, w3, 2) == 0 else -1 for g in ord2_all)
        alg_sum = next(r["twisted_G_Z_RP3"] for r in part1a if r["group"] == gname)
        rp3_tri_checks.append(
            {"group": gname, "tri_G_Z_RP3": tri_sum, "alg_G_Z_RP3": alg_sum, "match": 1 if tri_sum == alg_sum else 0}
        )

    l31_tri_checks = []
    for gname in ("Z_3", "Z_6", "S_3", "A_4"):
        G = by_name[gname]
        w3 = w_l31_map[gname]
        ord3_all = [g for g in range(G.n) if G.mul[G.mul[g][g]][g] == 0]
        ea, eb = 0, 0
        for g in ord3_all:
            ph = eval_triangulated_dw(l31_tets, l31_hol, G, g, w3, 3)
            if ph == 0:
                ea += 1
            elif ph == 1:
                eb += 1
            else:
                ea -= 1
                eb -= 1
        alg_e = next(r["twisted_G_Z_L31_eisenstein"] for r in part1a if r["group"] == gname)
        l31_tri_checks.append(
            {
                "group": gname,
                "tri_G_Z_L31": [ea, eb],
                "alg_G_Z_L31": alg_e,
                "match": 1 if [ea, eb] == alg_e else 0,
            }
        )

    part1b = build_part1b_modular_doubles()

    out = {
        "part1a_14_groups": part1a,
        "part1a_rp3_triangulated_check": rp3_tri_checks,
        "part1a_l31_triangulated_check": l31_tri_checks,
        "part1b_modular_doubles": part1b,
    }
    OUT_PATH.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")

    print("=== Part 1A: 2D & 3D State-Sum Interference (|G|*Z^0 -> |G|*Z^w) ===")
    for r in part1a:
        print(
            f"  {r['group']:6s} | T2: {r['untwisted_Z_T2']:2d}->{r['twisted_Z_T2']:2d} "
            f"| T3: {r['untwisted_Z_T3']:2d}->{r['twisted_Z_T3']:2d} "
            f"| RP3(|G|Z): {r['untwisted_G_Z_RP3']:2d}->{r['twisted_G_Z_RP3']:3d} "
            f"| L31(|G|Z): {str(r['untwisted_G_Z_L31_eisenstein']):8s}->{str(r['twisted_G_Z_L31_eisenstein']):9s} (|.|^2={r['twisted_G_Z_L31_norm_sq']})"
        )
    print("RP3 tri matches:", sum(c["match"] for c in rp3_tri_checks), "/", len(rp3_tri_checks))
    print("L31 tri matches:", sum(c["match"] for c in l31_tri_checks), "/", len(l31_tri_checks))
    print("=== Part 1B: Exact Cyclotomic Unitary Modular (S, T) & Verlinde Fusion ===")
    for m in part1b:
        print(
            f"  {m['name']:26s} N={m['N_sectors']:2d} nonab={m['nonabelian_sectors']:2d} "
            f"err(T,S,ST3,S4,Ver)=({m['T_unitary_errors']},{m['S_unitary_errors']},{m['SL2Z_ST3_eq_S2_errors']},{m['S4_eq_I_errors']},{m['verlinde_errors']}) "
            f"Ver_nz={m['verlinde_nonzero_entries']}"
        )


if __name__ == "__main__":
    main()
