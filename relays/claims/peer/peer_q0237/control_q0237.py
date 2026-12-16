#!/usr/bin/env python3
"""3-Fault Planted-Control for PEER_Q0237 (Exits 1, 0 stderr).

Fault 1: Retaining full U_25 without quotienting ker(pi) fails exchange S(u, v) = (v^-1, v^-1 u v)
         (v^5 = I in U_25 while S(v^5) = [[1, 5], [0, 1]] != I, with 4 nonzero Cayley edge defects).
Fault 2: Discarding the next vector digit and retaining only projective directions mod 25 collapses all
         300000 order-reversing displacements on the 25 lifts to 0.
Fault 3: Replacing the 4 exact Weyl assignments with the bare pair (Z, X) fails both exact gate
         intertwining equations F X F^dag == X^-1 Z X and Q X Q^dag == Z^-1 X in M_5(Z[zeta_5]).

Zero third-party imports, zero shared files. Zero AST float/complex/BoolOp-bool/lambda. 0 of 19.
"""

import ast
import pathlib
import sys
from collections import deque
from typing import Dict, List, Tuple

Mat2 = Tuple[int, int, int, int]
Cyc5 = Tuple[int, int, int, int]
Mat5 = List[List[Cyc5]]
Z0: Cyc5 = (0, 0, 0, 0)


def check_ast_hygiene(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden")
        if isinstance(node, ast.BoolOp) and any(
            isinstance(val, ast.Constant) and isinstance(val.value, bool) for val in node.values
        ):
            raise AssertionError("BoolOp bool constant forbidden")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Lambda forbidden")


def mm(a: Mat2, b: Mat2, mod: int) -> Mat2:
    return (
        (a[0] * b[0] + a[1] * b[2]) % mod,
        (a[0] * b[1] + a[1] * b[3]) % mod,
        (a[2] * b[0] + a[3] * b[2]) % mod,
        (a[2] * b[1] + a[3] * b[3]) % mod,
    )


def mi(a: Mat2, mod: int) -> Mat2:
    return (a[3] % mod, (-a[1]) % mod, (-a[2]) % mod, a[0] % mod)


def act_vec(m_mat: Mat2, v: Tuple[int, int], mod: int) -> Tuple[int, int]:
    return (
        (m_mat[0] * v[0] + m_mat[1] * v[1]) % mod,
        (m_mat[2] * v[0] + m_mat[3] * v[1]) % mod,
    )


def z_add(a: Cyc5, b: Cyc5) -> Cyc5:
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])


def z_pow(k: int) -> Cyc5:
    r = k % 5
    if r == 0:
        return (1, 0, 0, 0)
    if r == 1:
        return (0, 1, 0, 0)
    if r == 2:
        return (0, 0, 1, 0)
    if r == 3:
        return (0, 0, 0, 1)
    return (-1, -1, -1, -1)


def z_mul(a: Cyc5, b: Cyc5) -> Cyc5:
    t0 = a[0] * b[0]
    t1 = a[0] * b[1] + a[1] * b[0]
    t2 = a[0] * b[2] + a[1] * b[1] + a[2] * b[0]
    t3 = a[0] * b[3] + a[1] * b[2] + a[2] * b[1] + a[3] * b[0]
    t4 = a[1] * b[3] + a[2] * b[2] + a[3] * b[1]
    t5 = a[2] * b[3] + a[3] * b[2]
    t6 = a[3] * b[3]
    return (t0 - t4 + t5, t1 - t4 + t6, t2 - t4, t3 - t4)


def z_conj(a: Cyc5) -> Cyc5:
    return (a[0] - a[1], -a[1], a[3] - a[1], a[2] - a[1])


def z_scale(s: int, a: Cyc5) -> Cyc5:
    return (s * a[0], s * a[1], s * a[2], s * a[3])


def mat5_mul(a: Mat5, b: Mat5) -> Mat5:
    out: Mat5 = [[Z0 for _ in range(5)] for _ in range(5)]
    for i in range(5):
        for j in range(5):
            acc = Z0
            for k in range(5):
                if a[i][k] != Z0 and b[k][j] != Z0:
                    acc = z_add(acc, z_mul(a[i][k], b[k][j]))
            out[i][j] = acc
    return out


def mat5_dag(a: Mat5) -> Mat5:
    return [[z_conj(a[j][i]) for j in range(5)] for i in range(5)]


