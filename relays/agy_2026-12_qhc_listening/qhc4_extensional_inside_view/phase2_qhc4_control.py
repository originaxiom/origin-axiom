#!/usr/bin/env python3
"""QHC-4 Phase-2 Standalone 3-Fault Active Negative Control (Exits 1, 0 stderr).

Every planted fault is computed directly from the underlying operators (Guardrail 2):
- Fault 1 (Retractable non-abelian D_4 rival on V_2):
    lam = ((1,0,3,2),)*4, rho = ((1,2,3,0),(3,0,1,2),(1,2,3,0),(3,0,1,2)) satisfies full
    YBE, exchange-time-reversal tau r tau = r^-1, and non-abelian group order 8 (D_4),
    YET ESS retraction collapses it 4 -> 2 -> 1 (multipermutation core_size = 1).
- Fault 2 (Blind abelian non-involutive shift fools raw r^2, caught by relational r^2):
    r(x, y) = ((y + 1) mod 3, (x + 1) mod 3) satisfies full YBE and ord(r) = 3 with
    raw det_r2_raw_reg0 = 27/27 > 0, YET relational partner-conditioned detection gives
    det_r2_relational_reg0 = 0/81 and det_r2_relational_A2 = 0/81 identically.
- Fault 3 (Simple simplicial Set[Tri] blocks Delta-complex-flippable Stasheff Pentagons):
    On the tetrahedron S^2 (V=4, E=6, F=4), forbidding multi-edges yields 0/6 flippable
    edges and 0 pentagons because every opposite pair is already in K_4, whereas the exact
    same tetrahedron as a 2D Delta-complex yields 6/6 flippable edges and 12/12 exact
    2-flip vs 3-flip Stasheff Pentagons (0 blocked, 0 shattered).

Zero shared imports with producer. Zero AST float/complex/BoolOp-bool/lambda/Div.
"""

import ast
import pathlib
import sys
from collections import deque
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


def verify_ybe(lam: Tuple[Tuple[int, ...], ...], rho: Tuple[Tuple[int, ...], ...], n: int) -> int:
    viol = 0
    for x in range(n):
        for y in range(n):
            a1 = lam[x][y]
            b1 = rho[y][x]
            for z in range(n):
                b2 = lam[b1][z]
                c2 = rho[z][b1]
                p1 = lam[y][z]
                q1 = rho[z][y]
                o2 = lam[x][p1]
                p2 = rho[p1][x]
                if (lam[a1][b2], rho[b2][a1], c2) != (o2, lam[p2][q1], rho[q1][p2]):
                    viol += 1
    return viol


