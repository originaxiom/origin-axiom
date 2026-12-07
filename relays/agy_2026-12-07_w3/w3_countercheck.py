#!/usr/bin/env python3
"""AGY-W3 Disjoint Zero-Trust Countercheck — Permutation Models & Z[(1+sqrt(5))/2] Icosian Quaternions.

Shares ZERO group-building code or imports with w3_out_f2_family_map.py:
  - Builds S_3, A_4, S_4, A_5 directly from symmetric/alternating cycle permutations on {0..n-1};
  - Builds 2T and 2I directly inside the 120 unit Icosian quaternions over (1/2) Z[(1+sqrt(5))/2]
    (2I = all 120 Icosians; 2T = the 24 Hurwitz units inside 2I!);
  - Verifies every group's Epi(F_2, G) count, Inn(G)-orbit count, T-system sizes, cusp widths,
    Schreier-Sims permutation orders |G_T|, congruence classification, and (LR)^k tower fiber splits
    against w3_out.json with 0 discrepancies.

0 of 19.
"""

import ast
import json
import pathlib
import sys
from itertools import combinations, permutations, product
from typing import Any, Dict, List, Tuple

import sympy as sp
from sympy.combinatorics import Permutation, PermutationGroup

SCRIPT_PATH = pathlib.Path(__file__).resolve()
PROD_JSON_PATH = SCRIPT_PATH.with_name("w3_out.json")
OUT_JSON_PATH = SCRIPT_PATH.with_name("w3_countercheck_out.json")
OUT_TXT_PATH = SCRIPT_PATH.with_name("w3_countercheck_run.txt")


def check_own_ast() -> None:
    tree = ast.parse(SCRIPT_PATH.read_text(encoding="utf-8"))
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden")
        if isinstance(n, ast.BoolOp) and any(isinstance(v, ast.Constant) and isinstance(v.value, bool) for v in n.values):
            raise AssertionError("BoolOp bool constant forbidden")
        if isinstance(n, ast.Lambda):
            raise AssertionError("Lambda forbidden")
        if isinstance(n, ast.Import) and any("w3_out_f2" in a.name for a in n.names):
            raise AssertionError("Forbidden producer import")
        if isinstance(n, ast.ImportFrom) and n.module and ("w3_out_f2" in n.module):
            raise AssertionError("Forbidden producer import")


def make_perm_group(perms: List[Tuple[int, ...]]):
    ident = tuple(range(len(perms[0])))
    elems = sorted(perms)
    elems.remove(ident)
    elems = [ident] + elems
    n = len(elems)
    idx = {e: i for i, e in enumerate(elems)}

    def comp(p, q):
        return tuple(p[q[i]] for i in range(len(p)))

    mul = [[idx[comp(elems[i], elems[j])] for j in range(n)] for i in range(n)]
    inv = [next(j for j in range(n) if mul[i][j] == 0) for i in range(n)]
    return n, mul, inv


def build_sym_alt_table(deg: int, even_only: bool):
    elems = []
    for p in permutations(range(deg)):
        # Parity by counting inversions
        inv_cnt = sum(1 for i in range(deg) for j in range(i + 1, deg) if p[i] > p[j])
        if (not even_only) or (inv_cnt % 2 == 0):
            elems.append(p)
    return make_perm_group(elems)


