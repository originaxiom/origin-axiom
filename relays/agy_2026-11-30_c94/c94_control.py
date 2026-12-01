#!/usr/bin/env python3
"""Standalone Failing Control for Card AGY-C94 (Commit 2/6; Guardrails 2 & 6, 0 of 19).

Dual negative controls proving non-vacuity of Stage-4 Fix(C) Schur-complement & collar claims:
1. Control A (Flat O_27 Directed Chiral Schur Complement Has Zero Chiral Vorticity):
   Evaluates the zero-parameter valence-6 directed chiral Schur complement Sigma_DN(6I - Y_1)
   onto canonical 3-point Fix(C) on flat O_27 (72 = 3 + 69), confirming Sigma[0, 1] == Sigma[0, 2]
   (-28743/19391 == -28743/19391), so flat chiral vorticity c_1 - c_2 == 0 identically (in contrast
   to curved Q_216 where c_1 != c_2).
2. Control B (Boundary-Bulk Vertex-Swapping Permutation Breaks 3x3 Schur-Complement Spectrum):
   Replaces block-preserving U_F (+) U_B in U(3) x U(69) with a full 72x72 permutation swapping a
   Fix(C) site with a bulk site, confirming the 3x3 Schur complement trace changes strictly.

Exits with status code 1 (and zero stderr) when both expected control collapses occur.
"""

import ast
from collections import deque
import pathlib
import sys

import flint


def _verify_zero_ast_floats():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Forbidden float/complex literal in c94_control.py")


def _p_mul(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def _build_o27():
    mod = 27
    s = (3, 3, 3)
    seen = {s}
    dq = deque([s])
    while dq:
        x, y, z = dq.popleft()
        for nxt in (
            (x, z, (x * z - y) % mod),
            (z, y, (y * z - x) % mod),
            (x, (x * y - z) % mod, y),
            ((x * y - z) % mod, y, x),
        ):
            if nxt not in seen:
                seen.add(nxt)
                dq.append(nxt)
    pts = sorted(seen)
    pos = {p: i for i, p in enumerate(pts)}
    ops = {
        "L": tuple(pos[(x, z, (x * z - y) % mod)] for x, y, z in pts),
        "R": tuple(pos[(z, y, (y * z - x) % mod)] for x, y, z in pts),
        "Linv": tuple(pos[(x, (x * y - z) % mod, y)] for x, y, z in pts),
        "Rinv": tuple(pos[((x * y - z) % mod, y, x)] for x, y, z in pts),
        "X": tuple(pos[(y, (y * z - x) % mod, z)] for x, y, z in pts),
        "C": tuple(pos[(y, z, x)] for x, y, z in pts),
    }
    ops["Kc"] = _p_mul(ops["Rinv"], _p_mul(ops["Linv"], _p_mul(ops["R"], ops["L"])))
    fix = [i for i in range(72) if ops["C"][i] == i]
    return ops, fix


def _schur_3x3(ops, bnd_indices):
    b_set = set(bnd_indices)
    bulk = [i for i in range(72) if i not in b_set]
    f_pos = {idx: j for j, idx in enumerate(bnd_indices)}
    b_pos = {idx: j for j, idx in enumerate(bulk)}
    c1 = ops["C"]
    c2 = _p_mul(c1, c1)
    kc = ops["Kc"]
    kc1 = _p_mul(c1, _p_mul(kc, c2))
    kc2 = _p_mul(c2, _p_mul(kc, c1))

    l_ff = flint.fmpq_mat(3, 3)
    l_fb = flint.fmpq_mat(3, 69)
    l_bf = flint.fmpq_mat(69, 3)
    l_bb = flint.fmpq_mat(69, 69)
    for j in range(3):
        l_ff[j, j] = 6
    for j in range(69):
        l_bb[j, j] = 6
    for u in range(72):
        for mv in (ops["L"], ops["X"], ops["Rinv"], kc, kc1, kc2):
            v = mv[u]
            if v in f_pos and u in f_pos:
                l_ff[f_pos[v], f_pos[u]] -= 1
            elif v in f_pos and u in b_pos:
                l_fb[f_pos[v], b_pos[u]] -= 1
            elif v in b_pos and u in f_pos:
                l_bf[b_pos[v], f_pos[u]] -= 1
            else:
                l_bb[b_pos[v], b_pos[u]] -= 1
    return l_ff - l_fb * l_bb.solve(l_bf)


def main():
    _verify_zero_ast_floats()
    ops, fix = _build_o27()
    s_flat = _schur_3x3(ops, fix)
    flat_vorticity_zero = (s_flat[0, 1] == s_flat[0, 2])

    # Swap first Fix(C) vertex with a non-Fix(C) bulk vertex:
    first_bulk = next(i for i in range(72) if i not in set(fix))
    mixed_bnd = [first_bulk, fix[1], fix[2]]
    s_mixed = _schur_3x3(ops, mixed_bnd)
    tr_flat = s_flat[0, 0] + s_flat[1, 1] + s_flat[2, 2]
    tr_mixed = s_mixed[0, 0] + s_mixed[1, 1] + s_mixed[2, 2]
    mixing_breaks_trace = (tr_flat != tr_mixed)

    if flat_vorticity_zero and mixing_breaks_trace:
        print(
            "CONTROL_EXPECTED_COLLAPSE: flat O_27 Fix(C) chiral Schur vorticity vanishes (c_1 == c_2) "
            "and boundary-bulk vertex swapping breaks Schur trace invariance -> exiting 1"
        )
        return 1

    print("UNEXPECTED: negative controls did not trigger")
    return 0


if __name__ == "__main__":
    sys.exit(main())