def main() -> None:
    check_ast_hygiene(SCRIPT_PATH)
    faults = 0

    # Fault 1: Non-abelian D_4 V_2 rival collapses under ESS retraction 4 -> 2 -> 1
    lam_d4 = ((1, 0, 3, 2), (1, 0, 3, 2), (1, 0, 3, 2), (1, 0, 3, 2))
    rho_d4 = ((1, 2, 3, 0), (3, 0, 1, 2), (1, 2, 3, 0), (3, 0, 1, 2))
    ybe_v1 = verify_ybe(lam_d4, rho_d4, 4)
    # Verify exchange-time-reversal r(rho_x(y), lam_y(x)) == (x, y)
    et_v1 = sum(
        1 for x in range(4) for y in range(4)
        if (lam_d4[rho_d4[x][y]][lam_d4[y][x]], rho_d4[lam_d4[y][x]][rho_d4[x][y]]) != (x, y)
    )
    # Compute group order
    gens = list(set(lam_d4) | set(rho_d4))
    grp = set(gens)
    q = deque(gens)
    while q:
        cur = q.popleft()
        for g in gens:
            nxt = tuple(cur[g[i]] for i in range(4))
            if nxt not in grp:
                grp.add(nxt)
                q.append(nxt)
    # Compute exact ESS retraction chain
    cl, cr, cn = lam_d4, rho_d4, 4
    chain = [4]
    while cn > 1:
        s2c: Dict[Tuple, int] = {}
        cid = [0] * cn
        reps = []
        for x in range(cn):
            sg = (cl[x], cr[x])
            if sg not in s2c:
                s2c[sg] = len(reps)
                reps.append(x)
            cid[x] = s2c[sg]
        k = len(reps)
        if k == cn:
            break
        cl = tuple(tuple(cid[cl[reps[i]][reps[j]]] for j in range(k)) for i in range(k))
        cr = tuple(tuple(cid[cr[reps[i]][reps[j]]] for j in range(k)) for i in range(k))
        cn = k
        chain.append(cn)
    if ybe_v1 == 0 and et_v1 == 0 and len(grp) == 8 and chain == [4, 2, 1]:
        sys.stdout.write(
            f"FAULT1_DETECTED: D_4 V_2 rival (ybe_viol={ybe_v1}, et_viol={et_v1}, |G|={len(grp)}) retracts {chain}\n"
        )
        faults += 1

    # Fault 2: Abelian non-involutive blind shift fools raw r^2 yet scores 0/81 on relational r^2
    lam_sh = tuple(tuple((y + 1) % 3 for y in range(3)) for _ in range(3))
    rho_sh = tuple(tuple((x + 1) % 3 for x in range(3)) for _ in range(3))
    ybe_v2 = verify_ybe(lam_sh, rho_sh, 3)
    r1 = {(x, y): (lam_sh[x][y], rho_sh[y][x]) for x in range(3) for y in range(3)}
    r2 = {k: r1[v] for k, v in r1.items()}
    raw0 = sum(1 for a in range(3) for b in range(3) for c in range(3) if r1[(a, r2[(b, c)][0])][0] != r1[(a, b)][0])
    rel0 = sum(
        1 for a in range(3) for b in range(3) for c1 in range(3) for c2 in range(3)
        if r1[(a, r2[(b, c1)][0])][0] != r1[(a, r2[(b, c2)][0])][0]
    )
    relA2 = sum(
        1 for a in range(3) for b in range(3) for c1 in range(3) for c2 in range(3)
        if r1[(a, r2[(b, c1)][0])] != r1[(a, r2[(b, c2)][0])]
    )
    if ybe_v2 == 0 and raw0 == 27 and rel0 == 0 and relA2 == 0:
        sys.stdout.write(
            f"FAULT2_DETECTED: blind shift satisfies YBE (viol={ybe_v2}) and raw_r2={raw0}/27 yet rel_r2=({rel0},{relA2})/81\n"
        )
        faults += 1

    # Fault 3: Simplicial Set[Tri] blocks ALL 6 edges of tetrahedron S^2, while Delta-complex flips 6/6 & closes 12/12 pentagons
    tet = [(0, 1, 2), (0, 2, 3), (0, 3, 1), (1, 3, 2)]
    undir_tet = {(min(a, b), max(a, b)) for f in tet for a, b in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0]))}
    simp_flippable = 0
    for u, v in undir_tet:
        inc = [f for f in tet if u in f and v in f]
        if len(inc) == 2:
            opp = [x for f in inc for x in f if x != u and x != v]
            if (min(opp[0], opp[1]), max(opp[0], opp[1])) not in undir_tet:
                simp_flippable += 1

    # Build Delta-complex dart map for exact same tetrahedron
    phi = [0] * 12
    alpha = [-1] * 12
    ed: Dict[Tuple[int, int], int] = {}
    for fi, (a, b, c) in enumerate(tet):
        d0, d1, d2 = 3 * fi, 3 * fi + 1, 3 * fi + 2
        phi[d0] = d1
        phi[d1] = d2
        phi[d2] = d0
        ed[(a, b)] = d0
        ed[(b, c)] = d1
        ed[(c, a)] = d2
    for (u, v), d in ed.items():
        alpha[d] = ed[(v, u)]

    dc_flippable = sum(
        1 for d in range(12)
        if d < alpha[d] and alpha[d] != phi[d] and alpha[d] != phi[phi[d]]
    )

    def flip(p_arr: List[int], d: int) -> None:
        dp = alpha[d]
        a = p_arr[d]
        b = p_arr[a]
        c = p_arr[dp]
        f = p_arr[c]
        p_arr[d] = f
        p_arr[f] = a
        p_arr[a] = d
        p_arr[dp] = b
        p_arr[b] = c
        p_arr[c] = dp

    dc_pents = 0
    seen_p: Set[Tuple[int, int]] = set()
    for fi in range(4):
        d0, d1, d2 = 3 * fi, 3 * fi + 1, 3 * fi + 2
        for x, y in ((d0, d2), (d1, d0), (d2, d1)):
            ex = min(x, alpha[x])
            ey = min(y, alpha[y])
            pk = (min(ex, ey), max(ex, ey))
            if pk in seen_p:
                continue
            seen_p.add(pk)
            pa = list(phi)
            flip(pa, x)
            flip(pa, y)
            pb = list(phi)
            flip(pb, y)
            flip(pb, x)
            flip(pb, y)
            xp, yp = alpha[x], alpha[y]
            for perm in ({x: y, xp: yp, y: x, yp: xp}, {x: yp, xp: y, y: xp, yp: x}):
                if all(pb[perm.get(i, i)] == perm.get(pa[i], pa[i]) for i in range(12)):
                    dc_pents += 1
                    break

    if simp_flippable == 0 and dc_flippable == 6 and dc_pents == 12:
        sys.stdout.write(
            f"FAULT3_DETECTED: simplicial tetrahedron blocks {simp_flippable}/6 flips (0 pentagons) vs Delta-complex {dc_flippable}/6 flips ({dc_pents}/12 pentagons)\n"
        )
        faults += 1

    if faults != 3:
        sys.stdout.write(f"CONTROL_ERROR: expected 3 faults, got {faults}\n")
        sys.exit(0)
    sys.exit(1)


if __name__ == "__main__":
    main()