def weyl_mat(a: int, b: int, t: int) -> Mat5:
    m_mat: Mat5 = [[Z0 for _ in range(5)] for _ in range(5)]
    for j in range(5):
        m_mat[(j + a) % 5][j] = z_pow(t + b * j)
    return m_mat


def main() -> int:
    check_ast_hygiene(pathlib.Path(__file__).resolve())
    failures: List[str] = []

    # Fault 1: Retaining full U_25 fails generator exchange S
    ident: Mat2 = (1, 0, 0, 1)
    u25: Mat2 = (1, 1, 0, 1)
    v25: Mat2 = (1, 0, 5, 1)
    vi25 = mi(v25, 25)
    su = vi25
    sv = mm(vi25, mm(u25, v25, 25), 25)
    v5 = ident
    sv5 = ident
    for _ in range(5):
        v5 = mm(v5, v25, 25)
        sv5 = mm(sv5, sv, 25)
    img: Dict[Mat2, Mat2] = {ident: ident}
    q: deque[Mat2] = deque([ident])
    while q:
        g = q.popleft()
        sg = img[g]
        for x, sx in ((u25, su), (v25, sv)):
            gx = mm(g, x, 25)
            if gx not in img:
                img[gx] = mm(sg, sx, 25)
                q.append(gx)
    defects = {
        mm(mm(sg, sx, 25), mi(img[mm(g, x, 25)], 25), 25)
        for g, sg in img.items()
        for x, sx in ((u25, su), (v25, sv))
    }
    defects.discard(ident)
    if v5 == ident and sv5 != ident and len(defects) == 4:
        failures.append("FAULT1_DETECTED: keeping full U_25 fails exchange S (v^5=I while S(v^5)=u^5!=I, 4 defects)")

    # Fault 2: Projecting 25 lifts to directions mod 25 destroys all 300000 order displacements
    lifts = [((1 + 5 * z) % 25, (5 * y) % 25) for y in range(5) for z in range(5)]
    reps: Dict[Tuple[int, int, int], Mat2] = {}
    for g in img:
        key = (g[1] % 5, (g[2] // 5) % 5, ((g[0] - 1) // 5) % 5)
        if key not in reps:
            reps[key] = g
    rep_vals = list(reps.values())
    moved_vec = 0
    moved_dir = 0
    for g in rep_vals:
        for h in rep_vals:
            gh = mm(g, h, 25)
            hg = mm(h, g, 25)
            for pt in lifts:
                v1 = act_vec(gh, pt, 25)
                v2 = act_vec(hg, pt, 25)
                if v1 != v2:
                    moved_vec += 1
                d1 = (v1[1] * pow(v1[0], -1, 25)) % 25
                d2 = (v2[1] * pow(v2[0], -1, 25)) % 25
                if d1 != d2:
                    moved_dir += 1
    if moved_vec == 300000 and moved_dir == 0:
        failures.append("FAULT2_DETECTED: projecting lifts to directions loses all 300000 order displacements")

    # Fault 3: Bare Weyl pair (Z, X) fails exact F and Q gate intertwining in M_5(Z[zeta_5])
    f0 = [[z_scale(-1, z_pow(i * j)) for j in range(5)] for i in range(5)]
    f0d = mat5_dag(f0)
    qmat = [[z_pow(2 * i * i) if i == j else Z0 for j in range(5)] for i in range(5)]
    qd = mat5_dag(qmat)
    z_m = weyl_mat(0, 1, 0)
    x_m = weyl_mat(1, 0, 0)
    z_inv = weyl_mat(0, 4, 0)
    x_inv = weyl_mat(4, 0, 0)
    lhs_f = mat5_mul(mat5_mul(f0, x_m), f0d)
    rhs_f_base = mat5_mul(mat5_mul(x_inv, z_m), x_m)
    rhs_f = [[z_scale(5, rhs_f_base[i][j]) for j in range(5)] for i in range(5)]
    lhs_q = mat5_mul(mat5_mul(qmat, x_m), qd)
    rhs_q = mat5_mul(z_inv, x_m)
    if lhs_f != rhs_f and lhs_q != rhs_q:
        failures.append("FAULT3_DETECTED: bare Weyl pair (Z, X) fails both exact F and Q gate equations")

    for msg in failures:
        print(msg)
    return 1 if len(failures) == 3 else 2


if __name__ == "__main__":
    sys.exit(main())
