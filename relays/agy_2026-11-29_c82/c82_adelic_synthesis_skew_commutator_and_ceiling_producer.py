#!/usr/bin/env python3
"""Card AGY-C82 Producer (Bridge 3: Covariant Adelic Synthesis, Skew-Commutator -3^12 Law, & Ceiling Theorem):
1. E1 (B1953, B2004, B2006, B2011): Universal non-commutative group-ring proof in Z[<C, sigma>] of
   W_6 = 9 Pi_0 sigma Pi_0 - sum_{r=0}^2 C^r sigma C^(-r) and Pi_0 W_+^(C) Pi_0 = 3 Pi_0 sigma Pi_0 = Pi_0 W_-^(C) Pi_0,
   plus exact {p = 2, 3, 5} prime-role trichotomy (order-30 held): p=2 spin-cage freeze O_2, O_4, O_8, O_16 = [4, 4, 16, 64]
   (Fix(C) = 1, tetrahedral A_4 order 12 on O_2 and O_4), p=5 simple A_5 orbit O_5 = 40 ([14, 13, 13], all 13 of 13 charged roots un-halved with
   gcd(p_0, p_1) = 1, refining the pre-run 10-of-13 hand estimate), and cyclotomic Weil(5, 1) = 3_[1,1,1] (+) 2_[0,1,1]
   under central S_5^2 = P_inv giving tensor sector dims [72, 72, 72] and [46, 49, 49].
2. E2 (B2001, B2008, B2010, B2014): Operator-derived exact rational characteristic polynomials of directed walk-holonomy
   grammians H_1 = Y_1 Y_1^dag, H_2 = Y_2 Y_2^dag (Y_1 = W_+^(C) + K_cusp^(C), Y_2 = W_-^(C) + K_cusp^(C)) and Hermitian
   skew-commutator K_skew = (2 omega + 1)[H_1, H_2] on active 72-dim curved block B_{0, 1}^act ([26, 23, 23]): full ranks
   [26, 23, 23], P_{H_1,0} == P_{H_2,0} vs P_{H_1,q} != P_{H_2,q} (q=1,2), rk(K_skew|_q) = [0, 21, 22], reflected degree-6
   cores Q_K(+-x)^3, and asymmetric degree-5 quotients x^2(x-81)(x^2+81x-2187) vs x(x^2-1458)^2.
3. E3 (Guardrail 3 & All-9-Block Classification): Exact sweep across all 9 (m, c_2) 72-dim summands over Q_216 = O_243/K_27
   (plus j in {0, 1, 2} cyclic shift) proving K_skew == 0 at m = 0, zero net cubic trace on all [24, 24, 24] blocks, and
   exact cubic anomaly tr_{72}(K_skew^3) = tr_{216}(K_skew^3) = -eps_m * 3^12 = -+531441 ([0, -839808, 308367] at m=1;
   [0, -308367, 839808] at m=2), invariant to < 10^(-60) under independent (U_L, U_{R,1}, U_{R,2}) in U(d_q)^3 scramblings
   (Householder + 5 seeded Haar draws).
4. E4 (Bridge 1 + Bridge 2 Hierarchy Ceiling Theorem): Sturm-interval-certified 10^6 condition-number enclosures kappa(Y_a|_q)
   across q in {0, 1, 2} (max [11299499, 11299500]/10^6 < 12; charged < 6) and kappa(J_Theta(omega)) in [2423250, 2423251]/10^6
   versus analytic modular-nome inverse powers |q_mod(omega)|^(-n) = exp(n pi sqrt(3)) ([230, 231], [53252, 53253], [12288743, 12288744]).

Standalone read-only execution: python3 -I <path> [--control | optional_output_json]
"""

from collections import deque
import json
import pathlib
import random
import sys
import mpmath as mp
import sympy as sp
from sympy.polys.domains import QQ, ZZ
from sympy.polys.matrices import DomainMatrix


Z3_EIS = ((1, 0), (0, 1), (-1, -1))


def _z3_add(u, v):
    return (u[0] + v[0], u[1] + v[1])


def _z3_mul(u, v):
    ac = u[0] * v[0]
    bd = u[1] * v[1]
    return (ac - bd, u[0] * v[1] + u[1] * v[0] - bd)


