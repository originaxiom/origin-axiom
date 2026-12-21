#!/usr/bin/env python3
"""QHC-6 Phase-2 Standalone 3-Fault Active Negative Control (Exits 1, 0 stderr).

Every planted fault is computed directly from the underlying operators (Guardrail 2):
- Fault 1 (3D Apollonian 1-4 edge-degree hub runaway vs 2-3 curvature-smoothing):
    100 steps of pure 1-4 subdivision on S^3 produces high edge-degree hubs
    (max_edge_deg >= 15, E_curv_d5 > 2,000), whereas 100 steps with curvature-decreasing
    2-3 moves keeps max_edge_deg <= 9 and E_curv_d5 < 1,500.
- Fault 2 (Abelian Z_3 braided pair annihilates vs Non-Abelian S_3 Cheshire charge):
    Direct commutator computation gives [1, 2] = 0 in Z_3 (0 pinned defects) vs
    [c, d] != 0 in S_3 (1 permanent pinned defect).
- Fault 3 (Non-zero H^3(G, F_2) does NOT imply T^3-detectable DW3 phase):
    Z_2 has dim H^3(Z_2, F_2) = 1 yet dim_DW_T3(Z_2, F_2) = 0 (0 active T^3 bundles),
    whereas C2^3 has dim H^3(C2^3, F_2) = 10 and dim_DW_T3(C2^3, F_2) = 1 (168/512 active).

Zero shared imports with producer. Zero AST float/complex/BoolOp-bool/lambda/Div.
"""

import ast
import itertools
import pathlib
import sys
from typing import Dict, List, Set, Tuple

SCRIPT_PATH = pathlib.Path(__file__).resolve()


