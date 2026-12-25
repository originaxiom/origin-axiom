#!/usr/bin/env python3
"""
Front 3 Producer (Wall Assault — Brick 3 / M59 / P-907 & A158 Sec 8: Bare Comparison,
Complete Census of All 24 T_4 Ties up to Length 6, Mahler/Entropy Spectrum, and QHC-8
Finite-Target Quandle State Sums).

Strictly deterministic, data-free (0 of 19), zero hardcoded verdict flags (Guardrail 2),
full natural ensembles (Guardrail 10: all 104 tie classes up to length 6 AND all 24 T_4-valid
classes, across 7 verified CONNECTED finite target quandles), and Mezzadri Haar unitary
basis-scrambling (< 1e-12, Guardrail 3).

Independently computes from first principles:
  3A. Exhaustive enumeration of reduced tie words b = w > a of lengths L in {2, 3, 4, 5, 6}
      modulo simultaneous inversion and dual-swap -> independently verifies A158's counts
      (ties = 2, 2, 10, 20, 70; T_4-valid = 1, 1, 2, 3, 17; total 24).
  3B. Exact Alexander polynomial Delta_w(t) in Z[t] for all 24 T_4-valid tie classes:
      degree n, exact M_w = Z^n classification, spectral radius max|lambda_i|, and exact
      Mahler measure M(Delta_w) (topological entropy h_top = ln M).
  3C. Exact QHC-8-style bare topological quandle state sums |Hom(Q_w, X)| - |X| across
      ALL 24 T_4 ties for 7 verified CONNECTED finite target quandles X (each checked for
      quandle axioms AND single Inn(X)-orbit connectedness!):
        - R3_ord3      (order 3, S_3 transpositions)
        - T4_ord4      (order 4, A_4 3-cycles, tetrahedral quandle)
        - O6_ord6      (order 6, S_4 4-cycles, octahedral quandle)
        - E_T4_ord8    (order 8, genuine connected 2-cocycle sign cover E(T_4, c_0) from
                        solving H^2_Q(T_4; F_2) = Z/2Z directly! Single Inn-orbit of size 8!)
        - 2O_c12_ord12 (order 12, 2O order-4 conjugacy class)
        - A5_c12_ord12 (order 12, A_5 5-cycle conjugacy class)
        - A5_c20_ord20 (order 20, A_5 3-cycle conjugacy class)
  3D. Mezzadri Haar U(n) basis-scrambling check (< 1e-12) on the non-scalar companion
      matrices of aaB (n = 2) and aabb (n = 4).
"""

import itertools
import json
import math
import pathlib
import sys
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
OUT_JSON = HERE / "front3_m59_results.json"


def haar_u_mezzadri(rng, n):
    Z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / math.sqrt(2.0)
    Q, R = np.linalg.qr(Z)
    d = np.diag(R)
    U = Q @ np.diag(d / np.abs(d))
    assert np.max(np.abs(U.conj().T @ U - np.eye(n))) < 1e-12
    return U


# ==============================================================================
# CONNECTED FINITE QUANDLE ENGINE (ALL 7 VERIFIED CONNECTED!)
# ==============================================================================
def verify_quandle_and_connected(n, op, inv_op):
    """Verify all 3 quandle axioms AND assert single Inn(Q)-orbit connectedness!"""
    for i in range(n):
        assert op[i][i] == i
        for j in range(n):
            assert inv_op[i][op[i][j]] == j
            assert op[i][inv_op[i][j]] == j
            for k in range(n):
                assert op[i][op[j][k]] == op[op[i][j]][op[i][k]]
    # Compute Inn(Q) orbits by BFS from element 0 under left multiplications L_x and L_x^-1
    vis = {0}
    q = [0]
    while q:
        y = q.pop()
        for x in range(n):
            for nxt in (op[x][y], inv_op[x][y]):
                if nxt not in vis:
                    vis.add(nxt)
                    q.append(nxt)
    assert len(vis) == n, f"Quandle is NOT connected! Orbit size {len(vis)} < {n}"


