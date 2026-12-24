#!/usr/bin/env python3
"""Standalone Failing Control for Card AGY-C123 (Refiles Q0274 / Q0104 E1; 0 of 19).

Self-contained (zero importlib / zero sibling imports; stdlib + sympy only):
Computes exact Z[x] characteristic polynomials of W_6|_{H_0} (dim 26) and W_6|_{H_1}
(dim 23) on the 72-point orbit of (3, 3, 3) mod 27 via exact multi-prime CRT Hessenberg
and confirms h(x) = x(x^2 - 9) S(x) holds while replacing x^2 - 9 by x^2 - 4 fails
(Category (a) drops to strict Category (b)), exiting 1 cleanly with no traceback.
"""

import ast
import pathlib
import sys

import sympy as sp


def _hessenberg_cp_mod_p(M_raw, p_mod):
    n = len(M_raw)
    A = [[x % p_mod for x in row] for row in M_raw]
    for k in range(n - 2):
        piv = -1
        for i in range(k + 1, n):
            if A[i][k]:
                piv = i
                break
        if piv == -1:
            continue
        if piv != k + 1:
            A[k + 1], A[piv] = A[piv], A[k + 1]
            for row in A:
                row[k + 1], row[piv] = row[piv], row[k + 1]
        inv_p = pow(A[k + 1][k], p_mod - 2, p_mod)
        for i in range(k + 2, n):
            if A[i][k]:
                f = (A[i][k] * inv_p) % p_mod
                A[i][k] = 0
                for j in range(k + 1, n):
                    A[i][j] = (A[i][j] - f * A[k + 1][j]) % p_mod
                for r in range(n):
                    A[r][k + 1] = (A[r][k + 1] + f * A[r][i]) % p_mod
    dp = [[1]]
    for k in range(n):
        prev = dp[k]
        cur = [0] * (k + 2)
        akk = A[k][k]
        for idx, c in enumerate(prev):
            cur[idx + 1] = (cur[idx + 1] + c) % p_mod
            cur[idx] = (cur[idx] - akk * c) % p_mod
        prod_sub = 1
        for i in range(k - 1, -1, -1):
            prod_sub = (prod_sub * A[i + 1][i]) % p_mod
            if prod_sub == 0:
                break
            a_ik = A[i][k]
            if a_ik:
                term = (prod_sub * a_ik) % p_mod
                sub = dp[i]
                for idx, c in enumerate(sub):
                    cur[idx] = (cur[idx] - term * c) % p_mod
        dp.append(cur)
    return list(reversed(dp[n]))


def main():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float literal forbidden")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Lambda literal forbidden")

    N = 27
    def step_L(v): return (v[0], v[2], (v[0] * v[2] - v[1]) % N)
    def step_R(v): return (v[2], v[1], (v[1] * v[2] - v[0]) % N)
    def step_Li(v): return (v[0], (v[0] * v[1] - v[2]) % N, v[1])
    def step_Ri(v): return ((v[0] * v[1] - v[2]) % N, v[1], v[0])
    def rot_C(v): return (v[1], v[2], v[0])
    def rot_Ci(v): return (v[2], v[0], v[1])

    s0 = (3, 3, 3)
    seen, todo = {s0}, [s0]
    while todo:
        v = todo.pop()
        for fn in (step_L, step_R, step_Li, step_Ri):
            u = fn(v)
            if u not in seen:
                seen.add(u)
                todo.append(u)
    pts = sorted(seen)
    idx = {v: i for i, v in enumerate(pts)}
    adj = []
    for v in pts:
        mvs = (
            step_L(v), step_R(v),
            rot_C(step_L(rot_Ci(v))), rot_C(step_R(rot_Ci(v))),
            rot_Ci(step_L(rot_C(v))), rot_Ci(step_R(rot_C(v))),
        )
        adj.append(tuple(idx[u] for u in mvs))
    cp = [idx[rot_C(v)] for v in pts]

    vis = [False] * len(pts)
    fixed, orbs3, orb_map = [], [], {}
    for i in range(len(pts)):
        if vis[i]:
            continue
        if cp[i] == i:
            vis[i] = True
            orb_map[i] = (len(fixed), -1)
            fixed.append(i)
        else:
            oid = len(orbs3)
            u = i
            for j in range(3):
                vis[u] = True
                orb_map[u] = (oid, j)
                u = cp[u]
            orbs3.append(i)
    d0, d1 = len(fixed) + len(orbs3), len(orbs3)
    M0 = [[0] * d0 for _ in range(d0)]
    for col, u in enumerate(fixed + orbs3):
        for mv in adj[u]:
            oid, j = orb_map[mv]
            M0[oid if j == -1 else (len(fixed) + oid)][col] += 1

    # Reconstruct exact Z[x] charpolys p_neu(x) and S(x) via multi-prime CRT above 2 * 12^d0:
    bnd = 2 * (12 ** d0) + 1
    M_pr, c0, c1 = 1, None, None
    p_cur = (1 << 61)
    while M_pr <= bnd:
        p_cur = int(sp.nextprime(p_cur))
        while p_cur % 3 != 1:
            p_cur = int(sp.nextprime(p_cur))
        g_p = 2
        while pow(g_p, (p_cur - 1) // 3, p_cur) == 1:
            g_p += 1
        w_p = pow(g_p, (p_cur - 1) // 3, p_cur)
        pw = (1, w_p, (-1 - w_p) % p_cur)
        M1 = [[0] * d1 for _ in range(d1)]
        for col, u0 in enumerate(orbs3):
            u = u0
            for j in range(3):
                ph = pw[(3 - j) % 3]
                for mv in adj[u]:
                    oid, jm = orb_map[mv]
                    if jm == 0:
                        M1[oid][col] = (M1[oid][col] + ph) % p_cur
                u = cp[u]
        cp0_p = _hessenberg_cp_mod_p(M0, p_cur)
        cp1_p = _hessenberg_cp_mod_p(M1, p_cur)
        if c0 is None:
            c0, c1, M_pr = cp0_p[:], cp1_p[:], p_cur
        else:
            inv_m = pow(M_pr, p_cur - 2, p_cur)
            for k in range(d0 + 1):
                c0[k] += (((cp0_p[k] - c0[k]) % p_cur) * inv_m % p_cur) * M_pr
            for k in range(d1 + 1):
                c1[k] += (((cp1_p[k] - c1[k]) % p_cur) * inv_m % p_cur) * M_pr
            M_pr *= p_cur

    half = M_pr // 2
    p_neu = [c - M_pr if c > half else c for c in c0]
    s_zz = [c - M_pr if c > half else c for c in c1]
    h_zz = [ck // (1 << k) for k, ck in enumerate(p_neu)]
    x_s = sp.Symbol("x")
    hp = sp.Poly(h_zz, x_s, domain="ZZ")
    sp_p = sp.Poly(s_zz, x_s, domain="ZZ")
    true_cat_a = (hp == sp.Poly([1, 0, -9, 0], x_s, domain="ZZ") * sp_p)
    pert_cat_a = (hp == sp.Poly([1, 0, -4, 0], x_s, domain="ZZ") * sp_p)
    if true_cat_a and (not pert_cat_a):
        print(
            "CONTROL FAILS: as it must, on (3, 3, 3) mod 27 exact Z[x] holds for x^2 - 9 "
            "but fails for perturbed x^2 - 4 (Category (a) drops to 'b') -> exiting 1"
        )
        return 1
    print("CONTROL DID NOT FAIL")
    return 0


if __name__ == "__main__":
    sys.exit(main())
