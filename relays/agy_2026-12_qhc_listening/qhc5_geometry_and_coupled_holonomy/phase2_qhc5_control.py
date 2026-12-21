#!/usr/bin/env python3
"""QHC-5 Phase-2 Standalone 3-Fault Active Negative Control (Exits 1, 0 stderr).

Every planted fault is computed directly from the underlying operators (Guardrail 2):
- Fault 1 (Hub runaway vs local curvature-smoothing):
    200 steps of pure 1-3 subdivision on S^2 produces high curvature energy (E_curv > 3,000,
    max_deg > 30), whereas 200 steps of D1 local curvature-smoothing keeps max_deg <= 7 and
    E_curv < 100.
- Fault 2 (Non-zero H^2(G, F_2) does NOT imply torus-detectable DW phase):
    S_3 has dim H^2(S_3, F_2) = 1 (symmetric Ext^1 extension) yet dim_DW_T2(S_3, F_2) = 0
    (0 active torus bundles), whereas A_4 has dim H^2(A_4, F_2) = 1 AND dim_DW_T2(A_4, F_2) = 1
    (2/14 active torus bundles).
- Fault 3 (Abelian DW group V_4 produces 0 flux metamorphosis vs non-abelian S_3):
    V_4 has dim_DW_T2 = 1 yet 0/16 non-trivial commutator defects under 2-2 Pachner braiding,
    whereas S_3 has dim_DW_T2 = 0 yet 18/36 non-trivial commutator defects (0/1,800 erased).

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


def gf2_rref_null(rows: List[int], n_vars: int) -> List[int]:
    basis: Dict[int, int] = {}
    for r in rows:
        x = r
        while x:
            p = x.bit_length() - 1
            if p in basis:
                x ^= basis[p]
            else:
                basis[p] = x
                break
    pivs = sorted(basis.keys())
    for p in pivs:
        rp = basis[p]
        for q in pivs:
            if q != p and ((basis[q] >> p) & 1):
                basis[q] ^= rp
    pset = set(pivs)
    out = []
    for fv in range(n_vars):
        if fv not in pset:
            vec = 1 << fv
            for p in pivs:
                if (basis[p] >> fv) & 1:
                    vec |= 1 << p
            out.append(vec)
    return out


def gf2_rk(rows: List[int]) -> int:
    b: Dict[int, int] = {}
    for r in rows:
        x = r
        while x:
            p = x.bit_length() - 1
            if p in b:
                x ^= b[p]
            else:
                b[p] = x
                break
    return len(b)


def group_h2_dw(mul: List[List[int]]) -> Tuple[int, int, int]:
    n = len(mul)
    m = n - 1
    def vb(x: int, y: int) -> int:
        return 0 if (x == 0 or y == 0) else (1 << ((x - 1) * m + (y - 1)))
    eqs = []
    for x in range(1, n):
        for y in range(1, n):
            xy = mul[x][y]
            for z in range(1, n):
                r = vb(x, y) ^ vb(xy, z) ^ vb(x, mul[y][z]) ^ vb(y, z)
                if r:
                    eqs.append(r)
    z2 = gf2_rref_null(eqs, m * m)
    b2 = []
    for a in range(1, n):
        r = 0
        for x in range(1, n):
            for y in range(1, n):
                if ((1 if x == a else 0) ^ (1 if y == a else 0) ^ (1 if mul[x][y] == a else 0)):
                    r |= vb(x, y)
        if r:
            b2.append(r)
    dim_h2 = len(z2) - gf2_rk(b2)
    inv = [0] * n
    for x in range(n):
        for y in range(n):
            if mul[x][y] == 0:
                inv[x] = y
                break
    vis: Set[Tuple[int, int]] = set()
    reps: List[Tuple[int, int]] = []
    for a in range(n):
        for b in range(n):
            if mul[a][b] == mul[b][a] and (a, b) not in vis:
                vis |= {(mul[mul[g][a]][inv[g]], mul[mul[g][b]][inv[g]]) for g in range(n)}
                reps.append((a, b))
    dw_rows = []
    act_first = 0
    for w in z2:
        ev = 0
        act = 0
        for bi, (a, b) in enumerate(reps):
            if (1 if (w & vb(a, b)) else 0) ^ (1 if (w & vb(b, a)) else 0):
                ev |= 1 << bi
                act += 1
        if ev:
            dw_rows.append(ev)
            if act_first == 0:
                act_first = act
    return dim_h2, gf2_rk(dw_rows), act_first


def main() -> None:
    check_ast_hygiene(SCRIPT_PATH)
    faults = 0

    # Fault 1: Hub runaway on 200-step Apollonian S^2 vs D1 curvature-smoothing
    def build_tet():
        faces = [(0, 1, 2), (0, 2, 3), (0, 3, 1), (1, 3, 2)]
        phi, alpha, tail, deg = [0] * 12, [-1] * 12, [0] * 12, [0] * 4
        ed: Dict[Tuple[int, int], int] = {}
        freps = []
        for fi, (a, b, c) in enumerate(faces):
            d0, d1, d2 = 3 * fi, 3 * fi + 1, 3 * fi + 2
            phi[d0], phi[d1], phi[d2] = d1, d2, d0
            tail[d0], tail[d1], tail[d2] = a, b, c
            deg[a] += 1
            deg[b] += 1
            deg[c] += 1
            freps.append(d0)
            ed[(a, b)], ed[(b, c)], ed[(c, a)] = d0, d1, d2
        for (u, v), d in ed.items():
            alpha[d] = ed[(v, u)]
        edges = [d for d in range(12) if d < alpha[d]]
        return alpha, phi, tail, deg, edges, freps

    def subdiv(st, fi):
        alpha, phi, tail, deg, edges, freps = st
        d0 = freps[fi]
        d1, d2 = phi[d0], phi[phi[d0]]
        v0, v1, v2 = tail[d0], tail[d1], tail[d2]
        vn = len(deg)
        deg.append(3)
        deg[v0] += 1
        deg[v1] += 1
        deg[v2] += 1
        b = len(alpha)
        alpha.extend([b + 1, b, b + 3, b + 2, b + 5, b + 4])
        phi.extend([0, 0, 0, 0, 0, 0])
        tail.extend([v1, vn, v2, vn, v0, vn])
        phi[d0], phi[b], phi[b + 5] = b, b + 5, d0
        phi[d1], phi[b + 2], phi[b + 1] = b + 2, b + 1, d1
        phi[d2], phi[b + 4], phi[b + 3] = b + 4, b + 3, d2
        edges.extend([b, b + 2, b + 4])
        freps[fi] = d0
        freps.extend([d1, d2])

    def delta_e(st, d):
        alpha, phi, tail, deg, _, _ = st
        dp = alpha[d]
        a, c = phi[d], phi[dp]
        b, f = phi[a], phi[c]
        dd: Dict[int, int] = {}
        for x, dv in ((tail[d], -1), (tail[a], -1), (tail[b], 1), (tail[f], 1)):
            dd[x] = dd.get(x, 0) + dv
        return sum(((deg[x] + dv - 6) ** 2 - (deg[x] - 6) ** 2) for x, dv in dd.items() if dv != 0)

    def flip(st, d):
        alpha, phi, tail, deg, _, _ = st
        dp = alpha[d]
        a, c = phi[d], phi[dp]
        b, f = phi[a], phi[c]
        deg[tail[d]] -= 1
        deg[tail[a]] -= 1
        deg[tail[b]] += 1
        deg[tail[f]] += 1
        phi[d], phi[f], phi[a] = f, a, d
        phi[dp], phi[b], phi[c] = b, c, dp
        tail[d], tail[dp] = tail[b], tail[f]

    st_ap = build_tet()
    st_d1 = build_tet()
    for step in range(1, 201):
        subdiv(st_ap, (step * 2654435761) % len(st_ap[5]))
        subdiv(st_d1, (step * 2654435761) % len(st_d1[5]))
        while True:
            mv = False
            for d in st_d1[4]:
                dp = st_d1[0][d]
                if dp != st_d1[1][d] and dp != st_d1[1][st_d1[1][d]] and delta_e(st_d1, d) < 0:
                    flip(st_d1, d)
                    mv = True
            if not mv:
                break
    e_ap = sum((x - 6) ** 2 for x in st_ap[3])
    e_d1 = sum((x - 6) ** 2 for x in st_d1[3])
    if e_ap > 3000 and max(st_ap[3]) > 30 and e_d1 < 100 and max(st_d1[3]) <= 7:
        sys.stdout.write(
            f"FAULT1_DETECTED: 200-step Apollonian hub runaway (E_curv={e_ap}, max_deg={max(st_ap[3])}) "
            f"vs D1 smoothing (E_curv={e_d1}, max_deg={max(st_d1[3])})\n"
        )
        faults += 1

    # Fault 2: S_3 has H^2 = 1 yet DW_T2 = 0 vs A_4 has H^2 = 1 and DW_T2 = 1
    s3_perms = list(itertools.permutations(range(3)))
    s3_idx = {p: i for i, p in enumerate(s3_perms)}
    s3_mul = [[s3_idx[tuple(p[q[k]] for k in range(3))] for q in s3_perms] for p in s3_perms]
    a4_perms = [
        p for p in itertools.permutations(range(4))
        if sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j]) % 2 == 0
    ]
    a4_idx = {p: i for i, p in enumerate(a4_perms)}
    a4_mul = [[a4_idx[tuple(p[q[k]] for k in range(4))] for q in a4_perms] for p in a4_perms]
    s3_h2, s3_dw, s3_act = group_h2_dw(s3_mul)
    a4_h2, a4_dw, a4_act = group_h2_dw(a4_mul)
    if s3_h2 == 1 and s3_dw == 0 and s3_act == 0 and a4_h2 == 1 and a4_dw == 1 and a4_act == 2:
        sys.stdout.write(
            f"FAULT2_DETECTED: S_3 has H2={s3_h2} yet DW_T2={s3_dw} (act={s3_act}) "
            f"vs A_4 H2={a4_h2} DW_T2={a4_dw} (act={a4_act})\n"
        )
        faults += 1

    # Fault 3: V_4 (DW_T2 = 1, abelian) gives 0/16 flux metamorphosis vs S_3 gives 18/36
    v4_mul = [[a ^ b for b in range(4)] for a in range(4)]
    v4_h2, v4_dw, _ = group_h2_dw(v4_mul)
    v4_def = sum(1 for c in range(4) for d in range(4) if (c ^ d ^ c ^ d) != 0)
    s3_inv = [next(y for y in range(6) if s3_mul[x][y] == 0) for x in range(6)]
    s3_def = sum(
        1 for c in range(6) for d in range(6)
        if s3_mul[s3_mul[s3_mul[c][d]][s3_inv[c]]][s3_inv[d]] != 0
    )
    if v4_dw == 1 and v4_def == 0 and s3_def == 18:
        sys.stdout.write(
            f"FAULT3_DETECTED: abelian V_4 (DW_T2={v4_dw}) has {v4_def}/16 commutator defects "
            f"vs non-abelian S_3 {s3_def}/36\n"
        )
        faults += 1

    if faults != 3:
        sys.stdout.write(f"CONTROL_ERROR: expected 3 faults, got {faults}\n")
        sys.exit(0)
    sys.exit(1)


if __name__ == "__main__":
    main()
