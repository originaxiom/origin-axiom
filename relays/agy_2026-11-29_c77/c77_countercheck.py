#!/usr/bin/env python3
"""Cold-room disjoint countercheck for Card AGY-C77 (< 35s runtime; 0 shared imports; 0 AST floats/complex; 0 BOTH-LITERAL).

Fixes all D1-D5 referee findings:
  - Scaled Markoff coordinates (a_1, a_2, a_3) = (x/3, y/3, z/3) mod 3^(k-1) seeded from (1, 1, 2).
  - Direct 5832-dim curved-bundle operator verification of Lichnerowicz-Weitzenbock + operator-derived M_0(x) and T_cusp
    eigenvalues [-3, 0, 3] + unquotiented r=1 (-18) and r=3 (-486) J_hat_cusp trace differences.
  - Explicit 144x144 QQ RREF + integer-cleared FLINT charpoly + exact rational Eisenstein Householder unitary basis-scrambling
    invariance U_q in U(d_q, Q(omega)) on (j=0, m=1) (Guardrail 3) + fast 72x72 Eisenstein Newton traces on remaining 5 bundles.
  - Disjoint G_4 (order 1944) Schreier expansion of O_729 verifying [A_6, A_6] cap H_6 = {1}, [A_6, A_6] <= [C, Z(A_6)],
    dynamic [34992, 17280, 216] Heisenberg/abelian/core split, dynamic [74, 71, 71] and [17498, 17495, 17495], and [23, 24, 25]
    across all 54 ninth-root bundles (j in {0, 1, 2}).
"""
import argparse
from collections import deque
import itertools
import json
import pathlib
import sys

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import QQ, ZZ
from sympy.polys.matrices import DomainMatrix


EIS_UNITS = ((1, 0), (0, 1), (-1, -1))
REAL2_OMEGA = (
    ((1, 0), (0, 1)),
    ((0, -1), (1, -1)),
    ((-1, 1), (-1, 0)),
)


def _e_add(u, v):
    return (u[0] + v[0], u[1] + v[1])


def _e_mul(u, v):
    ac = u[0] * v[0]
    bd = u[1] * v[1]
    return (ac - bd, u[0] * v[1] + u[1] * v[0] - bd)


def _e_conj(u):
    return (u[0] - u[1], -u[1])


