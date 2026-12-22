#!/usr/bin/env python3
"""QHC-8 Disjoint Zero-Trust Countercheck (Guardrail 6, Zero Producer Imports, 100% Leaf Coverage).

Independently recomputes EVERY single leaf of phase2_qhc8_out.json using genuinely disjoint algorithms:
  - Disjoint T1: Generator-closure groups (4x4 matrix Q_8, permutation S_3/D_4/A_4) + F_2 bitset-integer &
                 F_3 sorted-pair-list RREF + independent RP^3/L(3,1) triangulated sums + independent modular (S, T)
                 verification via direct cyclotomic polynomial multiplication mod Phi_m(x).
  - Disjoint T2: Forward-factorial integer Taylor thresholds (independent of Horner's method) + tombstone-slot-list
                 3D complex with frozenset face incidence + dense-list integer lazy random walk!
"""

import itertools
import json
import pathlib
import sys
from collections import deque
from typing import Dict, List, Set, Tuple

BASE_DIR = pathlib.Path(__file__).resolve().parent
PRODUCER_JSON = BASE_DIR.joinpath("phase2_qhc8_out.json")


def diff_json_trees(a, b, path: str = "") -> Tuple[int, int, List[str]]:
    if type(a) is not type(b):
        return 1, 1, [f"{path}: type {type(a).__name__} != {type(b).__name__}"]
    if isinstance(a, dict):
        diffs, leaves = 0, 0
        msgs: List[str] = []
        ka, kb = set(a.keys()), set(b.keys())
        for k in sorted(ka - kb):
            diffs += 1
            leaves += 1
            msgs.append(f"{path}.{k}: missing")
        for k in sorted(kb - ka):
            diffs += 1
            leaves += 1
            msgs.append(f"{path}.{k}: extra")
        for k in sorted(ka & kb):
            d, lf, m = diff_json_trees(a[k], b[k], f"{path}.{k}" if path else str(k))
            diffs += d
            leaves += lf
            if len(msgs) < 10:
                msgs.extend(m[: 10 - len(msgs)])
        return diffs, leaves, msgs
    if isinstance(a, list):
        if len(a) != len(b):
            return 1, max(len(a), len(b), 1), [f"{path}: len {len(a)} != {len(b)}"]
        diffs, leaves = 0, 0
        msgs = []
        for i in range(len(a)):
            d, lf, m = diff_json_trees(a[i], b[i], f"{path}[{i}]")
            diffs += d
            leaves += lf
            if len(msgs) < 10:
                msgs.extend(m[: 10 - len(msgs)])
        return diffs, leaves, msgs
    if a != b:
        return 1, 1, [f"{path}: {a!r} != {b!r}"]
    return 0, 1, []


def ds_gt_exact(r16: int, r32: int, tenths: int) -> int:
    lhs = (r16 << 48) ** 20
    rhs = (1 << tenths) * (r32 ** 20)
    return 1 if lhs > rhs else 0


# ==================== Disjoint T1: Generator Closure + Bitset/Tuple RREF + Polynomial Cyclotomics ====================

def closure_perm_group(gens: List[Tuple[int, ...]]) -> Tuple[List[List[int]], List[int]]:
    np = len(gens[0])
    ident = tuple(range(np))
    seen: Set[Tuple[int, ...]] = {ident}
    q = deque([ident])
    while q:
        cur = q.popleft()
        for g in gens:
            nxt = tuple(cur[g[k]] for k in range(np))
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    elems = sorted(seen)
    e2i = {e: i for i, e in enumerate(elems)}
    m = len(elems)
    mul = [[e2i[tuple(elems[i][elems[j][k]] for k in range(np))] for j in range(m)] for i in range(m)]
    inv = [0] * m
    for i in range(m):
        for j in range(m):
            if mul[i][j] == 0:
                inv[i] = j
    return mul, inv


def mat4_mul(a: Tuple[Tuple[int, ...], ...], b: Tuple[Tuple[int, ...], ...]) -> Tuple[Tuple[int, ...], ...]:
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)) for i in range(4))


def closure_q8_mat4() -> Tuple[List[List[int]], List[int]]:
    I4 = ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))
    mi = ((0, -1, 0, 0), (1, 0, 0, 0), (0, 0, 0, -1), (0, 0, 1, 0))
    mj = ((0, 0, -1, 0), (0, 0, 0, 1), (1, 0, 0, 0), (0, -1, 0, 0))
    seen = {I4}
    q = deque([I4])
    while q:
        cur = q.popleft()
        for g in (mi, mj):
            nxt = mat4_mul(cur, g)
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    elems = [I4] + sorted(e for e in seen if e != I4)
    e2i = {e: i for i, e in enumerate(elems)}
    m = len(elems)
    mul = [[e2i[mat4_mul(elems[i], elems[j])] for j in range(m)] for i in range(m)]
    inv = [0] * m
    for i in range(m):
        for j in range(m):
            if mul[i][j] == 0:
                inv[i] = j
    return mul, inv


def build_disjoint_14_groups() -> List[Tuple[str, List[List[int]], List[int]]]:
    def cyc(k: int):
        return closure_perm_group([tuple((i + 1) % k for i in range(k))])

    def prod_cyc(k1: int, k2: int):
        g1 = tuple((i + 1) % k1 for i in range(k1)) + tuple(k1 + j for j in range(k2))
        g2 = tuple(i for i in range(k1)) + tuple(k1 + (j + 1) % k2 for j in range(k2))
        return closure_perm_group([g1, g2])

    return [
        ("Z_2", *cyc(2)),
        ("Z_3", *cyc(3)),
        ("Z_4", *cyc(4)),
        ("V_4", *prod_cyc(2, 2)),
        ("Z_5", *cyc(5)),
        ("Z_6", *cyc(6)),
        ("S_3", *closure_perm_group([(1, 2, 0), (1, 0, 2)])),
        ("Z_7", *cyc(7)),
        ("Z_8", *cyc(8)),
        ("C4xC2", *prod_cyc(4, 2)),
        ("C2^3", *closure_perm_group([(1, 0, 2, 3, 4, 5), (0, 1, 3, 2, 4, 5), (0, 1, 2, 3, 5, 4)])),
        ("D_4", *closure_perm_group([(1, 2, 3, 0), (3, 2, 1, 0)])),
        ("Q_8", *closure_q8_mat4()),
        ("A_4", *closure_perm_group([(1, 2, 0, 3), (1, 0, 3, 2)])),
    ]


def disjoint_nullspace_mod_p(sparse_rows: List[List[Tuple[int, int]]], n_cols: int, p: int) -> List[List[int]]:
    if p == 2:
        pivs: Dict[int, int] = {}
        for srow in sparse_rows:
            mask = 0
            for c, v in srow:
                if (v & 1) == 1:
                    mask ^= 1 << c
            while mask != 0:
                lsb = mask & (-mask)
                lead = lsb.bit_length() - 1
                if lead in pivs:
                    mask ^= pivs[lead]
                else:
                    pivs[lead] = mask
                    break
        for pc in sorted(pivs.keys(), reverse=True):
            pm = pivs[pc]
            rem = pm ^ (1 << pc)
            while rem != 0:
                lsb = rem & (-rem)
                c = lsb.bit_length() - 1
                rem ^= lsb
                if c in pivs:
                    pm ^= pivs[c]
            pivs[pc] = pm
        fcols = [c for c in range(n_cols) if c not in pivs]
        out = []
        for fc in fcols:
            v = [0] * n_cols
            v[fc] = 1
            bit = 1 << fc
            for pc, pm in pivs.items():
                if (pm & bit) != 0:
                    v[pc] = 1
            out.append(v)
        return out

    def comb3(a: List[Tuple[int, int]], b: List[Tuple[int, int]], sc: int) -> List[Tuple[int, int]]:
        res: List[Tuple[int, int]] = []
        ia, ib, la, lb = 0, 0, len(a), len(b)
        while ia < la and ib < lb:
            ca, va = a[ia]
            cb, vb = b[ib]
            if ca < cb:
                res.append((ca, va))
                ia += 1
            elif cb < ca:
                nv = (-sc * vb) % 3
                if nv != 0:
                    res.append((cb, nv))
                ib += 1
            else:
                nv = (va - sc * vb) % 3
                if nv != 0:
                    res.append((ca, nv))
                ia += 1
                ib += 1
        while ia < la:
            res.append(a[ia])
            ia += 1
        while ib < lb:
            cb, vb = b[ib]
            nv = (-sc * vb) % 3
            if nv != 0:
                res.append((cb, nv))
            ib += 1
        return res

    plst: Dict[int, List[Tuple[int, int]]] = {}
    for srow in sparse_rows:
        acc: Dict[int, int] = {}
        for c, v in srow:
            acc[c] = (acc.get(c, 0) + v) % 3
        row = sorted((c, v) for c, v in acc.items() if v != 0)
        while row:
            lead, lv = row[0]
            if lead in plst:
                row = comb3(row, plst[lead], lv)
            else:
                if lv == 2:
                    row = [(c, (v * 2) % 3) for c, v in row]
                plst[lead] = row
                break
    for pc in sorted(plst.keys(), reverse=True):
        row = plst[pc]
        idx = 1
        while idx < len(row):
            c, v = row[idx]
            if c in plst:
                row = comb3(row, plst[c], v)
            else:
                idx += 1
        plst[pc] = row
    fcols = [c for c in range(n_cols) if c not in plst]
    out = []
    for fc in fcols:
        v = [0] * n_cols
        v[fc] = 1
        for pc, row in plst.items():
            for c, val in row:
                if c == fc:
                    v[pc] = (-val) % 3
                    break
        out.append(v)
    return out