def check_ast_hygiene(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Lambda forbidden")
        if isinstance(node, ast.Div):
            raise AssertionError("True division / forbidden")
        if isinstance(node, ast.BoolOp) and any(
            isinstance(v, ast.Constant) and isinstance(v.value, bool) for v in node.values
        ):
            raise AssertionError("BoolOp with literal bool forbidden")


def h3_and_dw3(mul: List[List[int]]) -> Tuple[int, int, int]:
    n = len(mul)
    m = n - 1
    nv = m * m * m
    def vb(x: int, y: int, z: int) -> int:
        return 0 if (x == 0 or y == 0 or z == 0) else (1 << (((x - 1) * m + (y - 1)) * m + (z - 1)))

    basis: Dict[int, int] = {}
    for x in range(1, n):
        for y in range(1, n):
            xy = mul[x][y]
            for z in range(1, n):
                yz = mul[y][z]
                bxyz = vb(x, y, z)
                for w in range(1, n):
                    r = vb(y, z, w) ^ vb(xy, z, w) ^ vb(x, yz, w) ^ vb(x, y, mul[z][w]) ^ bxyz
                    while r:
                        p = r.bit_length() - 1
                        if p in basis:
                            r ^= basis[p]
                        else:
                            basis[p] = r
                            break
    pivs = sorted(basis.keys())
    for p in pivs:
        for q in pivs:
            if q != p and ((basis[q] >> p) & 1):
                basis[q] ^= basis[p]
    pset = set(pivs)
    z3 = []
    for fv in range(nv):
        if fv not in pset:
            vec = 1 << fv
            for p in pivs:
                if (basis[p] >> fv) & 1:
                    vec |= 1 << p
            z3.append(vec)
    b3: Dict[int, int] = {}
    for a in range(1, n):
        for b in range(1, n):
            row = 0
            for x in range(1, n):
                for y in range(1, n):
                    xy = mul[x][y]
                    fxy = 1 if (x == a and y == b) else 0
                    for z in range(1, n):
                        val = (
                            (1 if (y == a and z == b) else 0)
                            ^ (1 if (xy == a and z == b) else 0)
                            ^ (1 if (x == a and mul[y][z] == b) else 0)
                            ^ fxy
                        )
                        if val:
                            row |= vb(x, y, z)
            while row:
                p = row.bit_length() - 1
                if p in b3:
                    row ^= b3[p]
                else:
                    b3[p] = row
                    break
    dim_h3 = len(z3) - len(b3)
    s3_p = list(itertools.permutations((0, 1, 2)))
    trips = [(a, b, c) for a in range(n) for b in range(n) for c in range(n) if mul[a][b] == mul[b][a] and mul[b][c] == mul[c][b] and mul[a][c] == mul[c][a]]
    dw_b: Dict[int, int] = {}
    act_first = 0
    for w in z3:
        ev = 0
        act = 0
        for bi, tr in enumerate(trips):
            val = 0
            for p in s3_p:
                if w & vb(tr[p[0]], tr[p[1]], tr[p[2]]):
                    val ^= 1
            if val:
                ev |= 1 << bi
                act += 1
        if ev:
            if act_first == 0:
                act_first = act
            cur = ev
            while cur:
                p = cur.bit_length() - 1
                if p in dw_b:
                    cur ^= dw_b[p]
                else:
                    dw_b[p] = cur
                    break
    return dim_h3, len(dw_b), act_first


def main() -> None:
    check_ast_hygiene(SCRIPT_PATH)
    faults = 0

    # Fault 1: 100-step 3D Apollonian 1-4 hub runaway vs 3C_CurvSmooth_d5
    def run_3d(smooth: bool) -> Tuple[int, int]:
        tets = [(1, 2, 3, 4), (0, 3, 2, 4), (0, 1, 3, 4), (0, 2, 1, 4), (0, 1, 2, 3)]
        nv = 5
        f2t: Dict[Tuple[int, int, int], List[int]] = {}
        e2t: Dict[Tuple[int, int], Set[int]] = {}
        live: Dict[int, Tuple[int, int, int, int]] = {}
        ord_l: List[int] = []
        nid = 0

        def add(t: Tuple[int, int, int, int]) -> None:
            nonlocal nid
            tid = nid
            nid += 1
            live[tid] = t
            ord_l.append(tid)
            a, b, c, d = t
            for f in ((b, c, d), (a, d, c), (a, b, d), (a, c, b)):
                f2t.setdefault(tuple(sorted(f)), []).append(tid)
            for u, v in ((a, b), (a, c), (a, d), (b, c), (b, d), (c, d)):
                e2t.setdefault((u, v) if u < v else (v, u), set()).add(tid)

        def rem(tid: int) -> None:
            a, b, c, d = live.pop(tid)
            for f in ((b, c, d), (a, d, c), (a, b, d), (a, c, b)):
                fk = tuple(sorted(f))
                f2t[fk].remove(tid)
                if not f2t[fk]:
                    del f2t[fk]
            for u, v in ((a, b), (a, c), (a, d), (b, c), (b, d), (c, d)):
                ek = (u, v) if u < v else (v, u)
                e2t[ek].remove(tid)
                if not e2t[ek]:
                    del e2t[ek]

        for t in tets:
            add(t)
        for step in range(1, 101):
            lv = [tid for tid in ord_l if tid in live]
            tid = lv[(step * 2654435761) % len(lv)]
            a, b, c, d = live[tid]
            w = nv
            nv += 1
            rem(tid)
            add((w, b, c, d))
            add((a, w, c, d))
            add((a, b, w, d))
            add((a, b, c, w))
            if smooth:
                while True:
                    mv = False
                    for fk in sorted(f2t.keys()):
                        lst = f2t.get(fk)
                        if not lst or len(lst) != 2:
                            continue
                        t1, t2 = live[lst[0]], live[lst[1]]
                        p = next(v for v in t1 if v not in fk)
                        q = next(v for v in t2 if v not in fk)
                        if p == q or ((p, q) if p < q else (q, p)) in e2t:
                            continue
                        x, y, z = fk
                        # Orient (p, x, y, z) positively matching t1
                        a1, b1, c1, d1 = t1
                        for ap, ff in ((a1, (b1, c1, d1)), (b1, (a1, d1, c1)), (c1, (a1, b1, d1)), (d1, (a1, c1, b1))):
                            if tuple(sorted(ff)) == fk:
                                p, x, y, z = ap, ff[0], ff[1], ff[2]
                                break
                        de = 4
                        for u, v in ((x, y), (y, z), (z, x)):
                            dd = len(e2t[(u, v) if u < v else (v, u)])
                            de += (dd - 6) ** 2 - (dd - 5) ** 2
                        for u, v in ((p, x), (p, y), (p, z), (q, x), (q, y), (q, z)):
                            dd = len(e2t[(u, v) if u < v else (v, u)])
                            de += (dd - 4) ** 2 - (dd - 5) ** 2
                        if de < 0:
                            t1_id, t2_id = lst[0], lst[1]
                            rem(t1_id)
                            rem(t2_id)
                            add((p, q, x, y))
                            add((p, q, y, z))
                            add((p, q, z, x))
                            mv = True
                    if not mv:
                        break
        ed = [len(s) for s in e2t.values()]
        return max(ed), sum((x - 5) ** 2 for x in ed)

    m_ap, e_ap = run_3d(False)
    m_sm, e_sm = run_3d(True)
    if m_ap >= 15 and e_ap > 2000 and m_sm <= 9 and e_sm < 1500:
        sys.stdout.write(
            f"FAULT1_DETECTED: 100-step 3D Apollonian (max_edeg={m_ap}, E5={e_ap}) "
            f"vs 2-3 smoothing (max_edeg={m_sm}, E5={e_sm})\n"
        )
        faults += 1

    # Fault 2: Z_3 abelian annihilation vs S_3 non-abelian Cheshire defect
    z3_comm = (1 + (-2) + (-1) + 2) % 3
    s3_p = list(itertools.permutations(range(3)))
    s3_i = {p: i for i, p in enumerate(s3_p)}
    s3_m = [[s3_i[tuple(p[q[k]] for k in range(3))] for q in s3_p] for p in s3_p]
    s3_inv = [next(y for y in range(6) if s3_m[x][y] == 0) for x in range(6)]
    s3_nz = sum(1 for c in range(6) for d in range(6) if s3_m[c][s3_m[s3_m[s3_inv[d]][s3_inv[c]]][d]] != 0)
    if z3_comm == 0 and s3_nz == 18:
        sys.stdout.write(
            f"FAULT2_DETECTED: Z_3 braided commutator={z3_comm} (annihilates) "
            f"vs S_3 non-trivial braided commutators={s3_nz}/36\n"
        )
        faults += 1

    # Fault 3: Z_2 has H^3 = 1 yet DW_T3 = 0 vs C2^3 has H^3 = 10, DW_T3 = 1
    z2_m = [[a ^ b for b in range(2)] for a in range(2)]
    c23_m = [[a ^ b for b in range(8)] for a in range(8)]
    z2_h3, z2_dw, z2_act = h3_and_dw3(z2_m)
    c23_h3, c23_dw, c23_act = h3_and_dw3(c23_m)
    if z2_h3 == 1 and z2_dw == 0 and z2_act == 0 and c23_h3 == 10 and c23_dw == 1 and c23_act == 168:
        sys.stdout.write(
            f"FAULT3_DETECTED: Z_2 has H3={z2_h3} yet DW_T3={z2_dw} (act={z2_act}) "
            f"vs C2^3 H3={c23_h3} DW_T3={c23_dw} (act={c23_act})\n"
        )
        faults += 1

    if faults != 3:
        sys.stdout.write(f"CONTROL_ERROR: expected 3 faults, got {faults}\n")
        sys.exit(0)
    sys.exit(1)


if __name__ == "__main__":
    main()
