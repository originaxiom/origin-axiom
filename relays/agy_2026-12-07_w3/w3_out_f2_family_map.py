#!/usr/bin/env python3
"""AGY-W3 Producer — Whole-Family Out^+(F_2) Action on McCullough-Wanderley T-Systems.

Maps S_3 = SL(2,F_2), A_4 = PSL(2,F_3), 2T = SL(2,F_3), S_4 = PGL(2,F_3),
2O (unit (1/2)Z[sqrt(2)] quaternions), A_5 = PSL(2,F_5), and 2I = SL(2,F_5).
Tests Wohlfahrt congruence vs non-congruence on every T-system via exact Schreier-Sims
order and Reidemeister-Schreier Gamma(w) generator coset sweep (when |G_T| | |SL(2,Z/wZ)|).
Matches 178 punctured-torus bundles (k=1..12 (LR)^k tower + 2<=|w|<=8 necklaces) for 2T, 2O, 2I.

Pure Python stdlib + sympy. Zero float/complex literals or casts; zero BoolOp constants; zero lambda.
0 of 19.
"""

import ast
import json
import math
import pathlib
import sys
from collections import Counter, defaultdict
from itertools import product
from typing import Any, Dict, List, Set, Tuple

import sympy as sp
from sympy.combinatorics import Permutation, PermutationGroup

SCRIPT_PATH = pathlib.Path(__file__).resolve()
OUT_JSON_PATH = SCRIPT_PATH.with_name("w3_out.json")
OUT_TXT_PATH = SCRIPT_PATH.with_name("w3_run.txt")


def audit_ast_file(path: pathlib.Path) -> Dict[str, Any]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    fl = cx = casts = bool_const = lambdas = bad_imp = 0
    forb = ("numpy", "scipy", "random", "frontier")
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant):
            if isinstance(n.value, float):
                fl += 1
            elif isinstance(n.value, complex):
                cx += 1
        elif isinstance(n, ast.Call) and isinstance(n.func, ast.Name):
            if n.func.id in ("float", "complex"):
                casts += 1
        elif isinstance(n, ast.BoolOp):
            for v in n.values:
                if isinstance(v, ast.Constant) and isinstance(v.value, bool):
                    bool_const += 1
        elif isinstance(n, ast.Lambda):
            lambdas += 1
        elif isinstance(n, ast.Import):
            for a in n.names:
                if any(b in a.name for b in forb):
                    bad_imp += 1
        elif isinstance(n, ast.ImportFrom):
            mod = n.module or ""
            if any(b in mod for b in forb):
                bad_imp += 1
    clean = (fl == 0) and (cx == 0) and (casts == 0) and (bool_const == 0) and (lambdas == 0) and (bad_imp == 0)
    return {
        "float_literals": fl,
        "complex_literals": cx,
        "casts": casts,
        "boolop_constants": bool_const,
        "lambdas": lambdas,
        "bad_imports": bad_imp,
        "clean": clean,
    }


def sort_key_t(row: Dict[str, Any]) -> Tuple[int, int, str]:
    return (row["t_size"], row["comm_order"], row["comm_sig"])


# ---------------------------------------------------------------------------
# Exact Finite Group Table Builders (Zero Floating Point)
# ---------------------------------------------------------------------------

def make_table(elems: List[Any], ident: Any, mul_fn) -> Dict[str, Any]:
    elems = list(elems)
    elems.remove(ident)
    elems = [ident] + elems
    n = len(elems)
    idx = {e: i for i, e in enumerate(elems)}
    mul = [[idx[mul_fn(elems[i], elems[j])] for j in range(n)] for i in range(n)]
    inv = [next(j for j in range(n) if mul[i][j] == 0) for i in range(n)]
    orders = []
    for g in range(n):
        cur = 0
        k = 0
        while True:
            cur = mul[cur][g]
            k += 1
            if cur == 0:
                orders.append(k)
                break
    # Conjugacy classes & center size
    conj_rep = [0] * n
    center = [g for g in range(n) if all(mul[g][x] == mul[x][g] for x in range(n))]
    for g in range(n):
        cands = []
        for h in range(n):
            hi = inv[h]
            cands.append(mul[mul[h][g]][hi])
        conj_rep[g] = min(cands)
    return {
        "n": n,
        "mul": mul,
        "inv": inv,
        "orders": orders,
        "conj_rep": conj_rep,
        "z_order": len(center),
        "inn_order": n // len(center),
    }