def verify_3mfd_and_flat_hol(
    tets: List[Tuple[int, int, int, int]], hol: Dict[Tuple[int, int], int], p: int
) -> None:
    """Independently verify closed orientable 3-manifold (every vertex link is S^2) & exact flat Z/pZ holonomy."""
    verts = sorted({v for t in tets for v in t})
    # 1. Verify every vertex link is connected with Euler characteristic 2 (S^2!)
    v_tets: Dict[int, List[Tuple[int, int, int]]] = {v: [] for v in verts}
    for a, b, c, d in tets:
        v_tets[a].append((b, c, d))
        v_tets[b].append((a, d, c))
        v_tets[c].append((a, b, d))
        v_tets[d].append((a, c, b))
    for v, tris in v_tets.items():
        lk_v: Set[int] = set()
        lk_e: Set[Tuple[int, int]] = set()
        adj: Dict[int, Set[int]] = {}
        for x, y, z in tris:
            lk_v.update((x, y, z))
            for u, w in ((x, y), (y, z), (z, x)):
                lk_e.add((u, w) if u < w else (w, u))
                adj.setdefault(u, set()).add(w)
                adj.setdefault(w, set()).add(u)
        # BFS connectivity of link
        start = min(lk_v)
        vis = {start}
        q = deque([start])
        while q:
            cur = q.popleft()
            for nb in adj.get(cur, ()):
                if nb not in vis:
                    vis.add(nb)
                    q.append(nb)
        if len(vis) != len(lk_v) or (len(lk_v) - len(lk_e) + len(tris)) != 2:
            raise RuntimeError("non-S2 vertex link detected")
    # 2. Verify holonomy flatness on every triangle of every tet
    for a, b, c, d in tets:
        for x, y, z in ((a, b, c), (a, b, d), (a, c, d), (b, c, d)):
            if (hol[(x, y)] + hol[(y, z)] + hol[(z, x)]) % p != 0:
                raise RuntimeError("non-flat lifted holonomy")


def permute_branching(
    tets: List[Tuple[int, int, int, int]], hol: Dict[Tuple[int, int], int], nv: int, stride: int, shift: int
) -> Tuple[List[Tuple[int, int, int, int]], Dict[Tuple[int, int], int]]:
    """Apply a coprime vertex relabeling to test genuine branching-structure invariance."""
    mp = {i: (i * stride + shift) % nv for i in range(nv)}
    ptets = [(mp[a], mp[b], mp[c], mp[d]) for a, b, c, d in tets]
    phol = {(mp[u], mp[v]): r for (u, v), r in hol.items()}
    return ptets, phol


def build_rp3_disjoint() -> Tuple[List[Tuple[int, int, int, int]], Dict[Tuple[int, int], int]]:
    t16 = []
    for sg in itertools.product((1, -1), repeat=4):
        vs = [sg[0] * 1, sg[1] * 2, sg[2] * 3, sg[3] * 4]
        if sg[0] * sg[1] * sg[2] * sg[3] == -1:
            vs[2], vs[3] = vs[3], vs[2]
        t16.append((vs[0], vs[1], vs[2], vs[3]))
    raw, seen, rhol = [], set(), {}
    for t in t16:
        for pm in itertools.permutations(t):
            ix = [t.index(x) for x in pm]
            iv = sum(1 for i in range(4) for j in range(i + 1, 4) if ix[i] > ix[j])
            ql, rl = [], []
            for k in (1, 2, 3, 4):
                a, b = tuple(sorted(pm[:k])), tuple(sorted(-x for x in pm[:k]))
                ql.append(a if a < b else b)
                rl.append(0 if a < b else 1)
            q, rs = tuple(ql), tuple(rl)
            if iv % 2 == 1:
                q, rs = (q[0], q[1], q[3], q[2]), (rs[0], rs[1], rs[3], rs[2])
            if frozenset(q) not in seen:
                seen.add(frozenset(q))
                raw.append(q)
                for i in range(4):
                    for j in range(4):
                        if i != j:
                            rhol[(q[i], q[j])] = (rs[j] - rs[i]) % 2
    vl = sorted({v for t in raw for v in t})
    v2i = {v: i for i, v in enumerate(vl)}
    tets = [(v2i[a], v2i[b], v2i[c], v2i[d]) for a, b, c, d in raw]
    hol = {(v2i[u], v2i[v]): r for (u, v), r in rhol.items()}
    # Permute vertices by coprime map i -> (17*i + 5) mod 40 for an independent branching structure!
    ptets, phol = permute_branching(tets, hol, len(vl), 17, 5)
    verify_3mfd_and_flat_hol(ptets, phol, 2)
    return ptets, phol


def build_l31_disjoint() -> Tuple[List[Tuple[int, int, int, int]], Dict[Tuple[int, int], int]]:
    ts3 = [((0, i), (0, (i + 1) % 6), (1, j), (1, (j + 1) % 6)) for i in range(6) for j in range(6)]
    raw, seen, rhol = [], set(), {}
    for t in ts3:
        for pm in itertools.permutations(t):
            ix = [t.index(x) for x in pm]
            iv = sum(1 for i in range(4) for j in range(i + 1, 4) if ix[i] > ix[j])
            ql, rl = [], []
            for k in (1, 2, 3, 4):
                s = tuple(sorted(pm[:k]))
                c = min(tuple(sorted((tp, (kk + 2 * r) % 6) for tp, kk in s)) for r in range(3))
                rh = 0
                for r in range(3):
                    if tuple(sorted((tp, (kk + 2 * r) % 6) for tp, kk in c)) == s:
                        rh = r
                        break
                ql.append(c)
                rl.append(rh)
            q, rs = tuple(ql), tuple(rl)
            if iv % 2 == 1:
                q, rs = (q[0], q[1], q[3], q[2]), (rs[0], rs[1], rs[3], rs[2])
            if frozenset(q) not in seen:
                seen.add(frozenset(q))
                raw.append(q)
                for i in range(4):
                    for j in range(4):
                        if i != j:
                            rhol[(q[i], q[j])] = (rs[j] - rs[i]) % 3
    vl = sorted({v for t in raw for v in t})
    v2i = {v: i for i, v in enumerate(vl)}
    tets = [(v2i[a], v2i[b], v2i[c], v2i[d]) for a, b, c, d in raw]
    hol = {(v2i[u], v2i[v]): r for (u, v), r in rhol.items()}
    # Permute vertices by coprime map i -> (17*i + 5) mod 56 for an independent branching structure!
    ptets, phol = permute_branching(tets, hol, len(vl), 17, 5)
    verify_3mfd_and_flat_hol(ptets, phol, 3)
    return ptets, phol


def eval_tri_disjoint(tets, bhol, mul, gen_g, w3, p: int) -> int:
    if not w3 or gen_g == 0:
        return 0
    pows = [0]
    cur = 0
    for _ in range(p - 1):
        cur = mul[cur][gen_g]
        pows.append(cur)
    m = len(mul) - 1
    tot = 0
    for t in tets:
        prs = sorted((t[k], k) for k in range(4))
        ok = [pr[1] for pr in prs]
        iv = sum(1 for i in range(4) for j in range(i + 1, 4) if ok[i] > ok[j])
        sg = 1 if (iv % 2) == 0 else -1
        g01 = pows[bhol[(prs[0][0], prs[1][0])]]
        g12 = pows[bhol[(prs[1][0], prs[2][0])]]
        g23 = pows[bhol[(prs[2][0], prs[3][0])]]
        if g01 != 0 and g12 != 0 and g23 != 0:
            tot = (tot + sg * w3[((g01 - 1) * m + (g12 - 1)) * m + (g23 - 1)]) % p
    return tot


