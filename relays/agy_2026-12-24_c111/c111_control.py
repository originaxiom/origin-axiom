#!/usr/bin/env python3
"""Standalone 3-Fault Failing Control for Card AGY-C111 (M51 Shared Q_216 Construction; 0 of 19).

Pure-stdlib 3-fault negative control (0 AST float/complex/lambda literals, exits 1 with 0 stderr
under -B and -I -B):
1. Fault 1 (Collinear A_243 / K_27 Generators):
   Attempts to span A_243 / K_27 ~= Z_3 x Z_3 using (K_p, K_cusp^3) instead of (K_p, L^12).
   Because K_cusp^3 == K_p^(-1) mod K_27, the generated subgroup mod K_27 collapses from order 9
   to order 3.
2. Fault 2 (Flat Stabilizer m = 0 Collapses K_skew):
   Evaluates Y_1 = W_+^(C) + K_cusp^(C), Y_2 = W_-^(C) + K_cusp^(C), H_a = Y_a Y_a^dag, and
   K_skew = (2 omega + 1)[H_1, H_2] on the flat block B_{0, 0} (m = 0, c_2 = 0): K_skew vanishes
   identically (tr(K_skew^3) = 0 != -3^12).
3. Fault 3 (Inactive Curved Block m = 1, c_2 = 0 Collapses Net Cubic Trace):
   Evaluates the same operators on the [24, 24, 24] curved block B_{1, 0} (m + c_2 == 1 != 0 mod 3)
   instead of active B_{0, 1}^act = B_{1, 2}: q = 1 and q = 2 carry cancelling cubic traces summing
   to 0 instead of -3^12 = -531441.
"""

import ast
from collections import deque
import pathlib
import sys


def _verify_ast():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Forbidden float/complex literal in c111_control.py")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Forbidden lambda in c111_control.py")


def _comp(p, q):
    return tuple(p[x] for x in q)


