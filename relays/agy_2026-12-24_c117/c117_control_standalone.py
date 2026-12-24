#!/usr/bin/env python3
"""Standalone Failing Control for Card AGY-C122 (Refiles Q0273 / Q0104 E3; 0 of 19).

Self-contained (zero importlib / zero sibling imports; stdlib + sympy only):
1. Lowering the mod-243 new-fiber ceiling from 35 to 32 fails exact trace (32^32 < Delta_64 < 35^32).
2. Perturbing g_new(v) constant term 180361 -> 180360 collapses tau_+ nullity from 18 to 0 mod p_ctrl.
"""

import ast
import pathlib
import sys

import sympy as sp
from sympy.polys.domains import ZZ
from sympy.polys.matrices import DomainMatrix

G_NEW_V_COEFFS = [
    1, -63, 1809, -31359, 366453, -3053187, 18711432, -85809456,
    296843940, -775628381, 1524253446, -2231533503, 2396964081,
    -1846648809, 986438304, -346325130, 72709677, -7444224, 180361,
]


def _build_tau_blocks(N):
    def mL(v): return (v[0], v[2], (v[0] * v[2] - v[1]) % N)
    def mR(v): return (v[2], v[1], (v[1] * v[2] - v[0]) % N)
    def mLi(v): return (v[0], (v[0] * v[1] - v[2]) % N, v[1])
    def mRi(v): return ((v[0] * v[1] - v[2]) % N, v[1], v[0])
    def mC(v): return (v[1], v[2], v[0])
    def mCi(v): return (v[2], v[0], v[1])
    def mTau(v): return (v[1], v[0], v[2])

    s0 = (3 % N, 3 % N, 3 % N)
    seen, todo = {s0}, [s0]
    while todo:
        v = todo.pop()
        for fn in (mL, mR, mLi, mRi):
            u = fn(v)
            if u not in seen:
                seen.add(u)
                todo.append(u)
    pts = sorted(seen)
    moves = (
        mL, mR,
        lambda v: mC(mL(mCi(v))), lambda v: mC(mR(mCi(v))),
        lambda v: mCi(mL(mC(v))), lambda v: mCi(mR(mC(v))),
    )
    col = {s0: 0}
    dq = [s0]
    while dq:
        v = dq.pop()
        cv = col[v]
        for mv in moves:
            u = mv(v)
            if u not in col:
                col[u] = 1 - cv
                dq.append(u)
    p_pts = [v for v in pts if col[v] == 0]
    m_pts = [v for v in pts if col[v] == 1]

    def c_reps(lst):
        mp_o, reps = {}, []
        for v in lst:
            if v in mp_o:
                continue
            oid = len(reps)
            reps.append(v)
            u = v
            for _ in range(3):
                if u not in mp_o:
                    mp_o[u] = oid
                u = mC(u)
        return mp_o, reps

    p_map, p_reps = c_reps(p_pts)
    m_map, m_reps = c_reps(m_pts)
    B_mp = [[ZZ(0)] * len(p_reps) for _ in range(len(m_reps))]
    for j, v in enumerate(p_reps):
        for mv in moves:
            B_mp[m_map[mv(v)]][j] += ZZ(1)
    B_pm = [[ZZ(0)] * len(m_reps) for _ in range(len(p_reps))]
    for j, v in enumerate(m_reps):
        for mv in moves:
            B_pm[p_map[mv(v)]][j] += ZZ(1)
    S_dm = DomainMatrix(B_mp, (len(m_reps), len(p_reps)), ZZ) * DomainMatrix(B_pm, (len(p_reps), len(m_reps)), ZZ)
    tau_m = [m_map[mTau(v)] for v in m_reps]
    fixed_t, pairs_t = [], []
    vis_t = set()
    for i in range(len(m_reps)):
        if i in vis_t:
            continue
        ti = tau_m[i]
        if ti == i:
            fixed_t.append(i)
            vis_t.add(i)
        else:
            pairs_t.append((i, ti))
            vis_t.add(i)
            vis_t.add(ti)
    S_l = S_dm.to_list()
    d_plus = len(fixed_t) + len(pairs_t)
    d_minus = len(pairs_t)
    Sp_rows = [[ZZ(0)] * d_plus for _ in range(d_plus)]
    for ri, r_idx in enumerate(fixed_t):
        for ci, c_idx in enumerate(fixed_t):
            Sp_rows[ri][ci] = S_l[r_idx][c_idx]
        for ci, (a, b) in enumerate(pairs_t):
            Sp_rows[ri][len(fixed_t) + ci] = S_l[r_idx][a] + S_l[r_idx][b]
    for ri, (ra, rb) in enumerate(pairs_t):
        for ci, c_idx in enumerate(fixed_t):
            Sp_rows[len(fixed_t) + ri][ci] = S_l[ra][c_idx]
        for ci, (ca, cb) in enumerate(pairs_t):
            Sp_rows[len(fixed_t) + ri][len(fixed_t) + ci] = S_l[ra][ca] + S_l[ra][cb]
    Sm_rows = [
        [S_l[ra][ca] - S_l[ra][cb] for (ca, cb) in pairs_t]
        for (ra, rb) in pairs_t
    ]
    return DomainMatrix(Sp_rows, (d_plus, d_plus), ZZ), DomainMatrix(Sm_rows, (d_minus, d_minus), ZZ)