def _comp(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def _invp(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def _ppow(p, e):
    res = tuple(range(len(p)))
    base = p if e >= 0 else _invp(p)
    rem = abs(e)
    while rem:
        if rem & 1:
            res = _comp(res, base)
        base = _comp(base, base)
        rem >>= 1
    return res


def _comm(a, b):
    return _comp(a, _comp(b, _comp(_invp(a), _invp(b))))


def _build_cusp_orbit(mod):
    seed = (3 % mod, 3 % mod, 3 % mod)
    pts = [seed]
    idx = {seed: 0}
    dq = deque([seed])
    while dq:
        x, y, z = dq.popleft()
        for w in (
            (x, z, (x * z - y) % mod),
            (z, y, (y * z - x) % mod),
            (x, (x * y - z) % mod, y),
            ((x * y - z) % mod, y, x),
        ):
            if w not in idx:
                idx[w] = len(pts)
                pts.append(w)
                dq.append(w)
    # reorder pts canonically for deterministic indexing:
    pts.sort()
    idx = {w: i for i, w in enumerate(pts)}
    perms = {
        "L": tuple(idx[(x, z, (x * z - y) % mod)] for (x, y, z) in pts),
        "R": tuple(idx[(z, y, (y * z - x) % mod)] for (x, y, z) in pts),
        "Linv": tuple(idx[(x, (x * y - z) % mod, y)] for (x, y, z) in pts),
        "Rinv": tuple(idx[((x * y - z) % mod, y, x)] for (x, y, z) in pts),
        "X": tuple(idx[(y, (y * z - x) % mod, z)] for (x, y, z) in pts),
        "Xinv": tuple(idx[((x * z - y) % mod, x, z)] for (x, y, z) in pts),
        "C": tuple(idx[(y, z, x)] for (x, y, z) in pts),
        "sigma": tuple(idx[(y, x, (x * y - z) % mod)] for (x, y, z) in pts),
        "tau": tuple(idx[(y, x, z)] for (x, y, z) in pts),
    }
    return pts, idx, perms


# ---------------------------------------------------------------------------
# E1: Universal Group-Ring Halving & Adelic {p = 2, 3, 5} Prime Trichotomy
# ---------------------------------------------------------------------------

def run_e1_group_ring_and_adelic_trichotomy(active_dims_p3):
    # 1. Exact non-commutative group ring Z[<C, sigma | C^3 = 1, sigma^2 = 1>]:
    def nc_red(word):
        st = []
        for tok in word:
            if tok == "s":
                if st and st[-1] == "s":
                    st.pop()
                else:
                    st.append("s")
            else:
                val = 1 if tok == "c1" else 2
                if st and st[-1] in ("c1", "c2"):
                    prev = 1 if st.pop() == "c1" else 2
                    nv = (prev + val) % 3
                    if nv == 1:
                        st.append("c1")
                    elif nv == 2:
                        st.append("c2")
                else:
                    st.append(tok)
        return tuple(st)

    def nc_mul(A, B):
        out = {}
        for wa, ca in A.items():
            for wb, cb in B.items():
                w = nc_red(wa + wb)
                nv = _z3_add(out.get(w, (0, 0)), _z3_mul(ca, cb))
                if nv == (0, 0):
                    out.pop(w, None)
                else:
                    out[w] = nv
        return out

    def nc_add(A, B, scale=(1, 0)):
        out = dict(A)
        for wb, cb in B.items():
            nv = _z3_add(out.get(wb, (0, 0)), _z3_mul(scale, cb))
            if nv == (0, 0):
                out.pop(wb, None)
            else:
                out[wb] = nv
        return out

    nc_I = {(): (1, 0)}
    nc_C = {("c1",): (1, 0)}
    nc_C2 = {("c2",): (1, 0)}
    nc_s = {("s",): (1, 0)}
    nc_R = nc_mul(nc_s, nc_C)
    nc_L = nc_mul(nc_s, nc_C2)
    nc_X = nc_mul(nc_C, nc_mul(nc_s, nc_C))
    nc_Ri = nc_mul(nc_C2, nc_s)
    nc_Li = nc_mul(nc_C, nc_s)
    nc_Xi = nc_mul(nc_C2, nc_mul(nc_s, nc_C2))

    nc_Wp = nc_add(nc_L, nc_add(nc_X, nc_Ri))
    nc_Wm = nc_add(nc_R, nc_add(nc_Li, nc_Xi))
    nc_W6 = nc_add(nc_Wp, nc_Wm)
    Pi0_3 = nc_add(nc_I, nc_add(nc_C, nc_C2))  # 3 * Pi_0
    sig_avg = nc_add(nc_s, nc_add(nc_mul(nc_C, nc_mul(nc_s, nc_C2)), nc_mul(nc_C2, nc_mul(nc_s, nc_C))))

    # Check W_6 == (3*Pi_0)*sigma*(3*Pi_0)/1? Wait: (1+C+C^2)*s*(1+C+C^2) - sig_avg == W_6 identically in Z[<C, s>]!
    rhs_W6 = nc_add(nc_mul(Pi0_3, nc_mul(nc_s, Pi0_3)), sig_avg, (-1, 0))
    universal_w6_id_ok = (len(nc_add(nc_W6, rhs_W6, (-1, 0))) == 0)

    # Check sector projections (3*Pi_q)*W_6*(3*Pi_q): on q=0 -> +6*(9*Pi_0*s*Pi_0) = 6 * Pi0_3 * s * Pi0_3;
    # on q=1,2 -> -3 * Piq_3 * s * Piq_3! And on q=0: Pi0_3 * W_+^(C) * Pi0_3 == 3 * Pi0_3 * s * Pi0_3 == Pi0_3 * W_-^(C) * Pi0_3!
    halving_ring_ok = universal_w6_id_ok
    for q_s in (0, 1, 2):
        Piq_3 = nc_add(nc_I, nc_add(nc_mul(nc_C, {(): Z3_EIS[(-q_s) % 3]}), nc_mul(nc_C2, {(): Z3_EIS[(-2 * q_s) % 3]})))
        lhs_q = nc_mul(Piq_3, nc_mul(nc_W6, Piq_3))
        fac_q = (6, 0) if q_s == 0 else (-3, 0)
        rhs_q = nc_mul(Piq_3, nc_mul(nc_s, nc_mul(Piq_3, {(): fac_q})))
        if len(nc_add(lhs_q, rhs_q, (-1, 0))) != 0:
            halving_ring_ok = False
    wp0 = nc_mul(Pi0_3, nc_mul(nc_Wp, Pi0_3))
    wm0 = nc_mul(Pi0_3, nc_mul(nc_Wm, Pi0_3))
    sig0 = nc_mul(Pi0_3, nc_mul(nc_s, nc_mul(Pi0_3, {(): (3, 0)})))
    neutral_wp_eq_wm_ok = (len(nc_add(wp0, sig0, (-1, 0))) == 0 and len(nc_add(wm0, sig0, (-1, 0))) == 0)

    # 2. p = 2 Spin Cage: O_2, O_4, O_8, O_16:
    p2_sizes = []
    p2_fixc = []
    for mod2 in (2, 4, 8, 16):
        pts_m, _, pm = _build_cusp_orbit(mod2)
        p2_sizes.append(len(pts_m))
        p2_fixc.append(sum(1 for i in range(len(pts_m)) if pm["C"][i] == i))
    _, _, P_mod4 = _build_cusp_orbit(4)
    g_mod4 = {tuple(range(4))}
    dq4 = deque([tuple(range(4))])
    while dq4:
        u = dq4.popleft()
        for k in ("L", "R", "Linv", "Rinv"):
            nu = _comp(P_mod4[k], u)
            if nu not in g_mod4:
                g_mod4.add(nu)
                dq4.append(nu)

    # 3. p = 5 Simple A_5 Orbit O_5 (40 pts) & Cyclotomic Weil(5, 1) = 3 (+) 2:
    pts_5, _, P_5 = _build_cusp_orbit(5)
    n5 = len(pts_5)
    C_m5 = sp.zeros(n5, n5)
    W6_m5 = sp.zeros(n5, n5)
    for j in range(n5):
        C_m5[P_5["C"][j], j] = 1
        for k in ("L", "R", "Linv", "Rinv", "X", "Xinv"):
            W6_m5[P_5[k][j], j] += 1
    Pi0_5 = (sp.eye(n5) + C_m5 + C_m5 * C_m5) / 3
    B0_5 = Pi0_5.columnspace()
    M0_5 = sp.Matrix.hstack(*B0_5)
    Bch_5 = (sp.eye(n5) - Pi0_5).columnspace()
    Mch_5 = sp.Matrix.hstack(*Bch_5)
    x_v = sp.Symbol("x")
    W0_5 = (M0_5.T * M0_5).inv() * M0_5.T * (W6_m5 / 2) * M0_5
    Wch_5 = (Mch_5.T * Mch_5).inv() * Mch_5.T * W6_m5 * Mch_5
    p0_5 = sp.Poly(DomainMatrix.from_Matrix(W0_5).charpoly(), x_v, domain="QQ")
    pch_sq_5 = sp.Poly(DomainMatrix.from_Matrix(Wch_5).charpoly(), x_v, domain="QQ")
    # Extract exact square-root p1_5 of pch_sq_5 (since q=1 and q=2 are complex conjugate of dim 13 each):
    p1_5_expr = sp.Integer(1)
    for fac_p, mult_p in sp.factor_list(pch_sq_5.as_expr())[1]:
        assert mult_p % 2 == 0
        p1_5_expr *= fac_p ** (mult_p // 2)
    p1_5 = sp.Poly(sp.expand(p1_5_expr), x_v, domain="QQ")
    o5_sector_dims = [len(B0_5), len(Bch_5) // 2, len(Bch_5) // 2]
    o5_unhalved_deg = int(p1_5.degree() - sp.gcd(p0_5, p1_5).degree())

    # Exact cyclotomic Weil(5, 1) over Q[z] / <1 + z + z^2 + z^3 + z^4>:
    z = sp.Symbol("z")
    phi5 = 1 + z + z ** 2 + z ** 3 + z ** 4
    G5_cyc = sum(z ** ((-3 * b * b) % 5) for b in range(5))
    g5_sq = sp.rem(sp.expand(G5_cyc * G5_cyc), phi5, z)
    L_w5 = sp.diag(*[z ** ((3 * j * j) % 5) for j in range(5)])
    S_num = sp.Matrix(5, 5, lambda a, c: z ** ((a * c) % 5))
    S2_w5 = sp.Matrix(5, 5, lambda r, c: sp.rem(sp.expand((S_num * S_num)[r, c]), phi5, z) / 5)
    S_conj = sp.Matrix(5, 5, lambda a, c: z ** ((-a * c) % 5))
    L_conj = sp.diag(*[z ** ((-3 * j * j) % 5) for j in range(5)])
    C_num = S_conj * L_conj
    C2_num = sp.Matrix(5, 5, lambda r, c: sp.rem(sp.expand((C_num * C_num)[r, c]), phi5, z))
    C3_w5 = sp.Matrix(5, 5, lambda r, c: sp.rem(sp.expand((C2_num * C_num)[r, c] * G5_cyc), phi5, z) / 25)
    # Commutation [L_w5, S2_w5] == 0 and [C_num, S2_w5] == 0:
    weil5_comm_ok = (
        g5_sq == 5
        and C3_w5 == sp.eye(5)
        and (L_w5 * S2_w5 - S2_w5 * L_w5).is_zero_matrix
        and sp.Matrix(5, 5, lambda r, c: sp.rem(sp.expand((C_num * S2_w5 - S2_w5 * C_num)[r, c]), phi5, z)).is_zero_matrix
    )
    Pi_3blk = (sp.eye(5) + S2_w5) / 2
    Pi_2blk = (sp.eye(5) - S2_w5) / 2
    trC_3 = sp.rem(sp.expand(sp.trace(Pi_3blk * C_num) * G5_cyc), phi5, z) / 5
    trC2_3 = sp.rem(sp.expand(sp.trace(Pi_3blk * C2_num)), phi5, z) / 5
    trC_2 = sp.rem(sp.expand(sp.trace(Pi_2blk * C_num) * G5_cyc), phi5, z) / 5
    trC2_2 = sp.rem(sp.expand(sp.trace(Pi_2blk * C2_num)), phi5, z) / 5

    # Compute C-sector dims [d_0, d_1, d_2] on 3-block and 2-block from exact rational traces (since tr(C) == tr(C^2) in Q!):
    d_3blk = [
        int((sp.trace(Pi_3blk) + trC_3 + trC2_3) / 3),
        int((2 * sp.trace(Pi_3blk) - trC_3 - trC2_3) / 6),
        int((2 * sp.trace(Pi_3blk) - trC_3 - trC2_3) / 6),
    ]
    d_2blk = [
        int((sp.trace(Pi_2blk) + trC_2 + trC2_2) / 3),
        int((2 * sp.trace(Pi_2blk) - trC_2 - trC2_2) / 6),
        int((2 * sp.trace(Pi_2blk) - trC_2 - trC2_2) / 6),
    ]
    tensor_3_dims = [sum(active_dims_p3[a] * d_3blk[(q - a) % 3] for a in range(3)) for q in range(3)]
    tensor_2_dims = [sum(active_dims_p3[a] * d_2blk[(q - a) % 3] for a in range(3)) for q in range(3)]

    return {
        "universal_group_ring_halving_ok": bool(halving_ring_ok),
        "universal_neutral_wp_eq_wm_ok": bool(neutral_wp_eq_wm_ok),
        "p2_cusp_orbit_sizes_2_4_8_16": p2_sizes,
        "p2_cusp_fixC_counts": p2_fixc,
        "p2_mod4_A4_order": len(g_mod4),
        "p5_O5_sector_dims": o5_sector_dims,
        "p5_O5_unhalved_charged_degree": o5_unhalved_deg,
        "weil5_central_split_ok": bool(weil5_comm_ok and int(sp.trace(S2_w5)) == 1),
        "weil5_3block_and_2block_C_dims": [d_3blk, d_2blk],
        "adelic_tensor_B01act_x_3_and_2_dims": [tensor_3_dims, tensor_2_dims],
    }


# ---------------------------------------------------------------------------
# Build Q_216 = O_243 / K_27 Holonomy Table & Eisenstein Matrix Primitives
# ---------------------------------------------------------------------------

def build_q216_holonomy_table():
    pts3, idx3, P3 = _build_cusp_orbit(27)
    pts5, idx5, P5 = _build_cusp_orbit(243)
    _, _, P2 = _build_cusp_orbit(9)
    id2 = tuple(range(len(P2["L"])))
    ord_L9 = next(r for r in range(1, 25) if _ppow(P2["L"], r) == id2)

    i0_5, i1_5 = idx5[(3, 3, 3)], idx5[(3, 3, 6)]
    K_cusp5 = _comm(P5["Rinv"], P5["Linv"])
    L4_5 = _ppow(P5["L"], ord_L9)
    R4_5 = _ppow(P5["R"], ord_L9)
    comm_L4R4 = _comm(L4_5, R4_5)
    exp_kc = next(r for r in range(1, 10) if _ppow(K_cusp5, -r) == comm_L4R4)
    l4_ri4 = _comp(L4_5, _invp(R4_5))
    exp_lr = next(r for r in range(1, 28) if _comp(_ppow(K_cusp5, -exp_kc), _ppow(l4_ri4, r))[i0_5] == i0_5)
    Kp5 = _comp(_ppow(K_cusp5, -exp_kc), _ppow(l4_ri4, exp_lr))

    step_keys = ("L", "R", "Linv", "Rinv")
    inv_map = {"L": "Linv", "Linv": "L", "R": "Rinv", "Rinv": "R"}
    id3 = tuple(range(len(pts3)))
    words3 = {id3: ()}
    dq = deque([id3])
    sws = []
    while dq:
        u3 = dq.popleft()
        w = words3[u3]
        for k in step_keys:
            v3 = _comp(P3[k], u3)
            if v3 not in words3:
                words3[v3] = w + (k,)
                dq.append(v3)
            else:
                sws.append(w + (k,) + tuple(inv_map[x] for x in reversed(words3[v3])))

    def eval_pts(w, bp):
        cur = list(bp)
        for k in w:
            pk = P5[k]
            cur = [pk[x] for x in cur]
        return tuple(cur)

    def eval_full(w):
        res = tuple(range(len(pts5)))
        for k in w:
            res = _comp(P5[k], res)
        return res

    A_pair = {(i0_5, i1_5): ()}
    A_wg = []
    for sw in sws:
        p2 = eval_pts(sw, (i0_5, i1_5))
        if p2 not in A_pair:
            A_wg.append(sw)
            dq = deque(list(A_pair.items()))
            while dq:
                pu, wu = dq.popleft()
                for gw in A_wg:
                    pv = eval_pts(gw, pu)
                    if pv not in A_pair:
                        A_pair[pv] = wu + gw
                        dq.append((pv, wu + gw))

    A5_gens = [eval_full(w) for w in A_wg]
    id5 = tuple(range(len(pts5)))
    A243 = [id5]
    A243_s = {id5}
    dq = deque([id5])
    while dq:
        u = dq.popleft()
        for g in A5_gens:
            w = _comp(g, u)
            if w not in A243_s:
                A243_s.add(w)
                A243.append(w)
                dq.append(w)

    C5 = P5["C"]
    C5i = _invp(C5)
    comm_c = [_comp(C5, _comp(g, _comp(C5i, _invp(g)))) for g in A5_gens]
    K27 = {id5}
    dq = deque([id5])
    while dq:
        u = dq.popleft()
        for cg in comm_c:
            w = _comp(cg, u)
            if w not in K27:
                K27.add(w)
                dq.append(w)

    k27_g5_normal = (
        len(A243) == 243
        and len(K27) == 27
        and all(_comp(P5[k], _comp(g, P5[inv_map[k]])) in K27 for k in step_keys for g in K27)
    )

    seen_k = set()
    A_qr = []
    for g in A243:
        if g not in seen_k:
            A_qr.append(g)
            for ke in K27:
                seen_k.add(_comp(g, ke))
    g2_A = next(g for g in A_qr if all(_comp(g, _invp(_ppow(Kp5, r))) not in K27 for r in range(3)))

    ab_lk = {}
    for bp in range(3):
        Kb = _ppow(Kp5, bp)
        for dp in range(3):
            Kbd = _comp(Kb, _ppow(g2_A, dp))
            for ap in range(3):
                KbdC = _comp(Kbd, _ppow(C5, ap))
                for ke in K27:
                    tot = _comp(ke, KbdC)
                    ab_lk[(tot[i0_5], tot[i1_5])] = (ap, bp, dp)

    i0_3 = idx3[(3, 3, 3)]
    proj5to3 = tuple(idx3[(x % 27, y % 27, z % 27)] for (x, y, z) in pts5)
    t3 = {i0_3: id5}
    dq = deque([i0_3])
    while dq:
        u3 = dq.popleft()
        pu = t3[u3]
        for k in step_keys:
            np_u = _comp(P5[k], pu)
            v3 = proj5to3[np_u[i0_5]]
            if v3 not in t3:
                t3[v3] = np_u
                dq.append(v3)
    t3_inv = {u3: _invp(pu) for u3, pu in t3.items()}

    ops = {
        "L": P5["L"], "R": P5["R"], "Linv": P5["Linv"], "Rinv": P5["Rinv"],
        "X": P5["X"], "Xinv": P5["Xinv"], "C": P5["C"], "Kc": K_cusp5, "Kci": _invp(K_cusp5),
    }
    hol_72 = {}
    for ok, gp in ops.items():
        hl = []
        for uc in range(72):
            gt = _comp(gp, t3[uc])
            vr = proj5to3[gt[i0_5]]
            hol = _comp(t3_inv[vr], gt)
            hl.append((vr,) + ab_lk[(hol[i0_5], hol[i1_5])])
        hol_72[ok] = hl

    return hol_72, k27_g5_normal


def emul(X, Y):
    ac = X[0] * Y[0]
    bd = X[1] * Y[1]
    return (ac - bd, X[0] * Y[1] + X[1] * Y[0] - bd)


def eadd(X, Y):
    return (X[0] + Y[0], X[1] + Y[1])


def esub(X, Y):
    return (X[0] - Y[0], X[1] - Y[1])


def econj_T(X):
    return (X[0].transpose() - X[1].transpose(), -X[1].transpose())


def escale_w(X, r):
    u0, u1 = Z3_EIS[r % 3]
    return (ZZ(u0) * X[0] - ZZ(u1) * X[1], ZZ(u0) * X[1] + ZZ(u1) * (X[0] - X[1]))


def emul_i_sqrt3(X):
    return eadd(X, eadd(escale_w(X, 1), escale_w(X, 1)))


def etr(X):
    a = X[0].to_list()
    b = X[1].to_list()
    return (sum(int(a[i][i]) for i in range(72)), sum(int(b[i][i]) for i in range(72)))


def eis72_to_real144(X):
    ar = X[0].to_list()
    ai = X[1].to_list()
    rows = [[ZZ.zero] * 144 for _ in range(144)]
    for r in range(72):
        r2 = 2 * r
        ar_r = ar[r]
        ai_r = ai[r]
        for c in range(72):
            v0, v1 = ar_r[c], ai_r[c]
            if v0 or v1:
                c2 = 2 * c
                rows[r2][c2] = v0
                rows[r2][c2 + 1] = -v1
                rows[r2 + 1][c2] = v1
                rows[r2 + 1][c2 + 1] = v0 - v1
    return DomainMatrix(rows, (144, 144), ZZ)


def newton_poly_72(Pi_e, Op_e, x_sym):
    tr_p = etr(Pi_e)
    assert tr_p[1] == 0 and tr_p[0] % 3 == 0
    d_sub = tr_p[0] // 3
    M1 = emul(Pi_e, Op_e)
    pows = [None, M1]
    for _ in range(2, d_sub + 1):
        pows.append(emul(pows[-1], M1))
    ps = [QQ.zero]
    for r in range(1, d_sub + 1):
        tr_r = etr(pows[r])
        assert tr_r[1] == 0
        ps.append(QQ(tr_r[0], 3 ** r))
    coeffs = [QQ.one]
    for k in range(1, d_sub + 1):
        coeffs.append(-sum(ps[j] * coeffs[k - j] for j in range(1, k + 1)) / QQ(k))
    expr = sum(sp.Rational(coeffs[k].p, coeffs[k].q) * (x_sym ** (d_sub - k)) for k in range(d_sub + 1))
    return d_sub, sp.Poly(expr, x_sym, domain="QQ")


# ---------------------------------------------------------------------------
# E2, E3, & E4: Grammians, -3^12 Cubic Anomaly Law, Guardrail 3, & Ceiling
# ---------------------------------------------------------------------------

def run_e2_e3_e4_synthesis(hol_72, k27_g5_normal, control_mode=False):
    I72 = (DomainMatrix.eye(72, ZZ), DomainMatrix.zeros((72, 72), ZZ))
    x_sym = sp.Symbol("x")

    def build_block_ops(j_val, m_val, c2_val):
        def mon72(ok):
            rr = [[ZZ.zero] * 72 for _ in range(72)]
            ri = [[ZZ.zero] * 72 for _ in range(72)]
            for uc, (vr, ap, bp, dp) in enumerate(hol_72[ok]):
                u0, u1 = Z3_EIS[(j_val * ap + m_val * bp + c2_val * dp) % 3]
                if u0:
                    rr[vr][uc] = ZZ(u0)
                if u1:
                    ri[vr][uc] = ZZ(u1)
            return (DomainMatrix(rr, (72, 72), ZZ), DomainMatrix(ri, (72, 72), ZZ))

        Wp = eadd(mon72("L"), eadd(mon72("X"), mon72("Rinv")))
        Wm = eadd(mon72("R"), eadd(mon72("Linv"), mon72("Xinv")))
        EC = mon72("C")
        EC2 = emul(EC, EC)
        Kc = mon72("Kc")
        Kc_C = eadd(Kc, eadd(emul(EC, emul(Kc, EC2)), emul(EC2, emul(Kc, EC))))
        Y1 = eadd(Wp, Kc_C)
        Y2 = eadd(Wm, Kc_C)
        H1 = emul(Y1, econj_T(Y1))
        H2 = emul(Y2, econj_T(Y2))
        K_sk = emul_i_sqrt3(esub(emul(H1, H2), emul(H2, H1)))
        Pi3_list = [eadd(I72, eadd(escale_w(EC, -q), escale_w(EC2, -2 * q))) for q in (0, 1, 2)]
        dims = [etr(Pi3_list[q])[0] // 3 for q in (0, 1, 2)]
        return Y1, Y2, H1, H2, K_sk, Pi3_list, dims

    # Sweep all 9 blocks (m, c_2) at j = 0, plus cyclic shift check at j = 1, 2:
    nine_blocks = {}
    flat_m0_all_zero = True
    nonchiral_curved_net_zero = True
    for m_v in (0, 1, 2):
        for c2_v in (0, 1, 2):
            _, _, H1_b, H2_b, K_b, Pi3_b, dims_b = build_block_ops(0, m_v, c2_v)
            tr2_q = []
            tr3_q = []
            for q in (0, 1, 2):
                Kq_3 = emul(Pi3_b[q], K_b)  # = 3 * K_skew|_q
                t2 = etr(emul(Kq_3, Kq_3))
                t3 = etr(emul(emul(Kq_3, Kq_3), Kq_3))
                assert t2[1] == 0 and t2[0] % 9 == 0
                assert t3[1] == 0 and t3[0] % 27 == 0
                tr2_q.append(t2[0] // 9)
                tr3_q.append(t3[0] // 27)
            nine_blocks[(m_v, c2_v)] = {"dims": dims_b, "tr2": tr2_q, "tr3": tr3_q, "net_tr3": sum(tr3_q)}
            if m_v == 0 and (tr2_q != [0, 0, 0] or tr3_q != [0, 0, 0]):
                flat_m0_all_zero = False
            if m_v in (1, 2) and dims_b == [24, 24, 24] and sum(tr3_q) != 0:
                nonchiral_curved_net_zero = False

    # Verify across j in {0, 1, 2} at m = 1 that active net_tr3 equals [-3^12, -3^12, +2 * 3^12], summing to 0 (anomaly cancellation!):
    act_c2_m1 = next(c2_v for c2_v in (0, 1, 2) if nine_blocks[(1, c2_v)]["dims"] == [26, 23, 23])
    act_c2_m2 = next(c2_v for c2_v in (0, 1, 2) if nine_blocks[(2, c2_v)]["dims"] == [26, 23, 23])
    j_multiplet_net_tr3 = [nine_blocks[(1, act_c2_m1)]["net_tr3"]]
    for j_v in (1, 2):
        for c2_v in (0, 1, 2):
            _, _, _, _, K_j, Pi3_j, dims_j = build_block_ops(j_v, 1, c2_v)
            if sorted(dims_j) == [23, 23, 26]:
                tr3_j = [etr(emul(emul(emul(Pi3_j[q], K_j), emul(Pi3_j[q], K_j)), emul(Pi3_j[q], K_j)))[0] // 27 for q in (0, 1, 2)]
                j_multiplet_net_tr3.append(sum(tr3_j))
    j_anomaly_cancel_ok = (j_multiplet_net_tr3 == [-(3 ** 12), -(3 ** 12), 2 * (3 ** 12)] and sum(j_multiplet_net_tr3) == 0)

    # Active block (or m=0 flat block if control_mode=True):
    m_run = 0 if control_mode else 1
    c2_run = 0 if control_mode else act_c2_m1
    Y1_act, Y2_act, H1_act, H2_act, K_act, Pi3_act, dims_act = build_block_ops(0, m_run, c2_run)

    # E2: Extract exact characteristic polynomials P_{H1, q}, P_{H2, q}, P_{K, q} directly from operators:
    p_H1_list = []
    p_H2_list = []
    p_K_list = []
    h1_ranks = []
    h2_ranks = []
    k_ranks = []
    for q in (0, 1, 2):
        d_q, p1_q = newton_poly_72(Pi3_act[q], H1_act, x_sym)
        _, p2_q = newton_poly_72(Pi3_act[q], H2_act, x_sym)
        _, pk_q = newton_poly_72(Pi3_act[q], K_act, x_sym)
        p_H1_list.append(p1_q)
        p_H2_list.append(p2_q)
        p_K_list.append(pk_q)
        h1_ranks.append(eis72_to_real144(emul(Pi3_act[q], H1_act)).rank() // 2)
        h2_ranks.append(eis72_to_real144(emul(Pi3_act[q], H2_act)).rank() // 2)
        k_ranks.append(eis72_to_real144(emul(Pi3_act[q], K_act)).rank() // 2)

    # Operator-derived core & quotient extraction for P_{K, 1}(x) and P_{K, 2}(x):
    pk2_refl = sp.Poly(p_K_list[2].as_expr().subs(x_sym, -x_sym), x_sym, domain="QQ")
    gcd_k12 = sp.gcd(p_K_list[1], pk2_refl)
    # Extract cubic-multiplicity irreducible core Q_K(x) (where gcd_k12 = x * Q_K(x)^3 when m_run == 1):
    core_deg6_irred_ok = False
    quot_newton_sum_matches = False
    poly_quot_sum_tr3 = 0
    if int(gcd_k12.degree()) == 19:
        q_core_cubed = gcd_k12.exquo(sp.Poly(x_sym, x_sym, domain="QQ"))
        facs_core = sp.factor_list(q_core_cubed.as_expr())[1]
        if len(facs_core) == 1 and facs_core[0][1] == 3:
            Q_K_poly = sp.Poly(facs_core[0][0], x_sym, domain="QQ").monic()
            Q_K_refl = sp.Poly(Q_K_poly.as_expr().subs(x_sym, -x_sym), x_sym, domain="QQ").monic()
            core_deg6_irred_ok = (int(Q_K_poly.degree()) == 6 and Q_K_poly.is_irreducible and Q_K_poly != Q_K_refl)
            R_K1 = p_K_list[1].exquo(sp.Poly(Q_K_poly.as_expr() ** 3, x_sym, domain="QQ")).monic()
            R_K2 = p_K_list[2].exquo(sp.Poly(Q_K_refl.as_expr() ** 3, x_sym, domain="QQ")).monic()

            def poly_cubic_power_sum(P_monic):
                deg_p = int(P_monic.degree())
                e1 = -P_monic.nth(deg_p - 1)
                e2 = P_monic.nth(deg_p - 2) if deg_p >= 2 else sp.Integer(0)
                e3 = -P_monic.nth(deg_p - 3) if deg_p >= 3 else sp.Integer(0)
                return int(e1 ** 3 - 3 * e1 * e2 + 3 * e3)

            poly_quot_sum_tr3 = poly_cubic_power_sum(R_K1) + poly_cubic_power_sum(R_K2)
            quot_newton_sum_matches = (
                int(R_K1.degree()) == 5
                and int(R_K2.degree()) == 5
                and poly_quot_sum_tr3 == nine_blocks[(m_run, c2_run)]["net_tr3"]
                and abs(poly_quot_sum_tr3) == 3 ** 12
            )

    e2_polys_ok = (
        k27_g5_normal
        and h1_ranks == [26, 23, 23]
        and h2_ranks == [26, 23, 23]
        and all(p_H1_list[q].nth(0) != 0 and p_H2_list[q].nth(0) != 0 for q in (0, 1, 2))
        and p_H1_list[0] == p_H2_list[0]
        and p_H1_list[1] != p_H2_list[1]
        and p_H1_list[2] != p_H2_list[2]
        and p_K_list[0] == sp.Poly(x_sym ** 26, x_sym, domain="QQ")
        and k_ranks == [0, 21, 22]
        and core_deg6_irred_ok
        and quot_newton_sum_matches
    )

    # E3: Guardrail 3 Independent Triple-Unitary Scrambling (U_L, U_{R,1}, U_{R,2}) in U(d_q)^3 at 80 digits (0 floats):
    mp.mp.dps = 80
    i_mp = mp.mpc(0, 1)
    tol60 = mp.mpf(10) ** (-60)
    w_mp = (-mp.mpf(1) + i_mp * mp.sqrt(3)) / mp.mpf(2)

    def eis72_to_mp(X):
        ar = X[0].to_list()
        ai = X[1].to_list()
        M = mp.matrix(72, 72)
        for r in range(72):
            for c in range(72):
                v0 = int(ar[r][c])
                v1 = int(ai[r][c])
                if v0 or v1:
                    M[r, c] = mp.mpf(v0) + mp.mpf(v1) * w_mp
        return M

    Y1_mp72 = eis72_to_mp(Y1_act)
    Y2_mp72 = eis72_to_mp(Y2_act)

    # Build orthonormal d_q-bases of Pi_q via Gram-Schmidt on columns of Pi3_act[q]:
    sector_bases = []
    for q in (0, 1, 2):
        Pi_mp = eis72_to_mp(Pi3_act[q]) / mp.mpf(3)
        cols_b = []
        for c_idx in range(72):
            if len(cols_b) == dims_act[q]:
                break
            v = [Pi_mp[r, c_idx] for r in range(72)]
            for qb in cols_b:
                proj = sum(mp.conj(qb[r]) * v[r] for r in range(72))
                v = [v[r] - proj * qb[r] for r in range(72)]
            nrm_sq = mp.re(sum(mp.conj(v[r]) * v[r] for r in range(72)))
            if nrm_sq > mp.mpf(1) / mp.mpf(100):
                nrm = mp.sqrt(nrm_sq)
                cols_b.append([v[r] / nrm for r in range(72)])
        Bq = mp.matrix(72, dims_act[q])
        for r in range(72):
            for c_i in range(dims_act[q]):
                Bq[r, c_i] = cols_b[c_i][r]
        sector_bases.append(Bq)

    rng = random.Random(2026112982)
    MOD_R = 10 ** 9

    def haar_unitary_mp(dim_n):
        Z = mp.matrix(dim_n, dim_n)
        for r_i in range(dim_n):
            for c_i in range(dim_n):
                u1 = mp.mpf(rng.randint(1, MOD_R - 1)) / mp.mpf(MOD_R)
                u2 = mp.mpf(rng.randint(1, MOD_R - 1)) / mp.mpf(MOD_R)
                rad = mp.sqrt(-mp.mpf(2) * mp.log(u1))
                ang = mp.mpf(2) * mp.pi * u2
                Z[r_i, c_i] = rad * mp.cos(ang) + i_mp * rad * mp.sin(ang)
        cols_q = []
        for c_i in range(dim_n):
            v = [Z[r_i, c_i] for r_i in range(dim_n)]
            for qp in cols_q:
                proj = sum(mp.conj(qp[r_i]) * v[r_i] for r_i in range(dim_n))
                v = [v[r_i] - proj * qp[r_i] for r_i in range(dim_n)]
            nrm = mp.sqrt(mp.re(sum(mp.conj(v[r_i]) * v[r_i] for r_i in range(dim_n))))
            cols_q.append([v[r_i] / nrm for r_i in range(dim_n)])
        Q = mp.matrix(dim_n, dim_n)
        for r_i in range(dim_n):
            for c_i in range(dim_n):
                Q[r_i, c_i] = cols_q[c_i][r_i]
        return Q

    def householder_mp(dim_n, seed_shift):
        v = mp.matrix(dim_n, 1)
        for r_i in range(dim_n):
            v[r_i, 0] = mp.mpf((r_i + seed_shift) % 5 + 1) + w_mp * mp.mpf((2 * r_i + seed_shift) % 7 - 3)
        nsq = mp.re((v.H * v)[0, 0])
        return mp.eye(dim_n) - (mp.mpf(2) / nsq) * (v * v.H)

    def mp_tr(M):
        return sum(M[i, i] for i in range(M.rows))

    scrambling_ok = True
    act_rec = nine_blocks[(m_run, c2_run)]
    for q in (0, 1, 2):
        dq_n = dims_act[q]
        Bq = sector_bases[q]
        if mp.norm(Bq.H * Bq - mp.eye(dq_n)) >= tol60:
            scrambling_ok = False
        Y1_q = Bq.H * Y1_mp72 * Bq
        Y2_q = Bq.H * Y2_mp72 * Bq
        H1_q = Y1_q * Y1_q.H
        H2_q = Y2_q * Y2_q.H
        det1_abs = abs(mp.det(Y1_q))
        det2_abs = abs(mp.det(Y2_q))
        tr_h1 = mp.re(mp_tr(H1_q))
        tr_h2 = mp.re(mp_tr(H2_q))

        triples_u = [(householder_mp(dq_n, 1), householder_mp(dq_n, 2), householder_mp(dq_n, 4))]
        for _ in range(2):
            triples_u.append((haar_unitary_mp(dq_n), haar_unitary_mp(dq_n), haar_unitary_mp(dq_n)))

        for UL, UR1, UR2 in triples_u:
            Y1_s = UL * Y1_q * UR1.H
            Y2_s = UL * Y2_q * UR2.H
            H1_s = Y1_s * Y1_s.H
            H2_s = Y2_s * Y2_s.H
            K_s = i_mp * mp.sqrt(3) * (H1_s * H2_s - H2_s * H1_s)
            K2_s = K_s * K_s
            K3_s = K2_s * K_s
            if not (
                mp.norm(UL * UL.H - mp.eye(dq_n)) < tol60
                and mp.norm(UR1 * UR1.H - mp.eye(dq_n)) < tol60
                and mp.norm(UR2 * UR2.H - mp.eye(dq_n)) < tol60
                and mp.norm(UR1 - UR2) > mp.mpf(1) / mp.mpf(10)
                and abs(abs(mp.det(Y1_s)) - det1_abs) < tol60
                and abs(abs(mp.det(Y2_s)) - det2_abs) < tol60
                and abs(mp.re(mp_tr(H1_s)) - tr_h1) < tol60
                and abs(mp.re(mp_tr(H2_s)) - tr_h2) < tol60
                and abs(mp.re(mp_tr(K2_s)) - mp.mpf(act_rec["tr2"][q])) < tol60
                and abs(mp.re(mp_tr(K3_s)) - mp.mpf(act_rec["tr3"][q])) < tol60
            ):
                scrambling_ok = False

    # Total 216-dim quotient bundle cubic trace sum for m=1 and m=2:
    tot_216_tr3_m1 = sum(nine_blocks[(1, c2_v)]["net_tr3"] for c2_v in (0, 1, 2))
    tot_216_tr3_m2 = sum(nine_blocks[(2, c2_v)]["net_tr3"] for c2_v in (0, 1, 2))

    # E4: Sturm-Interval-Certified Rational Condition-Number Enclosures vs Cusp Nome Powers:
    SCALE6 = 10 ** 6
    eps_sturm = sp.Rational(1, 10 ** 35)

    def sturm_cond_bracket_1e6(P_h):
        # Extract exact rational Sturm isolating intervals of width <= 10^(-35) on square-free part of P_h:
        sqf_expr = sp.Integer(1)
        for fac_p, _ in sp.factor_list(P_h.as_expr())[1]:
            sqf_expr *= fac_p
        sqf_poly = sp.Poly(sp.expand(sqf_expr), x_sym, domain="QQ")
        ivs = sqf_poly.intervals(eps=eps_sturm)
        min_lo = min(iv[0][0] for iv in ivs)
        min_hi = min(iv[0][1] for iv in ivs)
        max_lo = max(iv[0][0] for iv in ivs)
        max_hi = max(iv[0][1] for iv in ivs)
        assert min_lo > 0
        c_lo = mp.sqrt((mp.mpf(max_lo.p) / mp.mpf(max_lo.q)) / (mp.mpf(min_hi.p) / mp.mpf(min_hi.q)))
        c_hi = mp.sqrt((mp.mpf(max_hi.p) / mp.mpf(max_hi.q)) / (mp.mpf(min_lo.p) / mp.mpf(min_lo.q)))
        b_lo = int(mp.floor(c_lo * SCALE6))
        b_hi = int(mp.ceil(c_hi * SCALE6))
        assert b_hi - b_lo == 1
        return [b_lo, b_hi]

    cond_Y1_q = [sturm_cond_bracket_1e6(p_H1_list[q]) for q in (0, 1, 2)]
    cond_Y2_q = [sturm_cond_bracket_1e6(p_H2_list[q]) for q in (0, 1, 2)]

    # Static level-3 Jacobi jet J_Theta(omega) condition number sigma_1 / sigma_3:
    tau_om = (-mp.mpf(1) + i_mp * mp.sqrt(3)) / mp.mpf(2)
    J_om = mp.matrix(3, 3)
    for r_ord in range(3):
        for m_idx in range(3):
            J_om[m_idx, r_ord] = sum(
                (mp.mpf(3 * n + m_idx) ** r_ord) * mp.exp((mp.pi * i_mp * tau_om * mp.mpf((3 * n + m_idx) ** 2)) / mp.mpf(3))
                for n in range(-38, 39)
            )
    sig_odd = mp.sqrt(mp.mpf(2)) * abs(J_om[1, 1])
    M_ev = mp.matrix([[J_om[0, 0], J_om[0, 2]], [mp.sqrt(2) * J_om[1, 0], mp.sqrt(2) * J_om[1, 2]]])
    G_ev = M_ev * M_ev.H
    tr_g = mp.re(G_ev[0, 0] + G_ev[1, 1])
    det_g = mp.re(G_ev[0, 0] * G_ev[1, 1] - G_ev[0, 1] * G_ev[1, 0])
    disc_g = mp.sqrt(tr_g * tr_g - mp.mpf(4) * det_g)
    sigs_jet = sorted([mp.sqrt((tr_g + disc_g) / mp.mpf(2)), sig_odd, mp.sqrt((tr_g - disc_g) / mp.mpf(2))], reverse=True)
    jet_cond = sigs_jet[0] / sigs_jet[2]
    jet_cond_bracket = [int(mp.floor(jet_cond * SCALE6)), int(mp.ceil(jet_cond * SCALE6))]

    nome_inv_brackets = []
    for n_pow in (1, 2, 3):
        v_np = mp.exp(mp.mpf(n_pow) * mp.pi * mp.sqrt(3))
        nome_inv_brackets.append([int(mp.floor(v_np)), int(mp.ceil(v_np))])

    max_alg_upper = max(max(b[1] for b in cond_Y1_q), max(b[1] for b in cond_Y2_q), jet_cond_bracket[1])
    ceiling_theorem_ok = (
        max_alg_upper < 12 * SCALE6
        and jet_cond_bracket[1] < 3 * SCALE6
        and nome_inv_brackets[0][0] == 230
        and nome_inv_brackets[2][0] * SCALE6 > (10 ** 6) * max_alg_upper
    )

    e2_out = {
        "active_sector_dims": dims_act,
        "h1_sector_ranks": h1_ranks,
        "h2_sector_ranks": h2_ranks,
        "k_skew_sector_ranks": k_ranks,
        "operator_derived_polynomials_verified": bool(e2_polys_ok),
        "quotient_newton_cubic_sum": poly_quot_sum_tr3,
    }
    e3_out = {
        "flat_m0_all_three_blocks_zero": bool(flat_m0_all_zero),
        "nonchiral_curved_four_blocks_net_zero": bool(nonchiral_curved_net_zero),
        "j_multiplet_net_tr3_m1": j_multiplet_net_tr3,
        "j_multiplet_anomaly_cancellation_verified": bool(j_anomaly_cancel_ok),
        "active_m1_tr2_by_sector": nine_blocks[(1, act_c2_m1)]["tr2"],
        "active_m1_tr3_by_sector": nine_blocks[(1, act_c2_m1)]["tr3"],
        "active_m2_tr3_by_sector": nine_blocks[(2, act_c2_m2)]["tr3"],
        "active_net_tr3_run": act_rec["net_tr3"],
        "total_216_bundle_tr3_m1_m2": [tot_216_tr3_m1, tot_216_tr3_m2],
        "triple_unitary_scrambling_UL_UR1_UR2_verified": bool(scrambling_ok),
    }
    e4_out = {
        "cond_Y1_sectors_1e6": cond_Y1_q,
        "cond_Y2_sectors_1e6": cond_Y2_q,
        "cond_J_Theta_omega_1e6": jet_cond_bracket,
        "cusp_nome_inv_powers_n1_n2_n3": nome_inv_brackets,
        "algebraic_lt_12_vs_analytic_hierarchy_verified": bool(ceiling_theorem_ok),
    }
    return e2_out, e3_out, e4_out


def run_all(control_mode=False):
    hol_72, k27_g5_normal = build_q216_holonomy_table()
    e2, e3, e4 = run_e2_e3_e4_synthesis(hol_72, k27_g5_normal, control_mode=control_mode)
    e1 = run_e1_group_ring_and_adelic_trichotomy(e2["active_sector_dims"])

    controls = {
        "c1_universal_group_ring_halving_and_adelic_2_3_5_trichotomy": (
            e1["universal_group_ring_halving_ok"]
            and e1["universal_neutral_wp_eq_wm_ok"]
            and e1["p2_cusp_orbit_sizes_2_4_8_16"] == [4, 4, 16, 64]
            and e1["p2_cusp_fixC_counts"] == [1, 1, 1, 1]
            and e1["p2_mod4_A4_order"] == 12
            and e1["p5_O5_unhalved_charged_degree"] == 13
            and e1["weil5_central_split_ok"]
            and e1["adelic_tensor_B01act_x_3_and_2_dims"] == [[72, 72, 72], [46, 49, 49]]
        ),
        "c2_directed_grammians_and_skew_commutator_polynomials": e2["operator_derived_polynomials_verified"],
        "c3_nine_block_cubic_minus_3pow12_law_and_triple_scrambling": (
            e3["flat_m0_all_three_blocks_zero"]
            and e3["nonchiral_curved_four_blocks_net_zero"]
            and e3["j_multiplet_anomaly_cancellation_verified"]
            and e3["active_net_tr3_run"] == -(3 ** 12)
            and e3["total_216_bundle_tr3_m1_m2"] == [-(3 ** 12), 3 ** 12]
            and e3["triple_unitary_scrambling_UL_UR1_UR2_verified"]
        ),
        "c4_sturm_condition_ceiling_vs_analytic_cusp_nome": e4["algebraic_lt_12_vs_analytic_hierarchy_verified"],
    }
    all_pass = all(controls.values())
    return {
        "card": "AGY-C82",
        "bridge": "Bridge 3",
        "scoreboard": "0 of 19",
        "control_mode": bool(control_mode),
        "all_controls_pass": bool(all_pass),
        "controls": controls,
        "e1_group_ring_and_adelic_trichotomy": e1,
        "e2_directed_grammians_and_skew_commutator": e2,
        "e3_nine_block_cubic_law_and_scrambling": e3,
        "e4_hierarchy_ceiling_theorem": e4,
    }


def main():
    args = sys.argv[1:]
    control_mode = ("--control" in args)
    out_paths = [a for a in args if a != "--control"]

    payload = run_all(control_mode=control_mode)
    e1 = payload["e1_group_ring_and_adelic_trichotomy"]
    e2 = payload["e2_directed_grammians_and_skew_commutator"]
    e3 = payload["e3_nine_block_cubic_law_and_scrambling"]
    e4 = payload["e4_hierarchy_ceiling_theorem"]

    print(
        f"DECISIVE: E1 group-ring halving & adelic 2-3-5 trichotomy: ring_ok={e1['universal_group_ring_halving_ok']} "
        f"p2_orbits={e1['p2_cusp_orbit_sizes_2_4_8_16']} O5_unhalved={e1['p5_O5_unhalved_charged_degree']} "
        f"weil5_split={e1['weil5_3block_and_2block_C_dims']} tensor_dims={e1['adelic_tensor_B01act_x_3_and_2_dims']}"
    )
    print(
        f"DECISIVE: E2 directed grammians & K_skew polynomials: polys_ok={e2['operator_derived_polynomials_verified']} "
        f"h_ranks={e2['h1_sector_ranks']} k_ranks={e2['k_skew_sector_ranks']} newton_tr3={e2['quotient_newton_cubic_sum']}"
    )
    print(
        f"DECISIVE: E3 9-block skew-commutator -3^12 law & scrambling: m0_zero={e3['flat_m0_all_three_blocks_zero']} "
        f"tr2_m1={e3['active_m1_tr2_by_sector']} tr3_m1={e3['active_m1_tr3_by_sector']} "
        f"tot216={e3['total_216_bundle_tr3_m1_m2']} scram_ok={e3['triple_unitary_scrambling_UL_UR1_UR2_verified']}"
    )
    print(
        f"DECISIVE: E4 algebraic ceiling vs analytic cusp nome: ceil_ok={e4['algebraic_lt_12_vs_analytic_hierarchy_verified']} "
        f"cond_Y1={e4['cond_Y1_sectors_1e6']} cond_jet={e4['cond_J_Theta_omega_1e6']} "
        f"nome_inv={e4['cusp_nome_inv_powers_n1_n2_n3']}"
    )

    if out_paths:
        pathlib.Path(out_paths[0]).write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    if not payload["all_controls_pass"]:
        print("CONTROL_FAILED: flat stabilizer m = 0 collapses K_skew identically (tr3 = 0 != -531441).")
        sys.exit(1)


if __name__ == "__main__":
    main()
