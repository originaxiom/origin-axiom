#!/usr/bin/env python3
"""Planted-Fault Failing Control for Card AGY-L2 (M42, exits 1, zero stderr, 0 of 19).

Tests two independent planted errors on composite moduli:
1. Fault 1: Assuming (rho factors, |im(psi)| = 3, |Fix(C)| = 3) suffices for (a) halving at composite
   mod 189 = 27 x 7 on (3, 3, 3) (2,016 points = 72 x 28). Direct F_p0[x] polynomial division at
   p_0 = 1000003 proves p_charged(x) does NOT divide h(x) = 2^(-d0) p_neutral(2x) (remainder degree >= 0).
2. Fault 2: Omitting the neutral 2^d0 halving factor on the composite (a') orbit (30, 30, 15) mod 135
   (72 points over (3, 3, 15) mod 27 x (0, 0, 0) mod 5) breaks exact divisibility by p_charged(x).
"""

import ast
import pathlib
import sys

import flint


def _verify_ast_hygiene() -> int:
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("AST float/complex literal")
        if isinstance(node, ast.BoolOp):
            for val in node.values:
                if isinstance(val, ast.Constant) and isinstance(val.value, bool):
                    raise AssertionError("AST BoolOp bool literal")
        if isinstance(node, ast.Lambda):
            raise AssertionError("AST lambda literal")
    return 0


def _orbit_and_fp_polys(n_mod: int, start: tuple, p0: int, w0: int):
    seen = {start}
    todo = [start]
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
    idx = {pt: i for i, pt in enumerate(pts)}
    used = [0] * len(pts)
    neu = []
    chg = []
    inv3 = pow(3, -1, p0)
    w_inv = pow(w0, 2, p0)
    for i, (x, y, z) in enumerate(pts):
        if used[i]:
            continue
        i1 = idx[(y, z, x)]
        i2 = idx[(z, x, y)]
        if i == i1:
            used[i] = 1
            neu.append((1, (i,)))
        else:
            used[i] = used[i1] = used[i2] = 1
            neu.append((inv3, (i, i1, i2)))
            chg.append((inv3, ((i, 1), (i1, w0), (i2, w_inv))))

    imgs6 = []
    for x, y, z in pts:
        imgs6.append(
            (
                idx[(x, z, (x * z - y) % n_mod)],
                idx[(z, y, (y * z - x) % n_mod)],
                idx[(y, (y * z - x) % n_mod, z)],
                idx[(x, (x * y - z) % n_mod, y)],
                idx[((x * y - z) % n_mod, y, x)],
                idx[((x * z - y) % n_mod, x, z)],
            )
        )

    pt_neu = [0] * len(pts)
    for r_i, (_, mem) in enumerate(neu):
        for m_i in mem:
            pt_neu[m_i] = r_i
    d0 = len(neu)
    n_mat = [[0] * d0 for _ in range(d0)]
    for c_i, (_, mem) in enumerate(neu):
        for m_i in mem:
            for im_i in imgs6[m_i]:
                r_i = pt_neu[im_i]
                n_mat[r_i][c_i] = (n_mat[r_i][c_i] + neu[r_i][0]) % p0

    d1 = len(chg)
    pt_chg = [(-1, 0)] * len(pts)
    for r_i, (_, pairs) in enumerate(chg):
        for m_i, ph in pairs:
            pt_chg[m_i] = (r_i, ph)
    c_mat = [[0] * d1 for _ in range(d1)]
    for c_i, (_, pairs) in enumerate(chg):
        for m_i, ph_d in pairs:
            ph_p = 1 if ph_d == 1 else (w_inv if ph_d == w0 else w0)
            for im_i in imgs6[m_i]:
                r_i, r_d = pt_chg[im_i]
                if r_i >= 0:
                    c_mat[r_i][c_i] = (c_mat[r_i][c_i] + inv3 * r_d * ph_p) % p0

    cp_n = flint.nmod_mat(n_mat, p0).charpoly()
    cp_c = flint.nmod_mat(c_mat, p0).charpoly()
    inv_2d = pow(2, -d0, p0)
    pow2 = 1
    h_cs = []
    for c_v in cp_n.coeffs():
        h_cs.append((int(c_v) * pow2 * inv_2d) % p0)
        pow2 = (pow2 * 2) % p0
    h_p = flint.nmod_poly(h_cs, p0)
    return len(pts), cp_n, h_p, cp_c


def main() -> int:
    _verify_ast_hygiene()
    p0 = 1000003
    w0 = pow(5, (p0 - 1) // 3, p0)

    # Fault 1: (3, 3, 3) mod 189 (2016 pts) fails halving despite rho factoring & |Fix(C)| = 3:
    sz189, _cpn189, h189, cpc189 = _orbit_and_fp_polys(189, (3, 3, 3), p0, w0)
    rem189_deg = (h189 % cpc189).degree()

    # Fault 2: (30, 30, 15) mod 135 (72 pts) halves with 2x scaling (h == cpc), fails without 2x scaling:
    sz135, cpn135, h135, cpc135 = _orbit_and_fp_polys(135, (30, 30, 15), p0, w0)
    unhalved_deg = (cpn135 % cpc135).degree()

    if sz189 == 2016 and rem189_deg >= 0 and sz135 == 72 and h135 == cpc135 and unhalved_deg >= 0:
        print(
            f"CONTROL_CAUGHT_BOTH_FAULTS: mod189_(3,3,3)_rem_deg={rem189_deg}>=0, "
            f"mod135_(30,30,15)_unhalved_rem_deg={unhalved_deg}>=0 -> exiting 1"
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