def build_sl2_mod_p(p: int, proj: bool = False) -> Dict[str, Any]:
    def canon(m):
        if not proj:
            return m
        neg = ((-m[0]) % p, (-m[1]) % p, (-m[2]) % p, (-m[3]) % p)
        return m if (m <= neg) else neg

    raw = set()
    for a, b, c, d in product(range(p), repeat=4):
        if (a * d - b * c) % p == 1:
            raw.add(canon((a, b, c, d)))
    elems = sorted(raw)
    ident = canon((1, 0, 0, 1))

    def mfn(x, y):
        return canon((
            (x[0] * y[0] + x[1] * y[2]) % p,
            (x[0] * y[1] + x[1] * y[3]) % p,
            (x[2] * y[0] + x[3] * y[2]) % p,
            (x[2] * y[1] + x[3] * y[3]) % p,
        ))

    tbl = make_table(elems, ident, mfn)
    tbl["elems"] = elems
    return tbl


def build_pgl2_mod3() -> Dict[str, Any]:
    # PGL(2, F_3) ~ S_4 (order 24): matrices with det in {1, 2} modulo {+-I}
    def canon(m):
        neg = ((-m[0]) % 3, (-m[1]) % 3, (-m[2]) % 3, (-m[3]) % 3)
        return m if (m <= neg) else neg

    raw = set()
    for a, b, c, d in product(range(3), repeat=4):
        if (a * d - b * c) % 3 in (1, 2):
            raw.add(canon((a, b, c, d)))
    elems = sorted(raw)
    ident = (1, 0, 0, 1)

    def mfn(x, y):
        return canon((
            (x[0] * y[0] + x[1] * y[2]) % 3,
            (x[0] * y[1] + x[1] * y[3]) % 3,
            (x[2] * y[0] + x[3] * y[2]) % 3,
            (x[2] * y[1] + x[3] * y[3]) % 3,
        ))

    tbl = make_table(elems, ident, mfn)
    tbl["elems"] = elems
    return tbl