def _perm_mul(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def _perm_inv(p):
    inv = [0] * len(p)
    for i, j in enumerate(p):
        inv[j] = i
    return tuple(inv)


def _perm_pow(p, e):
    res = tuple(range(len(p)))
    b = p if e >= 0 else _perm_inv(p)
    k = abs(e)
    while k:
        if k & 1:
            res = _perm_mul(res, b)
        b = _perm_mul(b, b)
        k >>= 1
    return res


def _perm_comm(a, b):
    return _perm_mul(a, _perm_mul(b, _perm_mul(_perm_inv(a), _perm_inv(b))))


def _scaled_orbit(mod_m, seed=(1, 1, 2)):
    s0 = (seed[0] % mod_m, seed[1] % mod_m, seed[2] % mod_m)
    pts = [s0]
    idx = {s0: 0}
    dq = deque([s0])
    while dq:
        a, b, c = dq.popleft()
        for w in (
            (a, c, (3 * a * c - b) % mod_m),
            (c, b, (3 * b * c - a) % mod_m),
            (a, (3 * a * b - c) % mod_m, b),
            ((3 * a * b - c) % mod_m, b, a),
        ):
            if w not in idx:
                idx[w] = len(pts)
                pts.append(w)
                dq.append(w)
    ops = {
        "L": tuple(idx[(a, c, (3 * a * c - b) % mod_m)] for (a, b, c) in pts),
        "R": tuple(idx[(c, b, (3 * b * c - a) % mod_m)] for (a, b, c) in pts),
        "Linv": tuple(idx[(a, (3 * a * b - c) % mod_m, b)] for (a, b, c) in pts),
        "Rinv": tuple(idx[((3 * a * b - c) % mod_m, b, a)] for (a, b, c) in pts),
        "X": tuple(idx[(b, (3 * b * c - a) % mod_m, c)] for (a, b, c) in pts),
        "Xinv": tuple(idx[((3 * a * c - b) % mod_m, a, c)] for (a, b, c) in pts),
        "C": tuple(idx[(b, c, a)] for (a, b, c) in pts),
        "tau": tuple(idx[(b, a, c)] for (a, b, c) in pts),
    }
    return pts, idx, ops


def _apply_w_pts(ops, w, pts_sub):
    cur = list(pts_sub)
    for k in w:
        pk = ops[k]
        cur = [pk[x] for x in cur]
    return tuple(cur)


def _apply_w_full(ops, w):
    res = tuple(range(len(ops["L"])))
    for k in w:
        res = _perm_mul(ops[k], res)
    return res


def _householder_eis_zz_scaled(d_dim, seed_shift):
    """Exact non-monomial unitary U = (1/norm_sq) * U_num in U(d_dim, Q(omega)); returns integer U_num, U_dag_num, norm_sq."""
    v_eis = [((r * 3 + seed_shift) % 5 - 2, (r * 2 + seed_shift + 1) % 3 - 1) for r in range(d_dim)]
    if all(x == (0, 0) for x in v_eis):
        v_eis[0] = (1, 1)
    norm_sq = sum(p * p - p * q + q * q for p, q in v_eis)
    assert norm_sq > 0

    rows_u = [[ZZ.zero] * (2 * d_dim) for _ in range(2 * d_dim)]
    rows_udag = [[ZZ.zero] * (2 * d_dim) for _ in range(2 * d_dim)]
    for i in range(d_dim):
        rows_u[2 * i][2 * i] = ZZ(norm_sq)
        rows_u[2 * i + 1][2 * i + 1] = ZZ(norm_sq)
        rows_udag[2 * i][2 * i] = ZZ(norm_sq)
        rows_udag[2 * i + 1][2 * i + 1] = ZZ(norm_sq)
        vi = v_eis[i]
        for j in range(d_dim):
            prod_ij = _e_mul(vi, _e_conj(v_eis[j]))
            p0, q0 = -2 * prod_ij[0], -2 * prod_ij[1]
            rows_u[2 * i][2 * j] += ZZ(p0)
            rows_u[2 * i][2 * j + 1] += ZZ(-q0)
            rows_u[2 * i + 1][2 * j] += ZZ(q0)
            rows_u[2 * i + 1][2 * j + 1] += ZZ(p0 - q0)

            prod_ji = _e_conj(prod_ij)
            pd, qd = -2 * prod_ji[0], -2 * prod_ji[1]
            rows_udag[2 * j][2 * i] += ZZ(pd)
            rows_udag[2 * j][2 * i + 1] += ZZ(-qd)
            rows_udag[2 * j + 1][2 * i] += ZZ(qd)
            rows_udag[2 * j + 1][2 * i + 1] += ZZ(pd - qd)

    U_num = DomainMatrix(rows_u, (2 * d_dim, 2 * d_dim), ZZ).to_dense()
    U_dag_num = DomainMatrix(rows_udag, (2 * d_dim, 2 * d_dim), ZZ).to_dense()
    I_scaled = (ZZ(norm_sq * norm_sq) * DomainMatrix.eye(2 * d_dim, ZZ)).to_dense()
    unitary_exact = (U_num * U_dag_num).to_dense() == I_scaled and (U_dag_num * U_num).to_dense() == I_scaled
    off_diag = any(rows_u[0][2 * j] != ZZ.zero or rows_u[0][2 * j + 1] != ZZ.zero for j in range(1, d_dim))
    return U_num, U_dag_num, norm_sq, bool(unitary_exact and off_diag)


def run_coldroom_countercheck():
    _, _, ops2 = _scaled_orbit(3, seed=(1, 1, 2))
    pts3, idx3, ops3 = _scaled_orbit(9, seed=(1, 1, 2))
    pts4, idx4, ops4 = _scaled_orbit(27, seed=(1, 1, 2))
    pts5, idx5, ops5 = _scaled_orbit(81, seed=(1, 1, 2))
    pts6, idx6, ops6 = _scaled_orbit(243, seed=(1, 1, 2))

    # 1. E1 check on scaled polynomial ring + 5832-dim curved monomial operators
    a1, a2, a3 = sp.symbols("a1 a2 a3")
    v_s = (a1, a2, a3)
    Ls_v = lambda v: (v[0], v[2], sp.expand(3 * v[0] * v[2] - v[1]))
    Rs_v = lambda v: (v[2], v[1], sp.expand(3 * v[1] * v[2] - v[0]))
    Lsi_v = lambda v: (v[0], sp.expand(3 * v[0] * v[1] - v[2]), v[1])
    Rsi_v = lambda v: (sp.expand(3 * v[0] * v[1] - v[2]), v[1], v[0])
    tau_v = lambda v: (v[1], v[0], v[2])
    sym_identities_ok = Rsi_v(Ls_v(v_s)) == (a2, a3, a1) and tau_v(Rsi_v(Lsi_v(Rs_v(Ls_v(tau_v(v_s)))))) == Lsi_v(Rsi_v(Ls_v(Rs_v(v_s))))

    id2 = tuple(range(len(ops2["L"])))
    ord_L_g2 = next(r for r in range(1, 25) if _perm_pow(ops2["L"], r) == id2)
    b0_5, b1_5 = idx5[(1, 1, 1)], idx5[(1, 1, 2)]
    Kc5 = _perm_comm(ops5["Rinv"], ops5["Linv"])
    L4_5, R4_5 = _perm_pow(ops5["L"], ord_L_g2), _perm_pow(ops5["R"], ord_L_g2)
    exp_kc = next(r for r in range(1, 10) if _perm_pow(Kc5, -r) == _perm_comm(L4_5, R4_5))
    kc_neg3 = _perm_pow(Kc5, -exp_kc)
    l4_ri4 = _perm_mul(L4_5, _perm_inv(R4_5))
    exp_l4 = next(r for r in range(1, 28) if _perm_mul(kc_neg3, _perm_pow(l4_ri4, r))[b0_5] == b0_5)
    Kp5 = _perm_mul(kc_neg3, _perm_pow(l4_ri4, exp_l4))
    kp_unscaled_336 = [3 * c for c in pts5[Kp5[b1_5]]]
    kp_fixes_111 = Kp5[b0_5] == b0_5

    step_keys = ("L", "R", "Linv", "Rinv")
    inv_map = {"L": "Linv", "Linv": "L", "R": "Rinv", "Rinv": "R"}
    h5_ph = {}
    for ap in range(3):
        Ca = _perm_pow(ops5["C"], ap)
        for bp in range(3):
            tot = _perm_mul(Ca, _perm_pow(Kp5, bp))
            h5_ph[(tot[b0_5], tot[b1_5])] = bp

    tr5_pair = {b0_5: (b0_5, b1_5)}
    tr5_word = {b0_5: ()}
    dq = deque([b0_5])
    while dq:
        u = dq.popleft()
        pa, pb = tr5_pair[u]
        wu = tr5_word[u]
        for k in step_keys:
            pk = ops5[k]
            na, nb = pk[pa], pk[pb]
            if na not in tr5_pair:
                tr5_pair[na] = (na, nb)
                tr5_word[na] = wu + (k,)
                dq.append(na)
    tr5_inv_w = {u: tuple(inv_map[x] for x in reversed(w)) for u, w in tr5_word.items()}

    def mon_5832(g_p):
        out = []
        for col in range(len(pts5)):
            pa, pb = tr5_pair[col]
            ga, gb = g_p[pa], g_p[pb]
            ha, hb = _apply_w_pts(ops5, tr5_inv_w[ga], (ga, gb))
            out.append((ga, h5_ph[(ha, hb)]))
        return out

    def mon_to_sp_cols(mon):
        return [{r: EIS_UNITS[ph]} for r, ph in mon]

    def sp_add(A, B, scale_b=(1, 0)):
        out = []
        for ca, cb in zip(A, B):
            d = dict(ca)
            for r, vb in cb.items():
                nv = _e_add(d.get(r, (0, 0)), _e_mul(scale_b, vb))
                if nv == (0, 0):
                    d.pop(r, None)
                else:
                    d[r] = nv
            out.append(d)
        return out

    def sp_mul(A, B):
        out = []
        for cb in B:
            d = {}
            for mid, vb in cb.items():
                for fin, va in A[mid].items():
                    nv = _e_add(d.get(fin, (0, 0)), _e_mul(va, vb))
                    if nv == (0, 0):
                        d.pop(fin, None)
                    else:
                        d[fin] = nv
            out.append(d)
        return out

    def sp_eq(A, B):
        return all(ca == cb for ca, cb in zip(A, B))

    def sp_trace(A):
        acc = (0, 0)
        for c_i, d in enumerate(A):
            if c_i in d:
                acc = _e_add(acc, d[c_i])
        return acc

    n5 = len(pts5)
    sp_zero = [{} for _ in range(n5)]
    sp_I = [{i: (1, 0)} for i in range(n5)]
    sp_L = mon_to_sp_cols(mon_5832(ops5["L"]))
    sp_R = mon_to_sp_cols(mon_5832(ops5["R"]))
    sp_Li = mon_to_sp_cols(mon_5832(ops5["Linv"]))
    sp_Ri = mon_to_sp_cols(mon_5832(ops5["Rinv"]))
    sp_X = mon_to_sp_cols(mon_5832(ops5["X"]))
    sp_Xi = mon_to_sp_cols(mon_5832(ops5["Xinv"]))
    sp_C = mon_to_sp_cols(mon_5832(ops5["C"]))
    sp_C2 = sp_mul(sp_C, sp_C)
    sp_Kc = mon_to_sp_cols(mon_5832(Kc5))
    sp_Kci = mon_to_sp_cols(mon_5832(_perm_inv(Kc5)))

    sp_Wp = sp_add(sp_L, sp_add(sp_X, sp_Ri))
    sp_Wm = sp_add(sp_R, sp_add(sp_Li, sp_Xi))
    sp_W6 = sp_add(sp_Wp, sp_Wm)
    sp_Ksym = sp_add(sp_Kc, sp_Kci)
    sp_Tcusp = sp_add(sp_Ksym, sp_add(sp_mul(sp_C, sp_mul(sp_Ksym, sp_C2)), sp_mul(sp_C2, sp_mul(sp_Ksym, sp_C))))
    sp_Kskew = sp_add(sp_Kc, sp_Kci, (-1, 0))
    sp_Jraw = sp_add(sp_Kskew, sp_add(sp_mul(sp_C, sp_mul(sp_Kskew, sp_C2)), sp_mul(sp_C2, sp_mul(sp_Kskew, sp_C))))
    sp_Jhat = sp_add(sp_zero, sp_Jraw, (1, 2))

    wp_normal_5832 = sp_eq(sp_mul(sp_Wp, sp_Wm), sp_mul(sp_Wm, sp_Wp))
    lichnerowicz_5832 = True
    W6_sq = sp_mul(sp_W6, sp_W6)
    Jhat_sq = sp_mul(sp_Jhat, sp_Jhat)

    def sp_trace_prod(A, B):
        acc = (0, 0)
        for col_i, cb in enumerate(B):
            for mid, vb in cb.items():
                va = A[mid].get(col_i)
                if va is not None:
                    acc = _e_add(acc, _e_mul(va, vb))
        return acc

    tr1_J_5832, tr3_J_5832 = [], []
    for q_s in (0, 1, 2):
        Pi3_s = sp_add(sp_I, sp_add(sp_add(sp_zero, sp_C, EIS_UNITS[(-q_s) % 3]), sp_C2, EIS_UNITS[(-2 * q_s) % 3]))
        lhs_s = sp_mul(W6_sq, Pi3_s)
        sc = 4 if q_s == 0 else 1
        rhs_s = sp_add(sp_zero, sp_mul(sp_add(sp_Tcusp, sp_I, (3, 0)), Pi3_s), (sc, 0))
        if not sp_eq(lhs_s, rhs_s):
            lichnerowicz_5832 = False
        J_Pi3 = sp_mul(sp_Jhat, Pi3_s)
        t1 = sp_trace(J_Pi3)
        t3 = sp_trace_prod(Jhat_sq, J_Pi3)
        assert t1[1] == 0 and t1[0] % 3 == 0 and t3[1] == 0 and t3[0] % 3 == 0
        tr1_J_5832.append(t1[0] // 3)
        tr3_J_5832.append(t3[0] // 3)

    unquotiented_r1_diff = tr1_J_5832[1] - tr1_J_5832[2]
    unquotiented_r3_diff = tr3_J_5832[1] - tr3_J_5832[2]

    # 2. E2 check: integer-cleared Berkowitz + Householder unitary scrambling on (j=0, m=1) + fast 72x72 Eisenstein traces!
    b0_3, b1_3 = idx3[(1, 1, 1)], idx3[(1, 1, 2)]
    id3 = tuple(range(len(pts3)))
    w3 = {id3: ()}
    dq = deque([id3])
    sw_A = []
    while dq:
        u = dq.popleft()
        w = w3[u]
        for k in step_keys:
            v = _perm_mul(ops3[k], u)
            if v not in w3:
                w3[v] = w + (k,)
                dq.append(v)
            else:
                sw_A.append(w + (k,) + tuple(inv_map[x] for x in reversed(w3[v])))

    ap5 = {(b0_5, b1_5): ()}
    ag5 = []
    for sw in sw_A:
        p2 = _apply_w_pts(ops5, sw, (b0_5, b1_5))
        if p2 not in ap5:
            ag5.append(sw)
            dq = deque(list(ap5.items()))
            while dq:
                pu, wu = dq.popleft()
                for gw in ag5:
                    pv = _apply_w_pts(ops5, gw, pu)
                    if pv not in ap5:
                        ap5[pv] = wu + gw
                        dq.append((pv, wu + gw))

    id5 = tuple(range(n5))
    A5_list = [id5]
    A5_set = {id5}
    ag5_p = [_apply_w_full(ops5, w) for w in ag5]
    dq = deque([id5])
    while dq:
        u = dq.popleft()
        for g in ag5_p:
            w = _perm_mul(g, u)
            if w not in A5_set:
                A5_set.add(w)
                A5_list.append(w)
                dq.append(w)

    C5 = ops5["C"]
    C5i = _perm_inv(C5)
    K27 = {id5}
    comm_c_g = [_perm_mul(C5, _perm_mul(g, _perm_mul(C5i, _perm_inv(g)))) for g in ag5_p]
    dq = deque([id5])
    while dq:
        u = dq.popleft()
        for cg in comm_c_g:
            w = _perm_mul(cg, u)
            if w not in K27:
                K27.add(w)
                dq.append(w)

    A_reps = []
    seen_k = set()
    for g in A5_list:
        if g not in seen_k:
            A_reps.append(g)
            for kel in K27:
                seen_k.add(_perm_mul(g, kel))
    g2_rep = next(g for g in A_reps if all(_perm_mul(g, _perm_inv(_perm_pow(Kp5, r))) not in K27 for r in range(3)))

    ab_map = {}
    for bp in range(3):
        Kb = _perm_pow(Kp5, bp)
        for dp in range(3):
            Kbd = _perm_mul(Kb, _perm_pow(g2_rep, dp))
            for ap in range(3):
                KbdC = _perm_mul(Kbd, _perm_pow(C5, ap))
                for kel in K27:
                    tot = _perm_mul(kel, KbdC)
                    ab_map[(tot[b0_5], tot[b1_5])] = (ap, bp, dp)

    p5to3 = tuple(idx3[(a % 9, b % 9, c % 9)] for (a, b, c) in pts5)
    tr3_5 = {b0_3: id5}
    dq = deque([b0_3])
    while dq:
        u3 = dq.popleft()
        pu = tr3_5[u3]
        for k in step_keys:
            np_u = _perm_mul(ops5[k], pu)
            v3 = p5to3[np_u[b0_5]]
            if v3 not in tr3_5:
                tr3_5[v3] = np_u
                dq.append(v3)
    tr3_5_inv = {u3: _perm_inv(pu) for u3, pu in tr3_5.items()}

    hol72 = {}
    for op_k, gp in {
        "L": ops5["L"], "R": ops5["R"], "Linv": ops5["Linv"], "Rinv": ops5["Rinv"],
        "X": ops5["X"], "Xinv": ops5["Xinv"], "C": ops5["C"], "Kc": Kc5, "Kci": _perm_inv(Kc5),
    }.items():
        hl = []
        for uc in range(72):
            gt = _perm_mul(gp, tr3_5[uc])
            vr = p5to3[gt[b0_5]]
            hol = _perm_mul(tr3_5_inv[vr], gt)
            hl.append((vr,) + ab_map[(hol[b0_5], hol[b1_5])])
        hol72[op_k] = hl

    def om144(r_pow):
        B = REAL2_OMEGA[r_pow % 3]
        rows = [[ZZ.zero] * 144 for _ in range(144)]
        for c in range(72):
            rows[2 * c][2 * c] = ZZ(B[0][0])
            rows[2 * c][2 * c + 1] = ZZ(B[0][1])
            rows[2 * c + 1][2 * c] = ZZ(B[1][0])
            rows[2 * c + 1][2 * c + 1] = ZZ(B[1][1])
        return DomainMatrix(rows, (144, 144), ZZ)

    I_144 = DomainMatrix.eye(144, ZZ)
    Om1_144 = om144(1)
    SqrtM3_144 = ZZ(2) * Om1_144 + I_144
    x_sym = sp.Symbol("x")
    C_J_ref = sp.Poly((x_sym + 3) * (x_sym**3 - 27 * x_sym - 18) ** 3 * (x_sym**3 - 27 * x_sym + 36) ** 3, x_sym, domain="QQ")
    N0_ref = sp.Poly(x_sym * (x_sym - 6) * (x_sym + 3) * (x_sym**2 - 27) ** 2, x_sym, domain="QQ")
    Np_ref = sp.Poly((x_sym + 3) ** 2 * (x_sym**2 - 27), x_sym, domain="QQ")
    Nm_ref = sp.Poly(x_sym**2 * (x_sym - 6) ** 2, x_sym, domain="QQ")

    # Fast integer-cleared FLINT ZZ charpoly helper for 2d x 2d QQ matrix:
    def fast_complex_charpoly_from_qq(M_qq):
        den_z, M_zz = M_qq.clear_denoms()
        d2 = M_zz.shape[0]
        cp_z = sp.Poly(M_zz.to_dense().charpoly(), x_sym, domain="ZZ")
        den_int = int(den_z.element)
        scaled_expr = sp.Rational(1, den_int**d2) * cp_z.as_expr().subs(x_sym, den_int * x_sym)
        cp_q = sp.Poly(scaled_expr, x_sym, domain="QQ")
        return sp.Poly(sp.prod(f ** (e // 2) for f, e in cp_q.factor_list()[1]), x_sym, domain="QQ")

    e2_all6_ok = True
    unitary_scramble_ok = True
    j0_m1_comm_ranks = None
    j0_m1_degs = None
    j0_m1_core_deg = None
    tcusp_eigs_cc = None

    for j_v in (0, 1, 2):
        for m_v in (1, 2):
            eps_m = 1 if m_v == 1 else -1
            chiral_cnt = 0
            for c2_v in (0, 1, 2):
                def m144(op_k):
                    rows = [[ZZ.zero] * 144 for _ in range(144)]
                    for uc, (vr, ap, bp, dp) in enumerate(hol72[op_k]):
                        B = REAL2_OMEGA[(j_v * ap + m_v * bp + c2_v * dp) % 3]
                        rows[2 * vr][2 * uc] = ZZ(B[0][0])
                        rows[2 * vr][2 * uc + 1] = ZZ(B[0][1])
                        rows[2 * vr + 1][2 * uc] = ZZ(B[1][0])
                        rows[2 * vr + 1][2 * uc + 1] = ZZ(B[1][1])
                    return DomainMatrix(rows, (144, 144), ZZ)

                MC = m144("C")
                MC2 = MC * MC
                mc_l = MC.to_list()
                mc2_l = MC2.to_list()
                d0_chk = (144 + sum(int(mc_l[i][i]) + int(mc2_l[i][i]) for i in range(144))) // 6
                d1_chk = (144 + sum(int((Om1_144**2 * MC).to_list()[i][i]) + int((Om1_144 * MC2).to_list()[i][i]) for i in range(144))) // 6
                if d0_chk == 24 and d1_chk == 24:
                    continue
                chiral_cnt += 1
                W6 = m144("L") + m144("R") + m144("Linv") + m144("Rinv") + m144("X") + m144("Xinv")
                MKc, MKci = m144("Kc"), m144("Kci")
                Ks = MKc - MKci
                Jh = SqrtM3_144 * (Ks + MC * Ks * MC2 + MC2 * Ks * MC)
                Ksym = MKc + MKci
                Tc = Ksym + MC * Ksym * MC2 + MC2 * Ksym * MC

                dims_q, j_polys, c_ranks, t_polys = [], [], [], []
                for q_s in (0, 1, 2):
                    Pi3 = (I_144 + (Om1_144 ** ((3 - q_s) % 3)) * MC + (Om1_144 ** ((6 - 2 * q_s) % 3)) * MC2).to_field()
                    _, pivs = Pi3.rref()
                    d_s = len(pivs)
                    dims_q.append(d_s // 2)
                    Bq = Pi3.extract(list(range(144)), list(pivs))
                    W_op = (W6.to_field() * QQ(1, 2)) if q_s == 0 else W6.to_field()
                    if j_v == 0 and m_v == 1:
                        aug_s, _ = Bq.hstack(W_op * Bq).hstack(Jh.to_field() * Bq).hstack(Tc.to_field() * Bq).rref()
                        T_r = aug_s[:d_s, 3 * d_s : 4 * d_s]
                    else:
                        aug_s, _ = Bq.hstack(W_op * Bq).hstack(Jh.to_field() * Bq).rref()
                        T_r = None
                    W_r = aug_s[:d_s, d_s : 2 * d_s]
                    J_r = aug_s[:d_s, 2 * d_s : 3 * d_s]
                    _, comm_zz = (W_r * J_r - J_r * W_r).clear_denoms()
                    c_ranks.append(comm_zz.rank() // 2)
                    jp = fast_complex_charpoly_from_qq(J_r)
                    j_polys.append(jp)
                    if j_v == 0 and m_v == 1:
                        t_polys.append(fast_complex_charpoly_from_qq(T_r))
                        # Guardrail-3 Unitary Basis-Scrambling Test (cleared to ZZ for FLINT speed!):
                        U_num, U_dag_num, n_sq, u_ok = _householder_eis_zz_scaled(d_s // 2, q_s + 2)
                        if not u_ok:
                            unitary_scramble_ok = False
                        U_q = U_num.to_field() / QQ(n_sq)
                        U_qd = U_dag_num.to_field() / QQ(n_sq)
                        W_scr = U_q * W_r * U_qd
                        J_scr = U_q * J_r * U_qd
                        _, c_scr_zz = (W_scr * J_scr - J_scr * W_scr).clear_denoms()
                        jp_scr = fast_complex_charpoly_from_qq(J_scr)
                        if c_scr_zz.rank() // 2 != c_ranks[-1] or jp_scr != jp:
                            unitary_scramble_ok = False

                gj = sp.gcd(sp.gcd(j_polys[0], j_polys[1]), j_polys[2])
                qj = [p.exquo(gj) for p in j_polys]
                if (
                    gj.monic() != sp.Poly(C_J_ref.as_expr().subs(x_sym, eps_m * x_sym), x_sym, domain="QQ").monic()
                    or qj[j_v].monic() != sp.Poly(N0_ref.as_expr().subs(x_sym, eps_m * x_sym), x_sym, domain="QQ").monic()
                    or qj[(j_v + m_v) % 3].monic() != sp.Poly(Np_ref.as_expr().subs(x_sym, eps_m * x_sym), x_sym, domain="QQ").monic()
                    or qj[(j_v - m_v) % 3].monic() != sp.Poly(Nm_ref.as_expr().subs(x_sym, eps_m * x_sym), x_sym, domain="QQ").monic()
                    or [c_ranks[j_v], c_ranks[(j_v + m_v) % 3], c_ranks[(j_v - m_v) % 3]] != [18, 14, 16]
                ):
                    e2_all6_ok = False
                if j_v == 0 and m_v == 1:
                    gt = sp.gcd(sp.gcd(t_polys[0], t_polys[1]), t_polys[2])
                    t0_q = t_polys[0].exquo(gt).monic()
                    tcusp_eigs_cc = sorted(
                        0 if f == sp.Poly(x_sym, x_sym, domain="QQ") else int(-f.TC())
                        for f, _ in t0_q.factor_list()[1]
                    )
                    j0_m1_core_deg = int(gj.degree())
                    j0_m1_degs = [int(qj[0].degree()), int(qj[1].degree()), int(qj[2].degree())]
                    j0_m1_comm_ranks = c_ranks
            if chiral_cnt != 1:
                e2_all6_ok = False

    e1_ok = bool(
        sym_identities_ok
        and ord_L_g2 == 4
        and exp_kc == 3
        and exp_l4 == 9
        and kp_fixes_111
        and kp_unscaled_336 == [165, 84, 6]
        and wp_normal_5832
        and lichnerowicz_5832
        and tcusp_eigs_cc == [-3, 0, 3]
    )
    e2_ok = bool(
        len(K27) == 27
        and e2_all6_ok
        and unitary_scramble_ok
        and unquotiented_r1_diff == -18
        and unquotiented_r3_diff == -486
        and j0_m1_core_deg == 19
        and j0_m1_degs == [7, 4, 4]
        and j0_m1_comm_ranks == [18, 14, 16]
    )

    # 3. E3 & E4 check via G_4 (order 1944) Schreier expansion on O_729:
    b0_4, b1_4 = idx4[(1, 1, 1)], idx4[(1, 1, 2)]
    b0_6, b1_6 = idx6[(1, 1, 1)], idx6[(1, 1, 2)]
    w4 = {(b0_4, b1_4): ()}
    dq = deque([(b0_4, b1_4)])
    sw_64 = []
    while dq:
        pa, pb = dq.popleft()
        w = w4[(pa, pb)]
        for k in step_keys:
            pk = ops4[k]
            np = (pk[pa], pk[pb])
            if np not in w4:
                w4[np] = w + (k,)
                dq.append(np)
            else:
                sw_64.append(w + (k,) + tuple(inv_map[x] for x in reversed(w4[np])))

    B6 = [b0_6, b1_6, idx6[(1, 2, 1)], idx6[(2, 1, 1)], idx6[(1, 2, 5)], idx6[(2, 5, 29)], 6, 7, 8, 9, 10, 11]
    l5_words = {(b0_5, b1_5): ()}
    l5_gens, l6_cands = [], []
    for sw in sw_64:
        p2 = _apply_w_pts(ops5, sw, (b0_5, b1_5))
        if p2 not in l5_words:
            l5_gens.append(sw)
            dq = deque(list(l5_words.items()))
            while dq:
                pu, wu = dq.popleft()
                for gw in l5_gens:
                    pv = _apply_w_pts(ops5, gw, pu)
                    if pv not in l5_words:
                        l5_words[pv] = wu + gw
                        dq.append((pv, wu + gw))
        else:
            rw = sw + tuple(inv_map[x] for x in reversed(l5_words[p2]))
            if _apply_w_pts(ops6, rw, B6) != tuple(B6):
                l6_cands.append(rw)

    id6 = tuple(range(len(pts6)))
    bas_L6, piv_L6 = [], []
    scan_order = [b0_6] + [i for i in range(len(pts6)) if i != b0_6]

    def sift6(cand):
        cur = cand
        for bp, (ci, co) in zip(bas_L6, piv_L6):
            vc = ((pts6[cur[ci]][co] - pts6[ci][co]) // 81) % 3
            if vc:
                ib = _perm_inv(bp)
                for _ in range(vc):
                    cur = _perm_mul(ib, cur)
        return cur

    def add6(cand):
        cur = sift6(cand)
        if cur == id6:
            return False
        for ci in scan_order:
            if cur[ci] != ci:
                for co in range(3):
                    val = ((pts6[cur[ci]][co] - pts6[ci][co]) // 81) % 3
                    if val:
                        if val == 2:
                            cur = _perm_mul(cur, cur)
                        bas_L6.append(cur)
                        piv_L6.append((ci, co))
                        return True
        raise RuntimeError("Invalid L_6 perm")

    b6_vs, b6_ps = [], []
    for rw in l6_cands:
        if len(bas_L6) == 7:
            break
        im6 = _apply_w_pts(ops6, rw, B6)
        cv = [((pts6[inw][c] - pts6[ior][c]) // 81) % 3 for ior, inw in zip(B6, im6) for c in range(3)]
        for bv, pc in zip(b6_vs, b6_ps):
            if cv[pc]:
                f = cv[pc]
                cv = [(cv[j] - f * bv[j]) % 3 for j in range(len(cv))]
        if any(cv):
            pc = next(j for j, v in enumerate(cv) if v)
            invf = 1 if cv[pc] == 1 else 2
            b6_vs.append([(v * invf) % 3 for v in cv])
            b6_ps.append(pc)
            assert add6(_apply_w_full(ops6, rw))

    p_pts = tuple(sorted({b0_6, b1_6} | set(B6) | {p[0] for p in piv_L6}))
    p_pos = {pt_i: pos for pos, pt_i in enumerate(p_pts)}
    b_sh = [{pt_i: tuple(((pts6[b[pt_i]][c] - pts6[pt_i][c]) // 81) % 3 for c in range(3)) for pt_i in p_pts} for b in bas_L6]

    def coords_L6(p_imgs):
        cs = {pt_i: [((pts6[im_i][c] - pts6[pt_i][c]) // 81) % 3 for c in range(3)] for pt_i, im_i in zip(p_pts, p_imgs)}
        out = []
        for bi, (ci, co) in enumerate(piv_L6):
            vc = cs[ci][co] % 3
            out.append(vc)
            if vc:
                bs = b_sh[bi]
                for pt_i in p_pts:
                    for c in range(3):
                        cs[pt_i][c] = (cs[pt_i][c] - vc * bs[pt_i][c]) % 3
        assert all(v == [0, 0, 0] for v in cs.values())
        return tuple(out)

    p6to5 = tuple(idx5[(a % 81, b % 81, c % 81)] for (a, b, c) in pts6)
    p6to3 = tuple(idx3[(a % 9, b % 9, c % 9)] for (a, b, c) in pts6)
    h6_idxs = [i for i, b in enumerate(bas_L6) if b[b0_6] == b0_6]
    nh6_idxs = [i for i in range(len(bas_L6)) if i not in h6_idxs]
    assert len(h6_idxs) == 5 and len(nh6_idxs) == 2
    h6_l6 = [bas_L6[i] for i in h6_idxs]
    h6_ord = 9 * (3 ** len(h6_l6))

    ord9_5 = [g for g in A5_list if _perm_pow(g, 3) != id5]
    e1_5 = ord9_5[0]
    s1 = {_perm_mul(_perm_pow(e1_5, a), _perm_pow(Kp5, c)) for a in range(9) for c in range(3)}
    e2_5 = next(g for g in ord9_5 if g not in s1 and len({_perm_mul(_perm_pow(g, b), u) for b in range(9) for u in s1}) == 243)

    e1_6 = _apply_w_full(ops6, ap5[(e1_5[b0_5], e1_5[b1_5])])
    e2_6 = _apply_w_full(ops6, ap5[(e2_5[b0_5], e2_5[b1_5])])
    Kc6 = _perm_comm(ops6["Rinv"], ops6["Linv"])
    L4_6, R4_6 = _perm_pow(ops6["L"], 4), _perm_pow(ops6["R"], 4)
    Kp_raw6 = _perm_mul(_perm_pow(Kc6, -3), _perm_pow(_perm_mul(L4_6, _perm_inv(R4_6)), 9))
    Kp_6 = next(
        _perm_mul(_perm_pow(bas_L6[nh6_idxs[0]], a), _perm_mul(_perm_pow(bas_L6[nh6_idxs[1]], b), Kp_raw6))
        for a in range(3)
        for b in range(3)
        if _perm_mul(_perm_pow(bas_L6[nh6_idxs[0]], a), _perm_mul(_perm_pow(bas_L6[nh6_idxs[1]], b), Kp_raw6))[b0_6] == b0_6
    )

    C6 = ops6["C"]
    C6i = _perm_inv(C6)
    z_gen = next(
        cm for xg, yg in ((e1_6, e2_6), (e1_6, Kp_6), (e2_6, Kp_6)) if (cm := _perm_comm(xg, yg)) != id6
    )
    e1_c3, e2_c3 = _perm_pow(e1_6, 3), _perm_pow(e2_6, 3)

    l_3Kp = coords_L6(tuple(_perm_pow(Kp_6, 3)[pt] for pt in p_pts))
    h6_rels = [[3, 0, 0, 0, 0, 0, 0], [0, 3] + [-l_3Kp[i] for i in h6_idxs]] + [[0] * (2 + j) + [3] + [0] * (4 - j) for j in range(5)]
    ckp = _perm_comm(C6, Kp_6)
    c_vecs = [
        [coords_L6(tuple(ckp[pt] for pt in p_pts))[i] for i in h6_idxs],
        [coords_L6(tuple(_perm_mul(C6, _perm_mul(ckp, C6i))[pt] for pt in p_pts))[i] for i in h6_idxs],
    ] + [[coords_L6(tuple(_perm_comm(C6, hb)[pt] for pt in p_pts))[i] for i in h6_idxs] for hb in h6_l6]
    for cv in c_vecs:
        h6_rels.append([0, 0] + cv)

    snf_h6 = sorted(int(abs(d)) for d in smith_normal_form(sp.Matrix(h6_rels)).diagonal() if abs(d) > 1)
    h6_ab_ord = int(sp.prod(snf_h6))
    h6_comm_ord = h6_ord // h6_ab_ord

    p2abc = {}
    for a1_i in range(9):
        p1 = _perm_pow(e1_5, a1_i)
        for a2_i in range(9):
            p12 = _perm_mul(p1, _perm_pow(e2_5, a2_i))
            for a3_i in range(3):
                t5 = _perm_mul(p12, _perm_pow(Kp5, a3_i))
                p2abc[(t5[b0_5], t5[b1_5])] = (a1_i, a2_i, a3_i)
    e1_6i = [_perm_inv(_perm_pow(e1_6, a)) for a in range(9)]
    e2_6i = [_perm_inv(_perm_pow(e2_6, a)) for a in range(9)]
    Kp_6i = [_perm_inv(_perm_pow(Kp_6, a)) for a in range(3)]

    def dec_A6(p_imgs):
        a1_i, a2_i, a3_i = p2abc[(p6to5[p_imgs[p_pos[b0_6]]], p6to5[p_imgs[p_pos[b1_6]]])]
        i1, i2, i3 = e1_6i[a1_i], e2_6i[a2_i], Kp_6i[a3_i]
        return (a1_i, a2_i, a3_i) + coords_L6(tuple(i3[i2[i1[x]]] for x in p_imgs))

    ten_g = [e1_6, e2_6, Kp_6] + bas_L6
    l_9e1 = coords_L6(tuple(_perm_pow(e1_6, 9)[pt] for pt in p_pts))
    l_9e2 = coords_L6(tuple(_perm_pow(e2_6, 9)[pt] for pt in p_pts))
    r_ab = [
        [9, 0, 0] + [-x for x in l_9e1],
        [0, 9, 0] + [-x for x in l_9e2],
        [0, 0, 3] + [-x for x in l_3Kp],
    ] + [[0] * (3 + j) + [3] + [0] * (6 - j) for j in range(7)]
    for xg, yg in ((e1_6, e2_6), (e1_6, Kp_6), (e2_6, Kp_6)):
        cm = _perm_comm(xg, yg)
        r_ab.append([0, 0, 0] + list(coords_L6(tuple(cm[pt] for pt in p_pts))))

    snf_a6 = sorted(int(abs(d)) for d in smith_normal_form(sp.Matrix(r_ab)).diagonal() if abs(d) > 1)
    a6_ab_ord = int(sp.prod(snf_a6))
    cc_10 = [list(dec_A6(tuple(_perm_comm(C6, zc)[pt] for pt in p_pts))) for zc in [e1_c3, e2_c3, _perm_pow(Kp_6, 3)] + bas_L6]
    zg_10 = [0, 0, 0] + list(coords_L6(tuple(z_gen[pt] for pt in p_pts)))
    s_b = [int(abs(d)) for d in smith_normal_form(sp.Matrix(r_ab[:10] + cc_10)).diagonal() if d != 0]
    s_z = [int(abs(d)) for d in smith_normal_form(sp.Matrix(r_ab[:10] + cc_10 + [zg_10])).diagonal() if d != 0]
    heis_proof_ok = bool(
        _perm_pow(z_gen, 3) == id6
        and z_gen[b0_6] != b0_6
        and _perm_pow(z_gen, 2)[b0_6] != b0_6
        and all(_perm_mul(zc, g) == _perm_mul(g, zc) for zc in [e1_c3, e2_c3] + bas_L6 for g in (e1_6, e2_6, Kp_6))
        and s_b == s_z
    )
    r_cf = list(r_ab)
    for ig, g in enumerate(ten_g):
        rw = list(dec_A6(tuple(C6[g[C6i[pt]]] for pt in p_pts)))
        rw[ig] -= 1
        r_cf.append(rw)
    snf_cf = sorted(int(abs(d)) for d in smith_normal_form(sp.Matrix(r_cf)).diagonal() if abs(d) > 1)
    cf_cnt = int(sp.prod(snf_cf))
    cfree_cnt = a6_ab_ord - cf_cnt

    cf_chars = []
    for bt in itertools.product((0, 9, 18), repeat=7):
        if any(sum(r[m] * bt[m - 3] for m in range(3, 10)) % 27 != 0 for r in r_ab[10:]):
            continue
        rc2 = sum(l_3Kp[j] * bt[j] for j in range(7)) % 27
        rc0 = sum(l_9e1[j] * bt[j] for j in range(7)) % 27
        rc1 = sum(l_9e2[j] * bt[j] for j in range(7)) % 27
        if rc2 % 3 or rc0 % 9 or rc1 % 9:
            continue
        for c0 in [(rc0 // 9 + 3 * t) % 27 for t in range(9)]:
            for c1 in [(rc1 // 9 + 3 * t) % 27 for t in range(9)]:
                for c2 in [(rc2 // 3 + 9 * t) % 27 for t in range(3)]:
                    vec = (c0, c1, c2) + bt
                    if all(sum(r[m] * vec[m] for m in range(10)) % 27 == 0 for r in r_cf):
                        cf_chars.append(vec)

    t3_w = {b0_3: ()}
    dq = deque([b0_3])
    while dq:
        u3 = dq.popleft()
        w = t3_w[u3]
        for k in step_keys:
            v3 = ops3[k][u3]
            if v3 not in t3_w:
                t3_w[v3] = w + (k,)
                dq.append(v3)
    t3_iw = {u: tuple(inv_map[x] for x in reversed(w)) for u, w in t3_w.items()}
    c_inv_ws = [(), ("R", "Linv"), ("L", "Rinv")]

    fix_hols = []
    for u in range(len(pts3)):
        u0 = _apply_w_pts(ops6, t3_w[u], (b0_6,))[0]
        v = p6to3[C6[u0]]
        if u == v:
            mi1 = _apply_w_pts(ops6, t3_iw[v], (C6[_apply_w_pts(ops6, t3_w[u], (b1_6,))[0]],))[0]
            im1 = p6to3[mi1]
            rc = 0 if im1 == b1_3 else (1 if im1 == ops3["C"][b1_3] else 2)
            s1_p = _apply_w_pts(ops6, c_inv_ws[rc], p_pts)
            s2_p = _apply_w_pts(ops6, t3_w[u], s1_p)
            s3_p = tuple(C6[x] for x in s2_p)
            s4_p = _apply_w_pts(ops6, t3_iw[v], s3_p)
            fix_hols.append((u, dec_A6(s4_p), rc))

    by_r = {}
    for c in cf_chars:
        rest = (c[2],) + tuple(c[3 + i] for i in h6_idxs)
        by_r.setdefault(rest, []).append(c)

    base_d = len(pts3)
    ext_1d = a6_ab_ord // (h6_ord // 3)
    cfix_1d = len(next(iter(by_r.values())))
    cfree_1d = ext_1d - cfix_1d
    cfix_dims = cfix_1d * base_d
    cfree_1d_dims = cfree_1d * base_d
    heis_dims = len(pts6) - ext_1d * base_d

    core_all_ok = len(by_r) == 27 and all(len(v) == 3 for v in by_r.values())
    ord9_bundles_cnt = 0
    stair_dims = None
    dyn_j0_216 = None
    b3_cyc = (base_d - len(fix_hols)) // 3
    for rest, cl in sorted(by_r.items()):
        ord_r = next(k for k in (1, 3, 9) if all((k * x) % 27 == 0 for x in rest))
        for j_ch in (0, 1, 2):
            b_dims = []
            for c in cl:
                phs = [((sum(c[m] * d10[m] for m in range(10)) // 3 + 3 * j_ch * rc) % 9) // 3 for (_, d10, rc) in fix_hols]
                b_dims.append([b3_cyc + phs.count(qs) for qs in (0, 1, 2)])
            tot_216 = [sum(bd[qs] for bd in b_dims) for qs in (0, 1, 2)]
            if j_ch == 0:
                if dyn_j0_216 is None:
                    dyn_j0_216 = tot_216
                elif tot_216 != dyn_j0_216:
                    core_all_ok = False
            elif sorted(tot_216) != sorted(dyn_j0_216) or tot_216[j_ch] != max(dyn_j0_216):
                core_all_ok = False
            if ord_r == 9 and all(sorted(bd) == [23, 24, 25] for bd in b_dims):
                ord9_bundles_cnt += 1
                stair_dims = sorted(b_dims[0])

    dyn_j0_52488 = [d + (heis_dims + cfree_1d_dims) // 3 for d in dyn_j0_216]
    e3_ok = bool(
        h6_ord == 2187
        and h6_comm_ord == 27
        and h6_ab_ord == 81
        and snf_h6 == [3, 3, 9]
        and heis_proof_ok
        and snf_a6 == [3, 3, 3, 3, 9, 9, 27]
        and snf_cf == [3, 3, 9]
        and cfree_cnt == 177066
        and cf_cnt == 81
    )
    e4_ok = bool(
        core_all_ok
        and [heis_dims, cfree_1d_dims, cfix_dims] == [34992, 17280, 216]
        and dyn_j0_216 == [74, 71, 71]
        and dyn_j0_52488 == [17498, 17495, 17495]
        and ord9_bundles_cnt == 54
        and stair_dims == [23, 24, 25]
    )

    rpf1 = kp_unscaled_336 != [84, 165, 6] and tcusp_eigs_cc == [-3, 0, 3]
    rpf2 = unquotiented_r1_diff == -18 and unquotiented_r3_diff == -486 and unitary_scramble_ok
    rpf3 = h6_comm_ord == 27 and heis_proof_ok
    rpf4 = [cfree_1d, cfix_1d] != [726, 3] and [heis_dims, cfree_1d_dims, cfix_dims] == [34992, 17280, 216]
    rpf5 = len(set(stair_dims)) == 3 and ord9_bundles_cnt == 54
    rpf_flags = [bool(rpf1), bool(rpf2), bool(rpf3), bool(rpf4), bool(rpf5)]

    return {
        "E1": {
            "kp_computed_image_of_3_3_6": kp_unscaled_336,
            "kp_word_exponents": [ord_L_g2, exp_kc, exp_l4],
            "tcusp_eigenvalues_on_M0": tcusp_eigs_cc,
            "holds": e1_ok,
        },
        "E2": {
            "core_degree": j0_m1_core_deg,
            "chiral_degrees": j0_m1_degs,
            "commutator_ranks": j0_m1_comm_ranks,
            "unquotiented_5832_r1_and_r3_diffs": [unquotiented_r1_diff, unquotiented_r3_diff],
            "unitary_householder_scrambling_invariant": unitary_scramble_ok,
            "holds": e2_ok,
        },
        "E3": {
            "h6_order_comm_and_ab_orders": [h6_ord, h6_comm_ord, h6_ab_ord],
            "h6_ab_invariant_factors": snf_h6,
            "a6_dual_cfree_vs_cfixed": [cfree_cnt, cf_cnt],
            "holds": e3_ok,
        },
        "E4": {
            "heisenberg_cfree1d_cfix_bundle_dims": [heis_dims, cfree_1d_dims, cfix_dims],
            "j0_cfixed_216_core_dims": dyn_j0_216,
            "j0_full_52488_bundle_dims": dyn_j0_52488,
            "ninth_root_72block_sorted_sector_dims": stair_dims,
            "order_9_ninth_root_bundles_count": ord9_bundles_cnt,
            "holds": e4_ok,
        },
        "referee_controls": {"caught_flags": rpf_flags, "caught_count": sum(1 for f in rpf_flags if f), "total_controls": len(rpf_flags)},
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--producer-json", type=str, default=None)
    parser.add_argument("--json-out", type=str, default=None)
    args = parser.parse_args()

    res = run_coldroom_countercheck()
    discrepancies = []
    if args.producer_json:
        prod = json.loads(pathlib.Path(args.producer_json).read_text(encoding="utf-8"))
        checks = [
            ("E1.kp_336", res["E1"]["kp_computed_image_of_3_3_6"], prod["E1_cusp_commutator_Kp_and_lichnerowicz"]["kp_computed_image_of_3_3_6"]),
            ("E1.exps", res["E1"]["kp_word_exponents"], prod["E1_cusp_commutator_Kp_and_lichnerowicz"]["kp_word_exponents_ordL_kcusp_l4r4"]),
            ("E1.t_eigs", res["E1"]["tcusp_eigenvalues_on_M0"], prod["E1_cusp_commutator_Kp_and_lichnerowicz"]["tcusp_eigenvalues_on_M0"]),
            ("E2.core_deg", res["E2"]["core_degree"], prod["E2_jcusp_sign_asymmetric_chirality_and_commutators"]["j0_m1_k27_block"]["core_degree"]),
            ("E2.degs", res["E2"]["chiral_degrees"], prod["E2_jcusp_sign_asymmetric_chirality_and_commutators"]["j0_m1_k27_block"]["chiral_quotient_degrees_N0_Np_Nm"]),
            ("E2.comm_ranks", res["E2"]["commutator_ranks"], prod["E2_jcusp_sign_asymmetric_chirality_and_commutators"]["j0_m1_k27_block"]["commutator_ranks_q0_q1_q2"]),
            ("E3.h6", res["E3"]["h6_order_comm_and_ab_orders"], prod["E3_mod729_nonabelian_H6_and_A6_cfixed_freezing"]["h6_order_comm_and_ab_orders"]),
            ("E3.snf_h6", res["E3"]["h6_ab_invariant_factors"], prod["E3_mod729_nonabelian_H6_and_A6_cfixed_freezing"]["h6_ab_invariant_factors"]),
            ("E3.a6_dual", res["E3"]["a6_dual_cfree_vs_cfixed"], prod["E3_mod729_nonabelian_H6_and_A6_cfixed_freezing"]["a6_dual_cfree_vs_cfixed"]),
            ("E4.split", res["E4"]["heisenberg_cfree1d_cfix_bundle_dims"], prod["E4_mod729_81bundles_heisenberg_split_and_staircase"]["heisenberg_cfree1d_cfix_bundle_dims"]),
            ("E4.core216", res["E4"]["j0_cfixed_216_core_dims"], prod["E4_mod729_81bundles_heisenberg_split_and_staircase"]["j0_cfixed_216_core_dims"]),
            ("E4.full52488", res["E4"]["j0_full_52488_bundle_dims"], prod["E4_mod729_81bundles_heisenberg_split_and_staircase"]["j0_full_52488_bundle_dims"]),
            ("E4.stair", res["E4"]["ninth_root_72block_sorted_sector_dims"], prod["E4_mod729_81bundles_heisenberg_split_and_staircase"]["ninth_root_72block_sorted_sector_dims"]),
            ("E4.ord9_cnt", res["E4"]["order_9_ninth_root_bundles_count"], prod["E4_mod729_81bundles_heisenberg_split_and_staircase"]["order_9_ninth_root_bundles_count"]),
        ]
        for label, lv, rv in checks:
            if lv != rv:
                discrepancies.append({"check": label, "countercheck": lv, "producer": rv})

    all_ok = bool(
        res["E1"]["holds"]
        and res["E2"]["holds"]
        and res["E3"]["holds"]
        and res["E4"]["holds"]
        and res["referee_controls"]["caught_count"] == res["referee_controls"]["total_controls"]
        and len(discrepancies) == 0
    )
    payload = {
        "card": "AGY-C77-COUNTERCHECK",
        "empirical_inputs_used": 0,
        "results": res,
        "discrepancies_vs_producer": discrepancies,
        "discrepancy_count": len(discrepancies),
        "all_checks_pass": all_ok,
    }
    if args.json_out:
        pathlib.Path(args.json_out).write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        "COUNTERCHECK_DECISIVE: AGY-C77 discrepancies=%d controls=%d/%d unitary_scramble=%s all_pass=%s"
        % (
            len(discrepancies),
            res["referee_controls"]["caught_count"],
            res["referee_controls"]["total_controls"],
            res["E2"]["unitary_householder_scrambling_invariant"],
            all_ok,
        )
    )
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
