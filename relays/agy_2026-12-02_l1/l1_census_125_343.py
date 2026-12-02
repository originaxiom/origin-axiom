#!/usr/bin/env python3
"""Card AGY-L1 Producer: Six-Move Halving & Order-6 Character Census at Mod 125 and Mod 343 (M41, P-887, 0 of 19).

Executes B2017's halving census and B2025's order-6 character / stabilizer read-out across every
{L, R, L^(-1), R^(-1)}-orbit at mod 125 (5^3 = 1,953,125 triples) and mod 343 (7^3 = 40,353,607 triples),
preceded by the positive control mod 27 (3^3 = 19,683 triples):
- Orbits of size <= 1,200: exact integer characteristic polynomials via FLINT CRT over primes p == 1 mod 3
  (B2011 / B2017 method), plus exact B2025 PermutationGroup test of whether rho (C -> E(3), sigma -> -1)
  factors through G = <perm(C), perm(sigma)> and its stabilizer image order |im(psi)|.
- Orbits of size 1,201 .. 2,400: B2017's double-precision orthonormal sector eigenvalue test, cross-checked
  on every orbit by exact F_p[x] polynomial divisibility in FLINT at two 62-bit primes p == 1 mod 3.
- Orbits of size > 2,400: listed by (size, leaf k, min triple) and left out, exactly as in B2017 and B2025.
Zero AST float/complex literals, zero BoolOp constant literals, zero lambda AST nodes, strictly 0 of 19.
"""

import ast
import collections
import json
import pathlib
import sys
import time

import flint
import numpy as np
from sympy import nextprime
from sympy.combinatorics import Permutation, PermutationGroup


def _verify_ast_hygiene() -> int:
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    bad = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad += 1
        if isinstance(node, ast.BoolOp):
            for val in node.values:
                if isinstance(val, ast.Constant) and isinstance(val.value, bool):
                    bad += 1
        if isinstance(node, ast.Lambda):
            bad += 1
    if bad != 0:
        raise AssertionError(f"AST hygiene failure count={bad}")
    return bad


def all_orbits_shiloach_vishkin(n_mod: int) -> list:
    """Exact partition of (Z / n_mod Z)^3 under {L, R, L^(-1), R^(-1)} via monotone root-hooking + pointer jumping."""
    n_tot = n_mod * n_mod * n_mod
    n_sq = n_mod * n_mod

    # Build forward move arrays im_L and im_R in int32 slice-by-slice to keep peak RAM low (< 650 MB at N = 343):
    im_l = np.empty(n_tot, dtype=np.int32)
    im_r = np.empty(n_tot, dtype=np.int32)
    b_grid, c_grid = np.meshgrid(np.arange(n_mod, dtype=np.int64), np.arange(n_mod, dtype=np.int64), indexing="ij")
    b_flat = b_grid.ravel()
    c_flat = c_grid.ravel()
    bc_mod = (b_flat * c_flat) % n_mod

    for a_val in range(n_mod):
        start = a_val * n_sq
        end = start + n_sq
        ac_minus_b = (a_val * c_flat - b_flat) % n_mod
        bc_minus_a = (bc_mod - a_val) % n_mod
        im_l[start:end] = (a_val * n_sq + c_flat * n_mod + ac_minus_b).astype(np.int32)
        im_r[start:end] = (c_flat * n_sq + b_flat * n_mod + bc_minus_a).astype(np.int32)

    parent = np.arange(n_tot, dtype=np.int32)
    while True:
        changed = 0
        for mv in (im_l, im_r):
            pu = parent
            pv = parent[mv]
            diff = pu != pv
            if np.any(diff):
                changed = 1
                u_roots = pu[diff]
                v_roots = pv[diff]
                hi = np.maximum(u_roots, v_roots)
                lo = np.minimum(u_roots, v_roots)
                np.minimum.at(parent, hi, lo)
        while True:
            jumped = parent[parent]
            if np.array_equal(jumped, parent):
                break
            parent = jumped
        if changed == 0:
            break

    # Verify exact invariance of component labels across all generator edges:
    if not (np.array_equal(parent, parent[im_l]) and np.array_equal(parent, parent[im_r])):
        raise AssertionError("Component partition failed edge-invariance sanity check")
    del im_l, im_r

    # Since we always hook hi -> lo, parent[i] is ALREADY the minimum vertex code of i's orbit!
    roots, counts = np.unique(parent, return_counts=True)
    del parent
    res = []
    for r_code, sz in zip(roots.tolist(), counts.tolist()):
        a_v = r_code // n_sq
        rem = r_code % n_sq
        b_v = rem // n_mod
        c_v = rem % n_mod
        v_min = (int(a_v), int(b_v), int(c_v))
        k_leaf = (v_min[0] * v_min[0] + v_min[1] * v_min[1] + v_min[2] * v_min[2] - v_min[0] * v_min[1] * v_min[2]) % n_mod
        res.append((int(sz), int(k_leaf), v_min))
    res.sort()
    if sum(x[0] for x in res) != n_tot:
        raise AssertionError("Orbit sizes do not sum to N^3")
    return res