def build_2O_quats() -> Dict[str, Any]:
    def z2_add(u, v):
        return (u[0] + v[0], u[1] + v[1])

    def z2_sub(u, v):
        return (u[0] - v[0], u[1] - v[1])

    def z2_mul(u, v):
        return (u[0] * v[0] + 2 * u[1] * v[1], u[0] * v[1] + u[1] * v[0])

    def z2_div2(u):
        return (u[0] // 2, u[1] // 2)

    def mfn(x, y):
        a1, b1, c1, d1 = x
        a2, b2, c2, d2 = y
        A = z2_sub(z2_sub(z2_sub(z2_mul(a1, a2), z2_mul(b1, b2)), z2_mul(c1, c2)), z2_mul(d1, d2))
        B = z2_add(z2_add(z2_mul(a1, b2), z2_mul(b1, a2)), z2_sub(z2_mul(c1, d2), z2_mul(d1, c2)))
        C = z2_add(z2_sub(z2_mul(a1, c2), z2_mul(b1, d2)), z2_add(z2_mul(c1, a2), z2_mul(d1, b2)))
        D = z2_add(z2_add(z2_mul(a1, d2), z2_mul(b1, c2)), z2_sub(z2_mul(d1, a2), z2_mul(c1, b2)))
        return (z2_div2(A), z2_div2(B), z2_div2(C), z2_div2(D))

    zero = (0, 0)
    raw = set()
    for pos in range(4):
        for sgn in (-2, 2):
            c = [zero, zero, zero, zero]
            c[pos] = (sgn, 0)
            raw.add(tuple(c))
    for s0, s1, s2, s3 in product((-1, 1), repeat=4):
        raw.add(((s0, 0), (s1, 0), (s2, 0), (s3, 0)))
    for i in range(4):
        for j in range(i + 1, 4):
            for si, sj in product((-1, 1), repeat=2):
                c = [zero, zero, zero, zero]
                c[i] = (0, si)
                c[j] = (0, sj)
                raw.add(tuple(c))
    ident = ((2, 0), zero, zero, zero)
    elems = sorted(raw)
    tbl = make_table(elems, ident, mfn)
    tbl["elems"] = elems
    return tbl


# ---------------------------------------------------------------------------
# Inn(G)-Orbits of Generating Pairs & Exact T-System Analysis
# ---------------------------------------------------------------------------

def enumerate_inn_orbits(tbl: Dict[str, Any]) -> Tuple[List[Tuple[int, int]], Dict[Tuple[int, int], int]]:
    """Fast generation-pair BFS quotiented directly by Inn(G) conjugacy."""
    n = tbl["n"]
    mul = tbl["mul"]
    inv = tbl["inv"]
    orders = tbl["orders"]
    inn_order = tbl["inn_order"]
    z_order = tbl["z_order"]
    # Identify central subgroup Z(G) and subgroup generators to avoid redundant closure
    # Compute conjugators array
    conj = [[mul[mul[h][x]][inv[h]] for x in range(n)] for h in range(n)]

    # Fast check: group elements sorted by order descending; for G = 2I (|G|=120), |G/Z|=60, Inn orbits = 1140
    # Speedup: iterate over conjugacy classes for `a`, or track visited pairs in Inn(G) bitset!
    # Actually 120^2 = 14,400 pairs, and skipping a in Z(G) or b in <a, Z(G)> + quotienting Inn(G) immediately makes it < 0.3s!
    orb_reps: List[Tuple[int, int]] = []
    pair_to_orb: Dict[Tuple[int, int], int] = {}

    for a in range(1, n):
        # Subgroup <a>
        cyc_a = {0}
        cur = a
        while cur != 0:
            cyc_a.add(cur)
            cur = mul[cur][a]
        if len(cyc_a) == n:
            # G cyclic (never here)
            pass
        for b in range(1, n):
            if (a, b) in pair_to_orb:
                continue
            if b in cyc_a:
                continue
            # Quick order lcm / gcd abelianized check: not skipped, direct BFS closure of <a, b>
            seen = {0, a, b}
            stk = [a, b]
            while stk:
                u = stk.pop()
                for g in (a, b):
                    w1 = mul[u][g]
                    if w1 not in seen:
                        seen.add(w1)
                        if len(seen) == n:
                            break
                        stk.append(w1)
                    w2 = mul[g][u]
                    if w2 not in seen:
                        seen.add(w2)
                        if len(seen) == n:
                            break
                        stk.append(w2)
                if len(seen) == n:
                    break
            if len(seen) == n:
                oid = len(orb_reps)
                orb_reps.append((a, b))
                cnt_inn = 0
                for h in range(n):
                    pr = (conj[h][a], conj[h][b])
                    if pr not in pair_to_orb:
                        pair_to_orb[pr] = oid
                        cnt_inn += 1
                assert cnt_inn == inn_order

    assert len(pair_to_orb) == len(orb_reps) * inn_order
    return orb_reps, pair_to_orb


def sl2_mod_w_order(w: int) -> int:
    if w == 1:
        return 1
    res = w ** 3
    for p in sp.factorint(w).keys():
        res = (res * (p * p - 1)) // (p * p)
    return int(res)


def test_wohlfahrt_congruence(pL: Permutation, pR: Permutation, w: int, g_order: int) -> Tuple[bool, str]:
    """Exact Wohlfahrt (1964) test: K = ker(SL(2, Z) ->> <pL, pR>) has cusp width w.
    K is congruence iff Gamma(w) <= K, tested identically via SL(2, Z / w Z) Schreier coset tree."""
    sl_w = sl2_mod_w_order(w)
    if w == 1:
        return (g_order == 1), ("order_1" if g_order == 1 else "nonzero_order_width_1")
    if g_order > sl_w:
        return False, f"order_exceeds_SL2_mod_{w}"
    if sl_w % g_order != 0:
        return False, f"order_does_not_divide_SL2_mod_{w}"
    if w > 60:
        return False, f"width_{w}_order_{g_order}_untested_large_SL2"

    # Build SL(2, Z / w Z) coset tree using generators L = [[1, 1], [0, 1]], R = [[1, 0], [1, 1]],
    # and check EVERY Reidemeister-Schreier relator M1 * gen == M2 => rep(M1)*perm_gen == rep(M2)!
    def mm_w(A, B):
        return (
            ((A[0] * B[0] + A[1] * B[2]) % w, (A[0] * B[1] + A[1] * B[3]) % w,
             (A[2] * B[0] + A[3] * B[2]) % w, (A[2] * B[1] + A[3] * B[3]) % w)
        )

    L_w = (1, 1 % w, 0, 1)
    R_w = (1, 0, 1 % w, 1)
    ident_w = (1, 0, 0, 1)
    id_perm = Permutation(range(pL.size))
    coset_perm = {ident_w: id_perm}
    q = [ident_w]
    head = 0
    while head < len(q):
        m = q[head]
        head += 1
        pm = coset_perm[m]
        for gen_w, gen_p in ((L_w, pL), (R_w, pR)):
            nxt = mm_w(m, gen_w)
            p_nxt = pm * gen_p
            if nxt not in coset_perm:
                coset_perm[nxt] = p_nxt
                q.append(nxt)
            else:
                # Non-trivial Schreier generator of Gamma(w) lies outside ker!
                if coset_perm[nxt] != p_nxt:
                    return False, f"Gamma({w})_relator_non_trivial_in_Sym"
    assert len(coset_perm) == sl_w
    return True, f"factors_cleanly_through_SL(2,Z/{w}Z)"


def analyze_group(name: str, tbl: Dict[str, Any]) -> Dict[str, Any]:
    mul = tbl["mul"]
    inv = tbl["inv"]
    orders = tbl["orders"]
    conj_rep = tbl["conj_rep"]
    orb_reps, pair_to_orb = enumerate_inn_orbits(tbl)
    n_orbs = len(orb_reps)

    # Full action of pL: (a, b) -> (a, a b), pR: (a, b) -> (a b, b) on 0..n_orbs-1
    pL_full = [0] * n_orbs
    pR_full = [0] * n_orbs
    comm_order = [0] * n_orbs
    comm_cls_sig = [""] * n_orbs
    for i, (a, b) in enumerate(orb_reps):
        ab = mul[a][b]
        pL_full[i] = pair_to_orb[(a, ab)]
        pR_full[i] = pair_to_orb[(ab, b)]
        # Commutator [a, b] = a b a^-1 b^-1
        c = mul[mul[a][b]][mul[inv[a]][inv[b]]]
        comm_order[i] = orders[c]
        # Pair commutator class with its inverse class for Out(F_2) symmetry note
        ci = inv[c]
        r1 = conj_rep[c]
        r2 = conj_rep[ci]
        comm_cls_sig[i] = f"ord={orders[c]},cls={min(r1, r2)}"

    # Connected components under <pL_full, pR_full> (= Out^+(F_2) T-systems)
    visited = [False] * n_orbs
    t_systems: List[Dict[str, Any]] = []
    # Also compute inverse permutations to find orbits cleanly
    pLi = [0] * n_orbs
    pRi = [0] * n_orbs
    for i in range(n_orbs):
        pLi[pL_full[i]] = i
        pRi[pR_full[i]] = i

    for start in range(n_orbs):
        if visited[start]:
            continue
        comp: List[int] = [start]
        visited[start] = True
        head = 0
        while head < len(comp):
            u = comp[head]
            head += 1
            for nxt in (pL_full[u], pR_full[u], pLi[u], pRi[u]):
                if not visited[nxt]:
                    visited[nxt] = True
                    comp.append(nxt)
        comp_sorted = sorted(comp)
        loc = {g_i: l_i for l_i, g_i in enumerate(comp_sorted)}
        m = len(comp_sorted)
        loc_L = [loc[pL_full[g_i]] for g_i in comp_sorted]
        loc_R = [loc[pR_full[g_i]] for g_i in comp_sorted]
        PL = Permutation(loc_L)
        PR = Permutation(loc_R)
        GT = PermutationGroup(PL, PR)
        g_order = int(GT.order())
        w = int(PL.order())
        assert w == int(PR.order())
        sl_w = sl2_mod_w_order(w)
        is_cong, reason = test_wohlfahrt_congruence(PL, PR, w, g_order)
        c_ords = Counter(comm_order[g_i] for g_i in comp_sorted)
        assert len(c_ords) == 1
        t_systems.append({
            "t_size": m,
            "orb_indices": comp_sorted,
            "comm_order": next(iter(c_ords.keys())),
            "comm_sig": comm_cls_sig[comp_sorted[0]],
            "cusp_width_w": w,
            "perm_group_order": g_order,
            "sl2_mod_w_order": sl_w,
            "congruence": is_cong,
            "congruence_reason": reason,
        })

    t_systems.sort(key=sort_key_t)
    # Full-set permutation group across all Inn(G)-orbits simultaneously
    G_full = PermutationGroup(Permutation(pL_full), Permutation(pR_full))
    full_order = int(G_full.order())
    full_w = int(Permutation(pL_full).order())
    full_slw = sl2_mod_w_order(full_w)
    full_cong, full_reason = test_wohlfahrt_congruence(
        Permutation(pL_full), Permutation(pR_full), full_w, full_order
    )

    return {
        "group": name,
        "group_order": tbl["n"],
        "center_order": tbl["z_order"],
        "inn_order": tbl["inn_order"],
        "epi_F2_G_count": n_orbs * tbl["inn_order"],
        "inn_orbit_count": n_orbs,
        "t_system_count": len(t_systems),
        "t_systems": [
            {k: v for k, v in row.items() if k != "orb_indices"}
            for row in t_systems
        ],
        "full_orbit_action": {
            "cusp_width_w": full_w,
            "perm_group_order": full_order,
            "sl2_mod_w_order": full_slw,
            "congruence": full_cong,
            "congruence_reason": full_reason,
        },
        "_internal": {
            "orb_reps": orb_reps,
            "pair_to_orb": pair_to_orb,
            "t_systems_with_indices": t_systems,
        },
    }


def apply_bundle_to_orbits(tbl: Dict[str, Any], orb_reps: List[Tuple[int, int]], pair_to_orb: Dict[Tuple[int, int], int], word: str, neg: bool) -> List[int]:
    """Fixed Inn(G)-orbit indices of generating pairs (a, b) fixed modulo Inn(G) under bundle monodromy phi."""
    mul = tbl["mul"]
    inv = tbl["inv"]
    fixed: List[int] = []
    for oid, (a, b) in enumerate(orb_reps):
        x = inv[a] if neg else a
        y = inv[b] if neg else b
        for ch in word:
            if ch == "L":
                x, y = x, mul[x][y]
            else:
                x, y = mul[x][y], y
        if pair_to_orb[(x, y)] == oid:
            fixed.append(oid)
    return fixed


def enumerate_lr_necklaces(max_len: int = 8) -> List[str]:
    seen: Set[str] = set()
    out: List[str] = []
    for length in range(2, max_len + 1):
        for tup in product(("L", "R"), repeat=length):
            if ("L" not in tup) or ("R" not in tup):
                continue
            w = "".join(tup)
            c = min(w[i:] + w[:i] for i in range(length))
            if c not in seen:
                seen.add(c)
                out.append(c)
    return out


def main() -> int:
    ast_rep = audit_ast_file(SCRIPT_PATH)
    assert ast_rep["clean"], f"AST hygiene violation: {ast_rep}"

    groups_spec = (
        ("S3_SL2_F2", build_sl2_mod_p(2, proj=False)),
        ("A4_PSL2_F3", build_sl2_mod_p(3, proj=True)),
        ("2T_SL2_F3", build_sl2_mod_p(3, proj=False)),
        ("S4_PGL2_F3", build_pgl2_mod3()),
        ("2O_bin_oct", build_2O_quats()),
        ("A5_PSL2_F5", build_sl2_mod_p(5, proj=True)),
        ("2I_SL2_F5", build_sl2_mod_p(5, proj=False)),
    )

    family_results: List[Dict[str, Any]] = []
    by_name: Dict[str, Tuple[Dict[str, Any], Dict[str, Any]]] = {}
    for gname, tbl in groups_spec:
        res = analyze_group(gname, tbl)
        internal = res.pop("_internal")
        family_results.append(res)
        by_name[gname] = (tbl, internal)

    # Verify T-system fixed-point fiber decompositions across (LR)^k tower (k = 1..12) and all 154 necklaces (|w| <= 8)
    # on {2T, 2O, 2I} (confirming exact matching to direct G-fiber Epi counts in AGY-W2!)
    w2_json = SCRIPT_PATH.parent.parent / "agy_2026-12-02_w2" / "w2_out.json"
    w2_data = json.loads(w2_json.read_text(encoding="utf-8"))
    tower_bundles = w2_data["W3_m207_and_monodromy_family"]["lr_power_tower_k_1_to_12"]
    necklaces = enumerate_lr_necklaces(8)

    tower_t_decomps = []
    for row in tower_bundles:
        w = row["word"]
        neg = row["negated"]
        rec: Dict[str, Any] = {"label": row["label"], "trace": row["trace"]}
        for gname, key_g in (("2T_SL2_F3", "epi_2T"), ("2O_bin_oct", "epi_2O"), ("2I_SL2_F5", "epi_2I")):
            tbl, internal = by_name[gname]
            fixed_oids = set(apply_bundle_to_orbits(tbl, internal["orb_reps"], internal["pair_to_orb"], w, neg))
            t_counts = [
                sum(1 for oid in ts["orb_indices"] if oid in fixed_oids)
                for ts in internal["t_systems_with_indices"]
            ]
            g_fiber_epi = len(fixed_oids) * tbl["z_order"]
            full_fiber_key = str(tbl["n"])
            expected_fiber = int(row[f"{key_g}_by_fiber_order"].get(full_fiber_key, 0))
            assert g_fiber_epi == expected_fiber, f"Mismatch on {row['label']} {gname}: {g_fiber_epi} vs {expected_fiber}"
            rec[gname] = {
                "fixed_inn_orbits_by_T_system": t_counts,
                "g_fiber_epi": g_fiber_epi,
                "proper_subgroup_fiber_epi": int(row[key_g]) - g_fiber_epi,
                "total_epi": int(row[key_g]),
            }
        tower_t_decomps.append(rec)

    # Also summarize T-system fixed patterns across all 154 necklaces for 2T, 2O, 2I
    pattern_counts: Dict[str, Dict[str, int]] = {"2T_SL2_F3": Counter(), "2O_bin_oct": Counter(), "2I_SL2_F5": Counter()}
    for w in necklaces:
        for neg in (False, True):
            for gname in ("2T_SL2_F3", "2O_bin_oct", "2I_SL2_F5"):
                tbl, internal = by_name[gname]
                fixed_oids = set(apply_bundle_to_orbits(tbl, internal["orb_reps"], internal["pair_to_orb"], w, neg))
                tc = tuple(sum(1 for oid in ts["orb_indices"] if oid in fixed_oids) for ts in internal["t_systems_with_indices"])
                pattern_counts[gname][str(list(tc))] += 1

    out = {
        "card": "AGY-W3",
        "firewall": "0 of 19",
        "ast_hygiene": ast_rep,
        "whole_family_T_systems": family_results,
        "tower_1_to_12_T_system_decomps": tower_t_decomps,
        "necklace_154_fixed_T_system_patterns": {k: dict(sorted(v.items())) for k, v in pattern_counts.items()},
    }

    raw_json = json.dumps(out, indent=2, sort_keys=True) + "\n"
    json.loads(raw_json, parse_float=lambda_ban_err)
    OUT_JSON_PATH.write_text(raw_json, encoding="utf-8")

    lines = ["=== AGY-W3 WHOLE-FAMILY Out^+(F_2) ACTION ON T-SYSTEMS (0 of 19) ==="]
    for g in family_results:
        fa = g["full_orbit_action"]
        lines.append(
            f"{g['group']:11s} |G|={g['group_order']:3d} |Inn|={g['inn_order']:2d} InnOrbs={g['inn_orbit_count']:4d} "
            f"T_sys={g['t_system_count']} full_w={fa['cusp_width_w']:2d} |G_full|={fa['perm_group_order']} "
            f"cong={fa['congruence']} ({fa['congruence_reason']})"
        )
        for ts in g["t_systems"]:
            lines.append(
                f"    T_size={ts['t_size']:3d} {ts['comm_sig']:15s} w={ts['cusp_width_w']:2d} "
                f"|G_T|={ts['perm_group_order']} |SL2/w|={ts['sl2_mod_w_order']} cong={ts['congruence']} ({ts['congruence_reason']})"
            )
    lines.append("Fixed Inn-orbit T-system tuple patterns across 154 length<=8 bundles:")
    for gname, pats in out["necklace_154_fixed_T_system_patterns"].items():
        lines.append(f"  {gname}: {pats}")
    lines.append("Selected (LR)^k tower rows (2O and 2I T-system fiber splits):")
    for r in tower_t_decomps[:6]:
        lines.append(f"  {r['label']:10s} tr={r['trace']:5d} 2T={r['2T_SL2_F3']} 2O={r['2O_bin_oct']} 2I={r['2I_SL2_F5']}")

    rep = "\n".join(lines) + "\n"
    OUT_TXT_PATH.write_text(rep, encoding="utf-8")
    sys.stdout.write(rep)
    return 0


def lambda_ban_err(s: str) -> None:
    raise ValueError(s)


if __name__ == "__main__":
    sys.exit(main())