def _tr32(M):
    M2 = M * M
    M4 = M2 * M2
    M8 = M4 * M4
    M16 = M8 * M8
    L = M16.to_list()
    n = len(L)
    return int(sum(L[i][j] * L[j][i] for i in range(n) for j in range(n)))


def _poly_eval_bsgs(M_dm, desc):
    n = M_dm.shape[0]
    Id = DomainMatrix.eye(n, ZZ)
    M2 = M_dm * M_dm
    M3 = M2 * M_dm
    M4 = M2 * M2
    babies = [Id, M_dm, M2, M3]
    c_asc = list(reversed(desc))
    d = len(c_asc) - 1
    blks = []
    for si in range(0, d + 1, 4):
        b = DomainMatrix.zeros((n, n), ZZ)
        for ri in range(min(4, d + 1 - si)):
            if c_asc[si + ri]:
                b = b + babies[ri] * ZZ(c_asc[si + ri])
        blks.append(b)
    acc = blks[-1]
    for b in reversed(blks[:-1]):
        acc = acc * M4 + b
    return acc


def _nullity_mod_p(A_int, p_mod):
    n = len(A_int)
    A = [[x % p_mod for x in row] for row in A_int]
    r_p = 0
    for col in range(n):
        if r_p >= n:
            break
        pv = next((i for i in range(r_p, n) if A[i][col]), -1)
        if pv == -1:
            continue
        if pv != r_p:
            A[r_p], A[pv] = A[pv], A[r_p]
        inv_v = pow(A[r_p][col], p_mod - 2, p_mod)
        rr = A[r_p]
        for j in range(col + 1, n):
            rr[j] = (rr[j] * inv_v) % p_mod
        for i in range(r_p + 1, n):
            aic = A[i][col]
            if aic:
                ri = A[i]
                for j in range(col + 1, n):
                    ri[j] = (ri[j] - aic * rr[j]) % p_mod
        r_p += 1
    return n - r_p


def main():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)):
            raise AssertionError("Float literal forbidden")

    Sp81, Sm81 = _build_tau_blocks(81)
    Sp243, Sm243 = _build_tau_blocks(243)
    d32 = (_tr32(Sp243) + _tr32(Sm243)) - (_tr32(Sp81) + _tr32(Sm81))
    fault1 = (d32 > (32 ** 32)) and (d32 < (35 ** 32))

    g_pert = list(G_NEW_V_COEFFS)
    g_pert[-1] -= 1
    deg_g = len(g_pert) - 1
    u_pert = [g_pert[i] * (4 ** i) for i in range(deg_g + 1)]
    p_ctrl = int(sp.nextprime(1 << 29))
    Fp_list = [[int(x) for x in row] for row in _poly_eval_bsgs(Sp243, u_pert).to_list()]
    nul_pert = _nullity_mod_p(Fp_list, p_ctrl)
    fault2 = (nul_pert == 0)

    if fault1 and fault2:
        print(
            "CONTROL_EXPECTED_COLLAPSE: ceiling 35->32 fails exact trace (32^32 < Delta_64 < 35^32) "
            f"and perturbing 180361->180360 collapses tau_+ nullity to {nul_pert} (!=18) -> exiting 1"
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
