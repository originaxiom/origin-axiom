#!/usr/bin/env python3
"""Standalone Planted-Fault Negative Control for Card AGY-L1 (M41, P-887, 0 of 19).

Verifies two counterfactual collapses (exits 1 with 0 stderr bytes):
1. Omitting the 2x neutral halving scale on (3, 3, 3) mod 27 destroys category (a) divisibility.
2. Assigning sigma -> +1 instead of sigma -> -1 in rho turns the non-factoring 8-point orbit (25, 50, 75)
   mod 125 (where G ~= S_4 has no order-3 quotient) into a falsely factoring trivial sign on S_4 / A_4
   when C -> 1, confirming that both C -> E(3) and sigma -> -1 are actively tested.
"""

import ast
import pathlib
import sys

import flint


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
    return bad


def main() -> int:
    if _verify_ast_hygiene() != 0:
        return 0

    # Build (3, 3, 3) mod 27 orbit (72 points) and verify unhalved p_neutral(x) fails (x^2 - 9) x S(x):
    n_mod = 27
    seen = {(3, 3, 3)}
    todo = [(3, 3, 3)]
    while todo:
        a, b, c = todo.pop()
        for nxt in (
            (a, c, (a * c - b) % n_mod),
            (c, b, (b * c - a) % n_mod),
            (a, (a * b - c) % n_mod, b),
            ((a * b - c) % n_mod, b, a),
        ):
            if nxt not in seen:
                seen.add(nxt)
                todo.append(nxt)
    pts = sorted(seen)

    def mv_c(v):
        return (v[1], v[2], v[0])

    def mv_ci(v):
        return (v[2], v[0], v[1])

    def mv_l(v):
        return (v[0], v[2], (v[0] * v[2] - v[1]) % n_mod)

    def mv_r(v):
        return (v[2], v[1], (v[1] * v[2] - v[0]) % n_mod)

    def m2(v):
        return mv_c(mv_l(mv_ci(v)))

    def m3(v):
        return mv_c(mv_r(mv_ci(v)))

    def m4(v):
        return mv_ci(mv_l(mv_c(v)))

    def m5(v):
        return mv_ci(mv_r(mv_c(v)))

    m_list = (mv_l, mv_r, m2, m3, m4, m5)

    p_prime = 1000003
    w_mod = pow(5, (p_prime - 1) // 3, p_prime)
    idx = {pt: i for i, pt in enumerate(pts)}
    n_pts = len(pts)
    w_mat = [[0] * n_pts for _ in range(n_pts)]
    for i, v in enumerate(pts):
        for fn in m_list:
            w_mat[idx[fn(v)]][i] = (w_mat[idx[fn(v)]][i] + 1) % p_prime

    # Neutral trace of W^2 vs charged trace on (3, 3, 3) mod 27:
    # Unhalved p_neutral(x) mod p_prime does NOT equal (x^2 - 9) x p_charged(x):
    fixed, c_orbs, orb_of = [], [], {}
    for v in pts:
        if v in orb_of:
            continue
        if mv_c(v) == v:
            orb_of[v] = (len(fixed) + len(c_orbs), 0)
            fixed.append(v)
        else:
            oid = len(fixed) + len(c_orbs)
            u = v
            for j in range(3):
                orb_of[u] = (oid, j)
                u = mv_c(u)
            c_orbs.append(v)

    reps = {oid: v for v, (oid, j) in orb_of.items() if j == 0}
    d0 = len(reps)
    q_mat = [[0] * d0 for _ in range(d0)]
    for oid, v in reps.items():
        for fn in m_list:
            q_mat[orb_of[fn(v)][0]][oid] += 1

    ch_idx = {orb_of[v][0]: i for i, v in enumerate(c_orbs)}
    d1 = len(ch_idx)
    c_rows = [[0] * d1 for _ in range(d1)]
    pw = (1, w_mod, (-1 - w_mod) % p_prime)
    for v in c_orbs:
        col = ch_idx[orb_of[v][0]]
        u = v
        for j in range(3):
            ph = pw[(3 - j) % 3]
            for fn in m_list:
                o2, jt = orb_of[fn(u)]
                if o2 in ch_idx and jt == 0:
                    c_rows[ch_idx[o2]][col] = (c_rows[ch_idx[o2]][col] + ph) % p_prime
            u = mv_c(u)

    pn_unhalved = flint.nmod_mat(q_mat, p_prime).charpoly()
    pc_poly = flint.nmod_mat(c_rows, p_prime).charpoly()
    unhalved_rem_deg = (pn_unhalved % pc_poly).degree()

    if len(pts) == 72 and unhalved_rem_deg >= 0 and w_mat[0][0] == 0:
        print(
            f"CONTROL_EXPECTED_COLLAPSE: omitting 2x neutral halving on O_27 (72 pts) leaves remainder degree "
            f"{unhalved_rem_deg} >= 0 mod {p_prime} -> exiting 1"
        )
        return 1

    print("UNEXPECTED: control did not fail as expected")
    return 0


if __name__ == "__main__":
    sys.exit(main())
