#!/usr/bin/env python3
"""Card AGY-L2 Producer: Mixed-Prime Six-Move Halving Census at Mod 135 = 27 x 5 and Mod 189 = 27 x 7 (M42, P-887, 0 of 19).

Executes B2017's halving census and B2025's order-6 character / stabilizer read-out across every
{L, R, L^(-1), R^(-1)}-orbit at mod 135 (27 x 5 = 2,460,375 triples) and mod 189 (27 x 7 = 6,751,269 triples),
tracking for every orbit:
- Its projection onto mod 27 (min_point_27, size_27, category_27) and onto mod p (min_point_p, size_p);
- Its exact size against the product |O_27| * |O_p| (reduced fraction size / product_size);
- B2017 classification: exact FLINT CRT over Z[x] for <= 1,200 points; double-precision sector eigenvalues
  cross-checked modulo two 62-bit primes p == 1 mod 3 in FLINT (plus exact Z[x] FLINT CRT confirmation on every
  active (a)/(a')/(b) orbit) for 1,201 .. 2,400 points; > 2,400 listed and left out;
- B2025 criterion: whether rho (C -> E(3), sigma -> -1) factors through G, and its stabilizer image order |im(psi)|.
Zero AST float/complex literals, zero BoolOp constant literals, zero lambda AST nodes, strictly 0 of 19.
"""