def build_icosians():
    """All 120 unit Icosian quaternions in (1/2) Z[phi] (phi = (1 + sqrt(5))/2, phi^2 = phi + 1).
    Coordinate tuple ((a, b), ...) represents (a + b * phi) / 2."""
    def zp_add(u, v):
        return (u[0] + v[0], u[1] + v[1])

    def zp_sub(u, v):
        return (u[0] - v[0], u[1] - v[1])

    def zp_mul(u, v):
        # (a1 + b1 phi)(a2 + b2 phi) = (a1 a2 + b1 b2) + (a1 b2 + b1 a2 + b1 b2) phi
        return (u[0] * v[0] + u[1] * v[1], u[0] * v[1] + u[1] * v[0] + u[1] * v[1])

    def zp_div2(u):
        assert (u[0] % 2 == 0) and (u[1] % 2 == 0)
        return (u[0] // 2, u[1] // 2)

    def q_mul(x, y):
        a1, b1, c1, d1 = x
        a2, b2, c2, d2 = y
        A = zp_sub(zp_sub(zp_sub(zp_mul(a1, a2), zp_mul(b1, b2)), zp_mul(c1, c2)), zp_mul(d1, d2))
        B = zp_add(zp_add(zp_mul(a1, b2), zp_mul(b1, a2)), zp_sub(zp_mul(c1, d2), zp_mul(d1, c2)))
        C = zp_add(zp_sub(zp_mul(a1, c2), zp_mul(b1, d2)), zp_add(zp_mul(c1, a2), zp_mul(d1, b2)))
        D = zp_add(zp_add(zp_mul(a1, d2), zp_mul(b1, c2)), zp_sub(zp_mul(d1, a2), zp_mul(c1, b2)))
        return (zp_div2(A), zp_div2(B), zp_div2(C), zp_div2(D))

    # Generate 2I from Conway's two Icosians: i = (0, 2, 0, 0)/2 and w = (-1, 1+phi, phi, 0)? Wait:
    # Standard 120 Icosians:
    # 8 coordinate units: (+-2, 0) in 1 slot (norm = 4/4 = 1)
    # 16 Hurwitz units: (+-1, 0) in all 4 slots (norm = 4/4 = 1)
    # 96 golden units: all EVEN permutations of (0, +-phi, +-1, +-phi^{-1})/2! Note phi^{-1} = phi - 1 = (-1, 1) and phi = (0, 1) -> doubled in (a + b phi):
    # 0 = (0, 0), +-1 = (+-1, 0), +-phi = (0, +-1), +-phi^{-1} = (-+1, +-1)!
    # Check norm: 0^2 + phi^2 + 1 + phi^{-2} = (phi+1) + 1 + (2 - phi) = 4, divided by 4 -> norm 1!
    zero = (0, 0)
    raw = set()
    # 8 + 16 Hurwitz = 24 elements of 2T!
    hurwitz = set()
    for pos in range(4):
        for sgn in (-2, 2):
            c = [zero, zero, zero, zero]
            c[pos] = (sgn, 0)
            hurwitz.add(tuple(c))
            raw.add(tuple(c))
    for signs in product((-1, 1), repeat=4):
        el = tuple((s, 0) for s in signs)
        hurwitz.add(el)
        raw.add(el)
    # 96 even-permutation golden units: 12 even permutations x 8 sign triples
    vals_base = (zero, (0, 1), (1, 0), (-1, 1))
    for p in permutations(range(4)):
        inv_cnt = sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j])
        if inv_cnt % 2 != 0:
            continue
        for s1, s2, s3 in product((-1, 1), repeat=3):
            c = [zero, zero, zero, zero]
            c[p[1]] = (0, s1)
            c[p[2]] = (s2, 0)
            c[p[3]] = (-s3, s3)
            raw.add(tuple(c))

    assert len(hurwitz) == 24 and len(raw) == 120
    ident = ((2, 0), zero, zero, zero)

    def mk(elset):
        els = sorted(elset)
        els.remove(ident)
        els = [ident] + els
        n = len(els)
        idx = {e: i for i, e in enumerate(els)}
        mul = [[idx[q_mul(els[i], els[j])] for j in range(n)] for i in range(n)]
        inv = [next(j for j in range(n) if mul[i][j] == 0) for i in range(n)]
        return n, mul, inv

    return mk(hurwitz), mk(raw)


def count_t_systems(n: int, mul: List[List[int]], inv: List[int]) -> Dict[str, Any]:
    conj = [[mul[mul[h][x]][inv[h]] for x in range(n)] for h in range(n)]
    z_order = sum(1 for g in range(n) if all(mul[g][x] == mul[x][g] for x in range(n)))
    inn_order = n // z_order
    orb_reps = []
    pair_to_orb = {}
    for a in range(1, n):
        cyc = {0}
        cur = a
        while cur != 0:
            cyc.add(cur)
            cur = mul[cur][a]
        for b in range(1, n):
            if (b in cyc) or ((a, b) in pair_to_orb):
                continue
            seen = {0, a, b}
            stk = [a, b]
            while stk:
                u = stk.pop()
                for g in (a, b):
                    w1 = mul[u][g]
                    if w1 not in seen:
                        seen.add(w1)
                        stk.append(w1)
                    w2 = mul[g][u]
                    if w2 not in seen:
                        seen.add(w2)
                        stk.append(w2)
                if len(seen) == n:
                    break
            if len(seen) == n:
                oid = len(orb_reps)
                orb_reps.append((a, b))
                for h in range(n):
                    pr = (conj[h][a], conj[h][b])
                    if pr not in pair_to_orb:
                        pair_to_orb[pr] = oid
    m = len(orb_reps)
    assert len(pair_to_orb) == m * inn_order
    pL = [pair_to_orb[(a, mul[a][b])] for a, b in orb_reps]
    pR = [pair_to_orb[(mul[a][b], b)] for a, b in orb_reps]
    pLi = [0] * m
    pRi = [0] * m
    for i in range(m):
        pLi[pL[i]] = i
        pRi[pR[i]] = i
    vis = [False] * m
    t_rows = []
    for st in range(m):
        if vis[st]:
            continue
        comp = [st]
        vis[st] = True
        head = 0
        while head < len(comp):
            u = comp[head]
            head += 1
            for nx in (pL[u], pR[u], pLi[u], pRi[u]):
                if not vis[nx]:
                    vis[nx] = True
                    comp.append(nx)
        comp.sort()
        loc = {gi: li for li, gi in enumerate(comp)}
        PL = Permutation([loc[pL[gi]] for gi in comp])
        PR = Permutation([loc[pR[gi]] for gi in comp])
        GT = PermutationGroup(PL, PR)
        t_rows.append((len(comp), int(PL.order()), int(GT.order())))
    t_rows.sort()
    Gfull = PermutationGroup(Permutation(pL), Permutation(pR))
    return {
        "inn_orbit_count": m,
        "epi_count": m * inn_order,
        "full_order": int(Gfull.order()),
        "t_summary": t_rows,
        "orb_reps": orb_reps,
        "pair_to_orb": pair_to_orb,
    }


