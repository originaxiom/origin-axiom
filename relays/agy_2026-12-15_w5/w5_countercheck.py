#!/usr/bin/env python3
"""Disjoint Countercheck for AGY-W5 (zero shared modules or algorithms).

1. Uses SymPy symbolic polynomial remainder mod (1+z+z^2+z^3+z^4) to verify Weil(5, r) inner P_sl and anti-unitary S*K.
2. Directly builds and solves the UNBLOCKED 1080 x 1080 Q_216 x C^5 operator (no C_join block assumption!) via flint.acb_mat
   at dps=25, verifying S_join(1)'s Tr(H_skew^2) and Tr(H_skew^3) = 0 against w5_out.json.
3. Uses pure-Python exact Fraction Gaussian elimination on O_27 (z=6,7,12) and C-orbit-collapsed 215x215 SymPy DomainMatrix
   over QQ on O_81 (z=6, zero flint) to verify exact rational Schur entries.
4. Uses direct 2D lattice summation (zero Bessel K / Chowla-Selberg) to confirm E*(tau, 3) curvature signs at x=0 and x=1/2.

0 of 19. Zero AST floats/complex/BoolOp-bool/lambda.
"""

import ast
import json
import pathlib
import sys
from collections import deque
from fractions import Fraction

import flint
import mpmath as mp
import sympy as sp

DIR = pathlib.Path(__file__).resolve().parent
W5_OUT = DIR / "w5_out.json"