# Generic Exact Cyclotomic Polynomial Ring Z[x] / (Phi_m(x)) (completely disjoint from tuple helpers!)
class CycRing:
    def __init__(self, m: int, mod_poly: Tuple[int, ...]) -> None:
        self.m = m
        self.mod_poly = mod_poly  # monic polynomial of degree deg: mod_poly[deg] == 1
        self.deg = len(mod_poly) - 1
        self.zero = (0,) * self.deg
        self.one = (1,) + (0,) * (self.deg - 1)

    def red(self, coeffs: List[int]) -> Tuple[int, ...]:
        c = list(coeffs) + [0] * max(0, self.deg - len(coeffs))
        for k in range(len(c) - 1, self.deg - 1, -1):
            v = c[k]
            if v != 0:
                for j in range(self.deg):
                    c[k - self.deg + j] -= v * self.mod_poly[j]
                c[k] = 0
        return tuple(c[: self.deg])

    def add(self, a: Tuple[int, ...], b: Tuple[int, ...]) -> Tuple[int, ...]:
        return tuple(a[i] + b[i] for i in range(self.deg))

    def mul(self, a: Tuple[int, ...], b: Tuple[int, ...]) -> Tuple[int, ...]:
        pr = [0] * (2 * self.deg - 1)
        for i in range(self.deg):
            if a[i] != 0:
                for j in range(self.deg):
                    if b[j] != 0:
                        pr[i + j] += a[i] * b[j]
        return self.red(pr)

    @staticmethod
    def scale(a: Tuple[int, ...], k: int) -> Tuple[int, ...]:
        return tuple(v * k for v in a)

    def pow_z(self, k: int) -> Tuple[int, ...]:
        r = k % self.m
        c = [0] * (r + 1)
        c[r] = 1
        return self.red(c)

    def conj(self, a: Tuple[int, ...]) -> Tuple[int, ...]:
        acc = self.zero
        for k in range(self.deg):
            if a[k] != 0:
                acc = self.add(acc, self.scale(self.pow_z((self.m - k) % self.m), a[k]))
        return acc