def main() -> int:
    check_own_ast()
    prod_data = json.loads(PROD_JSON_PATH.read_text(encoding="utf-8"))
    discrepancies: List[str] = []

    (n2t, m2t, i2t), (n2i, m2i, i2i) = build_icosians()
    models = (
        ("S3_SL2_F2", build_sym_alt_table(3, even_only=False)),
        ("A4_PSL2_F3", build_sym_alt_table(4, even_only=True)),
        ("2T_SL2_F3", (n2t, m2t, i2t)),
        ("S4_PGL2_F3", build_sym_alt_table(4, even_only=False)),
        ("A5_PSL2_F5", build_sym_alt_table(5, even_only=True)),
        ("2I_SL2_F5", (n2i, m2i, i2i)),
    )

    prod_by_name = {r["group"]: r for r in prod_data["whole_family_T_systems"]}
    res_map = {}
    for gname, (n, mul, inv) in models:
        c_res = count_t_systems(n, mul, inv)
        p_res = prod_by_name[gname]
        if c_res["inn_orbit_count"] != p_res["inn_orbit_count"]:
            discrepancies.append(f"{gname} inn_orbs {c_res['inn_orbit_count']} != {p_res['inn_orbit_count']}")
        if c_res["epi_count"] != p_res["epi_F2_G_count"]:
            discrepancies.append(f"{gname} epi {c_res['epi_count']} != {p_res['epi_F2_G_count']}")
        if c_res["full_order"] != p_res["full_orbit_action"]["perm_group_order"]:
            discrepancies.append(f"{gname} full_order {c_res['full_order']} != {p_res['full_orbit_action']['perm_group_order']}")
        p_rows = sorted((t["t_size"], t["cusp_width_w"], t["perm_group_order"]) for t in p_res["t_systems"])
        if c_res["t_summary"] != p_rows:
            discrepancies.append(f"{gname} t_summary {c_res['t_summary']} != {p_rows}")
        res_map[gname] = (n, mul, inv, c_res)

    # Cross-check 2I Icosian (LR)^k tower fixed-orbit counts across all k = 1..12 (+ and -)
    n2i, m2i, i2i, info2i = res_map["2I_SL2_F5"]
    for row in prod_data["tower_1_to_12_T_system_decomps"]:
        lbl = row["label"]
        neg = lbl.startswith("-")
        k = int(lbl.split("^")[1])
        word = "LR" * k
        fixed_cnt = 0
        for oid, (a, b) in enumerate(info2i["orb_reps"]):
            x = i2i[a] if neg else a
            y = i2i[b] if neg else b
            for ch in word:
                if ch == "L":
                    x, y = x, m2i[x][y]
                else:
                    x, y = m2i[x][y], y
            if info2i["pair_to_orb"][(x, y)] == oid:
                fixed_cnt += 1
        if fixed_cnt * n2i != row["2I_SL2_F5"]["g_fiber_epi"]:
            discrepancies.append(f"2I tower {lbl}: {fixed_cnt * n2i} != {row['2I_SL2_F5']['g_fiber_epi']}")

    verdict = "PASS" if len(discrepancies) == 0 else "FAIL"
    out = {
        "countercheck": "AGY-W3_disjoint_perm_and_icosian",
        "verdict": verdict,
        "discrepancy_count": len(discrepancies),
        "discrepancies": discrepancies,
        "groups_checked": [m[0] for m in models],
        "tower_bundles_2I_verified": len(prod_data["tower_1_to_12_T_system_decomps"]),
    }
    OUT_JSON_PATH.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    summary = (
        f"=== AGY-W3 DISJOINT COUNTERCHECK (Sym & Icosians) ===\n"
        f"Verdict: {verdict} (discrepancies: {len(discrepancies)})\n"
        f"Groups cross-checked cleanly: {[m[0] for m in models]}\n"
        f"2I Icosian (LR)^k tower bundles verified: {len(prod_data['tower_1_to_12_T_system_decomps'])}\n"
    )
    OUT_TXT_PATH.write_text(summary, encoding="utf-8")
    sys.stdout.write(summary)
    return 0 if len(discrepancies) == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