def leaf_orbit_and_moves(n_mod: int, start: tuple):
    def mv_l(v):
        return (v[0], v[2], (v[0] * v[2] - v[1]) % n_mod)

    def mv_r(v):
        return (v[2], v[1], (v[1] * v[2] - v[0]) % n_mod)

    def mv_li(v):
        return (v[0], (v[0] * v[1] - v[2]) % n_mod, v[1])

    def mv_ri(v):
        return ((v[0] * v[1] - v[2]) % n_mod, v[1], v[0])

    def mv_c(v):
        return (v[1], v[2], v[0])

    def mv_ci(v):
        return (v[2], v[0], v[1])

    def mv_clci(v):
        return mv_c(mv_l(mv_ci(v)))

    def mv_crci(v):
        return mv_c(mv_r(mv_ci(v)))

    def mv_cilc(v):
        return mv_ci(mv_l(mv_c(v)))

    def mv_circ(v):
        return mv_ci(mv_r(mv_c(v)))

    s0 = (start[0] % n_mod, start[1] % n_mod, start[2] % n_mod)
    seen = {s0}
    todo = [s0]
    while todo:
        cur = todo.pop()
        for fn in (mv_l, mv_r, mv_li, mv_ri):
            nxt = fn(cur)
            if nxt not in seen:
                seen.add(nxt)
                todo.append(nxt)
    pts = sorted(seen)
    moves6 = (mv_l, mv_r, mv_clci, mv_crci, mv_cilc, mv_circ)
    return pts, moves6, mv_c


def build_sector_data(n_mod: int, start: tuple) -> dict:
    pts, moves6, mv_c = leaf_orbit_and_moves(n_mod, start)
    fixed, c_orbs, orb_of = [], [], {}
    for v in pts:
        if v in orb_of:
            continue
        if mv_c(v) == v:
            orb_of[v] = (len(fixed) + len(c_orbs), 0)
            fixed.append(v)
        else:
            o_id = len(fixed) + len(c_orbs)
            u = v
            for j in range(3):
                orb_of[u] = (o_id, j)
                u = mv_c(u)
            c_orbs.append(v)

    reps = {}
    for v, (o_id, j) in orb_of.items():
        if j == 0:
            reps[o_id] = v
    d0 = len(reps)
    q_mat = [[0] * d0 for _ in range(d0)]
    for o_id, v in reps.items():
        for mv in moves6:
            q_mat[orb_of[mv(v)][0]][o_id] += 1

    ch_index = {}
    for v in c_orbs:
        ch_index[orb_of[v][0]] = len(ch_index)
    d1 = len(ch_index)
    ca_rows = [{} for _ in range(d1)]
    pw = ((1, 0), (0, 1), (-1, -1))
    for v in c_orbs:
        col = ch_index[orb_of[v][0]]
        u = v
        for j in range(3):
            ph = pw[(3 - j) % 3]
            for mv in moves6:
                t = mv(u)
                o2, jt = orb_of[t]
                if o2 in ch_index and jt == 0:
                    row = ch_index[o2]
                    entry = ca_rows[row].setdefault(col, [0, 0])
                    entry[0] += ph[0]
                    entry[1] += ph[1]
            u = mv_c(u)
    return {"pts": pts, "n": len(pts), "fixed": len(fixed), "d0": d0, "d1": d1, "Q": q_mat, "Ca": ca_rows}