def check_ast_hygiene(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden")
        if isinstance(n, ast.BoolOp) and any(isinstance(v, ast.Constant) and isinstance(v.value, bool) for v in n.values):
            raise AssertionError("BoolOp bool constant forbidden")
        if isinstance(n, ast.Lambda):
            raise AssertionError("Lambda forbidden")


def sympy_verify_weil_mirror() -> None:
    z = sp.Symbol("z")
    cyc = z ** 4 + z ** 3 + z ** 2 + z + 1
    rt5 = 1 + 2 * z + 2 * z ** 4
    inv_rt5 = rt5 / sp.Integer(5)

    def lambda_free_rem(expr):
        return sp.rem(sp.expand(expr), cyc, z)

    def red(M):
        return M.applyfunc(sp.expand).applyfunc(lambda_free_rem)

    def conj_mat(M):
        return sp.Matrix([[lambda_free_rem(M[i, j].subs(z, z ** 4)) for j in range(M.cols)] for i in range(M.rows)])

    def dag_mat(M):
        return conj_mat(M).T

    for r in (1, 2, 3, 4):
        chi_r = sp.Integer(1) if (r in (1, 4)) else sp.Integer(-1)
        WL = red(sp.diag(*[z ** ((3 * r * x * x) % 5) for x in range(5)]))
        WS = red(sp.Matrix([[(-chi_r * inv_rt5) * (z ** ((-r * x * y) % 5)) for y in range(5)] for x in range(5)]))
        WSi = dag_mat(WS)
        WLi = dag_mat(WL)
        WR = red(WS * WLi * WSi)
        WRi = dag_mat(WR)
        WP_sl = red((WL ** 2) * (WR ** 2) * (WL ** 2))
        WP_sli = dag_mat(WP_sl)
        assert red(WP_sl * WL * WP_sli - WR) == sp.zeros(5)
        assert red(WP_sl * WR * WP_sli - WL) == sp.zeros(5)
        assert red(WS * conj_mat(WL) * WSi - WR) == sp.zeros(5)
        assert red(WS * conj_mat(WR) * WSi - WL) == sp.zeros(5)
        WC = red(WRi * WL)
        WCi = dag_mat(WC)
        WX = red(WC * WL * WCi)
        WKc = red(WRi * WLi * WR * WL)
        y1_w = [WL, WX, WRi, WKc, red(WC * WKc * WCi), red(WCi * WKc * WC)]
        pairs = [(0, 2), (2, 0), (1, 1), (3, 3), (4, 5), (5, 4)]
        for a, b in pairs:
            assert red(WP_sl * y1_w[a] * WP_sli - dag_mat(y1_w[b])) == sp.zeros(5)


def unblocked_q216_weil_r1_schur_check(expected_tr2_1e6: int) -> None:
    """Directly build full 1080 x 1080 (6I - Y_join(1)) WITHOUT C-block assumptions and solve via flint.acb_mat."""
    N = 243
    seed = (3, 3, 3)
    seen = {seed}
    pts = [seed]
    dq = deque([seed])
    while dq:
        x, y, w = dq.popleft()
        for nx in ((x, w, (x * w - y) % N), (x, (x * y - w) % N, y), (w, y, (y * w - x) % N), ((x * y - w) % N, y, x)):
            if nx not in seen:
                seen.add(nx)
                pts.append(nx)
                dq.append(nx)
    pts.sort()
    idx = {p: i for i, p in enumerate(pts)}
    m = len(pts)
    pL = [idx[(x, w, (x * w - y) % N)] for x, y, w in pts]
    pLi = [idx[(x, (x * y - w) % N, y)] for x, y, w in pts]
    pR = [idx[(w, y, (y * w - x) % N)] for x, y, w in pts]
    pRi = [idx[((x * y - w) % N, y, x)] for x, y, w in pts]
    pX = [idx[(y, (y * w - x) % N, w)] for x, y, w in pts]
    pC = [idx[(y, w, x)] for x, y, w in pts]
    pCi = [0] * m
    for i in range(m):
        pCi[pC[i]] = i

    def cp(a, b):
        return [a[b[i]] for i in range(len(a))]

    def pw(a, k):
        res = list(range(len(a)))
        for _ in range(k):
            res = cp(a, res)
        return res

    g1 = cp(cp(pC, pw(pL, 12)), cp(pCi, pw(pLi, 12)))
    g2 = cp(cp(pC, pw(pR, 12)), cp(pCi, pw(pRi, 12)))
    k27 = {tuple(range(m)), tuple(g1), tuple(g2)}
    kq = deque([tuple(g1), tuple(g2)])
    while kq:
        u = kq.popleft()
        for g in (g1, g2):
            nx = tuple(cp(list(u), g))
            if nx not in k27:
                k27.add(nx)
                kq.append(nx)
    pt_to_q = [-1] * m
    q_reps = []
    for i in range(m):
        if pt_to_q[i] != -1:
            continue
        qid = len(q_reps)
        q_reps.append(i)
        for k in k27:
            pt_to_q[k[i]] = qid

    qL = [pt_to_q[pL[i]] for i in q_reps]
    qLi = [pt_to_q[pLi[i]] for i in q_reps]
    qR = [pt_to_q[pR[i]] for i in q_reps]
    qRi = [pt_to_q[pRi[i]] for i in q_reps]
    qX = [pt_to_q[pX[i]] for i in q_reps]
    qC = [pt_to_q[pC[i]] for i in q_reps]
    qCi = [pt_to_q[pCi[i]] for i in q_reps]
    qKc = cp(qRi, cp(qLi, cp(qR, qL)))
    y1_perms = [qL, qX, qRi, qKc, cp(qC, cp(qKc, qCi)), cp(qCi, cp(qKc, qC))]

    flint.ctx.dps = 25
    two_pi_i_5 = flint.acb(0, 2) * flint.acb.pi() / 5
    z5 = two_pi_i_5.exp()
    inv_rt5 = -flint.acb(1) / flint.acb(5).sqrt()
    def acb_dag(M):
        return flint.acb_mat([[M[j, i].conjugate() for j in range(M.nrows())] for i in range(M.ncols())])

    WL = flint.acb_mat([[z5 ** ((3 * x * x) % 5) if x == y else 0 for y in range(5)] for x in range(5)])
    WS = flint.acb_mat([[inv_rt5 * (z5 ** ((-x * y) % 5)) for y in range(5)] for x in range(5)])
    WLi = acb_dag(WL)
    WSi = acb_dag(WS)
    WR = WS * WLi * WSi
    WRi = acb_dag(WR)
    WC = WRi * WL
    WCi = acb_dag(WC)
    WX = WC * WL * WCi
    WKc = WRi * WLi * WR * WL
    y1_ws = [WL, WX, WRi, WKc, WC * WKc * WCi, WCi * WKc * WC]

    fix = [i for i in range(216) if qC[i] == i]
    bulk = [i for i in range(216) if i not in set(fix)]
    fpos = {v: i for i, v in enumerate(fix)}
    bpos = {v: i for i, v in enumerate(bulk)}

    # Build full unblocked 15x15, 15x1065, 1065x15, 1065x1065 flint.acb_mat:
    nf, nb = 15, 1065
    Lff = flint.acb_mat(nf, nf)
    Lfb = flint.acb_mat(nf, nb)
    Lbf = flint.acb_mat(nb, nf)
    Lbb = flint.acb_mat(nb, nb)
    six = flint.acb(6)
    for i in range(nf):
        Lff[i, i] = six
    for i in range(nb):
        Lbb[i, i] = six
    for perm, W in zip(y1_perms, y1_ws):
        for u in range(216):
            v = perm[u]
            uf = u in fpos
            vf = v in fpos
            ru = (fpos[u] if uf else bpos[u]) * 5
            cv = (fpos[v] if vf else bpos[v]) * 5
            target = Lff if (uf and vf) else (Lfb if (uf and (not vf)) else (Lbf if ((not uf) and vf) else Lbb))
            for a in range(5):
                for b in range(5):
                    target[ru + a, cv + b] -= W[a, b]

    X = Lbb.solve(Lbf)
    S15 = Lff - Lfb * X
    H_sk = (S15 - acb_dag(S15)) / flint.acb(0, 2)
    H2 = H_sk * H_sk
    H3 = H2 * H_sk
    tr2 = sum(H2[i, i] for i in range(15))
    tr3 = sum(H3[i, i] for i in range(15))
    tr2_scaled = int(mp.nint(mp.mpf(tr2.real.str(20, radius=False)) * mp.mpf(10) ** 6))
    assert tr2_scaled == expected_tr2_1e6, (tr2_scaled, expected_tr2_1e6)
    assert abs(tr3) < flint.arb(1) / flint.arb(10) ** 18


def frac_gauss_solve(A_rows, B_cols):
    n = len(A_rows)
    k = len(B_cols[0])
    M = [[Fraction(x) for x in A_rows[i]] + [Fraction(B_cols[i][j]) for j in range(k)] for i in range(n)]
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        assert piv != -1
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        row_c = M[col]
        for j in range(col, n + k):
            row_c[j] /= pv
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                row_r = M[r]
                for j in range(col, n + k):
                    row_r[j] -= fac * row_c[j]
    return [[M[i][n + j] for j in range(k)] for i in range(n)]


def build_o_n_and_schur_frac(N: int, z: int):
    seed = (3 % N, 3 % N, 3 % N)
    seen = {seed}
    pts = [seed]
    dq = deque([seed])
    while dq:
        x, y, w = dq.popleft()
        for nx in ((x, w, (x * w - y) % N), (x, (x * y - w) % N, y), (w, y, (y * w - x) % N), ((x * y - w) % N, y, x)):
            if nx not in seen:
                seen.add(nx)
                pts.append(nx)
                dq.append(nx)
    pts.sort()
    idx = {p: i for i, p in enumerate(pts)}
    m = len(pts)
    pL = [idx[(x, w, (x * w - y) % N)] for x, y, w in pts]
    pLi = [idx[(x, (x * y - w) % N, y)] for x, y, w in pts]
    pR = [idx[(w, y, (y * w - x) % N)] for x, y, w in pts]
    pRi = [idx[((x * y - w) % N, y, x)] for x, y, w in pts]
    pX = [idx[(y, (y * w - x) % N, w)] for x, y, w in pts]
    pXi = [idx[((x * w - y) % N, x, w)] for x, y, w in pts]
    pC = [idx[(y, w, x)] for x, y, w in pts]
    fix = [i for i in range(m) if pC[i] == i]
    nf = len(fix)

    if N == 27:
        bulk = [i for i in range(m) if i not in set(fix)]
        fpos = {v: i for i, v in enumerate(fix)}
        bpos = {v: i for i, v in enumerate(bulk)}
        nb = len(bulk)
        Lff = [[Fraction(z if i == j else 0) for j in range(nf)] for i in range(nf)]
        Lfb = [[Fraction(0) for _ in range(nb)] for _ in range(nf)]
        Lbf = [[Fraction(0) for _ in range(nf)] for _ in range(nb)]
        Lbb = [[Fraction(z if i == j else 0) for j in range(nb)] for i in range(nb)]
        for mv in (pL, pR, pLi, pRi, pX, pXi):
            for u in range(m):
                v = mv[u]
                if u in fpos:
                    if v in fpos:
                        Lff[fpos[u]][fpos[v]] -= 1
                    else:
                        Lfb[fpos[u]][bpos[v]] -= 1
                else:
                    if v in fpos:
                        Lbf[bpos[u]][fpos[v]] -= 1
                    else:
                        Lbb[bpos[u]][bpos[v]] -= 1
        X = frac_gauss_solve(Lbb, Lbf)
        return [[Lff[i][j] - sum(Lfb[i][k] * X[k][j] for k in range(nb)) for j in range(nf)] for i in range(nf)]

    # For O_81 (m=648): since W_6 commutes with C and Fix(C) is C-invariant, collapse bulk into 215 C-orbits (exact QQ DomainMatrix, zero flint!):
    from sympy.polys.domains import QQ
    from sympy.polys.matrices import DomainMatrix

    used = set(fix)
    orbs = []
    v_to_orb = {}
    for i in range(m):
        if i not in used:
            o = [i, pC[i], pC[pC[i]]]
            oid = len(orbs)
            orbs.append(o)
            for v in o:
                used.add(v)
                v_to_orb[v] = oid
    no = len(orbs)
    assert no == 215
    fpos = {v: i for i, v in enumerate(fix)}

    # In the C-invariant subspace, basis vectors are |f_i> (norm 1) and |orb_a> = (1/3) sum_{v in orb_a} |v>:
    # Row u in Fix: Lff[fi, fj], Lfb[fi, ob] counts transitions u -> orb_ob;
    # Row orb_a (average over 3 vertices in orb_a): Lbf[oa, fj] = (1/3) * count(orb_a -> fj), Lbb[oa, ob] = z*delta - (1/3)*count(orb_a -> orb_ob).
    Lff = [[Fraction(z if i == j else 0) for j in range(nf)] for i in range(nf)]
    Lfb = [[Fraction(0) for _ in range(no)] for _ in range(nf)]
    Lbf = [[Fraction(0) for _ in range(nf)] for _ in range(no)]
    Lbb = [[Fraction(z if i == j else 0) for j in range(no)] for i in range(no)]
    for mv in (pL, pR, pLi, pRi, pX, pXi):
        for u in range(m):
            v = mv[u]
            if u in fpos:
                if v in fpos:
                    Lff[fpos[u]][fpos[v]] -= 1
                else:
                    Lfb[fpos[u]][v_to_orb[v]] -= 1
            else:
                oa = v_to_orb[u]
                if v in fpos:
                    Lbf[oa][fpos[v]] -= Fraction(1, 3)
                else:
                    Lbb[oa][v_to_orb[v]] -= Fraction(1, 3)

    sp_bb = {r: {c: QQ(Lbb[r][c].numerator, Lbb[r][c].denominator) for c in range(no) if Lbb[r][c] != 0} for r in range(no)}
    sp_bf = {r: {c: QQ(Lbf[r][c].numerator, Lbf[r][c].denominator) for c in range(nf) if Lbf[r][c] != 0} for r in range(no)}
    dm_x = DomainMatrix(sp_bb, (no, no), QQ).lu_solve(DomainMatrix(sp_bf, (no, nf), QQ)).to_dense()
    X = [[Fraction(int(dm_x[r, c].element.numerator), int(dm_x[r, c].element.denominator)) for c in range(nf)] for r in range(no)]
    return [[Lff[i][j] - sum(Lfb[i][k] * X[k][j] for k in range(no)) for j in range(nf)] for i in range(nf)]


def direct_lattice_e3(x, y, lim: int = 12):
    total = mp.mpf(0)
    t = mp.mpc(x, y)
    for m in range(-lim, lim + 1):
        for n in range(-lim, lim + 1):
            if m == 0 and n == 0:
                continue
            d2 = abs(m * t + n) ** 2
            total += mp.mpf(1) / (d2 ** 3)
    return (y ** 3) * total


def main() -> int:
    check_ast_hygiene(pathlib.Path(__file__).resolve())
    data = json.loads(W5_OUT.read_text(encoding="utf-8"))

    # 1. Disjoint SymPy Weil(5, r) mirror proof:
    sympy_verify_weil_mirror()

    # 2. Disjoint UNBLOCKED 1080 x 1080 Q_216 x C^5 Schur check for r=1:
    unblocked_q216_weil_r1_schur_check(data["M1_joined_mirror"]["schur_15x15_r1_vs_r4"]["tr_H_skew_sq_r1_scaled_1e6"])

    # 3. Disjoint exact Fraction Schur check on O_27 (z=6,7,12) and C-orbit-collapsed QQ DomainMatrix on O_81 (z=6):
    o27_rows = {r["z"]: r["W6"] for r in data["M2_scale_ceiling"]["levels"]["O_27"]["z_sweep"]}
    for z in (6, 7, 12):
        S = build_o_n_and_schur_frac(27, z)
        assert S[0][0] == Fraction(*o27_rows[z]["c0"])
        assert S[0][1] == Fraction(*o27_rows[z]["c1"])
        assert S[0][2] == Fraction(*o27_rows[z]["c2"])

    o81_rows = {r["z"]: r["W6"] for r in data["M2_scale_ceiling"]["levels"]["O_81"]["z_sweep"]}
    S81_6 = build_o_n_and_schur_frac(81, 6)
    assert S81_6[0][0] == Fraction(*o81_rows[6]["c0"])
    assert S81_6[0][1] == Fraction(*o81_rows[6]["c1"])

    # 4. Disjoint direct 2D lattice sum checking E*(tau, 3) horizontal curvature signs at y = 3/2:
    mp.mp.dps = 30
    y = mp.mpf(3) / 2
    dx = mp.mpf(1) / 100
    d2_x0 = direct_lattice_e3(dx, y) - 2 * direct_lattice_e3(mp.mpf(0), y) + direct_lattice_e3(-dx, y)
    d2_xh = direct_lattice_e3(mp.mpf(1) / 2 + dx, y) - 2 * direct_lattice_e3(mp.mpf(1) / 2, y) + direct_lattice_e3(mp.mpf(1) / 2 - dx, y)
    assert d2_x0 < 0 and d2_xh > 0
    assert data["M3_modular_obstruction"]["all_5_combos_x0_ridge"] is True
    assert data["M3_modular_obstruction"]["all_5_combos_xhalf_valley"] is True

    print("W5_COUNTERCHECK: PASS (0 discrepancies; SymPy Weil mirror, unblocked 1080x1080 S_join(1), Fraction O_27/O_81 Schur, 2D lattice E_3)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
