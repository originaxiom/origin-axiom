#!/usr/bin/env python3
"""Standalone failing control for PEER_Q0121 (exits 1 with zero stderr; 0 of 19).

Tests the false group-level hypothesis that the whole's halving law
p_neutral(2 x) / 2^d_0 == (x^2 - 9) x S(x) is a universal property of G_3's six-move
action across its coset spaces G_3 / H, by evaluating G_3 (order 216 at mod 27) on:
1. G_3 / {e} (the regular representation, index 216, d_0 = d_1 = 72, where rho|_{e} = 1
   gives p_neutral(2 x) / 2^72 = S(x) in Category (b), missing the factor (x^2 - 9) x), and
2. G_3 / <sigma> (index 108, d_0 = d_1 = 36, where S(x) fails even to divide
   p_neutral(2 x) / 2^36, landing in Category (c)).
Both violate Category (a), refuting the group-universal halving hypothesis and exiting 1.
"""

import ast
from collections import deque
import pathlib
import sys

import flint


def _verify_no_floats():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal found in control AST")


def _build_g3():
    mod = 27
    seed = (3, 3, 3)
    seen = {seed}
    dq = deque([seed])
    while dq:
        x, y, z = dq.popleft()
        for w in (
            (x, z, (x * z - y) % mod),
            (z, y, (y * z - x) % mod),
            (x, (x * y - z) % mod, y),
            ((x * y - z) % mod, y, x),
        ):
            if w not in seen:
                seen.add(w)
                dq.append(w)
    pts = sorted(seen)
    idx = {p: i for i, p in enumerate(pts)}
    C = tuple(idx[(y, z, x)] for x, y, z in pts)
    sig = tuple(idx[(y, x, (x * y - z) % mod)] for x, y, z in pts)

    def comp(a, b):
        return tuple(a[b[i]] for i in range(len(a)))

    id_p = tuple(range(len(pts)))
    elems = [id_p]
    el_idx = {id_p: 0}
    dq = deque([0])
    for _ in range(1):
        while dq:
            u = dq.popleft()
            pu = elems[u]
            for gp in (C, sig):
                pv = comp(gp, pu)
                if pv not in el_idx:
                    el_idx[pv] = len(elems)
                    elems.append(pv)
                    dq.append(el_idx[pv])
    n = len(elems)
    mul = [[el_idx[comp(elems[i], elems[j])] for j in range(n)] for i in range(n)]
    inv = [next(j for j in range(n) if mul[i][j] == 0) for i in range(n)]
    return n, mul, inv, el_idx[C], el_idx[sig]


def _is_category_a(n, mul, inv, c_id, s_id, els_h):
    c2_id = mul[c_id][c_id]
    L_id = mul[s_id][c2_id]
    R_id = mul[s_id][c_id]
    moves6 = (L_id, R_id, inv[L_id], inv[R_id], mul[c_id][mul[L_id][c2_id]], inv[mul[c_id][mul[L_id][c2_id]]])

    coset_id = [-1] * n
    reps = []
    for x in range(n):
        if coset_id[x] == -1:
            cid = len(reps)
            reps.append(x)
            for h in els_h:
                coset_id[mul[h][x]] = cid
    idx_h = len(reps)
    c_perm = [coset_id[mul[x][c_id]] for x in reps]
    vis = [False] * idx_h
    fixed_cosets = []
    triples = []
    for u in range(idx_h):
        if not vis[u]:
            u1 = c_perm[u]
            if u1 == u:
                vis[u] = True
                fixed_cosets.append(u)
            else:
                u2 = c_perm[u1]
                vis[u] = vis[u1] = vis[u2] = True
                triples.append((u, u1, u2))
    d0 = len(fixed_cosets) + len(triples)
    d1 = len(triples)
    if d1 == 0:
        return False

    orb_of = [0] * idx_h
    orb_size = []
    orb_reps = []
    for f in fixed_cosets:
        orb_of[f] = len(orb_size)
        orb_size.append(1)
        orb_reps.append((f,))
    for t in triples:
        oid = len(orb_size)
        for w in t:
            orb_of[w] = oid
        orb_size.append(3)
        orb_reps.append(t)

    W0 = flint.fmpz_mat(d0, d0)
    for j, oj in enumerate(orb_reps):
        counts = [0] * d0
        for w in oj:
            xw = reps[w]
            for mv in moves6:
                counts[orb_of[coset_id[mul[xw][mv]]]] += 1
        for i in range(d0):
            W0[i, j] = counts[i] // orb_size[i]
    p_neu = W0.charpoly()

    W_chg2 = flint.fmpz_mat(2 * d1, 2 * d1)
    t_pos = {}
    for ti, (u0, u1, u2) in enumerate(triples):
        t_pos[u0] = (ti, 0)
        t_pos[u1] = (ti, 1)
        t_pos[u2] = (ti, 2)
    for tj, (u0, u1, u2) in enumerate(triples):
        for col_off, (wp, wm) in enumerate(((u0, u1), (u1, u2))):
            acc = [[0, 0, 0] for _ in range(d1)]
            for sgn, w in ((1, wp), (-1, wm)):
                xw = reps[w]
                for mv in moves6:
                    tgt = coset_id[mul[xw][mv]]
                    if tgt in t_pos:
                        ti, slot = t_pos[tgt]
                        acc[ti][slot] += sgn
            for ti in range(d1):
                a, b, _ = acc[ti]
                W_chg2[2 * ti, 2 * tj + col_off] = a
                W_chg2[2 * ti + 1, 2 * tj + col_off] = a + b
    p_chg_sq = W_chg2.charpoly()
    s_coeffs = [0] * (d1 + 1)
    s_coeffs[d1] = 1
    for k in range(d1 - 1, -1, -1):
        conv = sum(s_coeffs[i] * s_coeffs[d1 + k - i] for i in range(k + 1, d1))
        s_coeffs[k] = (int(p_chg_sq[d1 + k]) - conv) // 2
    S_poly = flint.fmpz_poly(s_coeffs)

    if not all(int(p_neu[k]) % (1 << (d0 - k)) == 0 for k in range(d0 + 1)):
        return False
    p_sc = flint.fmpz_poly([int(p_neu[k]) >> (d0 - k) for k in range(d0 + 1)])
    return p_sc == flint.fmpz_poly([0, -9, 0, 1]) * S_poly


def main():
    _verify_no_floats()
    n, mul, inv, c_id, s_id = _build_g3()
    reg_ok = _is_category_a(n, mul, inv, c_id, s_id, [0])
    sig_ok = _is_category_a(n, mul, inv, c_id, s_id, [0, s_id])
    if reg_ok or sig_ok:
        print(f"CONTROL DID NOT FAIL: reg_ok={reg_ok}, sig_ok={sig_ok}")
        return 0
    print(
        "CONTROL FAILS AS REQUIRED: G_3/{e} (Category b) and G_3/<sigma> (Category c) "
        "both fail the whole's halving form p_neutral(2x)/2^d = (x^2 - 9)x S(x)"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
