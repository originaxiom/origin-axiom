#!/usr/bin/env python3
"""QHC-8 Phase-2 Exact Producer (Pure Integer & Cyclotomic Arithmetic, Zero Floats, Zero Lambdas).

Certifies both QHC-8 theorems in exact integer / cyclotomic arithmetic:
  - T1: 2D & 3D Dijkgraaf-Witten complex state-sum interference across all 14 groups (|G| <= 8 + A_4),
        direct triangulated RP^3 & L(3,1) cross-checks, and exact cyclotomic unitary modular (S, T)
        matrices & Verlinde fusion integers across 7 modular tensor categories (including D^{w3}(C2^3) vs D(D_4)).
  - T2: Explicitly priced finite-temperature Metropolis 3D Pachner annealing ladder
        (beta in {0.0, 0.2, 0.5, 1.0, 2.0, inf} unconstrained & volume-banded + 5-stage quench on S^3 and T^3)
        via exact integer 2^32-scaled Taylor thresholds and exact integer dual-graph spectral-dimension gates.
"""

import itertools
import json
import pathlib
from collections import deque
from typing import Dict, List, Set, Tuple

BASE_DIR = pathlib.Path(__file__).resolve().parent
OUT_JSON = BASE_DIR.joinpath("phase2_qhc8_out.json")
OUT_TXT = BASE_DIR.joinpath("phase2_qhc8_run.txt")


def ds_gt_tenths(r16: int, r32: int, tenths: int) -> int:
    """Exact integer predicate for d_s(16->32) > tenths / 10 (returns 1 or 0)."""
    lhs = ((8 ** 16) * r16) ** 20
    rhs = (1 << tenths) * (r32 ** 20)
    return 1 if lhs > rhs else 0


# ==================== T1: Complex State-Sum Interference & Exact Modular (S, T) ====================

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
    return FiniteGroup("A_4", [[idx[tuple(p[q[k]] for k in range(4))] for q in elems] for p in elems])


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
    """Select a maximal F_p-linearly independent subset of (z_basis[i], eval_vecs[i]) wrt eval_vecs."""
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


def compute_h2_t2_state_sum(G: FiniteGroup) -> Dict:
    n = G.n
    m = n - 1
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
    z2_basis = nullspace_from_pivots_mod_p(piv, m * m, 2)
    comm_pairs = [(a, b) for a in range(n) for b in range(n) if mul[a][b] == mul[b][a]]
    untwisted = len(comm_pairs)

    ev_vecs = [
        [0 if (a == 0 or b == 0) else (w[i2(a, b)] ^ w[i2(b, a)]) for a, b in comm_pairs]
        for w in z2_basis
    ]
    _, sel_e = select_indep_eval_basis(z2_basis, ev_vecs, 2)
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
        "untwisted_Z_T2": untwisted // n,
        "min_twisted_Z_T2": min_twisted // n,
        "dw_t2_active": 1 if rk > 0 else 0,
    }


def compute_h3_state_sums(G: FiniteGroup) -> Tuple[Dict, List[int], List[int]]:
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

    # T^3 (F_2): exact global minimum over all combinations in reduced evaluation space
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
    _, sel_t3_e = select_indep_eval_basis(z3_f2, t3_evs, 2)
    t3_min = t3_untwisted
    for mask in range(1, 1 << len(sel_t3_e)):
        s = 0
        for idx_t in range(t3_untwisted):
            ph = 0
            for bit in range(len(sel_t3_e)):
                if (mask >> bit) & 1:
                    ph ^= sel_t3_e[bit][idx_t]
            s += -1 if ph == 1 else 1
        if s < t3_min:
            t3_min = s

    # RP^3 (F_2): exact global minimum over ALL 2^(dim_DW_RP3) combinations!
    ord2_all = [g for g in range(n) if mul[g][g] == 0]
    rp3_untwisted = len(ord2_all)
    rp3_evs = [[0 if g == 0 else w[i3(g, g, g)] for g in ord2_all] for w in z3_f2]
    sel_rp3_w, sel_rp3_e = select_indep_eval_basis(z3_f2, rp3_evs, 2)
    rk_r = len(sel_rp3_e)
    rp3_min = rp3_untwisted
    best_mask_r = 0
    for mask in range(1, 1 << rk_r):
        s = 0
        for idx_g in range(rp3_untwisted):
            ph = 0
            for bit in range(rk_r):
                if (mask >> bit) & 1:
                    ph ^= sel_rp3_e[bit][idx_g]
            s += -1 if ph == 1 else 1
        if s < rp3_min:
            rp3_min = s
            best_mask_r = mask
    w_rp3_best: List[int] = []
    if best_mask_r != 0:
        w_rp3_best = [0] * nc
        for bit in range(rk_r):
            if (best_mask_r >> bit) & 1:
                wb = sel_rp3_w[bit]
                for k in range(nc):
                    w_rp3_best[k] ^= wb[k]

    # L(3,1) (F_3): exact global minimum-modulus over ALL 3^(dim_DW_L31) combinations!
    ord3_all = [g for g in range(n) if mul[mul[g][g]][g] == 0]
    l31_untwisted_cnt = len(ord3_all)
    l31_evs = [
        [0 if g == 0 else ((w[i3(g, g, g)] + w[i3(g, mul[g][g], g)]) % 3) for g in ord3_all]
        for w in z3_f3
    ]
    sel_l3_w, sel_l3_e = select_indep_eval_basis(z3_f3, l31_evs, 3)
    rk_l = len(sel_l3_e)
    best_norm_sq = l31_untwisted_cnt * l31_untwisted_cnt
    best_abs_b = 0
    best_two_re = 2 * l31_untwisted_cnt
    best_coeffs_l: Tuple[int, ...] = ()
    for coeffs in itertools.product((0, 1, 2), repeat=rk_l):
        if all(c == 0 for c in coeffs):
            continue
        ea, eb = 0, 0
        for idx_g in range(l31_untwisted_cnt):
            ph = 0
            for bit in range(rk_l):
                if coeffs[bit] != 0:
                    ph = (ph + coeffs[bit] * sel_l3_e[bit][idx_g]) % 3
            if ph == 0:
                ea += 1
            elif ph == 1:
                eb += 1
            else:
                ea -= 1
                eb -= 1
        nsq = ea * ea - ea * eb + eb * eb
        if nsq < best_norm_sq:
            best_norm_sq = nsq
            best_abs_b = eb if eb >= 0 else -eb
            best_two_re = 2 * ea - eb
            best_coeffs_l = coeffs
    w_l31_best: List[int] = []
    if best_coeffs_l:
        w_l31_best = [0] * nc
        for bit in range(rk_l):
            cf = best_coeffs_l[bit]
            if cf != 0:
                wb = sel_l3_w[bit]
                for k in range(nc):
                    w_l31_best[k] = (w_l31_best[k] + cf * wb[k]) % 3

    res = {
        "untwisted_Z_T3": t3_untwisted // n,
        "min_twisted_Z_T3": t3_min // n,
        "untwisted_G_Z_RP3": rp3_untwisted,
        "min_twisted_G_Z_RP3": rp3_min,
        "untwisted_G_Z_L31_real": l31_untwisted_cnt,
        "min_twisted_G_Z_L31_norm_sq": best_norm_sq,
        "min_twisted_G_Z_L31_abs_imag_coeff": best_abs_b,
        "min_twisted_G_Z_L31_two_re": best_two_re,
        "twisted_L31_strictly_nonreal": 1 if best_abs_b > 0 else 0,
    }
    return res, w_rp3_best, w_l31_best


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