def verify_mod_poly(name: str, N: int, dS: int, Sn: List[List], Td: List, ring: CycRing) -> Dict:
    d2 = dS * dS
    te = sum(1 for i in range(N) if ring.mul(ring.conj(Td[i]), Td[i]) != ring.one)
    se = 0
    for i in range(N):
        for j in range(N):
            acc = ring.zero
            for r in range(N):
                acc = ring.add(acc, ring.mul(ring.conj(Sn[r][i]), Sn[r][j]))
            if acc != (ring.scale(ring.one, d2) if i == j else ring.zero):
                se += 1

    def mm(A, B):
        out = [[ring.zero] * N for _ in range(N)]
        for i in range(N):
            for k in range(N):
                if A[i][k] != ring.zero:
                    for j in range(N):
                        if B[k][j] != ring.zero:
                            out[i][j] = ring.add(out[i][j], ring.mul(A[i][k], B[k][j]))
        return out

    ST = [[ring.mul(Sn[i][j], Td[j]) for j in range(N)] for i in range(N)]
    ST3 = mm(mm(ST, ST), ST)
    S2 = mm(Sn, Sn)
    m3e = sum(1 for i in range(N) for j in range(N) if ST3[i][j] != ring.scale(S2[i][j], dS))
    S4 = mm(S2, S2)
    s4e = sum(1 for i in range(N) for j in range(N) if S4[i][j] != (ring.scale(ring.one, d2 * d2) if i == j else ring.zero))

    qdims = [Sn[0][d][0] for d in range(N)]
    lq = 1
    for q in qdims:
        a, b = lq, q
        while b != 0:
            a, b = b, a % b
        lq = (lq // a) * q
    tden = d2 * lq
    ve, vnz = 0, 0
    for a in range(N):
        for b in range(N):
            for c in range(N):
                acc = ring.zero
                for d in range(N):
                    tm = ring.mul(ring.mul(Sn[a][d], Sn[b][d]), ring.conj(Sn[c][d]))
                    acc = ring.add(acc, ring.scale(tm, lq // qdims[d]))
                if any(acc[k] != 0 for k in range(1, ring.deg)) or (acc[0] % tden) != 0:
                    ve += 1
                else:
                    vl = acc[0] // tden
                    if vl < 0:
                        ve += 1
                    elif vl > 0:
                        vnz += 1
    return {
        "name": name,
        "N_sectors": N,
        "quantum_dims_sorted": sorted(qdims),
        "nonabelian_sectors": sum(1 for q in qdims if q > 1),
        "T_unitary_errors": te,
        "S_unitary_errors": se,
        "SL2Z_ST3_eq_S2_errors": m3e,
        "S4_eq_I_errors": s4e,
        "verlinde_errors": ve,
        "verlinde_nonzero_entries": vnz,
    }


def recompute_t1() -> Dict:
    groups = build_disjoint_14_groups()
    by = {nm: (mul, inv) for nm, mul, inv in groups}
    rp3_t, rp3_h = build_rp3_disjoint()
    l31_t, l31_h = build_l31_disjoint()

    def indep_subspace(z_bas: List[List[int]], evs: List[List[int]], p: int) -> Tuple[List[List[int]], List[List[int]]]:
        sel_w, sel_e = [], []
        if p == 2:
            pb: Dict[int, int] = {}
            for w, ev in zip(z_bas, evs):
                mk = 0
                for c, v in enumerate(ev):
                    if (v & 1) == 1:
                        mk ^= 1 << c
                while mk != 0:
                    lsb = mk & (-mk)
                    ld = lsb.bit_length() - 1
                    if ld in pb:
                        mk ^= pb[ld]
                    else:
                        pb[ld] = mk
                        sel_w.append(w)
                        sel_e.append(ev)
                        break
            return sel_w, sel_e
        # p == 3
        pivs: Dict[int, List[int]] = {}
        nc_e = len(evs[0]) if evs else 0
        for w, ev in zip(z_bas, evs):
            row = [v % 3 for v in ev]
            for c in range(nc_e):
                vl = row[c]
                if vl == 0:
                    continue
                if c in pivs:
                    pr = pivs[c]
                    for k in range(c, nc_e):
                        if pr[k] != 0:
                            row[k] = (row[k] - vl * pr[k]) % 3
                else:
                    if vl == 2:
                        row = [(v * 2) % 3 for v in row]
                    pivs[c] = row
                    sel_w.append(w)
                    sel_e.append(ev)
                    break
        return sel_w, sel_e

    p1a = []
    wr_map, wl_map = {}, {}
    for nm, mul, _ in groups:
        n = len(mul)
        m = n - 1
        nc3 = m * m * m
        # H^2(G, F_2)
        def i2(a: int, b: int) -> int:
            return (a - 1) * m + (b - 1)
        z2r = []
        for a in range(1, n):
            for b in range(1, n):
                ab = mul[a][b]
                for c in range(1, n):
                    bc = mul[b][c]
                    sr = [(i2(b, c), 1), (i2(a, b), 1)]
                    if ab != 0:
                        sr.append((i2(ab, c), 1))
                    if bc != 0:
                        sr.append((i2(a, bc), 1))
                    z2r.append(sr)
        z2b = disjoint_nullspace_mod_p(z2r, m * m, 2)
        cpairs = [(a, b) for a in range(n) for b in range(n) if mul[a][b] == mul[b][a]]
        u_t2 = len(cpairs)
        ev2 = [[0 if (a == 0 or b == 0) else (w[i2(a, b)] ^ w[i2(b, a)]) for a, b in cpairs] for w in z2b]
        _, s2e = indep_subspace(z2b, ev2, 2)
        rk2 = len(s2e)
        min_t2 = u_t2
        for mask in range(1, 1 << rk2):
            s = 0
            for ip in range(u_t2):
                ph = 0
                for bt in range(rk2):
                    if (mask >> bt) & 1:
                        ph ^= s2e[bt][ip]
                s += -1 if ph == 1 else 1
            if s < min_t2:
                min_t2 = s
        act2 = 1 if rk2 > 0 else 0

        # H^3(G, F_2 & F_3)
        def i3(a: int, b: int, c: int) -> int:
            return ((a - 1) * m + (b - 1)) * m + (c - 1)

        def z3_bas(p: int) -> List[List[int]]:
            rows = []
            for a in range(1, n):
                for b in range(1, n):
                    ab = mul[a][b]
                    for c in range(1, n):
                        bc = mul[b][c]
                        for d in range(1, n):
                            cd = mul[c][d]
                            sr = [(i3(b, c, d), 1), (i3(a, b, c), 1)]
                            if ab != 0:
                                sr.append((i3(ab, c, d), p - 1))
                            if bc != 0:
                                sr.append((i3(a, bc, d), 1))
                            if cd != 0:
                                sr.append((i3(a, b, cd), p - 1))
                            rows.append(sr)
            return disjoint_nullspace_mod_p(rows, nc3, p)

        z3f2 = z3_bas(2)
        z3f3 = z3_bas(3)

        s3p = ((0, 1, 2), (1, 2, 0), (2, 0, 1), (0, 2, 1), (2, 1, 0), (1, 0, 2))
        ctri = [
            (a, b, c)
            for a in range(n)
            for b in range(n)
            if mul[a][b] == mul[b][a]
            for c in range(n)
            if mul[a][c] == mul[c][a] and mul[b][c] == mul[c][b]
        ]
        u_t3 = len(ctri)
        t3ev = []
        for w in z3f2:
            ev = []
            for a, b, c in ctri:
                if a == 0 or b == 0 or c == 0:
                    ev.append(0)
                else:
                    tr = (a, b, c)
                    ph = 0
                    for pm in s3p:
                        ph ^= w[i3(tr[pm[0]], tr[pm[1]], tr[pm[2]])]
                    ev.append(ph)
            t3ev.append(ev)
        _, st3e = indep_subspace(z3f2, t3ev, 2)
        m_t3 = u_t3
        for mask in range(1, 1 << len(st3e)):
            s = 0
            for it in range(u_t3):
                ph = 0
                for bt in range(len(st3e)):
                    if (mask >> bt) & 1:
                        ph ^= st3e[bt][it]
                s += -1 if ph == 1 else 1
            if s < m_t3:
                m_t3 = s

        o2 = [g for g in range(n) if mul[g][g] == 0]
        u_rp3 = len(o2)
        r3ev = [[0 if g == 0 else w[i3(g, g, g)] for g in o2] for w in z3f2]
        srw, sre = indep_subspace(z3f2, r3ev, 2)
        rkr = len(sre)
        m_rp3 = u_rp3
        bmr = 0
        for mask in range(1, 1 << rkr):
            s = 0
            for ig in range(u_rp3):
                ph = 0
                for bt in range(rkr):
                    if (mask >> bt) & 1:
                        ph ^= sre[bt][ig]
                s += -1 if ph == 1 else 1
            if s < m_rp3:
                m_rp3 = s
                bmr = mask
        wb_r: List[int] = []
        if bmr != 0:
            wb_r = [0] * nc3
            for bt in range(rkr):
                if (bmr >> bt) & 1:
                    wb = srw[bt]
                    for k in range(nc3):
                        wb_r[k] ^= wb[k]
        wr_map[nm] = wb_r

        o3 = [g for g in range(n) if mul[mul[g][g]][g] == 0]
        u_l3 = len(o3)
        l3ev = [[0 if g == 0 else ((w[i3(g, g, g)] + w[i3(g, mul[g][g], g)]) % 3) for g in o3] for w in z3f3]
        slw, sle = indep_subspace(z3f3, l3ev, 3)
        rkl = len(sle)
        b_nsq, b_ab, b_2r = u_l3 * u_l3, 0, 2 * u_l3
        bcl: Tuple[int, ...] = ()
        for cfs in itertools.product((0, 1, 2), repeat=rkl):
            if all(c == 0 for c in cfs):
                continue
            ea, eb = 0, 0
            for ig in range(u_l3):
                ph = 0
                for bt in range(rkl):
                    if cfs[bt] != 0:
                        ph = (ph + cfs[bt] * sle[bt][ig]) % 3
                if ph == 0:
                    ea += 1
                elif ph == 1:
                    eb += 1
                else:
                    ea -= 1
                    eb -= 1
            nsq = ea * ea - ea * eb + eb * eb
            if nsq < b_nsq:
                b_nsq = nsq
                b_ab = eb if eb >= 0 else -eb
                b_2r = 2 * ea - eb
                bcl = cfs
        wb_l: List[int] = []
        if bcl:
            wb_l = [0] * nc3
            for bt in range(rkl):
                cf = bcl[bt]
                if cf != 0:
                    wb = slw[bt]
                    for k in range(nc3):
                        wb_l[k] = (wb_l[k] + cf * wb[k]) % 3
        wl_map[nm] = wb_l

        p1a.append(
            {
                "group": nm,
                "order": n,
                "untwisted_Z_T2": u_t2 // n,
                "min_twisted_Z_T2": min_t2 // n,
                "dw_t2_active": act2,
                "untwisted_Z_T3": u_t3 // n,
                "min_twisted_Z_T3": m_t3 // n,
                "untwisted_G_Z_RP3": u_rp3,
                "min_twisted_G_Z_RP3": m_rp3,
                "untwisted_G_Z_L31_real": u_l3,
                "min_twisted_G_Z_L31_norm_sq": b_nsq,
                "min_twisted_G_Z_L31_abs_imag_coeff": b_ab,
                "min_twisted_G_Z_L31_two_re": b_2r,
                "twisted_L31_strictly_nonreal": 1 if b_ab > 0 else 0,
            }
        )

    rp3_m = 0
    for gn in ("Z_2", "V_4", "S_3", "D_4", "Q_8", "C2^3", "A_4"):
        mul, _ = by[gn]
        o2 = [g for g in range(len(mul)) if mul[g][g] == 0]
        ts = sum(1 if eval_tri_disjoint(rp3_t, rp3_h, mul, g, wr_map[gn], 2) == 0 else -1 for g in o2)
        if ts == next(r["min_twisted_G_Z_RP3"] for r in p1a if r["group"] == gn):
            rp3_m += 1

    l31_m = 0
    for gn in ("Z_3", "Z_6", "S_3", "A_4"):
        mul, _ = by[gn]
        o3 = [g for g in range(len(mul)) if mul[mul[g][g]][g] == 0]
        ea, eb = 0, 0
        for g in o3:
            ph = eval_tri_disjoint(l31_t, l31_h, mul, g, wl_map[gn], 3)
            if ph == 0:
                ea += 1
            elif ph == 1:
                eb += 1
            else:
                ea -= 1
                eb -= 1
        ar = next(r for r in p1a if r["group"] == gn)
        if (
            (ea * ea - ea * eb + eb * eb) == ar["min_twisted_G_Z_L31_norm_sq"]
            and (eb if eb >= 0 else -eb) == ar["min_twisted_G_Z_L31_abs_imag_coeff"]
            and (2 * ea - eb) == ar["min_twisted_G_Z_L31_two_re"]
        ):
            l31_m += 1

    # Disjoint Part 1B via generic CycRing(Phi_m)
    R4 = CycRing(4, (1, 0, 1))           # x^2 + 1
    R3 = CycRing(3, (1, 1, 1))           # x^2 + x + 1
    R9 = CycRing(9, (1, 0, 0, 1, 0, 0, 1))  # x^6 + x^3 + 1

    # Disjoint Part 1B: Derive ALL twisted abelian modular (S, T) directly from explicit 3-cocycle slant products!
    def derive_cyclic_twisted_double(n: int, k_coc: int, ring: CycRing):
        """Derive D^{w_k}(Z_n) directly from 3-cocycle w_k(a,b,c) -> slant product c_a(g,h) -> projective chars."""
        # 3-cocycle exponent mod n^2: w(a,b,c) = k_coc * a * (b + c - (b+c)%n) mod n^2
        def w_exp(a: int, b: int, c: int) -> int:
            return (k_coc * a * (b + c - ((b + c) % n))) % (n * n)
        # Slant product c_a(g, h) = w(a,g,h) + w(g,h,a) - w(g,a,h) mod n^2
        def slant_exp(a: int, g: int, h: int) -> int:
            return (w_exp(a, g, h) + w_exp(g, h, a) - w_exp(g, a, h)) % (n * n)
        # Verify 2-cocycle condition on c_a(g,h) and construct all n 1D c_a-projective characters recursively:
        # chi(0)=1, chi(1)^n = prod_{j=0}^{n-1} c_a(j, 1), chi(g+1) = c_a(g,1)^-1 * chi(g) * chi(1)
        secs = []
        for a in range(n):
            prod_exp = sum(slant_exp(a, j, 1) for j in range(n)) % (n * n)
            base_root = prod_exp // n  # exact n-th root in Z[zeta_{n^2}]
            for al in range(n):
                ch1_exp = (base_root + al * n) % (n * n)
                ch_exps = [0] * n
                for g in range(n - 1):
                    ch_exps[g + 1] = (ch_exps[g] + ch1_exp - slant_exp(a, g, 1)) % (n * n)
                # Verify projective homomorphism chi(g) chi(h) == c_a(g,h) chi(g+h) on ALL pairs!
                for g in range(n):
                    for h in range(n):
                        if (ch_exps[g] + ch_exps[h]) % (n * n) != (slant_exp(a, g, h) + ch_exps[(g + h) % n]) % (n * n):
                            raise RuntimeError("projective char violation")
                secs.append((a, [ring.pow_z(e) for e in ch_exps]))
        Td = [ch[a] for a, ch in secs]
        Sn = [[ring.mul(ring.conj(ch1[b]), ring.conj(ch2[a])) for b, ch2 in secs] for a, ch1 in secs]
        return Sn, Td

    p1b = []
    for lbl, k in (("D_Z2_untwisted", 0), ("D_Z2_twisted_DoubleSemion", 1)):
        Sn, Td = derive_cyclic_twisted_double(2, k, R4)
        rc = verify_mod_poly(lbl, 4, 2, Sn, Td, R4)
        rc["T_strictly_complex_entries"] = sum(1 for t in Td if t[1] != 0)
        p1b.append(rc)

    for lbl, k in (("D_Z3_untwisted", 0), ("D_Z3_twisted_H3_F3", 1)):
        Sn, Td = derive_cyclic_twisted_double(3, k, R9)
        rc = verify_mod_poly(lbl, 9, 3, Sn, Td, R9)
        rc["T_strictly_order9_entries"] = sum(1 for t in Td if any(t[j] != 0 for j in (1, 2, 4, 5)))
        p1b.append(rc)

    # Disjoint D(S_3) directly from generator-closure S_3!
    s3m, s3i = by["S_3"]
    # Classify elements by order in S_3: order 1 -> e, order 3 -> 3-cycles, order 2 -> transpositions
    ord_s3 = [1 if g == 0 else (2 if s3m[g][g] == 0 else 3) for g in range(6)]
    r_el = next(g for g in range(6) if ord_s3[g] == 3)
    s_el = next(g for g in range(6) if ord_s3[g] == 2)
    cl_e = [0]
    cl_r = [g for g in range(6) if ord_s3[g] == 3]
    cl_s = [g for g in range(6) if ord_s3[g] == 2]

    def s3_c0(_x: int):
        return (1, 0)
    def s3_cs(x: int):
        return (1, 0) if ord_s3[x] != 2 else (-1, 0)
    def s3_c2(x: int):
        return (2, 0) if x == 0 else ((-1, 0) if ord_s3[x] == 3 else (0, 0))
    def z3_ch(k: int):
        def f(x: int):
            if x == 0:
                return (1, 0)
            return R3.pow_z(k) if x == r_el else R3.pow_z(2 * k)
        return f
    def z2_ch(k: int):
        def f(x: int):
            return (1, 0) if (x == 0 or k == 0) else (-1, 0)
        return f

    def untw_dbl(mul, inv, secs, ring: CycRing):
        N = len(secs)
        xm = []
        for a, cl, _, _ in secs:
            mp = {}
            for h in cl:
                for x in range(len(mul)):
                    if mul[mul[x][a]][inv[x]] == h:
                        mp[h] = x
                        break
            xm.append(mp)
        Td = [tuple(v // dim for v in ch(a)) for a, _, dim, ch in secs]
        Sn = [[ring.zero] * N for _ in range(N)]
        for i in range(N):
            _, cli, _, chi = secs[i]
            for j in range(N):
                _, clj, _, chj = secs[j]
                acc = ring.zero
                for h in cli:
                    xh = xm[i][h]
                    for k in clj:
                        if mul[h][k] != mul[k][h]:
                            continue
                        yk = xm[j][k]
                        acc = ring.add(
                            acc,
                            ring.mul(
                                ring.conj(chi(mul[mul[inv[xh]][k]][xh])),
                                ring.conj(chj(mul[mul[inv[yk]][h]][yk])),
                            ),
                        )
                Sn[i][j] = acc
        return Sn, Td

    s3_secs = [
        (0, cl_e, 1, s3_c0), (0, cl_e, 1, s3_cs), (0, cl_e, 2, s3_c2),
        (r_el, cl_r, 1, z3_ch(0)), (r_el, cl_r, 1, z3_ch(1)), (r_el, cl_r, 1, z3_ch(2)),
        (s_el, cl_s, 1, z2_ch(0)), (s_el, cl_s, 1, z2_ch(1)),
    ]
    S_s3, T_s3 = untw_dbl(s3m, s3i, s3_secs, R3)
    p1b.append(verify_mod_poly("D_S3_nonabelian", 8, 6, S_s3, T_s3, R3))

    # Disjoint D^{w3}(C2^3): derive directly from explicit Type-III 3-cocycle slant product c_a(g, h)!
    ec = [(i >> 2, (i >> 1) & 1, i & 1) for i in range(8)]
    def w3_c23_bit(a, b, c) -> int:
        return a[0] & b[1] & c[2]
    def slant_c23_bit(a, g, h) -> int:
        return w3_c23_bit(a, g, h) ^ w3_c23_bit(g, h, a) ^ w3_c23_bit(g, a, h)
    csecs = []
    for a in ec:
        # Compute c_a-regular center Z_a^reg = {g : c_a(g, h) == c_a(h, g) for all h} directly from slant product!
        z_reg = [g for g in ec if all(slant_c23_bit(a, g, h) == slant_c23_bit(a, h, g) for h in ec)]
        # Projective irreps of abelian Heisenberg-type group of order 8 with center size |z_reg|:
        # number of irreps = |z_reg|, each of dimension d = isqrt(8 // |z_reg|)!
        if len(z_reg) == 8:
            # 8 1D characters of C2^3 (c_0 is identically trivial)
            for r in range(8):
                rv = ec[r]
                ch = {b: ((-1, 0) if ((rv[0] & b[0]) ^ (rv[1] & b[1]) ^ (rv[2] & b[2])) else (1, 0)) for b in ec}
                csecs.append((a, 1, ch))
        elif len(z_reg) == 2:
            # 2 2D projective irreps supported strictly on z_reg = {0, z1}, with lambda^2 = c_a(z1, z1)
            z1 = next(g for g in z_reg if g != (0, 0, 0))
            c_sq = slant_c23_bit(a, z1, z1)
            lams = ((0, 1), (0, -1)) if c_sq == 1 else ((1, 0), (-1, 0))
            for lm in lams:
                ch = {b: ((2, 0) if b == (0, 0, 0) else (R4.scale(lm, 2) if b == z1 else (0, 0))) for b in ec}
                csecs.append((a, 2, ch))
        else:
            raise RuntimeError("unexpected c_a center size")
    Tc = [tuple(v // dm for v in ch[a]) for a, dm, ch in csecs]
    Sc = [[R4.mul(R4.conj(ch1[b]), R4.conj(ch2[a])) for b, _, ch2 in csecs] for a, _, ch1 in csecs]
    rc_c23 = verify_mod_poly("D_w3_C2_3_TypeIII", 22, 8, Sc, Tc, R4)
    rc_c23["T_spectrum_counts"] = {
        "+1": sum(1 for t in Tc if t == (1, 0)),
        "-1": sum(1 for t in Tc if t == (-1, 0)),
        "+i": sum(1 for t in Tc if t == (0, 1)),
        "-i": sum(1 for t in Tc if t == (0, -1)),
    }
    p1b.append(rc_c23)

    # Disjoint D(D_4) from generator-closure D_4!
    d4m, d4i = by["D_4"]
    # Find center z (unique non-identity element commuting with all), order-4 r, and two non-conjugate non-central involutions s1, s2
    cent = [g for g in range(8) if g != 0 and all(d4m[g][x] == d4m[x][g] for x in range(8))]
    z_el = cent[0]
    r4_el = next(g for g in range(8) if d4m[g][g] == z_el)
    r4_cl = [r4_el, d4i[r4_el]]
    nonc_inv = [g for g in range(8) if g != 0 and g != z_el and d4m[g][g] == 0]
    # Split nonc_inv into its two conjugacy classes of size 2
    s1_el = nonc_inv[0]
    s1_cl = sorted({d4m[d4m[x][s1_el]][d4i[x]] for x in range(8)})
    s2_el = next(g for g in nonc_inv if g not in s1_cl)
    s2_cl = sorted({d4m[d4m[x][s2_el]][d4i[x]] for x in range(8)})

    def d4_1d(ar: int, as_: int):
        def f(x: int):
            if x == 0 or x == z_el:
                return (1, 0)
            if x in r4_cl:
                return (-1, 0) if ar == 1 else (1, 0)
            if x in s1_cl:
                return (-1, 0) if as_ == 1 else (1, 0)
            return (-1, 0) if ((ar ^ as_) == 1) else (1, 0)
        return f
    def d4_2(x: int):
        return (2, 0) if x == 0 else ((-2, 0) if x == z_el else (0, 0))
    def c4_ch(k: int):
        pows = {0: 0, r4_el: 1, z_el: 2, d4i[r4_el]: 3}
        def f(x: int):
            return R4.pow_z(k * pows[x])
        return f
    def v4_ch(a1: int, a2: int, g1: int, g2: int):
        def f(x: int):
            if x == 0:
                return (1, 0)
            if x == g1:
                return (-1, 0) if a1 == 1 else (1, 0)
            if x == g2:
                return (-1, 0) if a2 == 1 else (1, 0)
            return (-1, 0) if ((a1 ^ a2) == 1) else (1, 0)
        return f

    d4_secs = [
        (0, [0], 1, d4_1d(0, 0)), (0, [0], 1, d4_1d(0, 1)), (0, [0], 1, d4_1d(1, 0)), (0, [0], 1, d4_1d(1, 1)), (0, [0], 2, d4_2),
        (z_el, [z_el], 1, d4_1d(0, 0)), (z_el, [z_el], 1, d4_1d(0, 1)), (z_el, [z_el], 1, d4_1d(1, 0)), (z_el, [z_el], 1, d4_1d(1, 1)), (z_el, [z_el], 2, d4_2),
        (r4_el, r4_cl, 1, c4_ch(0)), (r4_el, r4_cl, 1, c4_ch(1)), (r4_el, r4_cl, 1, c4_ch(2)), (r4_el, r4_cl, 1, c4_ch(3)),
        (s1_el, s1_cl, 1, v4_ch(0, 0, z_el, s1_el)), (s1_el, s1_cl, 1, v4_ch(0, 1, z_el, s1_el)),
        (s1_el, s1_cl, 1, v4_ch(1, 0, z_el, s1_el)), (s1_el, s1_cl, 1, v4_ch(1, 1, z_el, s1_el)),
        (s2_el, s2_cl, 1, v4_ch(0, 0, z_el, s2_el)), (s2_el, s2_cl, 1, v4_ch(0, 1, z_el, s2_el)),
        (s2_el, s2_cl, 1, v4_ch(1, 0, z_el, s2_el)), (s2_el, s2_cl, 1, v4_ch(1, 1, z_el, s2_el)),
    ]
    S_d4, T_d4 = untw_dbl(d4m, d4i, d4_secs, R4)
    rc_d4 = verify_mod_poly("D_D4_untwisted", 22, 8, S_d4, T_d4, R4)
    rc_d4["T_spectrum_counts"] = {
        "+1": sum(1 for t in T_d4 if t == (1, 0)),
        "-1": sum(1 for t in T_d4 if t == (-1, 0)),
        "+i": sum(1 for t in T_d4 if t == (0, 1)),
        "-i": sum(1 for t in T_d4 if t == (0, -1)),
    }
    p1b.append(rc_d4)

    all_mod_ok = 1 if all(
        m["T_unitary_errors"] == 0 and m["S_unitary_errors"] == 0
        and m["SL2Z_ST3_eq_S2_errors"] == 0 and m["S4_eq_I_errors"] == 0
        and m["verlinde_errors"] == 0 for m in p1b
    ) else 0

    return {
        "part1a_14_groups": p1a,
        "part1b_modular_doubles": p1b,
        "summary": {
            "rp3_tri_matches": rp3_m,
            "l31_tri_matches": l31_m,
            "rp3_total_cancellation_groups": [r["group"] for r in p1a if r["min_twisted_G_Z_RP3"] == 0],
            "rp3_negative_amplitude_groups": [r["group"] for r in p1a if r["min_twisted_G_Z_RP3"] < 0],
            "l31_nonreal_amplitude_groups": [r["group"] for r in p1a if r["twisted_L31_strictly_nonreal"] == 1],
            "all_7_modular_categories_exact_zero_err": all_mod_ok,
            "c23_twisted_matches_d4_spectrum_and_fusion_nz": 1 if (
                rc_c23["N_sectors"] == rc_d4["N_sectors"]
                and rc_c23["quantum_dims_sorted"] == rc_d4["quantum_dims_sorted"]
                and rc_c23["T_spectrum_counts"] == rc_d4["T_spectrum_counts"]
                and rc_c23["verlinde_nonzero_entries"] == rc_d4["verlinde_nonzero_entries"]
            ) else 0,
        },
    }


# ==================== Disjoint T2: Forward-Factorial Taylor + Tombstone-List 3D + Dense Walk ====================

def disjoint_exp_pos_rat(beta_tenths: int, abs_dE: int) -> Tuple[int, int]:
    """Forward-factorial integer series sum_{k=0}^{60} (x^k / (10^k k!)) = (N, D) (disjoint from Horner's method)."""
    if abs_dE <= 0 or beta_tenths <= 0:
        return 1, 1
    x = beta_tenths * abs_dE
    K = 60
    fact = [1] * (K + 1)
    for k in range(1, K + 1):
        fact[k] = fact[k - 1] * k
    p10 = [1] * (K + 1)
    for k in range(1, K + 1):
        p10[k] = p10[k - 1] * 10
    D = p10[K] * fact[K]
    N = 0
    xk = 1
    for k in range(K + 1):
        N += xk * (p10[K - k] * (fact[K] // fact[k]))
        xk *= x
    return N, D


def _f4(t: Tuple[int, int, int, int]):
    a, b, c, d = t
    return ((b, c, d), (a, d, c), (a, b, d), (a, c, b))


def _e6(t: Tuple[int, int, int, int]):
    a, b, c, d = t
    return tuple((u, v) if u < v else (v, u) for u, v in ((a, b), (a, c), (a, d), (b, c), (b, d), (c, d)))


def _owf(t: Tuple[int, int, int, int], fk: Tuple[int, int, int]):
    a, b, c, d = t
    for ap, f in ((a, (b, c, d)), (b, (a, d, c)), (c, (a, b, d)), (d, (a, c, b))):
        if tuple(sorted(f)) == fk:
            return (ap, f[0], f[1], f[2])
    raise RuntimeError("missing face")


def _evp(t: Tuple[int, int, int, int], q: Tuple[int, int, int, int]) -> int:
    ix = [t.index(x) for x in q]
    return 1 if (sum(1 for i in range(4) for j in range(i + 1, 4) if ix[i] > ix[j]) % 2) == 0 else 0


class SwapList:
    def __init__(self) -> None:
        self.arr: List = []
        self.idx: Dict = {}

    def put(self, x) -> None:
        if x not in self.idx:
            self.idx[x] = len(self.arr)
            self.arr.append(x)

    def pop_item(self, x) -> None:
        i = self.idx.pop(x, None)
        if i is None:
            return
        last = self.arr.pop()
        if i < len(self.arr):
            self.arr[i] = last
            self.idx[last] = i


class Disjoint3DAnneal:
    def __init__(self, init_tets: List[Tuple[int, int, int, int]], nv: int) -> None:
        self.nv = nv
        self.slots: List[Tuple[int, int, int, int]] = []
        self.alive: List[int] = []
        self.n_alive = 0
        self.f_inc: Dict[frozenset, List[int]] = {}
        self.e_inc: Dict[Tuple[int, int], Set[int]] = {}
        self.f_list = SwapList()
        self.e3_list = SwapList()
        self.e4_list = SwapList()
        for t in init_tets:
            self.add(t)

    def copy(self) -> "Disjoint3DAnneal":
        return Disjoint3DAnneal([self.slots[i] for i, a in enumerate(self.alive) if a == 1], self.nv)

    def _bkt(self, e: Tuple[int, int], od: int, nd: int) -> None:
        if od == 3:
            self.e3_list.pop_item(e)
        elif od == 4:
            self.e4_list.pop_item(e)
        if nd == 3:
            self.e3_list.put(e)
        elif nd == 4:
            self.e4_list.put(e)

    def add(self, t: Tuple[int, int, int, int]) -> int:
        sid = len(self.slots)
        self.slots.append(t)
        self.alive.append(1)
        self.n_alive += 1
        for f in _f4(t):
            fk = tuple(sorted(f))
            fs = frozenset(fk)
            lst = self.f_inc.get(fs)
            if lst is None:
                self.f_inc[fs] = [sid]
                self.f_list.put(fk)
            else:
                lst.append(sid)
        for e in _e6(t):
            s = self.e_inc.get(e)
            if s is None:
                self.e_inc[e] = {sid}
                self._bkt(e, 0, 1)
            else:
                od = len(s)
                s.add(sid)
                self._bkt(e, od, od + 1)
        return sid

    def rem(self, sid: int) -> None:
        t = self.slots[sid]
        self.alive[sid] = 0
        self.n_alive -= 1
        for f in _f4(t):
            fk = tuple(sorted(f))
            fs = frozenset(fk)
            lst = self.f_inc[fs]
            lst.remove(sid)
            if not lst:
                del self.f_inc[fs]
                self.f_list.pop_item(fk)
        for e in _e6(t):
            s = self.e_inc[e]
            od = len(s)
            s.remove(sid)
            if not s:
                del self.e_inc[e]
                self._bkt(e, od, 0)
            else:
                self._bkt(e, od, od - 1)

    def live_ids(self) -> List[int]:
        return [i for i, a in enumerate(self.alive) if a == 1]

    def _ring(self, ek: Tuple[int, int], kl: int) -> List[int]:
        s = self.e_inc.get(ek)
        if not s or len(s) != kl:
            return []
        p, q = ek
        nx: Dict[int, int] = {}
        for sid in s:
            t = self.slots[sid]
            rm = [v for v in t if v != p and v != q]
            if len(rm) != 2:
                return []
            u, v = rm[0], rm[1]
            if _evp(t, (p, q, u, v)) == 0:
                u, v = v, u
            if u in nx:
                return []
            nx[u] = v
        if len(nx) != kl:
            return []
        st = min(nx.keys())
        ring = [st]
        cur = nx[st]
        while cur != st and len(ring) <= kl:
            ring.append(cur)
            cur = nx.get(cur, -1)
        if cur != st or len(ring) != kl or len(set(ring)) != kl:
            return []
        return ring

    def chk23(self, fk: Tuple[int, int, int]):
        lst = self.f_inc.get(frozenset(fk))
        if not lst or len(lst) != 2:
            return 0, 0, (0, 0, 0, 0, 0)
        p, x, y, z = _owf(self.slots[lst[0]], fk)
        q, _, _, _ = _owf(self.slots[lst[1]], fk)
        if p == q or ((p, q) if p < q else (q, p)) in self.e_inc:
            return 0, 0, (0, 0, 0, 0, 0)
        de = 4
        for u, v in ((x, y), (y, z), (z, x)):
            d = len(self.e_inc[(u, v) if u < v else (v, u)])
            de += (d - 6) ** 2 - (d - 5) ** 2
        for u, v in ((p, x), (p, y), (p, z), (q, x), (q, y), (q, z)):
            d = len(self.e_inc[(u, v) if u < v else (v, u)])
            de += (d - 4) ** 2 - (d - 5) ** 2
        return 1, de, (p, q, x, y, z)

    def chk32(self, ek: Tuple[int, int]):
        ring = self._ring(ek, 3)
        if not ring:
            return 0, 0, (0, 0, 0, 0, 0)
        x, y, z = ring
        if frozenset((x, y, z)) in self.f_inc:
            return 0, 0, (0, 0, 0, 0, 0)
        p, q = ek
        de = -4
        for u, v in ((x, y), (y, z), (z, x)):
            d = len(self.e_inc[(u, v) if u < v else (v, u)])
            de += (d - 4) ** 2 - (d - 5) ** 2
        for u, v in ((p, x), (p, y), (p, z), (q, x), (q, y), (q, z)):
            d = len(self.e_inc[(u, v) if u < v else (v, u)])
            de += (d - 6) ** 2 - (d - 5) ** 2
        return 1, de, (p, q, x, y, z)

    def chk44(self, ek: Tuple[int, int], sh: int):
        ring = self._ring(ek, 4)
        if not ring:
            return 0, 0, (0, 0, 0, 0, 0, 0)
        p, q = ek
        x0, x1, x2, x3 = ring[sh], ring[(sh + 1) % 4], ring[(sh + 2) % 4], ring[(sh + 3) % 4]
        if ((x0, x2) if x0 < x2 else (x2, x0)) in self.e_inc:
            return 0, 0, (0, 0, 0, 0, 0, 0)
        de = 0
        for u, v in ((p, x1), (q, x1), (p, x3), (q, x3)):
            d = len(self.e_inc[(u, v) if u < v else (v, u)])
            de += (d - 6) ** 2 - (d - 5) ** 2
        for u, v in ((x0, x1), (x1, x2), (x2, x3), (x3, x0)):
            d = len(self.e_inc[(u, v) if u < v else (v, u)])
            de += (d - 4) ** 2 - (d - 5) ** 2
        return 1, de, (p, q, x0, x1, x2, x3)

    def post_e3_23(self, p: int, q: int, x: int, y: int, z: int) -> int:
        d3 = 1
        for u, v in ((x, y), (y, z), (z, x)):
            dg = len(self.e_inc[(u, v) if u < v else (v, u)])
            if dg == 4:
                d3 += 1
            elif dg == 3:
                d3 -= 1
        for u, v in ((p, x), (p, y), (p, z), (q, x), (q, y), (q, z)):
            dg = len(self.e_inc[(u, v) if u < v else (v, u)])
            if dg == 3:
                d3 -= 1
        return len(self.e3_list.arr) + d3

    def post_e4_44(self, p: int, q: int, x0: int, x1: int, x2: int, x3: int) -> int:
        d4 = 0
        for u, v in ((p, x1), (q, x1), (p, x3), (q, x3)):
            dg = len(self.e_inc[(u, v) if u < v else (v, u)])
            if dg == 5:
                d4 += 1
            elif dg == 4:
                d4 -= 1
        for u, v in ((x0, x1), (x1, x2), (x2, x3), (x3, x0)):
            dg = len(self.e_inc[(u, v) if u < v else (v, u)])
            if dg == 3:
                d4 += 1
            elif dg == 4:
                d4 -= 1
        return len(self.e4_list.arr) + d4

    def quench(self, seed_edges: Set[Tuple[int, int]], tmin: int = 0, tmax: int = 0) -> Tuple[int, int, int]:
        df, in_df, de, in_de = deque(), set(), deque(), set()
        def enq(es: Set[Tuple[int, int]]) -> None:
            sids: Set[int] = set()
            for e in es:
                st = self.e_inc.get(e)
                if st:
                    sids.update(st)
            for sid in sids:
                t = self.slots[sid]
                for f in _f4(t):
                    fk = tuple(sorted(f))
                    if fk not in in_df:
                        in_df.add(fk)
                        df.append(fk)
                for e in _e6(t):
                    if e not in in_de:
                        in_de.add(e)
                        de.append(e)
        if not seed_edges:
            for fs in sorted(tuple(sorted(fs)) for fs in self.f_inc.keys()):
                in_df.add(fs)
                df.append(fs)
            for ek in sorted(self.e_inc.keys()):
                in_de.add(ek)
                de.append(ek)
        else:
            enq(seed_edges)
        m23, m32, m44 = 0, 0, 0
        while df or de:
            if df:
                fk = df.popleft()
                in_df.discard(fk)
                if tmax > 0 and self.n_alive >= tmax:
                    continue
                ok, dl, cfg = self.chk23(fk)
                if ok == 1 and dl < 0:
                    p, q, x, y, z = cfg
                    s1, s2 = list(self.f_inc[frozenset(fk)])
                    self.rem(s1)
                    self.rem(s2)
                    self.add((p, q, x, y))
                    self.add((p, q, y, z))
                    self.add((p, q, z, x))
                    m23 += 1
                    enq({(min(u, v), max(u, v)) for u, v in ((p, q), (x, y), (y, z), (z, x), (p, x), (p, y), (p, z), (q, x), (q, y), (q, z))})
                continue
            ek = de.popleft()
            in_de.discard(ek)
            st = self.e_inc.get(ek)
            if not st:
                continue
            dg = len(st)
            if dg == 3:
                if tmin > 0 and self.n_alive <= tmin:
                    continue
                ok, dl, cfg = self.chk32(ek)
                if ok == 1 and dl < 0:
                    p, q, x, y, z = cfg
                    for sid in list(st):
                        self.rem(sid)
                    self.add((p, x, y, z))
                    self.add((q, x, z, y))
                    m32 += 1
                    enq({(min(u, v), max(u, v)) for u, v in ((x, y), (y, z), (z, x), (p, x), (p, y), (p, z), (q, x), (q, y), (q, z))})
            elif dg == 4:
                bd, bc = 0, (0, 0, 0, 0, 0, 0)
                for sh in (0, 1):
                    ok, dl, c4 = self.chk44(ek, sh)
                    if ok == 1 and dl < bd:
                        bd, bc = dl, c4
                if bd < 0:
                    p, q, x0, x1, x2, x3 = bc
                    for sid in list(st):
                        self.rem(sid)
                    self.add((x0, x2, x1, p))
                    self.add((x0, x2, p, x3))
                    self.add((x0, x2, x3, q))
                    self.add((x0, x2, q, x1))
                    m44 += 1
                    enq({(min(u, v), max(u, v)) for u, v in ((x0, x2), (p, x0), (p, x1), (p, x2), (p, x3), (q, x0), (q, x1), (q, x2), (q, x3), (x0, x1), (x1, x2), (x2, x3), (x3, x0))})
        return m23, m32, m44

    def sweep(self, n_prop: int, bt: int, seed: int, tmin: int, tmax: int) -> Tuple[int, int, int, int]:
        st = seed & 0xFFFFFFFFFFFFFFFF
        def nxt_u32() -> int:
            nonlocal st
            st = (st + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
            z = st
            z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
            z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
            return (z ^ (z >> 31)) & 0xFFFFFFFF

        ec: Dict[int, Tuple[int, int]] = {}
        def acc_mh(dl: int, hn: int, hd: int) -> int:
            if bt < 0:
                return 1 if dl < 0 else 0
            if dl == 0 or bt == 0:
                A, B = hn, hd
            else:
                ad = dl if dl > 0 else -dl
                nd = ec.get(ad)
                if nd is None:
                    nd = disjoint_exp_pos_rat(bt, ad)
                    ec[ad] = nd
                N, D = nd
                if dl > 0:
                    A, B = hn * D, hd * N
                else:
                    A, B = hn * N, hd * D
            if A >= B:
                return 1
            return 1 if (nxt_u32() * B < (A << 32)) else 0

        m23, m32, m44, up = 0, 0, 0, 0
        for _ in range(n_prop):
            mv = nxt_u32() % 3
            if mv == 0:
                nf = len(self.f_list.arr)
                if nf == 0 or (tmax > 0 and self.n_alive >= tmax):
                    continue
                fk = self.f_list.arr[nxt_u32() % nf]
                ok, dl, cfg = self.chk23(fk)
                if ok == 1:
                    e3p = self.post_e3_23(cfg[0], cfg[1], cfg[2], cfg[3], cfg[4])
                    if acc_mh(dl, nf, e3p) == 1:
                        p, q, x, y, z = cfg
                        s1, s2 = list(self.f_inc[frozenset(fk)])
                        self.rem(s1)
                        self.rem(s2)
                        self.add((p, q, x, y))
                        self.add((p, q, y, z))
                        self.add((p, q, z, x))
                        m23 += 1
                        if dl > 0:
                            up += 1
            elif mv == 1:
                n3 = len(self.e3_list.arr)
                nf = len(self.f_list.arr)
                if n3 == 0 or (tmin > 0 and self.n_alive <= tmin):
                    continue
                ek = self.e3_list.arr[nxt_u32() % n3]
                ok, dl, cfg = self.chk32(ek)
                if ok == 1 and acc_mh(dl, n3, nf - 2) == 1:
                    p, q, x, y, z = cfg
                    for sid in list(self.e_inc[ek]):
                        self.rem(sid)
                    self.add((p, x, y, z))
                    self.add((q, x, z, y))
                    m32 += 1
                    if dl > 0:
                        up += 1
            else:
                n4 = len(self.e4_list.arr)
                if n4 == 0:
                    continue
                ek = self.e4_list.arr[nxt_u32() % n4]
                sh = nxt_u32() & 1
                ok, dl, c4 = self.chk44(ek, sh)
                if ok == 1:
                    e4p = self.post_e4_44(c4[0], c4[1], c4[2], c4[3], c4[4], c4[5])
                    if acc_mh(dl, n4, e4p) == 1:
                        p, q, x0, x1, x2, x3 = c4
                        for sid in list(self.e_inc[ek]):
                            self.rem(sid)
                        self.add((x0, x2, x1, p))
                        self.add((x0, x2, p, x3))
                        self.add((x0, x2, x3, q))
                        self.add((x0, x2, q, x1))
                        m44 += 1
                        if dl > 0:
                            up += 1
        return m23, m32, m44, up

    def measure(self, name: str, blbl: str, m23: int, m32: int, m44: int, up: int) -> Dict:
        bad = 0
        for fs, lst in self.f_inc.items():
            if len(lst) != 2:
                bad += 1
                continue
            fk = tuple(sorted(fs))
            _, x1, y1, z1 = _owf(self.slots[lst[0]], fk)
            _, x2, y2, z2 = _owf(self.slots[lst[1]], fk)
            if (x1, y1, z1) in ((x2, y2, z2), (y2, z2, x2), (z2, x2, y2)):
                bad += 1
        live = self.live_ids()
        T = len(live)
        V = len({v for sid in live for v in self.slots[sid]})
        E = len(self.e_inc)
        F = len(self.f_inc)
        ed = [len(s) for s in self.e_inc.values()]
        s2i = {sid: i for i, sid in enumerate(live)}
        adj: List[List[int]] = [[] for _ in range(T)]
        for lst in self.f_inc.values():
            i0, i1 = s2i[lst[0]], s2i[lst[1]]
            adj[i0].append(i1)
            adj[i1].append(i0)
        r_sum = [0] * 33
        for k in range(64):
            s0 = (k * T) // 64
            vec = [0] * T
            vec[s0] = 1
            for step in range(1, 33):
                nxt = [0] * T
                for u in range(T):
                    vu = vec[u]
                    if vu != 0:
                        nxt[u] += 4 * vu
                        for nb in adj[u]:
                            nxt[nb] += vu
                vec = nxt
                r_sum[step] += vec[s0]
        r16, r32 = r_sum[16], r_sum[32]
        return {
            "name": name,
            "beta": blbl,
            "V": V,
            "E": E,
            "F": F,
            "T": T,
            "chi": V - E + F - T,
            "bad_faces": bad,
            "min_edge_deg": min(ed),
            "max_edge_deg": max(ed),
            "E_curv_d5": sum((d - 5) ** 2 for d in ed),
            "m23": m23,
            "m32": m32,
            "m44": m44,
            "uphill_acc": up,
            "R_int_4_8_16_32": [r_sum[4], r_sum[8], r16, r32],
            "ds_16_32_gt_2p0": ds_gt_exact(r16, r32, 20),
            "ds_16_32_gt_2p6": ds_gt_exact(r16, r32, 26),
            "ds_16_32_gt_2p8": ds_gt_exact(r16, r32, 28),
        }


def recompute_t2() -> Dict:
    def grow500(base_tets, nv):
        cx = Disjoint3DAnneal(base_tets, nv)
        for step in range(1, 501):
            live = cx.live_ids()
            sid = live[(step * 2654435761) % len(live)]
            a, b, c, d = cx.slots[sid]
            w = cx.nv
            cx.nv += 1
            cx.rem(sid)
            cx.add((w, b, c, d))
            cx.add((a, w, c, d))
            cx.add((a, b, w, d))
            cx.add((a, b, c, w))
            cx.quench({(min(u, v), max(u, v)) for u, v in ((a, b), (a, c), (a, d), (b, c), (b, d), (c, d), (w, a), (w, b), (w, c), (w, d))})
        return cx

    s3_0 = grow500([(1, 2, 3, 4), (0, 3, 2, 4), (0, 1, 3, 4), (0, 2, 1, 4), (0, 1, 2, 3)], 5)
    t3_base = []
    for x in range(3):
        for y in range(3):
            for z in range(3):
                for p in itertools.permutations((0, 1, 2)):
                    cc = [x, y, z]
                    pts = [((cc[0] % 3) * 3 + (cc[1] % 3)) * 3 + (cc[2] % 3)]
                    for ax in p:
                        cc[ax] += 1
                        pts.append(((cc[0] % 3) * 3 + (cc[1] % 3)) * 3 + (cc[2] % 3))
                    if (sum(1 for i in range(3) for j in range(i + 1, 3) if p[i] > p[j]) % 2) == 1:
                        pts[2], pts[3] = pts[3], pts[2]
                    t3_base.append((pts[0], pts[1], pts[2], pts[3]))
    t3_0 = grow500(t3_base, 27)
    T0s, T0t = s3_0.n_alive, t3_0.n_alive

    runs = [s3_0.measure("Init_S3_Greedy", "inf_init", 0, 0, 0, 0), t3_0.measure("Init_T3_Greedy", "inf_init", 0, 0, 0, 0)]
    lad = [("0.0", 0), ("0.2", 2), ("0.5", 5), ("1.0", 10), ("2.0", 20), ("inf", -1)]
    for ix, (bl, bt) in enumerate(lad):
        c = s3_0.copy()
        m = c.sweep(20000, bt, 0x1000 + ix, 0, 0)
        runs.append(c.measure(f"S3_Unconst_b{bl}", bl, m[0], m[1], m[2], m[3]))
    for ix, (bl, bt) in enumerate(lad):
        c = s3_0.copy()
        m = c.sweep(20000, bt, 0x2000 + ix, T0s - 200, T0s + 200)
        runs.append(c.measure(f"S3_Band200_b{bl}", bl, m[0], m[1], m[2], m[3]))
    for lbl, bcx, T0, bs in (("S3_SimAnneal_Quench", s3_0, T0s, 0x3000), ("T3_SimAnneal_Quench", t3_0, T0t, 0x4000)):
        c = bcx.copy()
        t23, t32, t44, tup = 0, 0, 0, 0
        for si, bt in enumerate((2, 5, 10, 20)):
            m = c.sweep(5000, bt, bs + si, T0 - 200, T0 + 200)
            t23 += m[0]
            t32 += m[1]
            t44 += m[2]
            tup += m[3]
        q = c.quench(set(), T0 - 200, T0 + 200)
        runs.append(c.measure(lbl, "anneal->inf", t23 + q[0], t32 + q[1], t44 + q[2], tup))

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
    expected = json.loads(PRODUCER_JSON.read_text(encoding="utf-8"))
    rec = {"theorem1": recompute_t1(), "theorem2": recompute_t2()}
    d1, l1, m1 = diff_json_trees(expected["theorem1"], rec["theorem1"], "theorem1")
    d2, l2, m2 = diff_json_trees(expected["theorem2"], rec["theorem2"], "theorem2")
    top_diff = 0 if set(expected.keys()) == set(rec.keys()) else 1
    verdict = "PASS" if (d1 == 0 and d2 == 0 and top_diff == 0) else "FAIL"
    print(f"T1_diffs={d1}({l1} leaves) T2_diffs={d2}({l2} leaves) top_diff={top_diff} -> {verdict}")
    for msg in m1 + m2:
        print("DIFF:", msg)
    sys.exit(0 if verdict == "PASS" else 1)


if __name__ == "__main__":
    main()