def _invp(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


def _ppow(p, e):
    if e < 0:
        p, e = _invp(p), -e
    r = tuple(range(len(p)))
    b = p
    while e:
        if e & 1:
            r = _comp(r, b)
        b = _comp(b, b)
        e >>= 1
    return r


def _comm(a, b):
    return _comp(a, _comp(b, _comp(_invp(a), _invp(b))))


def _orbit(mod):
    seed = (3 % mod, 3 % mod, 3 % mod)
    pts = [seed]
    idx = {seed: 0}
    dq = deque([seed])
    while dq:
        x, y, z = dq.popleft()
        for nx in (
            (x, z, (x * z - y) % mod),
            (z, y, (y * z - x) % mod),
            (x, (x * y - z) % mod, y),
            ((x * y - z) % mod, y, x),
        ):
            if nx not in idx:
                idx[nx] = len(pts)
                pts.append(nx)
                dq.append(nx)
    L = tuple(idx[(x, z, (x * z - y) % mod)] for (x, y, z) in pts)
    R = tuple(idx[(z, y, (y * z - x) % mod)] for (x, y, z) in pts)
    C = tuple(idx[(y, z, x)] for (x, y, z) in pts)
    return pts, idx, L, R, _invp(L), _invp(R), C, _invp(C)


def _e_add(X, Y):
    n = len(X[0])
    return (
        [[X[0][i][j] + Y[0][i][j] for j in range(n)] for i in range(n)],
        [[X[1][i][j] + Y[1][i][j] for j in range(n)] for i in range(n)],
    )


def _e_sub(X, Y):
    n = len(X[0])
    return (
        [[X[0][i][j] - Y[0][i][j] for j in range(n)] for i in range(n)],
        [[X[1][i][j] - Y[1][i][j] for j in range(n)] for i in range(n)],
    )


def _e_mul(X, Y):
    A1, B1 = X
    A2, B2 = Y
    n = len(A1)
    A = [[0] * n for _ in range(n)]
    B = [[0] * n for _ in range(n)]
    for i in range(n):
        a1i, b1i, ai, bi = A1[i], B1[i], A[i], B[i]
        for k in range(n):
            a1, b1 = a1i[k], b1i[k]
            if a1 == 0 and b1 == 0:
                continue
            a2k, b2k = A2[k], B2[k]
            for j in range(n):
                a2, b2 = a2k[j], b2k[j]
                if a2 == 0 and b2 == 0:
                    continue
                ai[j] += a1 * a2 - b1 * b2
                bi[j] += a1 * b2 + b1 * a2 - b1 * b2
    return (A, B)


def _e_dag(X):
    n = len(X[0])
    return (
        [[X[0][j][i] - X[1][j][i] for j in range(n)] for i in range(n)],
        [[-X[1][j][i] for j in range(n)] for i in range(n)],
    )


def _e_2w1(X):
    n = len(X[0])
    return (
        [[X[0][i][j] - 2 * X[1][i][j] for j in range(n)] for i in range(n)],
        [[2 * X[0][i][j] - X[1][i][j] for j in range(n)] for i in range(n)],
    )


def _e_tr(X):
    n = len(X[0])
    return (sum(X[0][i][i] for i in range(n)), sum(X[1][i][i] for i in range(n)))


def main():
    _verify_ast()
    pts3, idx3, L3, R3, Li3, Ri3, C3, _ = _orbit(27)
    pts5, idx5, L5, R5, Li5, Ri5, C5, Ci5 = _orbit(243)
    i0, i1 = idx5[(3, 3, 3)], idx5[(3, 3, 6)]
    id5 = tuple(range(len(pts5)))
    Kc5 = _comm(Ri5, Li5)
    Kp5 = _comp(_ppow(Kc5, -3), _ppow(_comp(_ppow(L5, 4), _ppow(R5, -4)), 9))
    g2_5 = _ppow(L5, 12)

    P3 = {"L": L3, "R": R3, "Linv": Li3, "Rinv": Ri3}
    P5 = {"L": L5, "R": R5, "Linv": Li5, "Rinv": Ri5}
    inv_m = {"L": "Linv", "Linv": "L", "R": "Rinv", "Rinv": "R"}
    id3 = tuple(range(len(pts3)))
    w3 = {id3: ()}
    dq = deque([id3])
    sws = []
    while dq:
        u = dq.popleft()
        wu = w3[u]
        for k in ("L", "R", "Linv", "Rinv"):
            v = _comp(P3[k], u)
            if v not in w3:
                w3[v] = wu + (k,)
                dq.append(v)
            else:
                sws.append(wu + (k,) + tuple(inv_m[x] for x in reversed(w3[v])))

    def ev_pts(w, bp):
        c = list(bp)
        for k in w:
            pk = P5[k]
            c = [pk[x] for x in c]
        return tuple(c)

    def ev_full(w):
        r = id5
        for k in w:
            r = _comp(P5[k], r)
        return r

    Ap = {(i0, i1): ()}
    Awg = []
    for sw in sws:
        p2 = ev_pts(sw, (i0, i1))
        if p2 not in Ap:
            Awg.append(sw)
            dq = deque(list(Ap.items()))
            while dq:
                pu, wu = dq.popleft()
                for gw in Awg:
                    pv = ev_pts(gw, pu)
                    if pv not in Ap:
                        Ap[pv] = wu + gw
                        dq.append((pv, wu + gw))
    A5_gens = [ev_full(w) for w in Awg]
    K27 = {id5}
    dq = deque([id5])
    cgens = [_comm(C5, g) for g in A5_gens]
    while dq:
        u = dq.popleft()
        for cg in cgens:
            v = _comp(cg, u)
            if v not in K27:
                K27.add(v)
                dq.append(v)

    # Fault 1: subgroup <K27, Kp, Kc^3> has order 81 (quotient order 3), not 243 (quotient order 9):
    sub_bad = {_comp(ke, _comp(_ppow(Kp5, a), _ppow(_ppow(Kc5, 3), b))) for ke in K27 for a in range(3) for b in range(3)}
    fault1 = (len(sub_bad) // len(K27) == 3)

    # Build lookup & transversal for Faults 2 and 3:
    ab_lk = {}
    for bp in range(3):
        for dp in range(3):
            for ap in range(3):
                base = _comp(_ppow(Kp5, bp), _comp(_ppow(g2_5, dp), _ppow(C5, ap)))
                for ke in K27:
                    tot = _comp(ke, base)
                    ab_lk[(tot[i0], tot[i1])] = (ap, bp, dp)

    i0_3 = idx3[(3, 3, 3)]
    proj5to3 = tuple(idx3[(x % 27, y % 27, z % 27)] for (x, y, z) in pts5)
    t3 = {i0_3: id5}
    dq = deque([i0_3])
    while dq:
        u3 = dq.popleft()
        pu = t3[u3]
        for k in ("L", "R", "Linv", "Rinv"):
            np_u = _comp(P5[k], pu)
            v3 = proj5to3[np_u[i0]]
            if v3 not in t3:
                t3[v3] = np_u
                dq.append(v3)
    t3_inv = {u3: _invp(pu) for u3, pu in t3.items()}
    X5 = _comp(C5, _comp(L5, Ci5))
    ops5 = {"L": L5, "R": R5, "Linv": Li5, "Rinv": Ri5, "X": X5, "Xinv": _invp(X5), "C": C5, "Kc": Kc5}

    def net_tr_kskew3(m_v, c2_v):
        M = {}
        for ok, gp in ops5.items():
            A = [[0] * 72 for _ in range(72)]
            B = [[0] * 72 for _ in range(72)]
            for uc in range(72):
                gt = _comp(gp, t3[uc])
                vr = proj5to3[gt[i0]]
                _, bp, dp = ab_lk[(_comp(t3_inv[vr], gt)[i0], _comp(t3_inv[vr], gt)[i1])]
                pw = (m_v * bp + c2_v * dp) % 3
                if pw == 0:
                    A[vr][uc] = 1
                elif pw == 1:
                    B[vr][uc] = 1
                else:
                    A[vr][uc] = -1
                    B[vr][uc] = -1
            M[ok] = (A, B)
        Cinv = _e_dag(M["C"])
        Wp = _e_add(M["L"], _e_add(M["X"], M["Rinv"]))
        Wm = _e_add(M["R"], _e_add(M["Linv"], M["Xinv"]))
        KcC = _e_add(M["Kc"], _e_add(_e_mul(M["C"], _e_mul(M["Kc"], Cinv)), _e_mul(Cinv, _e_mul(M["Kc"], M["C"]))))
        Y1, Y2 = _e_add(Wp, KcC), _e_add(Wm, KcC)
        H1, H2 = _e_mul(Y1, _e_dag(Y1)), _e_mul(Y2, _e_dag(Y2))
        Ksk = _e_2w1(_e_sub(_e_mul(H1, H2), _e_mul(H2, H1)))
        return Ksk, _e_tr(_e_mul(_e_mul(Ksk, Ksk), Ksk))

    K_flat, tr_flat = net_tr_kskew3(0, 0)
    _, tr_inact = net_tr_kskew3(1, 0)
    fault2 = (all(v == 0 for row in K_flat[0] for v in row) and all(v == 0 for row in K_flat[1] for v in row) and tr_flat == (0, 0))
    fault3 = (tr_inact == (0, 0))

    if fault1 and fault2 and fault3:
        print(
            "CONTROL_EXPECTED_COLLAPSE: (1) <Kp, Kc^3> mod K_27 collapses from order 9 to 3, "
            "(2) flat block B_{0,0} collapses K_skew to 0, and "
            "(3) inactive curved block B_{1,0} collapses net tr(K_skew^3) to 0 != -3^12 -> exiting 1"
        )
        return 1

    print("UNEXPECTED: controls did not trigger")
    return 0


if __name__ == "__main__":
    sys.exit(main())