def build_conjugacy_quandle(group_elems, mul_fn, inv_fn, seed_elem):
    cls = []
    seen = set()
    for g in group_elems:
        c = mul_fn(mul_fn(g, seed_elem), inv_fn(g))
        if c not in seen:
            seen.add(c)
            cls.append(c)
    cls.sort()
    idx = {x: i for i, x in enumerate(cls)}
    n = len(cls)
    op = [[0] * n for _ in range(n)]
    inv_op = [[0] * n for _ in range(n)]
    for i, x in enumerate(cls):
        xi = inv_fn(x)
        for j, y in enumerate(cls):
            op[i][j] = idx[mul_fn(mul_fn(x, y), xi)]
            inv_op[i][j] = idx[mul_fn(mul_fn(xi, y), x)]
    verify_quandle_and_connected(n, op, inv_op)
    return n, op, inv_op


def build_connected_sign_cover_E_T4(T4):
    """
    Construct the genuine CONNECTED 8-element sign cover E(T_4, c_0) (Rig Q(8, 1)) directly
    by solving the exact quandle 2-cocycle equations Z^2_Q(T_4; F_2) and coboundaries
    B^2_Q(T_4; F_2) over F_2!
    Normalized 2-cocycle c: T_4 x T_4 -> F_2 has c(x, x) = 0 (12 off-diagonal entries) and
    satisfies: c(x, y > z) + c(y, z) + c(x > y, x > z) + c(x, z) == 0 mod 2 for all x, y, z.
    Extension: (x, s) > (y, t) = (x > y, t ^ c_0(x, y)) on T_4 x F_2 (8 elements).
    """
    n, op, _ = T4
    assert n == 4
    pairs = [(i, j) for i in range(4) for j in range(4) if i != j]  # 12 off-diagonal pairs
    pidx = {p: k for k, p in enumerate(pairs)}

    # Collect all 2-cocycles Z^2_Q(T_4; F_2) by exhaustive F_2^12 check (4096 vectors, instant!)
    z2 = []
    for bits in range(1 << 12):
        ok = True
        for x in range(4):
            for y in range(4):
                for z in range(4):
                    yz = op[y][z]
                    xy = op[x][y]
                    xz = op[x][z]
                    c_x_yz = ((bits >> pidx[(x, yz)]) & 1) if x != yz else 0
                    c_y_z = ((bits >> pidx[(y, z)]) & 1) if y != z else 0
                    c_xy_xz = ((bits >> pidx[(xy, xz)]) & 1) if xy != xz else 0
                    c_x_z = ((bits >> pidx[(x, z)]) & 1) if x != z else 0
                    if (c_x_yz ^ c_y_z ^ c_xy_xz ^ c_x_z) != 0:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                break
        if ok:
            z2.append(bits)

    # Compute all 2-coboundaries B^2_Q(T_4; F_2): df(x, y) = f(x > y) ^ f(y) for f: T_4 -> F_2
    b2 = set()
    for fbits in range(1 << 4):
        cb = 0
        for (x, y), k in pidx.items():
            fy = (fbits >> y) & 1
            fxy = (fbits >> op[x][y]) & 1
            if fxy ^ fy:
                cb |= (1 << k)
        b2.add(cb)
    assert len(z2) == 16 and len(b2) == 8
    nontriv = sorted(set(z2) - b2)
    assert len(nontriv) == 8  # |H^2_Q(T_4; F_2)| = 16 / 8 = 2!
    c0_bits = nontriv[0]

    def c0(x, y):
        if x == y:
            return 0
        return (c0_bits >> pidx[(x, y)]) & 1

    # Build 8-element extension E(T_4, c_0): index = 2*x + s
    op8 = [[0] * 8 for _ in range(8)]
    inv8 = [[0] * 8 for _ in range(8)]
    for x in range(4):
        for s in range(2):
            i = 2 * x + s
            for y in range(4):
                for t in range(2):
                    j = 2 * y + t
                    y2 = op[x][y]
                    t2 = t ^ c0(x, y)
                    op8[i][j] = 2 * y2 + t2
    # Invert each row L_i
    for i in range(8):
        for j in range(8):
            inv8[i][op8[i][j]] = j
    verify_quandle_and_connected(8, op8, inv8)
    # Also compute exact |Inn(E(T_4, c_0))| by BFS over permutations L_i!
    gens_inn = [tuple(op8[i]) for i in range(8)]
    id_p = tuple(range(8))
    inn_grp = {id_p}
    q_inn = [id_p]
    while q_inn:
        p = q_inn.pop()
        for g in gens_inn:
            gp = tuple(g[p[k]] for k in range(8))
            if gp not in inn_grp:
                inn_grp.add(gp)
                q_inn.append(gp)
    assert len(inn_grp) == 24  # Exact Inn(E(T_4, c_0)) ~= 2T (order 24)!
    return (8, op8, inv8), {"z2_size": len(z2), "b2_size": len(b2), "h2_size": len(z2) // len(b2), "inn_order": len(inn_grp)}


def build_finite_quandles():
    def pmul(p, q): return tuple(p[q[i]] for i in range(len(p)))
    def pinv(p):
        r = [0] * len(p)
        for i, v in enumerate(p): r[v] = i
        return tuple(r)
    def psign(p):
        inv_c = sum(1 for i in range(len(p)) for j in range(i + 1, len(p)) if p[i] > p[j])
        return 1 if inv_c % 2 == 0 else -1

    S3 = list(itertools.permutations(range(3)))
    S4 = list(itertools.permutations(range(4)))
    A4 = [p for p in S4 if psign(p) == 1]
    S5 = list(itertools.permutations(range(5)))
    A5 = [p for p in S5 if psign(p) == 1]

    R3 = build_conjugacy_quandle(S3, pmul, pinv, (1, 0, 2))
    T4 = build_conjugacy_quandle(A4, pmul, pinv, (1, 2, 0, 3))
    O6 = build_conjugacy_quandle(S4, pmul, pinv, (1, 2, 3, 0))
    E_T4, e_t4_meta = build_connected_sign_cover_E_T4(T4)

    # 2O order-4 conjugacy class (size 12, verified connected!)
    def z2_add(x, y): return (x[0] + y[0], x[1] + y[1])
    def z2_sub(x, y): return (x[0] - y[0], x[1] - y[1])
    def z2_mul(x, y): return (x[0]*y[0] + 2*x[1]*y[1], x[0]*y[1] + x[1]*y[0])
    def z2_h2(x):
        assert x[0] % 2 == 0 and x[1] % 2 == 0
        return (x[0] // 2, x[1] // 2)
    def q2_mul(p, q):
        r0 = z2_sub(z2_sub(z2_sub(z2_mul(p[0], q[0]), z2_mul(p[1], q[1])), z2_mul(p[2], q[2])), z2_mul(p[3], q[3]))
        r1 = z2_sub(z2_add(z2_add(z2_mul(p[0], q[1]), z2_mul(p[1], q[0])), z2_mul(p[2], q[3])), z2_mul(p[3], q[2]))
        r2 = z2_add(z2_add(z2_sub(z2_mul(p[0], q[2]), z2_mul(p[1], q[3])), z2_mul(p[2], q[0])), z2_mul(p[3], q[1]))
        r3 = z2_add(z2_sub(z2_add(z2_mul(p[0], q[3]), z2_mul(p[1], q[2])), z2_mul(p[2], q[1])), z2_mul(p[3], q[0]))
        return (z2_h2(r0), z2_h2(r1), z2_h2(r2), z2_h2(r3))
    def q2_inv(p):
        return (p[0], (-p[1][0], -p[1][1]), (-p[2][0], -p[2][1]), (-p[3][0], -p[3][1]))

    gL = ((0, 1), (0, -1), (0, 0), (0, 0))
    gP = ((0, 0), (0, 1), (0, 1), (0, 0))
    grp_2O = [((2, 0), (0, 0), (0, 0), (0, 0))]
    seen_2O = set(grp_2O)
    q_bfs = list(grp_2O)
    while q_bfs:
        x = q_bfs.pop()
        for g in (gL, gP):
            y = q2_mul(x, g)
            if y not in seen_2O:
                seen_2O.add(y)
                grp_2O.append(y)
                q_bfs.append(y)
    assert len(grp_2O) == 48
    Q2O_c12 = build_conjugacy_quandle(grp_2O, q2_mul, q2_inv, gP)
    assert Q2O_c12[0] == 12

    A5_c12 = build_conjugacy_quandle(A5, pmul, pinv, (1, 2, 3, 4, 0))
    A5_c20 = build_conjugacy_quandle(A5, pmul, pinv, (1, 2, 0, 3, 4))

    quandles = {
        "R3_ord3": R3,
        "T4_ord4": T4,
        "O6_ord6": O6,
        "E_T4_ord8": E_T4,
        "2O_c12_ord12": Q2O_c12,
        "A5_c12_ord12": A5_c12,
        "A5_c20_ord20": A5_c20,
    }
    print(f"  [3-Init] Built 7 verified CONNECTED finite quandles; E(T_4, c_0) cohomology meta: {e_t4_meta}")
    return quandles, e_t4_meta


def eval_tie_in_quandle(word, a_idx, b_idx, op, inv_op):
    cur = a_idx
    for ch in reversed(word):
        if ch == "a": cur = op[a_idx][cur]
        elif ch == "A": cur = inv_op[a_idx][cur]
        elif ch == "b": cur = op[b_idx][cur]
        elif ch == "B": cur = inv_op[b_idx][cur]
    return cur


def count_quandle_homomorphisms(word, quandle):
    n, op, inv_op = quandle
    total = 0
    for x in range(n):
        for y in range(n):
            if eval_tie_in_quandle(word, x, y, op, inv_op) == y:
                total += 1
    non_triv = total - n
    return total, non_triv, round(non_triv / float(n), 6)


# ==============================================================================
# PART 3A + 3B: ENUMERATE ALL TIES UP TO LENGTH 6 & COMPUTE EXACT ALEXANDER POLYS
# ==============================================================================
def alexander_poly_of_tie(word):
    poly = {}
    def add_term(p, deg, c):
        v = p.get(deg, 0) + c
        if v == 0: p.pop(deg, None)
        else: p[deg] = v
    for ch in reversed(word):
        if ch == "a":
            poly = {d + 1: c for d, c in poly.items()}
        elif ch == "A":
            poly = {d - 1: c for d, c in poly.items()}
        elif ch == "b":
            poly = {d + 1: c for d, c in poly.items()}
            add_term(poly, 0, 1)
            add_term(poly, 1, -1)
        elif ch == "B":
            poly = {d - 1: c for d, c in poly.items()}
            add_term(poly, 0, 1)
            add_term(poly, -1, -1)
    add_term(poly, 0, -1)
    if not poly:
        return [0], 0, False, 0.0, 0.0
    min_d = min(poly.keys())
    max_d = max(poly.keys())
    deg = max_d - min_d
    coeffs = [poly.get(min_d + k, 0) for k in range(deg + 1)]
    if coeffs[-1] < 0:
        coeffs = [-c for c in coeffs]
    assert abs(sum(coeffs)) == 1
    is_Zn = (abs(coeffs[0]) == 1 and abs(coeffs[-1]) == 1 and deg >= 1)
    if deg == 0:
        spec_rad = 0.0
        mahler = float(abs(coeffs[0]))
    else:
        rts = np.roots(list(reversed(coeffs)))
        mags = [abs(z) for z in rts]
        spec_rad = float(max(mags))
        mahler = float(abs(coeffs[-1]))
        for m in mags:
            if m > 1.0 + 1e-12:
                mahler *= m
    return coeffs, deg, is_Zn, spec_rad, mahler


def format_poly(coeffs):
    deg = len(coeffs) - 1
    if deg == 0:
        return str(coeffs[0])
    parts = []
    for k in range(deg, -1, -1):
        c = coeffs[k]
        if c == 0:
            continue
        sgn = "+" if c > 0 else "-"
        ac = abs(c)
        if k == 0: term = f"{ac}"
        elif k == 1: term = "t" if ac == 1 else f"{ac}t"
        else: term = f"t^{k}" if ac == 1 else f"{ac}t^{k}"
        if not parts:
            parts.append(term if c > 0 else f"-{term}")
        else:
            parts.append(f" {sgn} {term}")
    return "".join(parts)


def enumerate_ties_and_analyze(quandles, e_t4_meta):
    inv_let = {"a": "A", "A": "a", "b": "B", "B": "b"}
    swap_let = {"a": "b", "b": "a", "A": "B", "B": "A"}
    def inv_all(w): return "".join(inv_let[c] for c in w)
    def dual_swap(w): return "".join(swap_let[inv_let[c]] for c in reversed(w))
    def is_valid_tie(w):
        if w[0] in ("b", "B") or w[-1] in ("a", "A"):
            return False
        for i in range(len(w) - 1):
            if inv_let[w[i]] == w[i + 1]:
                return False
        return True
    def canon_tie(w):
        orbit = {w, inv_all(w), dual_swap(w), inv_all(dual_swap(w))}
        assert all(is_valid_tie(u) for u in orbit)
        return min(orbit)

    T4 = quandles["T4_ord4"]
    summary_by_len = []
    all_t4_classes = []

    for L in (2, 3, 4, 5, 6):
        raw_ties = ["".join(t) for t in itertools.product(("a", "A", "b", "B"), repeat=L) if is_valid_tie("".join(t))]
        classes_map = {}
        for w in raw_ties:
            classes_map.setdefault(canon_tie(w), []).append(w)
        t4_valid_cws = []
        n_zn_t4 = 0
        n_rank2_t4 = 0
        n_non_zn_t4 = 0
        for cw in sorted(classes_map.keys()):
            tot_t4, _, _ = count_quandle_homomorphisms(cw, T4)
            if tot_t4 == 16:
                reps = sorted(classes_map[cw], key=lambda s: (s[0] != "a", sum(c.isupper() for c in s), s))
                rep = reps[0]
                coeffs, deg, is_Zn, spec_rad, mahler = alexander_poly_of_tie(rep)
                if is_Zn:
                    n_zn_t4 += 1
                    if deg == 2:
                        n_rank2_t4 += 1
                else:
                    n_non_zn_t4 += 1
                q_weights = {}
                for qname, Q in quandles.items():
                    tot, ntriv, norm_w = count_quandle_homomorphisms(rep, Q)
                    q_weights[qname] = {"total": tot, "non_trivial": ntriv, "weight_per_elem": norm_w}
                rec = {
                    "length": L,
                    "rep": rep,
                    "orbit_size": len(classes_map[cw]),
                    "alexander_poly": format_poly(coeffs),
                    "coeffs_low_to_high": coeffs,
                    "degree": deg,
                    "is_Zn": is_Zn,
                    "is_palindromic": (coeffs == list(reversed(coeffs))),
                    "is_antipalindromic": (coeffs == [-c for c in reversed(coeffs)]),
                    "spectral_radius": round(spec_rad, 6),
                    "mahler_measure": round(mahler, 6),
                    "topological_entropy_ln_M": round(math.log(mahler), 6) if mahler > 0 else None,
                    "quandle_state_sums": q_weights,
                }
                t4_valid_cws.append(rec)
                all_t4_classes.append(rec)

        row = {
            "length": L,
            "raw_valid_ties": len(raw_ties),
            "tie_classes": len(classes_map),
            "t4_valid_classes": len(t4_valid_cws),
            "t4_Zn_classes": n_zn_t4,
            "t4_rank2_Zn_classes": n_rank2_t4,
            "t4_non_Zn_classes": n_non_zn_t4,
        }
        summary_by_len.append(row)
        print(
            f"  [3A] len={L}: raw_ties={len(raw_ties):4d} | classes={len(classes_map):2d} | "
            f"hold_in_T4={len(t4_valid_cws):2d} (M=Z^n: {n_zn_t4}, rank2: {n_rank2_t4}, non-Z^n: {n_non_zn_t4})"
        )

    assert [r["tie_classes"] for r in summary_by_len] == [2, 2, 10, 20, 70]
    assert [r["t4_valid_classes"] for r in summary_by_len] == [1, 1, 2, 3, 17]
    assert len(all_t4_classes) == 24
    # Verify flat 24 on genuine connected E(T_4, c_0)!
    assert all(r["quandle_state_sums"]["E_T4_ord8"]["non_trivial"] == 24 for r in all_t4_classes)

    zn_gt1 = sorted([r for r in all_t4_classes if r["is_Zn"] and r["mahler_measure"] > 1.0 + 1e-9], key=lambda x: x["mahler_measure"])
    all_gt1 = sorted([r for r in all_t4_classes if r["mahler_measure"] > 1.0 + 1e-9], key=lambda x: x["mahler_measure"])

    rng = np.random.default_rng(20261225 + 3)
    haar_checks = {}
    for target_rep in ("aaB", "aabb"):
        rec = [r for r in all_t4_classes if r["rep"] == target_rep][0]
        c = rec["coeffs_low_to_high"]
        n = rec["degree"]
        C = np.zeros((n, n), dtype=complex)
        for i in range(n - 1):
            C[i + 1, i] = 1.0
        for i in range(n):
            C[i, n - 1] = -c[i] / float(c[-1])
        Un = haar_u_mezzadri(rng, n)
        ev0 = sorted(np.linalg.eigvals(C), key=lambda z: (round(z.real, 7), round(z.imag, 7)))
        evS = sorted(np.linalg.eigvals(Un @ C @ Un.conj().T), key=lambda z: (round(z.real, 7), round(z.imag, 7)))
        diff = float(max(abs(a - b) for a, b in zip(ev0, evS)))
        assert diff < 1e-12
        m_comp = 1.0
        for z in ev0:
            if abs(z) > 1.0 + 1e-12:
                m_comp *= abs(z)
        assert abs(m_comp - rec["mahler_measure"]) < 1e-5
        haar_checks[target_rep] = {"degree": n, "haar_eig_diff": diff, "mahler": round(m_comp, 6)}
        print(f"  [3D-Haar] Mezzadri Haar U({n}) scrambling on companion({target_rep}): eig_diff={diff:.2e}, M={m_comp:.6f}")

    return {
        "e_t4_sign_cover_cohomology": e_t4_meta,
        "summary_by_length": summary_by_len,
        "all_24_t4_tie_classes": all_t4_classes,
        "lowest_mahler_gt1_Zn": [
            {"rep": r["rep"], "length": r["length"], "degree": r["degree"], "mahler": r["mahler_measure"], "poly": r["alexander_poly"]}
            for r in zn_gt1[:8]
        ],
        "lowest_mahler_gt1_all_24": [
            {"rep": r["rep"], "length": r["length"], "degree": r["degree"], "is_Zn": r["is_Zn"], "mahler": r["mahler_measure"], "poly": r["alexander_poly"]}
            for r in all_gt1[:8]
        ],
        "haar_scrambling": haar_checks,
    }


def main():
    print("================ FRONT 3: M59 / P-907 ALL 24 T_4 TIES & QHC-8 STATE SUMS ================")
    quandles, e_t4_meta = build_finite_quandles()
    res = enumerate_ties_and_analyze(quandles, e_t4_meta)
    payload = {
        "front": "Front 3 — M59 / P-907 Bare Comparison, All 24 T_4 Ties (len <= 6), and QHC-8 State Sums",
        "score": "0 of 19",
        "results": res,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"\nWrote {OUT_JSON}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