def eval_tri_dw(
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


# Exact Cyclotomic Rings Z[i], Z[zeta_3], Z[zeta_9]
def zi_add(x: Tuple[int, int], y: Tuple[int, int]) -> Tuple[int, int]:
    return (x[0] + y[0], x[1] + y[1])


def zi_mul(x: Tuple[int, int], y: Tuple[int, int]) -> Tuple[int, int]:
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def zi_conj(x: Tuple[int, int]) -> Tuple[int, int]:
    return (x[0], -x[1])


def zi_scale(x: Tuple[int, int], k: int) -> Tuple[int, int]:
    return (x[0] * k, x[1] * k)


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
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])


def z3_conj(x: Tuple[int, int]) -> Tuple[int, int]:
    return (x[0] - x[1], -x[1])


def z3_scale(x: Tuple[int, int], k: int) -> Tuple[int, int]:
    return (x[0] * k, x[1] * k)


def z3_pow(k: int) -> Tuple[int, int]:
    r = k % 3
    if r == 0:
        return (1, 0)
    if r == 1:
        return (0, 1)
    return (-1, -1)


def z9_reduce(poly: List[int]) -> Tuple[int, int, int, int, int, int]:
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
            out = z9_add(out, (x[k] * p[0], x[k] * p[1], x[k] * p[2], x[k] * p[3], x[k] * p[4], x[k] * p[5]))
    return out


def z9_scale(x: Tuple[int, ...], k: int) -> Tuple[int, int, int, int, int, int]:
    return (x[0] * k, x[1] * k, x[2] * k, x[3] * k, x[4] * k, x[5] * k)