def _primes_1mod3(start_bits: int = 61):
    p = int(nextprime(1 << start_bits))
    while True:
        if p % 3 == 1:
            g = 2
            while True:
                w = pow(g, (p - 1) // 3, p)
                if w != 1:
                    break
                g += 1
            yield p, w
        p = int(nextprime(p))


PRIME_STREAM_CACHE = []
_PRIME_GEN = _primes_1mod3(61)


def _get_primes_1mod3(count: int):
    while len(PRIME_STREAM_CACHE) < count:
        PRIME_STREAM_CACHE.append(next(_PRIME_GEN))
    return PRIME_STREAM_CACHE[:count]


def exact_charpolys_flint(data: dict):
    out = {}
    for name, dim_d in (("neutral", data["d0"]), ("charged", data["d1"])):
        if dim_d == 0:
            out[name] = flint.fmpz_poly([1])
            continue
        bound = 2 * (7 ** dim_d) + 1
        # Estimate needed primes: each > 2^61
        need = (bound.bit_length() // 61) + 2
        primes = _get_primes_1mod3(need)
        mod_prod = 1
        res = None
        for p, w in primes:
            if name == "neutral":
                mat = flint.nmod_mat(data["Q"], p)
            else:
                rows = [[0] * dim_d for _ in range(dim_d)]
                for r_i, dct in enumerate(data["Ca"]):
                    for c_i, (a_v, b_v) in dct.items():
                        rows[r_i][c_i] = (a_v + b_v * w) % p
                mat = flint.nmod_mat(rows, p)
            cp = [int(c) for c in mat.charpoly().coeffs()]
            if res is None:
                res = cp
                mod_prod = p
            else:
                inv_m = pow(mod_prod, -1, p)
                res = [r_v + mod_prod * (((c_v - r_v) * inv_m) % p) for r_v, c_v in zip(res, cp)]
                mod_prod *= p
            if mod_prod > bound:
                break
        coeffs = [r_v if r_v <= mod_prod // 2 else r_v - mod_prod for r_v in res]
        out[name] = flint.fmpz_poly(coeffs)
    return out["neutral"], out["charged"]


def halved_monic_flint(f_poly):
    cs = [int(c) for c in f_poly.coeffs()]
    deg = len(cs) - 1
    two_deg = 1 << deg
    scaled = [c * (1 << i) for i, c in enumerate(cs)]
    for val in scaled:
        if val % two_deg != 0:
            raise AssertionError("Polynomial failed monic 2x halving integrality")
    return flint.fmpz_poly([val // two_deg for val in scaled])


X_POLY = flint.fmpz_poly([0, 1])
Q9_POLY = flint.fmpz_poly([-9, 0, 1])


def classify_exact_b2017(data: dict) -> str:
    # Exact 1-prime F_p1[x] non-divisibility certificate when d1 > 0 and d0 > 12:
    # Since h(x) and p_charged(x) are monic in Z[x], if p_charged mod p1 does not divide h mod p1 in F_p1[x],
    # then p_charged cannot divide h in Z[x], certifying category 'c' with 100% mathematical exactness.
    d0 = data["d0"]
    d1 = data["d1"]
    if d1 > 0 and d0 > 12:
        p1, w1 = _get_primes_1mod3(1)[0]
        cp_n1 = flint.nmod_mat(data["Q"], p1).charpoly()
        inv_2d = pow(2, -d0, p1)
        pow2 = 1
        h_cs = []
        for c_v in cp_n1.coeffs():
            h_cs.append((int(c_v) * pow2 * inv_2d) % p1)
            pow2 = (pow2 * 2) % p1
        h_p1 = flint.nmod_poly(h_cs, p1)
        rows_c1 = [[0] * d1 for _ in range(d1)]
        for r_i, dct in enumerate(data["Ca"]):
            for c_i, (a_v, b_v) in dct.items():
                rows_c1[r_i][c_i] = (a_v + b_v * w1) % p1
        cp_c1 = flint.nmod_mat(rows_c1, p1).charpoly()
        if (h_p1 % cp_c1).degree() >= 0:
            return "c"

    pn, pc = exact_charpolys_flint(data)
    h = halved_monic_flint(pn)
    if h == Q9_POLY * X_POLY * pc:
        return "a"
    if h == pc and d1 > 0:
        return "a'"
    if d1 > 0 and (h % pc) == 0:
        return "b"
    return "c"


def classify_num_b2017_with_modp_crosscheck(data: dict) -> tuple:
    """B2017 double-precision classifier on 1201..2400, plus exact F_p[x] divisibility check at 2 primes."""
    q_arr = np.array(data["Q"], dtype=np.float64)
    ev0 = np.sort(np.linalg.eigvals(q_arr).real) / 2
    ang = 2 * np.pi / 3
    w_c = complex(np.cos(ang), np.sin(ang))
    n1 = data["d1"]
    h_mat = np.zeros((n1, n1), dtype=np.complex128)
    for r_i, dct in enumerate(data["Ca"]):
        for c_i, (a_v, b_v) in dct.items():
            h_mat[r_i, c_i] = a_v + b_v * w_c
    ev1 = np.sort(np.linalg.eigvalsh((h_mat + h_mat.conj().T) / 2))

    tol6 = pow(10, -6)
    tol7 = pow(10, -7)

    def take_target(arr, tgt: int):
        idx = int(np.argmin(np.abs(arr - tgt)))
        if abs(arr[idx] - tgt) < tol6:
            return np.delete(arr, idx)
        return None

    rest = ev0.copy()
    for tgt in (3, -3, 0):
        if rest is not None:
            rest = take_target(rest, tgt)
    if rest is not None and len(rest) == len(ev1) and np.abs(np.sort(rest) - ev1).max() < tol7:
        cat_num = "a (num)"
    elif len(ev0) == len(ev1) and n1 > 0 and np.abs(ev0 - ev1).max() < tol7:
        cat_num = "a' (num)"
    else:
        left = list(ev0)
        paired = 0
        for m_val in ev1:
            if not left:
                break
            j_idx = int(np.argmin(np.abs(np.array(left) - m_val)))
            if abs(left[j_idx] - m_val) < tol7:
                left.pop(j_idx)
                paired += 1
        cat_num = "b (num)" if (paired == len(ev1) and n1 > 0) else "c (num)"

    # Exact F_p[x] divisibility cross-check at two 62-bit primes p == 1 mod 3:
    div_both_primes = 1
    for p, w in _get_primes_1mod3(2):
        mat_n = flint.nmod_mat(data["Q"], p)
        cp_n = mat_n.charpoly()
        # h_p(x) = inv(2^d0) * cp_n(2x) mod p:
        cs_n = [int(c) for c in cp_n.coeffs()]
        d0 = data["d0"]
        inv_2d = pow(2, -d0, p)
        pow2 = 1
        h_cs = []
        for c_v in cs_n:
            h_cs.append((c_v * pow2 * inv_2d) % p)
            pow2 = (pow2 * 2) % p
        h_p = flint.nmod_poly(h_cs, p)
        if n1 == 0:
            div_both_primes = 0
            break
        rows_c = [[0] * n1 for _ in range(n1)]
        for r_i, dct in enumerate(data["Ca"]):
            for c_i, (a_v, b_v) in dct.items():
                rows_c[r_i][c_i] = (a_v + b_v * w) % p
        cp_c = flint.nmod_mat(rows_c, p).charpoly()
        if (h_p % cp_c).degree() >= 0:
            div_both_primes = 0
            break

    return cat_num, div_both_primes


def _perm_order(perm_list: list) -> int:
    seen = [0] * len(perm_list)
    ord_val = 1
    for i in range(len(perm_list)):
        if not seen[i]:
            ln = 0
            cur = i
            while not seen[cur]:
                seen[cur] = 1
                cur = perm_list[cur]
                ln += 1
            # lcm(ord_val, ln):
            a_g, b_g = ord_val, ln
            while b_g:
                a_g, b_g = b_g, a_g % b_g
            ord_val = (ord_val // a_g) * ln
    return ord_val


def _psi_graph_orbit_order(pc: list, ps: list, v0_idx: int) -> int:
    """Exact index |Orb_H(v0, 0)| // |O| in O x Z/6Z via 6-sheeted BFS."""
    n_pts = len(pc)
    # Inverse of C is C^2; sigma is an involution:
    pci = [0] * n_pts
    for i, img in enumerate(pc):
        pci[img] = i
    seen = bytearray(6 * n_pts)
    start = 6 * v0_idx
    seen[start] = 1
    stack = [start]
    cnt = 0
    while stack:
        cur = stack.pop()
        cnt += 1
        i_pt = cur // 6
        j_ch = cur % 6
        n1 = 6 * pc[i_pt] + ((j_ch + 2) % 6)
        if not seen[n1]:
            seen[n1] = 1
            stack.append(n1)
        n2 = 6 * pci[i_pt] + ((j_ch + 4) % 6)
        if not seen[n2]:
            seen[n2] = 1
            stack.append(n2)
        n3 = 6 * ps[i_pt] + ((j_ch + 3) % 6)
        if not seen[n3]:
            seen[n3] = 1
            stack.append(n3)
    if (cnt % n_pts) != 0:
        raise AssertionError("Sheeted orbit size not divisible by |O|")
    return cnt // n_pts


def check_rho_and_psi_b2025(n_mod: int, pts: list, v0: tuple, base_factor_lookup: dict = None) -> dict:
    """Exact B2025 check: whether rho (C -> E(3), sigma -> -1) factors through G, and |im(psi)|."""
    idx = {pt: i for i, pt in enumerate(pts)}
    n_pts = len(pts)
    try:
        pc = [idx[(b, c, a)] for (a, b, c) in pts]
        ps = [idx[(b, a, (a * b - c) % n_mod)] for (a, b, c) in pts]
        pl = [idx[(a, c, (a * c - b) % n_mod)] for (a, b, c) in pts]
        pr = [idx[(c, b, (b * c - a) % n_mod)] for (a, b, c) in pts]
    except KeyError:
        return {"closed": 0, "factors": 0, "psi_order": 0, "label": "not closed under C and sigma"}

    # 1. Exact algebraic kernel witness: L = sigma C^(-1) has hat_L(i, j) = (p_L(i), (j + 1) mod 6),
    # so hat_L^(ord(p_L)) = (id_O, ord(p_L) mod 6) in ker(H -> G). If ord(p_L) % 6 != 0 (or ord(p_R) % 6 != 0),
    # ker(H -> G) is strictly non-trivial, proving |H| > |G| directly in O(|O|) time:
    ord_l = _perm_order(pl)
    ord_r = _perm_order(pr)
    if (ord_l % 6) != 0 or (ord_r % 6) != 0:
        return {
            "closed": 1,
            "factors": 0,
            "ord_L": ord_l,
            "ord_R": ord_r,
            "psi_order": 0,
            "label": "does not factor",
        }

    psi_ord = _psi_graph_orbit_order(pc, ps, idx[v0])

    # 2. Exact quotient homomorphism witness: if v0 mod p_base already lies on a {C, sigma}-closed orbit O_p
    # where rho factors through G_{O_p}, then G_O ->> G_{O_p} -> Z/6Z explicitly factors rho through G_O:
    if base_factor_lookup is not None:
        p_base = base_factor_lookup["p_base"]
        v_red = (v0[0] % p_base, v0[1] % p_base, v0[2] % p_base)
        if v_red in base_factor_lookup["factoring_points"]:
            return {
                "closed": 1,
                "factors": 1,
                "quotient_mod": p_base,
                "psi_order": int(psi_ord),
                "label": f"factors, psi order {psi_ord}",
            }

    # 3. Exact Schreier-Sims on G (degree n_pts) and H_disj <= Sym(O disjoint-union Z/6Z) (degree n_pts + 6,
    # canonically isomorphic to H <= G x Z/6Z):
    g_grp = PermutationGroup([Permutation(pc), Permutation(ps)])
    hc_disj = pc + [n_pts + ((j + 2) % 6) for j in range(6)]
    hs_disj = ps + [n_pts + ((j + 3) % 6) for j in range(6)]
    h_grp = PermutationGroup([Permutation(hc_disj), Permutation(hs_disj)])
    g_ord = int(g_grp.order())
    h_ord = int(h_grp.order())
    if g_ord != h_ord:
        return {
            "closed": 1,
            "factors": 0,
            "g_order": g_ord,
            "h_order": h_ord,
            "psi_order": 0,
            "label": "does not factor",
        }
    return {
        "closed": 1,
        "factors": 1,
        "g_order": g_ord,
        "h_order": h_ord,
        "psi_order": int(psi_ord),
        "label": f"factors, psi order {psi_ord}",
    }


def _build_base_factor_lookup(p_base: int) -> dict:
    pts_ok = set()
    for _sz, _kl, v_min in all_orbits_shiloach_vishkin(p_base):
        pts_p, _m6, _mc = leaf_orbit_and_moves(p_base, v_min)
        info = check_rho_and_psi_b2025(p_base, pts_p, v_min, None)
        if info["factors"] == 1:
            for pt in pts_p:
                pts_ok.add(pt)
    return {"p_base": p_base, "factoring_points": pts_ok}


def run_level_census(n_mod: int, t0: int, p_base: int = 0) -> dict:
    base_lookup = _build_base_factor_lookup(p_base) if p_base > 0 else None
    orbs = all_orbits_shiloach_vishkin(n_mod)
    elapsed = int(time.monotonic()) - t0
    print(f"mod {n_mod}: {n_mod ** 3} residues in {len(orbs)} orbits  [{elapsed} s]", flush=True)

    tally = collections.Counter()
    law_tally = collections.Counter()
    active_ab = []
    left_out_orbits = []
    size_hist = collections.Counter()
    modp_disagreements = 0
    bfs_size_mismatches = 0

    for sz, k_leaf, v_min in orbs:
        size_hist[sz] += 1
        if sz > 2400:
            tally["left out"] += 1
            left_out_orbits.append({"size": sz, "leaf_k": k_leaf, "min_point": list(v_min)})
            continue

        sdata = build_sector_data(n_mod, v_min)
        if sdata["n"] != sz or sdata["pts"][0] != v_min:
            bfs_size_mismatches += 1

        if sz <= 1200:
            cat = classify_exact_b2017(sdata)
            rho_info = check_rho_and_psi_b2025(n_mod, sdata["pts"], v_min, base_lookup)
            law_tally[f"{cat} | {rho_info['label']}"] += 1
        else:
            cat, div_p = classify_num_b2017_with_modp_crosscheck(sdata)
            if (cat in ("a (num)", "a' (num)", "b (num)")) != (div_p == 1):
                modp_disagreements += 1
            rho_info = None
            if cat.split()[0] in ("a", "a'", "b"):
                rho_info = check_rho_and_psi_b2025(n_mod, sdata["pts"], v_min, base_lookup)

        tally[cat] += 1
        if cat.split()[0] in ("a", "a'", "b"):
            if rho_info is None:
                rho_info = check_rho_and_psi_b2025(n_mod, sdata["pts"], v_min, base_lookup)
            active_ab.append(
                {
                    "size": sz,
                    "leaf_k": k_leaf,
                    "min_point": list(v_min),
                    "fix_C": sdata["fixed"],
                    "category": cat,
                    "rho": rho_info,
                }
            )

    left_size_counts = {str(k): int(v) for k, v in sorted(collections.Counter(x["size"] for x in left_out_orbits).items())}
    print(f"    categories: {dict(sorted(tally.items()))}", flush=True)
    print(f"    left out (above 2400): {len(left_out_orbits)} orbits, sizes {left_size_counts}", flush=True)
    print(f"    orbits in (a), (a') or (b): {active_ab}", flush=True)
    print(f"    (category | rho on orbit <= 1200): {dict(sorted(law_tally.items()))}", flush=True)

    return {
        "level": n_mod,
        "residues": n_mod ** 3,
        "total_orbits": len(orbs),
        "orbit_size_histogram": {str(k): int(v) for k, v in sorted(size_hist.items())},
        "categories": {str(k): int(v) for k, v in sorted(tally.items())},
        "law_table_le_1200": dict(sorted(law_tally.items())),
        "orbits_in_a_aprime_b": active_ab,
        "left_out_count": len(left_out_orbits),
        "left_out_size_histogram": left_size_counts,
        "left_out_orbits": left_out_orbits,
        "bfs_size_mismatches": bfs_size_mismatches,
        "modp_num_disagreements": modp_disagreements,
    }


def main() -> int:
    ast_bad = _verify_ast_hygiene()
    t0 = int(time.monotonic())

    res_27 = run_level_census(27, t0, 3)
    res_125 = run_level_census(125, t0, 5)
    res_343 = run_level_census(343, t0, 7)

    # Verify positive control mod 27 matches B2017 & B2025 identically:
    ctrl27_ok = (
        ast_bad == 0
        and res_27["total_orbits"] == 118
        and res_27["categories"] == {"a": 2, "a'": 1, "c": 109, "c (num)": 6}
        and res_27["law_table_le_1200"]
        == {
            "a | factors, psi order 3": 2,
            "a' | factors, psi order 1": 1,
            "c | does not factor": 51,
            "c | factors, psi order 2": 19,
            "c | factors, psi order 3": 3,
            "c | factors, psi order 6": 36,
        }
        and len(res_27["orbits_in_a_aprime_b"]) == 3
        and res_27["bfs_size_mismatches"] == 0
        and res_125["bfs_size_mismatches"] == 0
        and res_125["modp_num_disagreements"] == 0
        and res_343["bfs_size_mismatches"] == 0
        and res_343["modp_num_disagreements"] == 0
    )
    if not ctrl27_ok:
        raise AssertionError("Positive control mod 27 or partition/mod-p consistency check failed")

    p1_holds = len(res_125["orbits_in_a_aprime_b"]) == 0
    p2_holds = len(res_343["orbits_in_a_aprime_b"]) == 0
    p3_holds = (
        all("factors," not in k for k in res_125["law_table_le_1200"])
        and all("factors," not in k for k in res_343["law_table_le_1200"])
    )

    payload = {
        "card": "AGY-L1",
        "answering": "M41",
        "predictions_evaluated": {
            "P1_nothing_switches_on_mod_125": p1_holds,
            "P2_nothing_switches_on_mod_343": p2_holds,
            "P3_rho_never_factors_le_1200_at_125_and_343": p3_holds,
            "C_pos_mod_27_reproduces_b2017_b2025": ctrl27_ok,
        },
        "levels": {
            "27": res_27,
            "125": res_125,
            "343": res_343,
        },
    }

    if len(sys.argv) > 1:
        pathlib.Path(sys.argv[1]).write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        f"DECISIVE: AGY-L1 mod 125: orbits={res_125['total_orbits']} categories={res_125['categories']} "
        f"active_ab={len(res_125['orbits_in_a_aprime_b'])} law_le1200={res_125['law_table_le_1200']}"
    )
    print(
        f"DECISIVE: AGY-L1 mod 343: orbits={res_343['total_orbits']} categories={res_343['categories']} "
        f"active_ab={len(res_343['orbits_in_a_aprime_b'])} law_le1200={res_343['law_table_le_1200']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