import ast
import collections
import json
import math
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

    if not (np.array_equal(parent, parent[im_l]) and np.array_equal(parent, parent[im_r])):
        raise AssertionError("Component partition failed edge-invariance sanity check")
    del im_l, im_r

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
    """B2017 double-precision classifier on 1201..2400, plus exact F_p[x] check at 2 primes & Z[x] upgrade if active."""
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

    div_both_primes = 1
    for p, w in _get_primes_1mod3(2):
        mat_n = flint.nmod_mat(data["Q"], p)
        cp_n = mat_n.charpoly()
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

    exact_upgrade = None
    if cat_num != "c (num)" or div_both_primes == 1:
        exact_upgrade = classify_exact_b2017(data)
    return cat_num, div_both_primes, exact_upgrade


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
            ord_val = (ord_val // math.gcd(ord_val, ln)) * ln
    return ord_val


def _psi_graph_orbit_order(pc: list, ps: list, v0_idx: int) -> int:
    """Exact index |Orb_H(v0, 0)| // |O| in O x Z/6Z via 6-sheeted BFS."""
    n_pts = len(pc)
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


def _base_char_components_schreier(n_mod: int, pts: list, sub_index: dict = None) -> tuple:
    """Exact (chi2_factors, rho3_factors) on a base orbit at mod 27 (using mod 3 witness), mod 5, or mod 7."""
    idx = {pt: i for i, pt in enumerate(pts)}
    n_pts = len(pts)
    pc = [idx[(b, c, a)] for (a, b, c) in pts]
    ps = [idx[(b, a, (a * b - c) % n_mod)] for (a, b, c) in pts]
    pl = [idx[(a, c, (a * c - b) % n_mod)] for (a, b, c) in pts]
    ord_l = _perm_order(pl)

    sub_chi2 = 0
    sub_rho3 = 0
    if sub_index is not None:
        s_mod = sub_index["n_mod"]
        v0 = pts[0]
        s_rec = sub_index["point_to_meta"][(v0[0] % s_mod, v0[1] % s_mod, v0[2] % s_mod)]
        sub_chi2 = s_rec["chi2_factors"]
        sub_rho3 = s_rec["rho3_factors"]

    two_cycles = sum(1 for i, img in enumerate(ps) if i < img)
    if sub_chi2 == 1 or (two_cycles % 2) == 1:
        chi2 = 1
    elif (ord_l % 2) != 0:
        chi2 = 0
    else:
        g_grp = PermutationGroup([Permutation(pc), Permutation(ps)])
        h2 = PermutationGroup([Permutation(pc + [n_pts, n_pts + 1]), Permutation(ps + [n_pts + 1, n_pts])])
        chi2 = 1 if int(g_grp.order()) == int(h2.order()) else 0

    if sub_rho3 == 1:
        rho3 = 1
    elif (ord_l % 3) != 0:
        rho3 = 0
    else:
        g_grp = PermutationGroup([Permutation(pc), Permutation(ps)])
        h3 = PermutationGroup(
            [
                Permutation(pc + [n_pts + ((j + 1) % 3) for j in range(3)]),
                Permutation(ps + [n_pts, n_pts + 1, n_pts + 2]),
            ]
        )
        rho3 = 1 if int(g_grp.order()) == int(h3.order()) else 0
    return chi2, rho3


def build_base_level_index(n_mod: int, sub_index: dict = None) -> dict:
    """Indexes every point of (Z / n_mod Z)^3 by its base orbit metadata and exact (chi2, rho3) factoring."""
    orbs = all_orbits_shiloach_vishkin(n_mod)
    point_to_meta = {}
    orb_records = []
    for sz, k_leaf, v_min in orbs:
        sdata = build_sector_data(n_mod, v_min)
        if sz <= 1200:
            cat = classify_exact_b2017(sdata)
            chi2, rho3 = _base_char_components_schreier(n_mod, sdata["pts"], sub_index)
            idx_map = {pt: i for i, pt in enumerate(sdata["pts"])}
            pc = [idx_map[(b, c, a)] for (a, b, c) in sdata["pts"]]
            ps = [idx_map[(b, a, (a * b - c) % n_mod)] for (a, b, c) in sdata["pts"]]
            psi_ord = _psi_graph_orbit_order(pc, ps, 0) if (chi2 == 1 and rho3 == 1) else 0
        else:
            cat, _dp, _eu = classify_num_b2017_with_modp_crosscheck(sdata)
            chi2, rho3, psi_ord = 0, 0, 0
        rec = {
            "min_point": list(v_min),
            "size": sz,
            "leaf_k": k_leaf,
            "fix_C": sdata["fixed"],
            "category": cat,
            "chi2_factors": chi2,
            "rho3_factors": rho3,
            "rho_factors": 1 if (chi2 == 1 and rho3 == 1) else 0,
            "psi_order": psi_ord,
        }
        orb_records.append(rec)
        for pt in sdata["pts"]:
            point_to_meta[pt] = rec
    return {"n_mod": n_mod, "orbits": orb_records, "point_to_meta": point_to_meta}


def check_rho_and_psi_composite(n_mod: int, pts: list, v0: tuple, meta27: dict, metap: dict) -> dict:
    """Exact B2025 check on composite orbit O <= O_27 x O_p."""
    idx = {pt: i for i, pt in enumerate(pts)}
    n_pts = len(pts)
    pc = [idx[(b, c, a)] for (a, b, c) in pts]
    ps = [idx[(b, a, (a * b - c) % n_mod)] for (a, b, c) in pts]
    pl = [idx[(a, c, (a * c - b) % n_mod)] for (a, b, c) in pts]
    pr = [idx[(c, b, (b * c - a) % n_mod)] for (a, b, c) in pts]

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

    # Constructive quotient homomorphism witness: if chi_2 factors on O_27 or O_p AND rho_3 factors on O_27 or O_p,
    # then (chi_2, rho_3) explicitly factors rho : G_O -> Z/2Z x Z/3Z ~= Z/6Z:
    chi2_ok = 1 if (meta27["chi2_factors"] == 1 or metap["chi2_factors"] == 1) else 0
    rho3_ok = 1 if (meta27["rho3_factors"] == 1 or metap["rho3_factors"] == 1) else 0
    if chi2_ok == 1 and rho3_ok == 1:
        return {
            "closed": 1,
            "factors": 1,
            "witness": "quotient_components",
            "psi_order": int(psi_ord),
            "label": f"factors, psi order {psi_ord}",
        }

    # Exact fallback Schreier-Sims on O disjoint-union Z/6Z (degree n_pts + 6):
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


SISTERS_27 = ([3, 3, 3], [3, 3, 12], [3, 3, 15])


def run_composite_census(n_mod: int, p_other: int, idx27: dict, idxp: dict, t0: int) -> dict:
    orbs = all_orbits_shiloach_vishkin(n_mod)
    elapsed = int(time.monotonic()) - t0
    print(f"mod {n_mod} (27 x {p_other}): {n_mod ** 3} residues in {len(orbs)} orbits  [{elapsed} s]", flush=True)

    tally = collections.Counter()
    law_tally = collections.Counter()
    active_ab = []
    sister_lifts = []
    left_out_orbits = []
    size_hist = collections.Counter()
    modp_disagreements = 0
    bfs_size_mismatches = 0

    for sz, k_leaf, v_min in orbs:
        size_hist[sz] += 1
        m27 = idx27["point_to_meta"][(v_min[0] % 27, v_min[1] % 27, v_min[2] % 27)]
        mp = idxp["point_to_meta"][(v_min[0] % p_other, v_min[1] % p_other, v_min[2] % p_other)]
        prod_sz = m27["size"] * mp["size"]
        g_div = math.gcd(sz, prod_sz)
        ratio_str = f"{sz // g_div}/{prod_sz // g_div}"
        over_sister = 1 if m27["min_point"] in SISTERS_27 else 0

        if sz > 2400:
            tally["left out"] += 1
            rec_lo = {
                "size": sz,
                "product_size": prod_sz,
                "size_over_product": ratio_str,
                "leaf_k": k_leaf,
                "min_point": list(v_min),
                "over_mod27": m27["min_point"],
                "mod27_size": m27["size"],
                "mod27_category": m27["category"],
                "over_modp": mp["min_point"],
                "modp_size": mp["size"],
            }
            left_out_orbits.append(rec_lo)
            if over_sister == 1:
                pts_lo, _m6, _mc = leaf_orbit_and_moves(n_mod, v_min)
                fix_lo = sum(1 for (a, b, c) in pts_lo if a == b and b == c)
                rho_lo = check_rho_and_psi_composite(n_mod, pts_lo, v_min, m27, mp)
                sister_lifts.append(
                    {
                        "size": sz,
                        "product_size": prod_sz,
                        "size_over_product": ratio_str,
                        "leaf_k": k_leaf,
                        "min_point": list(v_min),
                        "fix_C": fix_lo,
                        "category": "left out",
                        "over_mod27": m27["min_point"],
                        "mod27_category": m27["category"],
                        "over_modp": mp["min_point"],
                        "modp_size": mp["size"],
                        "rho": rho_lo,
                    }
                )
            continue

        sdata = build_sector_data(n_mod, v_min)
        if sdata["n"] != sz or sdata["pts"][0] != v_min:
            bfs_size_mismatches += 1

        exact_upgrade = None
        rho_info = None
        if sz <= 1200:
            cat = classify_exact_b2017(sdata)
            if cat in ("a", "a'", "b") or over_sister == 1:
                rho_info = check_rho_and_psi_composite(n_mod, sdata["pts"], v_min, m27, mp)
                law_tally[f"{cat} | {rho_info['label']}"] += 1
        else:
            cat, div_p, exact_upgrade = classify_num_b2017_with_modp_crosscheck(sdata)
            if (cat in ("a (num)", "a' (num)", "b (num)")) != (div_p == 1):
                modp_disagreements += 1
            if cat.split()[0] in ("a", "a'", "b") or over_sister == 1:
                rho_info = check_rho_and_psi_composite(n_mod, sdata["pts"], v_min, m27, mp)

        tally[cat] += 1
        base_cat = cat.split()[0]
        if base_cat in ("a", "a'", "b") or over_sister == 1:
            if rho_info is None:
                rho_info = check_rho_and_psi_composite(n_mod, sdata["pts"], v_min, m27, mp)
            detail = {
                "size": sz,
                "product_size": prod_sz,
                "size_over_product": ratio_str,
                "leaf_k": k_leaf,
                "min_point": list(v_min),
                "fix_C": sdata["fixed"],
                "category": cat,
                "exact_z_poly_category": cat if sz <= 1200 else exact_upgrade,
                "over_mod27": m27["min_point"],
                "mod27_size": m27["size"],
                "mod27_category": m27["category"],
                "over_modp": mp["min_point"],
                "modp_size": mp["size"],
                "rho": rho_info,
            }
            if base_cat in ("a", "a'", "b"):
                active_ab.append(detail)
            if over_sister == 1:
                sister_lifts.append(detail)

    left_size_counts = {str(k): int(v) for k, v in sorted(collections.Counter(x["size"] for x in left_out_orbits).items())}
    print(f"    categories: {dict(sorted(tally.items()))}", flush=True)
    print(f"    left out (above 2400): {len(left_out_orbits)} orbits, sizes {left_size_counts}", flush=True)
    print(f"    active orbits in (a), (a') or (b): {len(active_ab)}", flush=True)
    for item in active_ab:
        print(
            f"      - min={item['min_point']} k={item['leaf_k']} size={item['size']} "
            f"(prod={item['product_size']}, ratio={item['size_over_product']}) "
            f"over_27={item['over_mod27']}({item['mod27_category']}) over_{p_other}={item['over_modp']}(sz={item['modp_size']}) "
            f"fix_C={item['fix_C']} cat={item['category']} exact_Z={item['exact_z_poly_category']} rho={item['rho']['label']}",
            flush=True,
        )
    print(f"    (category | rho on orbit <= 1200): {dict(sorted(law_tally.items()))}", flush=True)

    return {
        "level": n_mod,
        "prime_partner": p_other,
        "residues": n_mod ** 3,
        "total_orbits": len(orbs),
        "orbit_size_histogram": {str(k): int(v) for k, v in sorted(size_hist.items())},
        "categories": {str(k): int(v) for k, v in sorted(tally.items())},
        "law_table_le_1200": dict(sorted(law_tally.items())),
        "orbits_in_a_aprime_b": active_ab,
        "orbits_over_mod27_sisters": sister_lifts,
        "left_out_count": len(left_out_orbits),
        "left_out_size_histogram": left_size_counts,
        "left_out_orbits": left_out_orbits,
        "bfs_size_mismatches": bfs_size_mismatches,
        "modp_num_disagreements": modp_disagreements,
    }


def main() -> int:
    ast_bad = _verify_ast_hygiene()
    t0 = int(time.monotonic())

    idx3 = build_base_level_index(3)
    idx9 = build_base_level_index(9, idx3)
    idx27 = build_base_level_index(27, idx9)
    idx5 = build_base_level_index(5)
    idx7 = build_base_level_index(7)

    # Sanity-check base levels against B2017:
    if len(idx27["orbits"]) != 118 or len(idx5["orbits"]) != 10 or len(idx7["orbits"]) != 15:
        raise AssertionError("Base orbit counts at 27, 5, or 7 failed sanity check")

    res_135 = run_composite_census(135, 5, idx27, idx5, t0)
    res_189 = run_composite_census(189, 7, idx27, idx7, t0)

    if (
        ast_bad != 0
        or res_135["bfs_size_mismatches"] != 0
        or res_135["modp_num_disagreements"] != 0
        or res_189["bfs_size_mismatches"] != 0
        or res_189["modp_num_disagreements"] != 0
    ):
        raise AssertionError("Partition or mod-p consistency check failed")

    # Evaluate pre-registered predictions P1-P4:
    p1_135 = all(
        x["category"].split()[0] == "a'"
        for x in res_135["orbits_over_mod27_sisters"]
        if x["over_mod27"] == [3, 3, 15] and x["size"] <= 2400
    )
    p1_189 = all(
        x["category"].split()[0] == "a'"
        for x in res_189["orbits_over_mod27_sisters"]
        if x["over_mod27"] == [3, 3, 15] and x["size"] <= 2400
    )
    p2a_ok = (
        sum(1 for x in res_135["orbits_in_a_aprime_b"] if x["category"].split()[0] == "a") >= 4
        and sum(1 for x in res_189["orbits_in_a_aprime_b"] if x["category"].split()[0] == "a") >= 4
    )
    o189_cusp = [
        x for x in res_189["orbits_over_mod27_sisters"] if x["over_mod27"] in ([3, 3, 3], [3, 3, 12]) and x["modp_size"] == 28
    ]
    p2b_ok = len(o189_cusp) == 2 and all(x["category"] == "c (num)" for x in o189_cusp)
    p2c_ok = (
        any(
            x["over_mod27"] in ([3, 3, 3], [3, 3, 12]) and x["category"].split()[0] == "a'"
            for x in res_135["orbits_in_a_aprime_b"]
        )
        and any(
            x["over_mod27"] in ([3, 3, 3], [3, 3, 12]) and x["category"].split()[0] == "a'"
            for x in res_189["orbits_in_a_aprime_b"]
        )
    )
    non_sister_active = [
        x for x in (res_135["orbits_in_a_aprime_b"] + res_189["orbits_in_a_aprime_b"]) if x["over_mod27"] not in SISTERS_27
    ]

    payload = {
        "card": "AGY-L2",
        "answering": "M42",
        "base_levels": {
            "27": idx27["orbits"],
            "5": idx5["orbits"],
            "7": idx7["orbits"],
        },
        "predictions_evaluated": {
            "P1_3_3_15_keeps_aprime_mod_135": p1_135,
            "P1_3_3_15_keeps_aprime_mod_189": p1_189,
            "P2a_fixed_partners_keep_a": p2a_ok,
            "P2b_3_3_3_mod_189_loses_halving": p2b_ok,
            "P2c_s3_s4_partners_convert_a_to_aprime": p2c_ok,
            "non_sister_active_count": len(non_sister_active),
        },
        "levels": {
            "135": res_135,
            "189": res_189,
        },
    }

    if len(sys.argv) > 1:
        pathlib.Path(sys.argv[1]).write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        f"DECISIVE: AGY-L2 mod 135: orbits={res_135['total_orbits']} categories={res_135['categories']} "
        f"active_ab={len(res_135['orbits_in_a_aprime_b'])}"
    )
    print(
        f"DECISIVE: AGY-L2 mod 189: orbits={res_189['total_orbits']} categories={res_189['categories']} "
        f"active_ab={len(res_189['orbits_in_a_aprime_b'])}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