def verify_modular_exact(name: str, N: int, denom_S: int, S_num: List[List], T_diag: List, ops) -> Dict:
    add_fn, mul_fn, conj_fn, zero, one, scale_fn = ops
    d2 = denom_S * denom_S
    t_err = sum(1 for i in range(N) if mul_fn(conj_fn(T_diag[i]), T_diag[i]) != one)
    s_err = 0
    for i in range(N):
        for j in range(N):
            acc = zero
            for r in range(N):
                acc = add_fn(acc, mul_fn(conj_fn(S_num[r][i]), S_num[r][j]))
            if acc != (scale_fn(one, d2) if i == j else zero):
                s_err += 1

    def mm(A, B):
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
    ST3 = mm(mm(ST, ST), ST)
    S2 = mm(S_num, S_num)
    st3_err = sum(1 for i in range(N) for j in range(N) if ST3[i][j] != scale_fn(S2[i][j], denom_S))
    S4 = mm(S2, S2)
    d4 = d2 * d2
    s4_err = sum(1 for i in range(N) for j in range(N) if S4[i][j] != (scale_fn(one, d4) if i == j else zero))

    qdims = [S_num[0][d][0] for d in range(N)]
    lcm_q = 1
    for q in qdims:
        a, b = lcm_q, q
        while b != 0:
            a, b = b, a % b
        lcm_q = (lcm_q // a) * q
    tot_den = d2 * lcm_q
    ver_err = 0
    ver_nz = 0
    for a in range(N):
        for b in range(N):
            for c in range(N):
                acc = zero
                for d in range(N):
                    term = mul_fn(mul_fn(S_num[a][d], S_num[b][d]), conj_fn(S_num[c][d]))
                    acc = add_fn(acc, scale_fn(term, lcm_q // qdims[d]))
                if any(acc[k] != 0 for k in range(1, len(acc))) or (acc[0] % tot_den) != 0:
                    ver_err += 1
                else:
                    val = acc[0] // tot_den
                    if val < 0:
                        ver_err += 1
                    elif val > 0:
                        ver_nz += 1
    return {
        "name": name,
        "N_sectors": N,
        "quantum_dims_sorted": sorted(qdims),
        "nonabelian_sectors": sum(1 for q in qdims if q > 1),
        "T_unitary_errors": t_err,
        "S_unitary_errors": s_err,
        "SL2Z_ST3_eq_S2_errors": st3_err,
        "S4_eq_I_errors": s4_err,
        "verlinde_errors": ver_err,
        "verlinde_nonzero_entries": ver_nz,
    }


def compute_untwisted_double(G: FiniteGroup, secs, ops):
    add_fn, mul_fn, conj_fn, zero, _, _ = ops
    N = len(secs)
    x_map = []
    for a, cl, _, _ in secs:
        mp = {}
        for h in cl:
            for x in range(G.n):
                if G.mul[G.mul[x][a]][G.inv[x]] == h:
                    mp[h] = x
                    break
        x_map.append(mp)
    T_diag = [(ch(a)[0] // dim, ch(a)[1] // dim) for a, _, dim, ch in secs]
    S_num = [[zero] * N for _ in range(N)]
    for i in range(N):
        _, cl_i, _, ch_i = secs[i]
        for j in range(N):
            _, cl_j, _, ch_j = secs[j]
            acc = zero
            for h in cl_i:
                xh = x_map[i][h]
                xh_i = G.inv[xh]
                for k in cl_j:
                    if G.mul[h][k] != G.mul[k][h]:
                        continue
                    yk = x_map[j][k]
                    yk_i = G.inv[yk]
                    acc = add_fn(
                        acc,
                        mul_fn(
                            conj_fn(ch_i(G.mul[G.mul[xh_i][k]][xh])),
                            conj_fn(ch_j(G.mul[G.mul[yk_i][h]][yk])),
                        ),
                    )
            S_num[i][j] = acc
    return S_num, T_diag


def build_theorem1() -> Dict:
    groups = build_14_groups()
    by_name = {g.name: g for g in groups}
    rp3_tets, rp3_hol = build_rp3_triangulation()
    l31_tets, l31_hol = build_l31_triangulation()

    p1a = []
    w_rp3_map: Dict[str, List[int]] = {}
    w_l31_map: Dict[str, List[int]] = {}
    for G in groups:
        r2 = compute_h2_t2_state_sum(G)
        r3, wr, wl = compute_h3_state_sums(G)
        w_rp3_map[G.name] = wr
        w_l31_map[G.name] = wl
        rec = {"group": G.name, "order": G.n}
        rec.update(r2)
        rec.update(r3)
        p1a.append(rec)

    rp3_tri_matches = 0
    for gname in ("Z_2", "V_4", "S_3", "D_4", "Q_8", "C2^3", "A_4"):
        G = by_name[gname]
        w3 = w_rp3_map[gname]
        ord2_all = [g for g in range(G.n) if G.mul[g][g] == 0]
        tri_s = sum(1 if eval_tri_dw(rp3_tets, rp3_hol, G, g, w3, 2) == 0 else -1 for g in ord2_all)
        alg_s = next(r["min_twisted_G_Z_RP3"] for r in p1a if r["group"] == gname)
        if tri_s == alg_s:
            rp3_tri_matches += 1

    l31_tri_matches = 0
    for gname in ("Z_3", "Z_6", "S_3", "A_4"):
        G = by_name[gname]
        w3 = w_l31_map[gname]
        ord3_all = [g for g in range(G.n) if G.mul[G.mul[g][g]][g] == 0]
        ea, eb = 0, 0
        for g in ord3_all:
            ph = eval_tri_dw(l31_tets, l31_hol, G, g, w3, 3)
            if ph == 0:
                ea += 1
            elif ph == 1:
                eb += 1
            else:
                ea -= 1
                eb -= 1
        nsq = ea * ea - ea * eb + eb * eb
        abs_b = eb if eb >= 0 else -eb
        two_re = 2 * ea - eb
        alg_r = next(r for r in p1a if r["group"] == gname)
        if (
            nsq == alg_r["min_twisted_G_Z_L31_norm_sq"]
            and abs_b == alg_r["min_twisted_G_Z_L31_abs_imag_coeff"]
            and two_re == alg_r["min_twisted_G_Z_L31_two_re"]
        ):
            l31_tri_matches += 1

    # Part 1B: 7 modular tensor categories
    zi_ops = (zi_add, zi_mul, zi_conj, (0, 0), (1, 0), zi_scale)
    z3_ops = (z3_add, z3_mul, z3_conj, (0, 0), (1, 0), z3_scale)
    z9_ops = (z9_add, z9_mul, z9_conj, (0, 0, 0, 0, 0, 0), (1, 0, 0, 0, 0, 0), z9_scale)

    p1b = []
    for lbl, k in (("D_Z2_untwisted", 0), ("D_Z2_twisted_DoubleSemion", 1)):
        objs = [(a, al) for a in range(2) for al in range(2)]
        Td = [zi_pow(2 * a * al + k * a * a) for a, al in objs]
        Sn = [[zi_pow(-(2 * (a * bt + b * al) + 2 * k * a * b)) for b, bt in objs] for a, al in objs]
        rec = verify_modular_exact(lbl, 4, 2, Sn, Td, zi_ops)
        rec["T_strictly_complex_entries"] = sum(1 for t in Td if t[1] != 0)
        p1b.append(rec)

    for lbl, k in (("D_Z3_untwisted", 0), ("D_Z3_twisted_H3_F3", 1)):
        objs = [(a, al) for a in range(3) for al in range(3)]
        Td = [z9_pow(3 * a * al + k * a * a) for a, al in objs]
        Sn = [[z9_pow(-(3 * (a * bt + b * al) + 2 * k * a * b)) for b, bt in objs] for a, al in objs]
        rec = verify_modular_exact(lbl, 9, 3, Sn, Td, z9_ops)
        rec["T_strictly_order9_entries"] = sum(1 for t in Td if any(t[j] != 0 for j in (1, 2, 4, 5)))
        p1b.append(rec)

    s3 = by_name["S_3"]
    def ch_s3_triv(_x: int) -> Tuple[int, int]:
        return (1, 0)
    def ch_s3_sgn(x: int) -> Tuple[int, int]:
        return (1, 0) if x < 3 else (-1, 0)
    def ch_s3_2d(x: int) -> Tuple[int, int]:
        return (2, 0) if x == 0 else ((-1, 0) if x < 3 else (0, 0))
    def mk_z3c(k: int):
        def f(x: int) -> Tuple[int, int]:
            return z3_pow(k * x)
        return f
    def mk_z2c(k: int):
        def f(x: int) -> Tuple[int, int]:
            return (1, 0) if (x == 0 or k == 0) else (-1, 0)
        return f

    s3_secs = [
        (0, [0], 1, ch_s3_triv), (0, [0], 1, ch_s3_sgn), (0, [0], 2, ch_s3_2d),
        (1, [1, 2], 1, mk_z3c(0)), (1, [1, 2], 1, mk_z3c(1)), (1, [1, 2], 1, mk_z3c(2)),
        (3, [3, 4, 5], 1, mk_z2c(0)), (3, [3, 4, 5], 1, mk_z2c(1)),
    ]
    S_s3, T_s3 = compute_untwisted_double(s3, s3_secs, z3_ops)
    p1b.append(verify_modular_exact("D_S3_nonabelian", 8, 6, S_s3, T_s3, z3_ops))

    el_c23 = [(i >> 2, (i >> 1) & 1, i & 1) for i in range(8)]
    c23_secs = []
    for r in range(8):
        rv = el_c23[r]
        ch = {b: ((-1, 0) if ((rv[0] & b[0]) ^ (rv[1] & b[1]) ^ (rv[2] & b[2])) else (1, 0)) for b in el_c23}
        c23_secs.append(((0, 0, 0), 1, ch))
    for a in el_c23[1:]:
        lams = ((0, 1), (0, -1)) if (a[0] & a[1] & a[2]) == 1 else ((1, 0), (-1, 0))
        for lam in lams:
            ch = {b: ((2, 0) if b == (0, 0, 0) else (zi_scale(lam, 2) if b == a else (0, 0))) for b in el_c23}
            c23_secs.append((a, 2, ch))
    T_c23 = [(ch[a][0] // dim, ch[a][1] // dim) for a, dim, ch in c23_secs]
    S_c23 = [[zi_mul(zi_conj(ch1[b]), zi_conj(ch2[a])) for b, _, ch2 in c23_secs] for a, _, ch1 in c23_secs]
    rec_c23 = verify_modular_exact("D_w3_C2_3_TypeIII", 22, 8, S_c23, T_c23, zi_ops)
    rec_c23["T_spectrum_counts"] = {
        "+1": sum(1 for t in T_c23 if t == (1, 0)),
        "-1": sum(1 for t in T_c23 if t == (-1, 0)),
        "+i": sum(1 for t in T_c23 if t == (0, 1)),
        "-i": sum(1 for t in T_c23 if t == (0, -1)),
    }
    p1b.append(rec_c23)

    d4 = by_name["D_4"]
    def d4_c(ar: int, as_: int):
        def f(x: int) -> Tuple[int, int]:
            return (-1, 0) if ((as_ * (x // 4) + ar * ((x % 4) % 2)) % 2) == 1 else (1, 0)
        return f
    def d4_2d(x: int) -> Tuple[int, int]:
        return (2, 0) if x == 0 else ((-2, 0) if x == 2 else (0, 0))
    def c4_c(k: int):
        def f(x: int) -> Tuple[int, int]:
            return zi_pow(k * (x % 4))
        return f
    def v4_c(a1: int, a2: int, g1: int, g2: int):
        def f(x: int) -> Tuple[int, int]:
            if x == 0:
                return (1, 0)
            if x == g1:
                return (-1, 0) if a1 == 1 else (1, 0)
            if x == g2:
                return (-1, 0) if a2 == 1 else (1, 0)
            return (-1, 0) if ((a1 ^ a2) == 1) else (1, 0)
        return f

    d4_secs = [
        (0, [0], 1, d4_c(0, 0)), (0, [0], 1, d4_c(0, 1)), (0, [0], 1, d4_c(1, 0)), (0, [0], 1, d4_c(1, 1)), (0, [0], 2, d4_2d),
        (2, [2], 1, d4_c(0, 0)), (2, [2], 1, d4_c(0, 1)), (2, [2], 1, d4_c(1, 0)), (2, [2], 1, d4_c(1, 1)), (2, [2], 2, d4_2d),
        (1, [1, 3], 1, c4_c(0)), (1, [1, 3], 1, c4_c(1)), (1, [1, 3], 1, c4_c(2)), (1, [1, 3], 1, c4_c(3)),
        (4, [4, 6], 1, v4_c(0, 0, 2, 4)), (4, [4, 6], 1, v4_c(0, 1, 2, 4)), (4, [4, 6], 1, v4_c(1, 0, 2, 4)), (4, [4, 6], 1, v4_c(1, 1, 2, 4)),
        (5, [5, 7], 1, v4_c(0, 0, 2, 5)), (5, [5, 7], 1, v4_c(0, 1, 2, 5)), (5, [5, 7], 1, v4_c(1, 0, 2, 5)), (5, [5, 7], 1, v4_c(1, 1, 2, 5)),
    ]
    S_d4, T_d4 = compute_untwisted_double(d4, d4_secs, zi_ops)
    rec_d4 = verify_modular_exact("D_D4_untwisted", 22, 8, S_d4, T_d4, zi_ops)
    rec_d4["T_spectrum_counts"] = {
        "+1": sum(1 for t in T_d4 if t == (1, 0)),
        "-1": sum(1 for t in T_d4 if t == (-1, 0)),
        "+i": sum(1 for t in T_d4 if t == (0, 1)),
        "-i": sum(1 for t in T_d4 if t == (0, -1)),
    }
    p1b.append(rec_d4)

    all_mod_zero_err = 1 if all(
        m["T_unitary_errors"] == 0
        and m["S_unitary_errors"] == 0
        and m["SL2Z_ST3_eq_S2_errors"] == 0
        and m["S4_eq_I_errors"] == 0
        and m["verlinde_errors"] == 0
        for m in p1b
    ) else 0

    return {
        "part1a_14_groups": p1a,
        "part1b_modular_doubles": p1b,
        "summary": {
            "rp3_tri_matches": rp3_tri_matches,
            "l31_tri_matches": l31_tri_matches,
            "rp3_total_cancellation_groups": [r["group"] for r in p1a if r["min_twisted_G_Z_RP3"] == 0],
            "rp3_negative_amplitude_groups": [r["group"] for r in p1a if r["min_twisted_G_Z_RP3"] < 0],
            "l31_nonreal_amplitude_groups": [r["group"] for r in p1a if r["twisted_L31_strictly_nonreal"] == 1],
            "all_7_modular_categories_exact_zero_err": all_mod_zero_err,
            "c23_twisted_matches_d4_spectrum_and_fusion_nz": 1 if (
                rec_c23["N_sectors"] == rec_d4["N_sectors"]
                and rec_c23["quantum_dims_sorted"] == rec_d4["quantum_dims_sorted"]
                and rec_c23["T_spectrum_counts"] == rec_d4["T_spectrum_counts"]
                and rec_c23["verlinde_nonzero_entries"] == rec_d4["verlinde_nonzero_entries"]
            ) else 0,
        },
    }


# ==================== T2: Finite-Temperature Metropolis 3D Pachner Annealing ====================

def exact_exp_pos_rat(beta_tenths: int, abs_dE: int) -> Tuple[int, int]:
    if abs_dE <= 0 or beta_tenths <= 0:
        return 1, 1
    x_num = beta_tenths * abs_dE
    num = 1
    den = 1
    for k in range(60, 0, -1):
        den_k = 10 * k * den
        num = den_k + x_num * num
        den = den_k
    return num, den


class SplitMix32:
    def __init__(self, seed: int) -> None:
        self.state = seed & 0xFFFFFFFFFFFFFFFF

    def next_u32(self) -> int:
        self.state = (self.state + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
        z = self.state
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
        z = z ^ (z >> 31)
        return z & 0xFFFFFFFF


def tet_oriented_faces(t: Tuple[int, int, int, int]) -> Tuple[Tuple[int, int, int], ...]:
    a, b, c, d = t
    return ((b, c, d), (a, d, c), (a, b, d), (a, c, b))


def tet_edges(t: Tuple[int, int, int, int]) -> Tuple[Tuple[int, int], ...]:
    a, b, c, d = t
    return (
        (a, b) if a < b else (b, a),
        (a, c) if a < c else (c, a),
        (a, d) if a < d else (d, a),
        (b, c) if b < c else (c, b),
        (b, d) if b < d else (d, b),
        (c, d) if c < d else (d, c),
    )


def orient_tet_with_face(t: Tuple[int, int, int, int], fk: Tuple[int, int, int]) -> Tuple[int, int, int, int]:
    a, b, c, d = t
    for ap, f in ((a, (b, c, d)), (b, (a, d, c)), (c, (a, b, d)), (d, (a, c, b))):
        if tuple(sorted(f)) == fk:
            return (ap, f[0], f[1], f[2])
    raise ValueError("face missing")


def same_tet_orientation(t: Tuple[int, int, int, int], cand: Tuple[int, int, int, int]) -> int:
    pos = [t.index(x) for x in cand]
    inv = sum(1 for i in range(4) for j in range(i + 1, 4) if pos[i] > pos[j])
    return 1 if (inv % 2) == 0 else 0


class IndexedSet:
    def __init__(self) -> None:
        self.items: List = []
        self.pos: Dict = {}

    def add(self, x) -> None:
        if x not in self.pos:
            self.pos[x] = len(self.items)
            self.items.append(x)

    def remove(self, x) -> None:
        idx = self.pos.pop(x, None)
        if idx is None:
            return
        last = self.items.pop()
        if idx < len(self.items):
            self.items[idx] = last
            self.pos[last] = idx

    def __len__(self) -> int:
        return len(self.items)


class Simplicial3DAnneal:
    def __init__(self, tets: List[Tuple[int, int, int, int]], n_verts: int) -> None:
        self.n_verts = n_verts
        self.tets: Dict[int, Tuple[int, int, int, int]] = {}
        self.tet_order: List[int] = []
        self.next_tid = 0
        self.face_to_tets: Dict[Tuple[int, int, int], List[int]] = {}
        self.edge_to_tets: Dict[Tuple[int, int], Set[int]] = {}
        self.faces_idx = IndexedSet()
        self.deg3_idx = IndexedSet()
        self.deg4_idx = IndexedSet()
        for t in tets:
            self._add_tet(t)

    def clone(self) -> "Simplicial3DAnneal":
        return Simplicial3DAnneal([self.tets[tid] for tid in self.live_tids()], self.n_verts)

    def _upd_bucket(self, e: Tuple[int, int], old_d: int, new_d: int) -> None:
        if old_d == 3:
            self.deg3_idx.remove(e)
        elif old_d == 4:
            self.deg4_idx.remove(e)
        if new_d == 3:
            self.deg3_idx.add(e)
        elif new_d == 4:
            self.deg4_idx.add(e)

    def _add_tet(self, t: Tuple[int, int, int, int]) -> int:
        tid = self.next_tid
        self.next_tid += 1
        self.tets[tid] = t
        self.tet_order.append(tid)
        for f in tet_oriented_faces(t):
            fk = tuple(sorted(f))
            lst = self.face_to_tets.get(fk)
            if lst is None:
                self.face_to_tets[fk] = [tid]
                self.faces_idx.add(fk)
            else:
                lst.append(tid)
        for e in tet_edges(t):
            s = self.edge_to_tets.get(e)
            if s is None:
                self.edge_to_tets[e] = {tid}
                self._upd_bucket(e, 0, 1)
            else:
                od = len(s)
                s.add(tid)
                self._upd_bucket(e, od, od + 1)
        return tid

    def _remove_tet(self, tid: int) -> None:
        t = self.tets.pop(tid)
        for f in tet_oriented_faces(t):
            fk = tuple(sorted(f))
            lst = self.face_to_tets[fk]
            lst.remove(tid)
            if not lst:
                del self.face_to_tets[fk]
                self.faces_idx.remove(fk)
        for e in tet_edges(t):
            s = self.edge_to_tets[e]
            od = len(s)
            s.remove(tid)
            if not s:
                del self.edge_to_tets[e]
                self._upd_bucket(e, od, 0)
            else:
                self._upd_bucket(e, od, od - 1)

    def live_tids(self) -> List[int]:
        if len(self.tet_order) > 2 * len(self.tets):
            self.tet_order = [tid for tid in self.tet_order if tid in self.tets]
        return [tid for tid in self.tet_order if tid in self.tets]

    def subdiv_14(self, tid: int) -> int:
        a, b, c, d = self.tets[tid]
        w = self.n_verts
        self.n_verts += 1
        self._remove_tet(tid)
        self._add_tet((w, b, c, d))
        self._add_tet((a, w, c, d))
        self._add_tet((a, b, w, d))
        self._add_tet((a, b, c, w))
        return w

    def check_23(self, fk: Tuple[int, int, int]) -> Tuple[int, int, Tuple[int, int, int, int, int]]:
        lst = self.face_to_tets.get(fk)
        if not lst or len(lst) != 2:
            return 0, 0, (0, 0, 0, 0, 0)
        p, x, y, z = orient_tet_with_face(self.tets[lst[0]], fk)
        q, _, _, _ = orient_tet_with_face(self.tets[lst[1]], fk)
        if p == q or ((p, q) if p < q else (q, p)) in self.edge_to_tets:
            return 0, 0, (0, 0, 0, 0, 0)
        de = 4
        for u, v in ((x, y), (y, z), (z, x)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            de += (d - 6) ** 2 - (d - 5) ** 2
        for u, v in ((p, x), (p, y), (p, z), (q, x), (q, y), (q, z)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            de += (d - 4) ** 2 - (d - 5) ** 2
        return 1, de, (p, q, x, y, z)

    def apply_23(self, fk: Tuple[int, int, int], p: int, q: int, x: int, y: int, z: int) -> None:
        t1_id, t2_id = list(self.face_to_tets[fk])
        self._remove_tet(t1_id)
        self._remove_tet(t2_id)
        self._add_tet((p, q, x, y))
        self._add_tet((p, q, y, z))
        self._add_tet((p, q, z, x))

    def _edge_ring(self, ek: Tuple[int, int], klen: int) -> Tuple[int, List[int]]:
        tset = self.edge_to_tets.get(ek)
        if not tset or len(tset) != klen:
            return 0, []
        p, q = ek
        arcs: Dict[int, int] = {}
        for tid in tset:
            t = self.tets[tid]
            others = [v for v in t if v != p and v != q]
            if len(others) != 2:
                return 0, []
            u, v = others[0], others[1]
            if same_tet_orientation(t, (p, q, u, v)) == 0:
                u, v = v, u
            if u in arcs:
                return 0, []
            arcs[u] = v
        if len(arcs) != klen:
            return 0, []
        st = min(arcs.keys())
        ring = [st]
        cur = arcs[st]
        while cur != st and len(ring) <= klen:
            ring.append(cur)
            cur = arcs.get(cur, -1)
        if cur != st or len(ring) != klen or len(set(ring)) != klen:
            return 0, []
        return 1, ring

    def check_32(self, ek: Tuple[int, int]) -> Tuple[int, int, Tuple[int, int, int, int, int]]:
        ok, ring = self._edge_ring(ek, 3)
        if ok == 0:
            return 0, 0, (0, 0, 0, 0, 0)
        x, y, z = ring
        if tuple(sorted((x, y, z))) in self.face_to_tets:
            return 0, 0, (0, 0, 0, 0, 0)
        p, q = ek
        de = -4
        for u, v in ((x, y), (y, z), (z, x)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            de += (d - 4) ** 2 - (d - 5) ** 2
        for u, v in ((p, x), (p, y), (p, z), (q, x), (q, y), (q, z)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            de += (d - 6) ** 2 - (d - 5) ** 2
        return 1, de, (p, q, x, y, z)

    def apply_32(self, ek: Tuple[int, int], p: int, q: int, x: int, y: int, z: int) -> None:
        for tid in list(self.edge_to_tets[ek]):
            self._remove_tet(tid)
        self._add_tet((p, x, y, z))
        self._add_tet((q, x, z, y))

    def check_44_diag(self, ek: Tuple[int, int], shift: int) -> Tuple[int, int, Tuple[int, int, int, int, int, int]]:
        ok, ring = self._edge_ring(ek, 4)
        if ok == 0:
            return 0, 0, (0, 0, 0, 0, 0, 0)
        p, q = ek
        x0, x1, x2, x3 = ring[shift], ring[(shift + 1) % 4], ring[(shift + 2) % 4], ring[(shift + 3) % 4]
        if ((x0, x2) if x0 < x2 else (x2, x0)) in self.edge_to_tets:
            return 0, 0, (0, 0, 0, 0, 0, 0)
        de = 0
        for u, v in ((p, x1), (q, x1), (p, x3), (q, x3)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            de += (d - 6) ** 2 - (d - 5) ** 2
        for u, v in ((x0, x1), (x1, x2), (x2, x3), (x3, x0)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            de += (d - 4) ** 2 - (d - 5) ** 2
        return 1, de, (p, q, x0, x1, x2, x3)

    def apply_44(self, ek: Tuple[int, int], p: int, q: int, x0: int, x1: int, x2: int, x3: int) -> None:
        for tid in list(self.edge_to_tets[ek]):
            self._remove_tet(tid)
        self._add_tet((x0, x2, x1, p))
        self._add_tet((x0, x2, p, x3))
        self._add_tet((x0, x2, x3, q))
        self._add_tet((x0, x2, q, x1))

    def post_e3_after_23(self, p: int, q: int, x: int, y: int, z: int) -> int:
        de3 = 1
        for u, v in ((x, y), (y, z), (z, x)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            if d == 4:
                de3 += 1
            elif d == 3:
                de3 -= 1
        for u, v in ((p, x), (p, y), (p, z), (q, x), (q, y), (q, z)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            if d == 3:
                de3 -= 1
        return len(self.deg3_idx) + de3

    def post_e4_after_44(self, p: int, q: int, x0: int, x1: int, x2: int, x3: int) -> int:
        de4 = 0
        for u, v in ((p, x1), (q, x1), (p, x3), (q, x3)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            if d == 5:
                de4 += 1
            elif d == 4:
                de4 -= 1
        for u, v in ((x0, x1), (x1, x2), (x2, x3), (x3, x0)):
            d = len(self.edge_to_tets[(u, v) if u < v else (v, u)])
            if d == 3:
                de4 += 1
            elif d == 4:
                de4 -= 1
        return len(self.deg4_idx) + de4

    def relax_greedy_quench(self, seed_edges: Set[Tuple[int, int]], t_min: int = 0, t_max: int = 0) -> Tuple[int, int, int]:
        df: deque = deque()
        in_df: Set[Tuple[int, int, int]] = set()
        de: deque = deque()
        in_de: Set[Tuple[int, int]] = set()

        def enq(es: Set[Tuple[int, int]]) -> None:
            tids: Set[int] = set()
            for e in es:
                s = self.edge_to_tets.get(e)
                if s:
                    tids.update(s)
            for tid in tids:
                t = self.tets[tid]
                for f in tet_oriented_faces(t):
                    fk = tuple(sorted(f))
                    if fk not in in_df:
                        in_df.add(fk)
                        df.append(fk)
                for e in tet_edges(t):
                    if e not in in_de:
                        in_de.add(e)
                        de.append(e)

        if not seed_edges:
            for fk in sorted(self.face_to_tets.keys()):
                in_df.add(fk)
                df.append(fk)
            for ek in sorted(self.edge_to_tets.keys()):
                in_de.add(ek)
                de.append(ek)
        else:
            enq(seed_edges)

        m23, m32, m44 = 0, 0, 0
        while df or de:
            if df:
                fk = df.popleft()
                in_df.discard(fk)
                if t_max > 0 and len(self.tets) >= t_max:
                    continue
                ok, delta, cfg = self.check_23(fk)
                if ok == 1 and delta < 0:
                    p, q, x, y, z = cfg
                    self.apply_23(fk, p, q, x, y, z)
                    m23 += 1
                    enq({
                        (min(u, v), max(u, v))
                        for u, v in (
                            (p, q), (x, y), (y, z), (z, x),
                            (p, x), (p, y), (p, z), (q, x), (q, y), (q, z),
                        )
                    })
                continue
            ek = de.popleft()
            in_de.discard(ek)
            s = self.edge_to_tets.get(ek)
            if not s:
                continue
            deg = len(s)
            if deg == 3:
                if t_min > 0 and len(self.tets) <= t_min:
                    continue
                ok, delta, cfg = self.check_32(ek)
                if ok == 1 and delta < 0:
                    p, q, x, y, z = cfg
                    self.apply_32(ek, p, q, x, y, z)
                    m32 += 1
                    enq({
                        (min(u, v), max(u, v))
                        for u, v in (
                            (x, y), (y, z), (z, x),
                            (p, x), (p, y), (p, z), (q, x), (q, y), (q, z),
                        )
                    })
            elif deg == 4:
                best_d = 0
                best_c = (0, 0, 0, 0, 0, 0)
                for sh in (0, 1):
                    ok, delta, cfg44 = self.check_44_diag(ek, sh)
                    if ok == 1 and delta < best_d:
                        best_d = delta
                        best_c = cfg44
                if best_d < 0:
                    p, q, x0, x1, x2, x3 = best_c
                    self.apply_44(ek, p, q, x0, x1, x2, x3)
                    m44 += 1
                    enq({
                        (min(u, v), max(u, v))
                        for u, v in (
                            (x0, x2),
                            (p, x0), (p, x1), (p, x2), (p, x3),
                            (q, x0), (q, x1), (q, x2), (q, x3),
                            (x0, x1), (x1, x2), (x2, x3), (x3, x0),
                        )
                    })
        return m23, m32, m44

    def metropolis_sweep(
        self, n_proposals: int, beta_tenths: int, seed: int, t_min: int, t_max: int
    ) -> Tuple[int, int, int, int]:
        rng = SplitMix32(seed)
        ecache: Dict[int, Tuple[int, int]] = {}

        def acc_mh(delta: int, h_num: int, h_den: int) -> int:
            if beta_tenths < 0:
                return 1 if delta < 0 else 0
            if delta == 0 or beta_tenths == 0:
                A, B = h_num, h_den
            else:
                ad = delta if delta > 0 else -delta
                nd = ecache.get(ad)
                if nd is None:
                    nd = exact_exp_pos_rat(beta_tenths, ad)
                    ecache[ad] = nd
                N, D = nd
                if delta > 0:
                    A, B = h_num * D, h_den * N
                else:
                    A, B = h_num * N, h_den * D
            if A >= B:
                return 1
            return 1 if (rng.next_u32() * B < (A << 32)) else 0

        m23, m32, m44, up = 0, 0, 0, 0
        for _ in range(n_proposals):
            mv = rng.next_u32() % 3
            if mv == 0:
                nf = len(self.faces_idx)
                if nf == 0 or (t_max > 0 and len(self.tets) >= t_max):
                    continue
                fk = self.faces_idx.items[rng.next_u32() % nf]
                ok, delta, cfg = self.check_23(fk)
                if ok == 1:
                    e3_p = self.post_e3_after_23(cfg[0], cfg[1], cfg[2], cfg[3], cfg[4])
                    if acc_mh(delta, nf, e3_p) == 1:
                        self.apply_23(fk, cfg[0], cfg[1], cfg[2], cfg[3], cfg[4])
                        m23 += 1
                        if delta > 0:
                            up += 1
            elif mv == 1:
                n3 = len(self.deg3_idx)
                nf = len(self.faces_idx)
                if n3 == 0 or (t_min > 0 and len(self.tets) <= t_min):
                    continue
                ek = self.deg3_idx.items[rng.next_u32() % n3]
                ok, delta, cfg = self.check_32(ek)
                if ok == 1 and acc_mh(delta, n3, nf - 2) == 1:
                    self.apply_32(ek, cfg[0], cfg[1], cfg[2], cfg[3], cfg[4])
                    m32 += 1
                    if delta > 0:
                        up += 1
            else:
                n4 = len(self.deg4_idx)
                if n4 == 0:
                    continue
                ek = self.deg4_idx.items[rng.next_u32() % n4]
                sh = rng.next_u32() & 1
                ok, delta, cfg44 = self.check_44_diag(ek, sh)
                if ok == 1:
                    e4_p = self.post_e4_after_44(cfg44[0], cfg44[1], cfg44[2], cfg44[3], cfg44[4], cfg44[5])
                    if acc_mh(delta, n4, e4_p) == 1:
                        self.apply_44(ek, cfg44[0], cfg44[1], cfg44[2], cfg44[3], cfg44[4], cfg44[5])
                        m44 += 1
                        if delta > 0:
                            up += 1
        return m23, m32, m44, up

    def measure_exact(self, name: str, beta_label: str, m23: int, m32: int, m44: int, uphill: int) -> Dict:
        bad = 0
        for fk, lst in self.face_to_tets.items():
            if len(lst) != 2:
                bad += 1
                continue
            _, x1, y1, z1 = orient_tet_with_face(self.tets[lst[0]], fk)
            _, x2, y2, z2 = orient_tet_with_face(self.tets[lst[1]], fk)
            if (x1, y1, z1) in ((x2, y2, z2), (y2, z2, x2), (z2, x2, y2)):
                bad += 1
        tids = self.live_tids()
        T = len(tids)
        verts = {v for tid in tids for v in self.tets[tid]}
        V = len(verts)
        E = len(self.edge_to_tets)
        F = len(self.face_to_tets)
        edegs = [len(s) for s in self.edge_to_tets.values()]
        e5 = sum((d - 5) ** 2 for d in edegs)

        tid2i = {tid: i for i, tid in enumerate(tids)}
        adj: List[List[int]] = [[] for _ in range(T)]
        for lst in self.face_to_tets.values():
            i0, i1 = tid2i[lst[0]], tid2i[lst[1]]
            adj[i0].append(i1)
            adj[i1].append(i0)

        r_sum = [0] * 33
        for k in range(64):
            s0 = (k * T) // 64
            vec: Dict[int, int] = {s0: 1}
            for step in range(1, 33):
                nxt: Dict[int, int] = {}
                for u, val in vec.items():
                    nxt[u] = nxt.get(u, 0) + 4 * val
                    for nb in adj[u]:
                        nxt[nb] = nxt.get(nb, 0) + val
                vec = nxt
                r_sum[step] += vec.get(s0, 0)

        r16, r32 = r_sum[16], r_sum[32]
        return {
            "name": name,
            "beta": beta_label,
            "V": V,
            "E": E,
            "F": F,
            "T": T,
            "chi": V - E + F - T,
            "bad_faces": bad,
            "min_edge_deg": min(edegs),
            "max_edge_deg": max(edegs),
            "E_curv_d5": e5,
            "m23": m23,
            "m32": m32,
            "m44": m44,
            "uphill_acc": uphill,
            "R_int_4_8_16_32": [r_sum[4], r_sum[8], r16, r32],
            "ds_16_32_gt_2p0": ds_gt_tenths(r16, r32, 20),
            "ds_16_32_gt_2p6": ds_gt_tenths(r16, r32, 26),
            "ds_16_32_gt_2p8": ds_gt_tenths(r16, r32, 28),
        }


def build_init_s3() -> Simplicial3DAnneal:
    cx = Simplicial3DAnneal([(1, 2, 3, 4), (0, 3, 2, 4), (0, 1, 3, 4), (0, 2, 1, 4), (0, 1, 2, 3)], 5)
    for step in range(1, 501):
        live = cx.live_tids()
        tid = live[(step * 2654435761) % len(live)]
        a, b, c, d = cx.tets[tid]
        w = cx.subdiv_14(tid)
        cx.relax_greedy_quench({
            (min(u, v), max(u, v))
            for u, v in ((a, b), (a, c), (a, d), (b, c), (b, d), (c, d), (w, a), (w, b), (w, c), (w, d))
        })
    return cx


def build_init_t3() -> Simplicial3DAnneal:
    n = 3
    def vid(x: int, y: int, z: int) -> int:
        return ((x % n) * n + (y % n)) * n + (z % n)
    tets: List[Tuple[int, int, int, int]] = []
    for x in range(n):
        for y in range(n):
            for z in range(n):
                for p in itertools.permutations((0, 1, 2)):
                    pts = [(x, y, z)]
                    cx_, cy_, cz_ = x, y, z
                    for ax in p:
                        if ax == 0:
                            cx_ += 1
                        elif ax == 1:
                            cy_ += 1
                        else:
                            cz_ += 1
                        pts.append((cx_, cy_, cz_))
                    inv = sum(1 for i in range(3) for j in range(i + 1, 3) if p[i] > p[j])
                    v = [vid(pt[0], pt[1], pt[2]) for pt in pts]
                    if inv % 2 == 1:
                        v[2], v[3] = v[3], v[2]
                    tets.append((v[0], v[1], v[2], v[3]))
    cx = Simplicial3DAnneal(tets, 27)
    for step in range(1, 501):
        live = cx.live_tids()
        tid = live[(step * 2654435761) % len(live)]
        a, b, c, d = cx.tets[tid]
        w = cx.subdiv_14(tid)
        cx.relax_greedy_quench({
            (min(u, v), max(u, v))
            for u, v in ((a, b), (a, c), (a, d), (b, c), (b, d), (c, d), (w, a), (w, b), (w, c), (w, d))
        })
    return cx


def build_theorem2() -> Dict:
    init_s3 = build_init_s3()
    init_t3 = build_init_t3()
    T0_s3 = len(init_s3.tets)
    T0_t3 = len(init_t3.tets)

    runs = [
        init_s3.measure_exact("Init_S3_Greedy", "inf_init", 0, 0, 0, 0),
        init_t3.measure_exact("Init_T3_Greedy", "inf_init", 0, 0, 0, 0),
    ]
    ladder = [("0.0", 0), ("0.2", 2), ("0.5", 5), ("1.0", 10), ("2.0", 20), ("inf", -1)]

    for idx, (blbl, bt) in enumerate(ladder):
        c = init_s3.clone()
        m23, m32, m44, up = c.metropolis_sweep(20000, bt, 0x1000 + idx, 0, 0)
        runs.append(c.measure_exact(f"S3_Unconst_b{blbl}", blbl, m23, m32, m44, up))

    for idx, (blbl, bt) in enumerate(ladder):
        c = init_s3.clone()
        m23, m32, m44, up = c.metropolis_sweep(20000, bt, 0x2000 + idx, T0_s3 - 200, T0_s3 + 200)
        runs.append(c.measure_exact(f"S3_Band200_b{blbl}", blbl, m23, m32, m44, up))

    for label, base_cx, T0, bseed in (
        ("S3_SimAnneal_Quench", init_s3, T0_s3, 0x3000),
        ("T3_SimAnneal_Quench", init_t3, T0_t3, 0x4000),
    ):
        c = base_cx.clone()
        t23, t32, t44, tup = 0, 0, 0, 0
        for st_i, bt in enumerate((2, 5, 10, 20)):
            a23, a32, a44, aup = c.metropolis_sweep(5000, bt, bseed + st_i, T0 - 200, T0 + 200)
            t23 += a23
            t32 += a32
            t44 += a44
            tup += aup
        q23, q32, q44 = c.relax_greedy_quench(set(), T0 - 200, T0 + 200)
        runs.append(c.measure_exact(label, "anneal->inf", t23 + q23, t32 + q32, t44 + q44, tup))

    by = {r["name"]: r for r in runs}
    return {
        "runs": runs,
        "summary": {
            "all_16_chi_zero_and_valid": 1 if all(r["chi"] == 0 and r["bad_faces"] == 0 for r in runs) else 0,
            "hot_unconst_expands_T": 1 if (
                by["S3_Unconst_b0.0"]["T"] > by["Init_S3_Greedy"]["T"]
                and by["S3_Unconst_b0.2"]["T"] > by["Init_S3_Greedy"]["T"]
            ) else 0,
            "runs_crossing_ds_2p6": [r["name"] for r in runs if r["ds_16_32_gt_2p6"] == 1],
            "cold_b1p0_and_b2p0_lower_E5_below_greedy": 1 if (
                by["S3_Unconst_b1.0"]["E_curv_d5"] < by["Init_S3_Greedy"]["E_curv_d5"]
                and by["S3_Unconst_b2.0"]["E_curv_d5"] < by["Init_S3_Greedy"]["E_curv_d5"]
                and by["S3_Band200_b1.0"]["E_curv_d5"] < by["Init_S3_Greedy"]["E_curv_d5"]
                and by["S3_Band200_b2.0"]["E_curv_d5"] < by["Init_S3_Greedy"]["E_curv_d5"]
            ) else 0,
            "zero_of_16_runs_cross_ds_2p8": 1 if all(r["ds_16_32_gt_2p8"] == 0 for r in runs) else 0,
        },
    }


def main() -> None:
    t1 = build_theorem1()
    t2 = build_theorem2()
    out = {"theorem1": t1, "theorem2": t2}
    OUT_JSON.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    lines = [
        "DECISIVE_T1: rp3_tri={rp3_tri_matches}/7 l31_tri={l31_tri_matches}/4 "
        "rp3_zero={rp3_total_cancellation_groups} rp3_neg={rp3_negative_amplitude_groups} "
        "l31_nonreal={l31_nonreal_amplitude_groups} mod7_ok={all_7_modular_categories_exact_zero_err} "
        "c23_eq_d4={c23_twisted_matches_d4_spectrum_and_fusion_nz}".format(**t1["summary"]),
        "DECISIVE_T2: all16_valid={all_16_chi_zero_and_valid} hot_expands={hot_unconst_expands_T} "
        "gt_2p6={runs_crossing_ds_2p6} cold_lowers_E5={cold_b1p0_and_b2p0_lower_E5_below_greedy} "
        "none_gt_2p8={zero_of_16_runs_cross_ds_2p8}".format(**t2["summary"]),
    ]
    OUT_TXT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    for ln in lines:
        print(ln)


if __name__ == "__main__":
    main()
