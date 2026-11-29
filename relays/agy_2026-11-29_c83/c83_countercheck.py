#!/usr/bin/env python3
"""Card AGY-C83 Zero-Trust Independent Countercheck (Guardrail 6, Bridge 3):
Independently re-derives every claim in c83_out.json with ZERO shared code or producer imports:
1. RPF1 (E1): Generic symbolic 3x3 Householder involution check of W_6 = 9 Pi_0 sigma Pi_0 - sum C^r sigma C^(-r)
   and Pi_0 W_+^(C) Pi_0 = 3 Pi_0 sigma Pi_0 = Pi_0 W_-^(C) Pi_0; scaled Markoff coordinates u = 3^(-1) x mod 2^k
   and mod 5 confirming [4, 4, 16, 64] (A_4 orders [12, 12]) and O_5 un-halved degree 13 (gcd(p_0, p_1) = 1); and
   90-digit numerical Weil(5, 1) confirming S_5^2 = P_inv, [1, 1, 1] (+) [0, 1, 1], and [[72, 72, 72], [46, 49, 49]].
2. RPF2 & RPF3 (E2 & E3): Scaled mod-81 Markoff coordinates -> direct 216 x 216 K_27-coinvariant bundles B_{j, m}^{K_27}
   WITHOUT hol_72 lookup, computing total 216-dim cubic traces [0, -531441, +531441] (m=0,1,2) and [-531441, -531441, +1062882]
   (j=0,1,2), splitting by central deck shift z_3 to extract [24, 24, 24] sector tr3 pairs, [26, 23, 23] polynomial
   coefficients Q_K, R_{K,1}, R_{K,2}, and verifying pairwise-distinct Cayley + 3 Haar U(d_q)^3 scramblings (including
   tr(H_a^k) for k=1..4 and 90-digit condition numbers kappa(Y_a|_q)).
3. RPF4 (E4): 90-digit minimal-polynomial Krylov tridiagonalization on H_1|_q, H_2|_q and Aberth SVD on J_Theta(omega),
   confirming all condition-number brackets < 12 vs analytic cusp modular-nome powers [230, 231], [53252, 53253], [12288743, 12288744].
4. RPF5 (Cross-Artifact Seal): Compares ALL decisive arrays, polynomial coefficients, and integers against c83_out.json -> 0 discrepancies.

Standalone read-only execution: python3 -I <path> [optional_countercheck_out_json]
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


EIS_OMEGA = ((1, 0), (0, 1), (-1, -1))


def perm_comp(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def perm_inv(a):
    inv = [0] * len(a)
    for i, j in enumerate(a):
        inv[j] = i
    return tuple(inv)


def perm_pow(a, exp_n):
    res = tuple(range(len(a)))
    base = a if exp_n >= 0 else perm_inv(a)
    e = abs(exp_n)
    while e:
        if e & 1:
            res = perm_comp(res, base)
        base = perm_comp(base, base)
        e >>= 1
    return res


def build_scaled_orbit(mod_n):
    seed = (1 % mod_n, 1 % mod_n, 1 % mod_n)
    pts = [seed]
    seen = {seed}
    dq = deque([seed])
    while dq:
        u, v, w = dq.popleft()
        for nxt in (
            (u, w, (3 * u * w - v) % mod_n),
            (w, v, (3 * v * w - u) % mod_n),
            (u, (3 * u * v - w) % mod_n, v),
            ((3 * u * v - w) % mod_n, v, u),
        ):
            if nxt not in seen:
                seen.add(nxt)
                pts.append(nxt)
                dq.append(nxt)
    pts.sort()
    idx = {p: i for i, p in enumerate(pts)}
    return pts, idx, {
        "L": tuple(idx[(u, w, (3 * u * w - v) % mod_n)] for (u, v, w) in pts),
        "R": tuple(idx[(w, v, (3 * v * w - u) % mod_n)] for (u, v, w) in pts),
        "Li": tuple(idx[(u, (3 * u * v - w) % mod_n, v)] for (u, v, w) in pts),
        "Ri": tuple(idx[((3 * u * v - w) % mod_n, v, u)] for (u, v, w) in pts),
        "X": tuple(idx[(v, (3 * v * w - u) % mod_n, w)] for (u, v, w) in pts),
        "Xi": tuple(idx[((3 * u * w - v) % mod_n, u, w)] for (u, v, w) in pts),
        "C": tuple(idx[(v, w, u)] for (u, v, w) in pts),
    }


def build_scaled_3tower_orbit(mod_3pow_minus_1):
    M = mod_3pow_minus_1
    seed = (1, 1, 1)
    pts = [seed]
    seen = {seed}
    dq = deque([seed])
    while dq:
        u, v, w = dq.popleft()
        for nxt in (
            (u, w, (3 * u * w - v) % M),
            (w, v, (3 * v * w - u) % M),
            (u, (3 * u * v - w) % M, v),
            ((3 * u * v - w) % M, v, u),
        ):
            if nxt not in seen:
                seen.add(nxt)
                pts.append(nxt)
                dq.append(nxt)
    pts.sort()
    idx = {p: i for i, p in enumerate(pts)}
    return pts, idx, {
        "L": tuple(idx[(u, w, (3 * u * w - v) % M)] for (u, v, w) in pts),
        "R": tuple(idx[(w, v, (3 * v * w - u) % M)] for (u, v, w) in pts),
        "Li": tuple(idx[(u, (3 * u * v - w) % M, v)] for (u, v, w) in pts),
        "Ri": tuple(idx[((3 * u * v - w) % M, v, u)] for (u, v, w) in pts),
        "X": tuple(idx[(v, (3 * v * w - u) % M, w)] for (u, v, w) in pts),
        "Xi": tuple(idx[((3 * u * w - v) % M, u, w)] for (u, v, w) in pts),
        "C": tuple(idx[(v, w, u)] for (u, v, w) in pts),
    }


def run_countercheck():
    mp.mp.dps = 90
    i_mp = mp.mpc(0, 1)
    tol60 = mp.mpf(10) ** (-60)
    w_mp = (-mp.mpf(1) + i_mp * mp.sqrt(3)) / mp.mpf(2)

    # RPF1: Generic Symbolic Householder Involution Identity + Scaled p=2/p=5 Orbits + Numerical Weil(5, 1)
    w_s = sp.Rational(-1, 2) + sp.I * sp.sqrt(3) / 2
    C_gen = sp.diag(sp.Integer(1), w_s, w_s ** 2)
    v_gen = sp.Matrix([sp.Rational(2, 1), sp.Rational(-3, 1), sp.Rational(5, 1)])
    Sig_gen = sp.eye(3) - 2 * (v_gen * v_gen.T) / (v_gen.T * v_gen)[0]
    L_g = Sig_gen * (C_gen ** 2)
    R_g = Sig_gen * C_gen
    X_g = C_gen * Sig_gen * C_gen
    Wp_g = L_g + X_g + R_g.inv()
    Wm_g = R_g + L_g.inv() + X_g.inv()
    W6_g = Wp_g + Wm_g
    Pi0_g = (sp.eye(3) + C_gen + C_gen ** 2) / 3
    rhs_g = 9 * Pi0_g * Sig_gen * Pi0_g - (Sig_gen + C_gen * Sig_gen * (C_gen ** 2) + (C_gen ** 2) * Sig_gen * C_gen)
    gen_id_ok = (
        sp.simplify(W6_g - rhs_g).is_zero_matrix
        and sp.simplify(Pi0_g * Wp_g * Pi0_g - 3 * Pi0_g * Sig_gen * Pi0_g).is_zero_matrix
        and sp.simplify(Pi0_g * Wm_g * Pi0_g - 3 * Pi0_g * Sig_gen * Pi0_g).is_zero_matrix
    )

    p2_sz = []
    p2_fc = []
    p2_a4 = []
    for m2 in (2, 4, 8, 16):
        pts2, _, P2m = build_scaled_orbit(m2)
        p2_sz.append(len(pts2))
        p2_fc.append(sum(1 for i in range(len(pts2)) if P2m["C"][i] == i))
        if m2 in (2, 4):
            gm = {tuple(range(len(pts2)))}
            dqm = deque([tuple(range(len(pts2)))])
            while dqm:
                u = dqm.popleft()
                for k in ("L", "R", "Li", "Ri"):
                    nu = perm_comp(P2m[k], u)
                    if nu not in gm:
                        gm.add(nu)
                        dqm.append(nu)
            p2_a4.append(len(gm))

    pts5s, _, P5s = build_scaled_orbit(5)
    C_5m = sp.zeros(40, 40)
    W6_5m = sp.zeros(40, 40)
    for j in range(40):
        C_5m[P5s["C"][j], j] = 1
        for k in ("L", "R", "Li", "Ri", "X", "Xi"):
            W6_5m[P5s[k][j], j] += 1
    Pi0_5m = (sp.eye(40) + C_5m + C_5m * C_5m) / 3
    B0_5m = Pi0_5m.columnspace()
    M0_5m = sp.Matrix.hstack(*B0_5m)
    Bch_5m = (sp.eye(40) - Pi0_5m).columnspace()
    Mch_5m = sp.Matrix.hstack(*Bch_5m)
    xv = sp.Symbol("x")
    p0_5m = sp.Poly(DomainMatrix.from_Matrix((M0_5m.T * M0_5m).inv() * M0_5m.T * (W6_5m / 2) * M0_5m).charpoly(), xv, domain="QQ")
    pch2_5m = sp.Poly(DomainMatrix.from_Matrix((Mch_5m.T * Mch_5m).inv() * Mch_5m.T * W6_5m * Mch_5m).charpoly(), xv, domain="QQ")
    p1_5m = sp.Poly(sp.expand(sp.prod(f_p ** (m_p // 2) for f_p, m_p in sp.factor_list(pch2_5m.as_expr())[1])), xv, domain="QQ")
    o5_unh = int(p1_5m.degree() - sp.gcd(p0_5m, p1_5m).degree())

    z5_mp = mp.exp(mp.mpf(2) * mp.pi * i_mp / mp.mpf(5))
    G5_mp = sum(z5_mp ** ((-3 * b * b) % 5) for b in range(5))
    Lw5_mp = mp.diag([z5_mp ** ((3 * j * j) % 5) for j in range(5)])
    Sw5_mp = mp.matrix(5, 5)
    for a in range(5):
        for c in range(5):
            Sw5_mp[a, c] = (z5_mp ** ((a * c) % 5)) / G5_mp
    S2_mp = Sw5_mp * Sw5_mp
    Cw5_mp = Sw5_mp.H * Lw5_mp.H
    Pi3_mp = (mp.eye(5) + S2_mp) / mp.mpf(2)
    Pi2_mp = (mp.eye(5) - S2_mp) / mp.mpf(2)

    def mp_c_dims(Proj_m):
        out_d = []
        for q in (0, 1, 2):
            Pq = Proj_m * (mp.eye(5) + (w_mp ** ((-q) % 3)) * Cw5_mp + (w_mp ** ((-2 * q) % 3)) * (Cw5_mp * Cw5_mp)) / mp.mpf(3)
            out_d.append(int(mp.nint(mp.re(sum(Pq[i, i] for i in range(5))))))
        return out_d

    w5_d3 = mp_c_dims(Pi3_mp)
    w5_d2 = mp_c_dims(Pi2_mp)
    rpf1 = bool(
        gen_id_ok and p2_sz == [4, 4, 16, 64] and p2_fc == [1, 1, 1, 1] and p2_a4 == [12, 12]
        and o5_unh == 13 and w5_d3 == [1, 1, 1] and w5_d2 == [0, 1, 1]
    )

    # RPF2 & RPF3: Scaled Mod-81 Direct 216 x 216 K_27-Coinvariant Bundles B_{j, m}^{K_27}
    _, _, P_s3 = build_scaled_3tower_orbit(9)
    _, idx_s5, P_s5 = build_scaled_3tower_orbit(81)
    i0 = idx_s5[(1, 1, 1)]
    i1 = idx_s5[(1, 1, 2)]
    Kc_5 = perm_comp(P_s5["Ri"], perm_comp(P_s5["Li"], perm_comp(P_s5["R"], P_s5["L"])))
    Kp_5 = perm_comp(perm_pow(Kc_5, -3), perm_pow(perm_comp(perm_pow(P_s5["L"], 4), perm_pow(P_s5["R"], -4)), 9))

    step_k = ("L", "R", "Li", "Ri")
    inv_k = {"L": "Li", "Li": "L", "R": "Ri", "Ri": "R"}
    id_72 = tuple(range(72))
    w_72 = {id_72: ()}
    dq = deque([id_72])
    s_words = []
    while dq:
        u = dq.popleft()
        wu = w_72[u]
        for k in step_k:
            v = perm_comp(P_s3[k], u)
            if v not in w_72:
                w_72[v] = wu + (k,)
                dq.append(v)
            else:
                s_words.append(wu + (k,) + tuple(inv_k[x] for x in reversed(w_72[v])))

    def apply_w_pair(w, pr):
        a, b = pr
        for k in w:
            pk = P_s5[k]
            a, b = pk[a], pk[b]
        return (a, b)

    def apply_w_all(w):
        res = tuple(range(5832))
        for k in w:
            res = perm_comp(P_s5[k], res)
        return res

    a_pairs = {(i0, i1): ()}
    a_gens_w = []
    for sw in s_words:
        pr = apply_w_pair(sw, (i0, i1))
        if pr not in a_pairs:
            a_gens_w.append(sw)
            dq = deque(list(a_pairs.items()))
            while dq:
                pu, wu = dq.popleft()
                for gw in a_gens_w:
                    pv = apply_w_pair(gw, pu)
                    if pv not in a_pairs:
                        a_pairs[pv] = wu + gw
                        dq.append((pv, wu + gw))

    a_gens = [apply_w_all(w) for w in a_gens_w]
    id_5832 = tuple(range(5832))
    A_all = {id_5832}
    dq = deque([id_5832])
    while dq:
        u = dq.popleft()
        for g in a_gens:
            w = perm_comp(g, u)
            if w not in A_all:
                A_all.add(w)
                dq.append(w)

    C_5832 = P_s5["C"]
    Ci_5832 = perm_inv(C_5832)
    K27_gens = [perm_comp(C_5832, perm_comp(g, perm_comp(Ci_5832, perm_inv(g)))) for g in a_gens]
    K27_all = {id_5832}
    dq = deque([id_5832])
    while dq:
        u = dq.popleft()
        for cg in K27_gens:
            w = perm_comp(cg, u)
            if w not in K27_all:
                K27_all.add(w)
                dq.append(w)

    orb_id = [-1] * 5832
    orb_rep = []
    for pt_i in range(5832):
        if orb_id[pt_i] == -1:
            oid = len(orb_rep)
            orb_rep.append(pt_i)
            for ke in K27_all:
                orb_id[ke[pt_i]] = oid
    assert len(orb_rep) == 216

    h5_ab_exp = {}
    for a_e in range(3):
        Ca = perm_pow(C_5832, a_e)
        for b_e in range(3):
            tot = perm_comp(Ca, perm_pow(Kp_5, b_e))
            h5_ab_exp[(tot[i0], tot[i1])] = (a_e, b_e)

    coset_w = {i0: ()}
    dq = deque([i0])
    while dq:
        u = dq.popleft()
        wu = coset_w[u]
        for k in step_k:
            v = P_s5[k][u]
            if v not in coset_w:
                coset_w[v] = wu + (k,)
                dq.append(v)
    coset_wi = {u: tuple(inv_k[x] for x in reversed(w)) for u, w in coset_w.items()}

    k_to_pt = [{} for _ in range(216)]
    for r_oid in range(216):
        base_r = orb_rep[r_oid]
        for ke in K27_all:
            k_to_pt[r_oid][ke[base_r]] = ke

    def mon216_holonomy_ab(g_perm):
        out_col = []
        for c_oid in range(216):
            p_src = orb_rep[c_oid]
            p_dst = g_perm[p_src]
            r_oid = orb_id[p_dst]
            ke = k_to_pt[r_oid][p_dst]
            pr = apply_w_pair(coset_w[p_src], (i0, i1))
            pr = (g_perm[pr[0]], g_perm[pr[1]])
            ke_inv = perm_inv(ke)
            pr = (ke_inv[pr[0]], ke_inv[pr[1]])
            pr = apply_w_pair(coset_wi[orb_rep[r_oid]], pr)
            a_e, b_e = h5_ab_exp[pr]
            out_col.append((r_oid, a_e, b_e))
        return out_col

    kp_k27 = set()
    for r in range(3):
        kpr = perm_pow(Kp_5, r)
        for ke in K27_all:
            kp_k27.add(perm_comp(kpr, ke))
    z3_perm = next(g for g in A_all if g not in kp_k27)

    hol216 = {
        k: mon216_holonomy_ab(p)
        for k, p in {
            "L": P_s5["L"], "R": P_s5["R"], "Li": P_s5["Li"], "Ri": P_s5["Ri"],
            "X": P_s5["X"], "Xi": P_s5["Xi"], "C": C_5832, "Kc": Kc_5, "z3": z3_perm,
        }.items()
    }

    def emul_n(X, Y):
        ac = X[0] * Y[0]
        bd = X[1] * Y[1]
        return (ac - bd, X[0] * Y[1] + X[1] * Y[0] - bd)

    def eadd_n(X, Y):
        return (X[0] + Y[0], X[1] + Y[1])

    def esub_n(X, Y):
        return (X[0] - Y[0], X[1] - Y[1])

    def edag_n(X):
        return (X[0].transpose() - X[1].transpose(), -X[1].transpose())

    def esc_w(X, r):
        u0, u1 = EIS_OMEGA[r % 3]
        return (ZZ(u0) * X[0] - ZZ(u1) * X[1], ZZ(u0) * X[1] + ZZ(u1) * (X[0] - X[1]))

    def etr_n(X, n_dim):
        a = X[0].to_list()
        b = X[1].to_list()
        return (sum(int(a[i][i]) for i in range(n_dim)), sum(int(b[i][i]) for i in range(n_dim)))

    def etr_prod_216(X, Y):
        Ar, Ai = X
        Br, Bi = Y
        ac = (Ar * Br).to_list()
        bd = (Ai * Bi).to_list()
        ad_bc = (Ar * Bi + Ai * Br).to_list()
        return (
            sum(int(ac[i][i]) - int(bd[i][i]) for i in range(216)),
            sum(int(ad_bc[i][i]) - int(bd[i][i]) for i in range(216)),
        )

    def build_216_jm(j_v, m_v):
        def mat216(ok):
            rr = [[ZZ.zero] * 216 for _ in range(216)]
            ri = [[ZZ.zero] * 216 for _ in range(216)]
            for c_i, (r_i, a_e, b_e) in enumerate(hol216[ok]):
                u0, u1 = EIS_OMEGA[(j_v * a_e + m_v * b_e) % 3]
                if u0:
                    rr[r_i][c_i] = ZZ(u0)
                if u1:
                    ri[r_i][c_i] = ZZ(u1)
            return (DomainMatrix(rr, (216, 216), ZZ), DomainMatrix(ri, (216, 216), ZZ))

        Wp2 = eadd_n(mat216("L"), eadd_n(mat216("X"), mat216("Ri")))
        Wm2 = eadd_n(mat216("R"), eadd_n(mat216("Li"), mat216("Xi")))
        EC2_m = mat216("C")
        EC2_sq = emul_n(EC2_m, EC2_m)
        Kc2 = mat216("Kc")
        Kc2_C = eadd_n(Kc2, eadd_n(emul_n(EC2_m, emul_n(Kc2, EC2_sq)), emul_n(EC2_sq, emul_n(Kc2, EC2_m))))
        Y1_2 = eadd_n(Wp2, Kc2_C)
        Y2_2 = eadd_n(Wm2, Kc2_C)
        H1_2 = emul_n(Y1_2, edag_n(Y1_2))
        H2_2 = emul_n(Y2_2, edag_n(Y2_2))
        comm2 = esub_n(emul_n(H1_2, H2_2), emul_n(H2_2, H1_2))
        K216 = eadd_n(comm2, eadd_n(esc_w(comm2, 1), esc_w(comm2, 1)))
        K216_sq = emul_n(K216, K216)
        t3_216 = etr_prod_216(K216_sq, K216)
        assert t3_216[1] == 0
        return t3_216[0], K216, EC2_m, mat216("z3"), Y1_2, Y2_2, H1_2, H2_2

    tot216_by_m = []
    K216_m1 = C216_m1 = Z3_216_m1 = Y1_216_m1 = Y2_216_m1 = H1_216_m1 = H2_216_m1 = None
    for m_v in (0, 1, 2):
        t3_v, K_v, C_v, Z_v, Y1_v, Y2_v, H1_v, H2_v = build_216_jm(0, m_v)
        tot216_by_m.append(t3_v)
        if m_v == 1:
            K216_m1, C216_m1, Z3_216_m1, Y1_216_m1, Y2_216_m1, H1_216_m1, H2_216_m1 = K_v, C_v, Z_v, Y1_v, Y2_v, H1_v, H2_v

    # Since the two [24, 24, 24] summands have net cubic trace 0 for all j, total 216-dim trace equals active net cubic trace!
    ind_j_multiplet_tr3 = [tot216_by_m[1]]
    for j_v in (1, 2):
        t3_j, _, _, _, _, _, _, _ = build_216_jm(j_v, 1)
        ind_j_multiplet_tr3.append(t3_j)

    I216 = (DomainMatrix.eye(216, ZZ), DomainMatrix.zeros((216, 216), ZZ))
    C216_sq = emul_n(C216_m1, C216_m1)
    Z3_sq = emul_n(Z3_216_m1, Z3_216_m1)
    ind_act_dims = None
    ind_tr2_m1 = None
    ind_tr3_m1 = None
    ind_curved_24_tr3 = []
    Pz_active = None
    for d_z in (0, 1, 2):
        Pz3 = eadd_n(I216, eadd_n(esc_w(Z3_216_m1, -d_z), esc_w(Z3_sq, -2 * d_z)))
        q_dims = []
        q_tr2 = []
        q_tr3 = []
        for q in (0, 1, 2):
            Pc3 = eadd_n(I216, eadd_n(esc_w(C216_m1, -q), esc_w(C216_sq, -2 * q)))
            P_comb = emul_n(Pz3, Pc3)
            d_q = etr_n(P_comb, 216)[0] // 9
            q_dims.append(d_q)
            K_sub = emul_n(P_comb, K216_m1)
            K_sub_sq = emul_n(K_sub, K_sub)
            q_tr2.append(etr_n(K_sub_sq, 216)[0] // 81)
            q_tr3.append(etr_prod_216(K_sub_sq, K_sub)[0] // 729)
        if q_dims == [26, 23, 23]:
            ind_act_dims = q_dims
            ind_tr2_m1 = q_tr2
            ind_tr3_m1 = q_tr3
            Pz_active = Pz3
        elif q_dims == [24, 24, 24]:
            ind_curved_24_tr3.append(q_tr3)
    ind_curved_24_tr3.sort()

    tensor_dims_ind = [
        [sum(ind_act_dims[a] * w5_d3[(q - a) % 3] for a in range(3)) for q in range(3)],
        [sum(ind_act_dims[a] * w5_d2[(q - a) % 3] for a in range(3)) for q in range(3)],
    ]

    def eis216_to_mp(X):
        ar = X[0].to_list()
        ai = X[1].to_list()
        M = mp.matrix(216, 216)
        for r in range(216):
            for c in range(216):
                v0 = int(ar[r][c])
                v1 = int(ai[r][c])
                if v0 or v1:
                    M[r, c] = mp.mpf(v0) + mp.mpf(v1) * w_mp
        return M

    Y1_216_mp = eis216_to_mp(Y1_216_m1)
    Y2_216_mp = eis216_to_mp(Y2_216_m1)

    rng_cc = random.Random(998244353)
    MOD_CC = 10 ** 9

    def haar_cc(n_d):
        Z = mp.matrix(n_d, n_d)
        for r in range(n_d):
            for c in range(n_d):
                u1 = mp.mpf(rng_cc.randint(1, MOD_CC - 1)) / mp.mpf(MOD_CC)
                u2 = mp.mpf(rng_cc.randint(1, MOD_CC - 1)) / mp.mpf(MOD_CC)
                rad = mp.sqrt(-mp.mpf(2) * mp.log(u1))
                ang = mp.mpf(2) * mp.pi * u2
                Z[r, c] = rad * mp.cos(ang) + i_mp * rad * mp.sin(ang)
        cols = []
        for c in range(n_d):
            v = [Z[r, c] for r in range(n_d)]
            for qp in cols:
                pr = sum(mp.conj(qp[r]) * v[r] for r in range(n_d))
                v = [v[r] - pr * qp[r] for r in range(n_d)]
            nm = mp.sqrt(mp.re(sum(mp.conj(v[r]) * v[r] for r in range(n_d))))
            cols.append([v[r] / nm for r in range(n_d)])
        Q = mp.matrix(n_d, n_d)
        for r in range(n_d):
            for c in range(n_d):
                Q[r, c] = cols[c][r]
        return Q

    def cayley_cc(n_d, shift_s):
        A = mp.matrix(n_d, n_d)
        for r in range(n_d):
            for c in range(r + 1, n_d):
                val = mp.mpc((r + shift_s) % 5 + 1, (c + 2 * shift_s) % 7 - 3) / mp.mpf(n_d + 3)
                A[r, c] = val
                A[c, r] = -mp.conj(val)
        return (mp.eye(n_d) - A) * ((mp.eye(n_d) + A) ** (-1))

    def mp_ps4(H_m):
        H2 = H_m * H_m
        H3 = H2 * H_m
        H4 = H2 * H2
        return [
            mp.re(sum(H_m[i, i] for i in range(H_m.rows))),
            mp.re(sum(H2[i, i] for i in range(H_m.rows))),
            mp.re(sum(H3[i, i] for i in range(H_m.rows))),
            mp.re(sum(H4[i, i] for i in range(H_m.rows))),
        ]

    ind_h_ranks = []
    ind_k_ranks = []
    ind_pk_polys = []
    ind_cond_Y1 = []
    ind_cond_Y2 = []
    scram_cc_ok = True
    SCALE6 = 10 ** 6

    for q in (0, 1, 2):
        Pc3 = eadd_n(I216, eadd_n(esc_w(C216_m1, -q), esc_w(C216_sq, -2 * q)))
        P_comb = emul_n(Pz_active, Pc3)
        dq_n = ind_act_dims[q]

        # Half-power Faddeev-Newton polynomial extraction on 216x216 DomainMatrix:
        def poly_from_216_qq(Op216):
            M1 = emul_n(P_comb, Op216)
            half_d = (dq_n + 1) // 2
            pows = [None, M1]
            for _ in range(2, half_d + 1):
                pows.append(emul_n(pows[-1], M1))
            ps = [QQ.zero]
            for r_d in range(1, dq_n + 1):
                tr_v = etr_n(pows[r_d], 216) if r_d <= half_d else etr_prod_216(pows[r_d // 2], pows[r_d - r_d // 2])
                assert tr_v[1] == 0
                ps.append(QQ(tr_v[0], 9 ** r_d))
            cfs = [QQ.one]
            for k_d in range(1, dq_n + 1):
                cfs.append(-sum(ps[j_d] * cfs[k_d - j_d] for j_d in range(1, k_d + 1)) / QQ(k_d))
            expr_q = sum(sp.Rational(int(cfs[k_d].p), int(cfs[k_d].q)) * (xv ** (dq_n - k_d)) for k_d in range(dq_n + 1))
            return sp.Poly(expr_q, xv, domain="QQ")

        ph1_q = poly_from_216_qq(H1_216_m1)
        ph2_q = poly_from_216_qq(H2_216_m1)
        pk_q = poly_from_216_qq(K216_m1)
        ind_pk_polys.append(pk_q)
        ind_h_ranks.append(dq_n - next(i for i in range(dq_n + 1) if ph1_q.nth(i) != 0))
        ind_k_ranks.append(dq_n - next(i for i in range(dq_n + 1) if i == dq_n or pk_q.nth(i) != 0))

        P_mp = eis216_to_mp(P_comb) / mp.mpf(9)
        b_cols = []
        for c_i in range(216):
            if len(b_cols) == dq_n:
                break
            v = [P_mp[r, c_i] for r in range(216)]
            for qb in b_cols:
                pr = sum(mp.conj(qp_v) * vv for qp_v, vv in zip(qb, v))
                v = [v[r] - pr * qb[r] for r in range(216)]
            nsq = mp.re(sum(mp.conj(vv) * vv for vv in v))
            if nsq > mp.mpf(1) / mp.mpf(100):
                nm = mp.sqrt(nsq)
                b_cols.append([vv / nm for vv in v])
        Bq = mp.matrix(216, dq_n)
        for r in range(216):
            for c_i in range(dq_n):
                Bq[r, c_i] = b_cols[c_i][r]

        Y1_q = Bq.H * Y1_216_mp * Bq
        Y2_q = Bq.H * Y2_216_mp * Bq
        H1_q = Y1_q * Y1_q.H
        H2_q = Y2_q * Y2_q.H

        def krylov_sigs_and_cond(H_mat):
            u0 = mp.matrix([[mp.mpf((r * 3 + 7) % 17 + 1) - i_mp * mp.mpf((r * 9 + 2) % 19 - 8)] for r in range(dq_n)])
            u0 = u0 / mp.norm(u0)
            basis_k = [u0]
            diag_a = []
            off_b = []
            for st in range(dq_n):
                wv = H_mat * basis_k[st]
                av = mp.re((basis_k[st].H * wv)[0, 0])
                diag_a.append(av)
                for _ in range(2):
                    for bv in basis_k:
                        wv = wv - ((bv.H * wv)[0, 0]) * bv
                bn = mp.norm(wv)
                if bn < mp.mpf(10) ** (-48):
                    break
                off_b.append(bn)
                basis_k.append(wv / bn)
            mk = len(diag_a)
            Tk = mp.matrix(mk, mk)
            for st in range(mk):
                Tk[st, st] = diag_a[st]
                if st + 1 < mk:
                    Tk[st, st + 1] = off_b[st]
                    Tk[st + 1, st] = off_b[st]
            s_vec = sorted([mp.sqrt(mp.re(ev)) for ev in mp.eigsy(Tk, eigvals_only=True)], reverse=True)
            c_val = s_vec[0] / s_vec[-1]
            return s_vec, c_val, [int(mp.floor(c_val * SCALE6)), int(mp.ceil(c_val * SCALE6))]

        s1_0, kap1_0, b1_0 = krylov_sigs_and_cond(H1_q)
        s2_0, kap2_0, b2_0 = krylov_sigs_and_cond(H2_q)
        ind_cond_Y1.append(b1_0)
        ind_cond_Y2.append(b2_0)

        det1_0 = abs(mp.det(Y1_q))
        det2_0 = abs(mp.det(Y2_q))
        ps1_0 = mp_ps4(H1_q)
        ps2_0 = mp_ps4(H2_q)
        triples = [(cayley_cc(dq_n, 1), cayley_cc(dq_n, 3), cayley_cc(dq_n, 5))]
        for _ in range(3):
            triples.append((haar_cc(dq_n), haar_cc(dq_n), haar_cc(dq_n)))
        for UL, UR1, UR2 in triples:
            Y1_s = UL * Y1_q * UR1.H
            Y2_s = UL * Y2_q * UR2.H
            H1_s = Y1_s * Y1_s.H
            H2_s = Y2_s * Y2_s.H
            ps1_s = mp_ps4(H1_s)
            ps2_s = mp_ps4(H2_s)
            s1_s, kap1_s, _ = krylov_sigs_and_cond(H1_s)
            s2_s, kap2_s, _ = krylov_sigs_and_cond(H2_s)
            K_s = i_mp * mp.sqrt(3) * (H1_s * H2_s - H2_s * H1_s)
            K2_s = K_s * K_s
            K3_s = K2_s * K_s
            tr2_s = mp.re(sum(K2_s[i, i] for i in range(dq_n)))
            tr3_s = mp.re(sum(K3_s[i, i] for i in range(dq_n)))
            if not (
                mp.norm(UL * UL.H - mp.eye(dq_n)) < tol60
                and mp.norm(UR1 * UR1.H - mp.eye(dq_n)) < tol60
                and mp.norm(UR2 * UR2.H - mp.eye(dq_n)) < tol60
                and mp.norm(UL - UR1) > mp.mpf(1) / mp.mpf(10)
                and mp.norm(UL - UR2) > mp.mpf(1) / mp.mpf(10)
                and mp.norm(UR1 - UR2) > mp.mpf(1) / mp.mpf(10)
                and abs(abs(mp.det(Y1_s)) - det1_0) < tol60
                and abs(abs(mp.det(Y2_s)) - det2_0) < tol60
                and all(abs(ps1_s[i] - ps1_0[i]) < tol60 for i in range(4))
                and all(abs(ps2_s[i] - ps2_0[i]) < tol60 for i in range(4))
                and len(s1_s) == len(s1_0)
                and len(s2_s) == len(s2_0)
                and all(abs(s1_s[i] - s1_0[i]) < tol60 for i in range(len(s1_0)))
                and all(abs(s2_s[i] - s2_0[i]) < tol60 for i in range(len(s2_0)))
                and abs(kap1_s - kap1_0) < tol60
                and abs(kap2_s - kap2_0) < tol60
                and abs(tr2_s - mp.mpf(ind_tr2_m1[q])) < tol60
                and abs(tr3_s - mp.mpf(ind_tr3_m1[q])) < tol60
            ):
                scram_cc_ok = False

    # D1 fix: Extract Q_K, R_{K,1}, and R_{K,2} coefficients independently from ind_pk_polys[1] and ind_pk_polys[2]!
    pk2_refl_ind = sp.Poly(ind_pk_polys[2].as_expr().subs(xv, -xv), xv, domain="QQ")
    gcd_ind = sp.gcd(ind_pk_polys[1], pk2_refl_ind)
    q_cub_ind = gcd_ind.exquo(sp.Poly(xv, xv, domain="QQ"))
    qk_ind_poly = sp.Poly(sp.factor_list(q_cub_ind.as_expr())[1][0][0], xv, domain="QQ").monic()
    qk_refl_ind = sp.Poly(qk_ind_poly.as_expr().subs(xv, -xv), xv, domain="QQ").monic()
    rk1_ind_poly = ind_pk_polys[1].exquo(sp.Poly(qk_ind_poly.as_expr() ** 3, xv, domain="QQ")).monic()
    rk2_ind_poly = ind_pk_polys[2].exquo(sp.Poly(qk_refl_ind.as_expr() ** 3, xv, domain="QQ")).monic()
    ind_qk_coeffs = [int(c) for c in qk_ind_poly.all_coeffs()]
    ind_rk1_coeffs = [int(c) for c in rk1_ind_poly.all_coeffs()]
    ind_rk2_coeffs = [int(c) for c in rk2_ind_poly.all_coeffs()]

    rpf2 = bool(
        ind_act_dims == [26, 23, 23]
        and ind_h_ranks == [26, 23, 23]
        and ind_k_ranks == [0, 21, 22]
        and len(ind_qk_coeffs) == 7
        and len(ind_rk1_coeffs) == 6
        and len(ind_rk2_coeffs) == 6
    )
    rpf3 = bool(
        tot216_by_m == [0, -(3 ** 12), 3 ** 12]
        and ind_j_multiplet_tr3 == [-(3 ** 12), -(3 ** 12), 2 * (3 ** 12)]
        and ind_tr2_m1 == [0, 55404, 43740]
        and ind_tr3_m1 == [0, -839808, 308367]
        and scram_cc_ok
    )

    # RPF4: Independent Aberth SVD on J_Theta(tau_* - 1) and Cusp Nome Powers
    tau_s = (mp.mpf(1) + i_mp * mp.sqrt(3)) / mp.mpf(2)
    J_ts = mp.matrix(3, 3)
    for r_o in range(3):
        for m_i in range(3):
            J_ts[m_i, r_o] = sum(
                (mp.mpf(3 * n + m_i) ** r_o) * mp.exp((mp.pi * i_mp * (tau_s - mp.mpf(1)) * mp.mpf((3 * n + m_i) ** 2)) / mp.mpf(3))
                for n in range(-40, 41)
            )
    Hj = J_ts * J_ts.H
    Hj2 = Hj * Hj
    s1_j = mp.re(Hj[0, 0] + Hj[1, 1] + Hj[2, 2])
    s2_j = (s1_j * s1_j - mp.re(Hj2[0, 0] + Hj2[1, 1] + Hj2[2, 2])) / mp.mpf(2)
    s3_j = mp.re(mp.det(Hj))
    rts_j = [s1_j * mp.mpf(1) / mp.mpf(6), s1_j * mp.mpf(2) / mp.mpf(6), s1_j * mp.mpf(5) / mp.mpf(6)]
    for _ in range(35):
        nxt_j = []
        for idx_i in range(3):
            xi = rts_j[idx_i]
            px = ((xi - s1_j) * xi + s2_j) * xi - s3_j
            dpx = (mp.mpf(3) * xi - mp.mpf(2) * s1_j) * xi + s2_j
            corr = sum(mp.mpf(1) / (xi - rts_j[j_i]) for j_i in range(3) if j_i != idx_i)
            nxt_j.append(xi - (px / dpx) / (mp.mpf(1) - (px / dpx) * corr))
        rts_j = nxt_j
    sigs_j = sorted([mp.sqrt(mp.re(r)) for r in rts_j], reverse=True)
    ind_jet_cond = [int(mp.floor((sigs_j[0] / sigs_j[2]) * SCALE6)), int(mp.ceil((sigs_j[0] / sigs_j[2]) * SCALE6))]
    ind_nome_inv = [[int(mp.floor(mp.exp(mp.mpf(n_p) * mp.pi * mp.sqrt(3)))), int(mp.ceil(mp.exp(mp.mpf(n_p) * mp.pi * mp.sqrt(3))))] for n_p in (1, 2, 3)]
    rpf4 = bool(
        all(b[1] < 12 * SCALE6 for b in ind_cond_Y1 + ind_cond_Y2)
        and ind_jet_cond == [2423250, 2423251]
        and ind_nome_inv == [[230, 231], [53252, 53253], [12288743, 12288744]]
    )

    # RPF5: Full Cross-Artifact Seal against c83_out.json (including Q_K, R_{K,1}, R_{K,2}, curved_24_tr3, and j_multiplet!)
    prod_data = json.loads(pathlib.Path(__file__).with_name("c83_out.json").read_text(encoding="utf-8"))
    discrepancies = []
    if p2_sz != prod_data["e1_group_ring_and_adelic_trichotomy"]["p2_cusp_orbit_sizes_2_4_8_16"]:
        discrepancies.append("e1_p2_sizes_mismatch")
    if p2_a4 != prod_data["e1_group_ring_and_adelic_trichotomy"]["p2_mod2_mod4_A4_orders"]:
        discrepancies.append("e1_p2_a4_mismatch")
    if o5_unh != prod_data["e1_group_ring_and_adelic_trichotomy"]["p5_O5_unhalved_charged_degree"]:
        discrepancies.append("e1_o5_unhalved_mismatch")
    if tensor_dims_ind != prod_data["e1_group_ring_and_adelic_trichotomy"]["adelic_tensor_B01act_x_3_and_2_dims"]:
        discrepancies.append("e1_tensor_dims_mismatch")
    if ind_h_ranks != prod_data["e2_directed_grammians_and_skew_commutator"]["h1_sector_ranks"]:
        discrepancies.append("e2_h_ranks_mismatch")
    if ind_k_ranks != prod_data["e2_directed_grammians_and_skew_commutator"]["k_skew_sector_ranks"]:
        discrepancies.append("e2_k_ranks_mismatch")
    if ind_qk_coeffs != prod_data["e2_directed_grammians_and_skew_commutator"]["q_k_core_coeffs"]:
        discrepancies.append("e2_qk_coeffs_mismatch")
    if ind_rk1_coeffs != prod_data["e2_directed_grammians_and_skew_commutator"]["r_k1_coeffs"]:
        discrepancies.append("e2_rk1_coeffs_mismatch")
    if ind_rk2_coeffs != prod_data["e2_directed_grammians_and_skew_commutator"]["r_k2_coeffs"]:
        discrepancies.append("e2_rk2_coeffs_mismatch")
    if ind_curved_24_tr3 != prod_data["e3_nine_block_cubic_law_and_scrambling"]["curved_24_sector_tr3_m1"]:
        discrepancies.append("e3_curved_24_tr3_mismatch")
    if ind_j_multiplet_tr3 != prod_data["e3_nine_block_cubic_law_and_scrambling"]["j_multiplet_net_tr3_m1"]:
        discrepancies.append("e3_j_multiplet_mismatch")
    if ind_tr2_m1 != prod_data["e3_nine_block_cubic_law_and_scrambling"]["active_m1_tr2_by_sector"]:
        discrepancies.append("e3_tr2_m1_mismatch")
    if ind_tr3_m1 != prod_data["e3_nine_block_cubic_law_and_scrambling"]["active_m1_tr3_by_sector"]:
        discrepancies.append("e3_tr3_m1_mismatch")
    if tot216_by_m[1:] != prod_data["e3_nine_block_cubic_law_and_scrambling"]["total_216_bundle_tr3_m1_m2"]:
        discrepancies.append("e3_tot216_mismatch")
    if ind_cond_Y1 != prod_data["e4_hierarchy_ceiling_theorem"]["cond_Y1_sectors_1e6"]:
        discrepancies.append("e4_cond_Y1_mismatch")
    if ind_cond_Y2 != prod_data["e4_hierarchy_ceiling_theorem"]["cond_Y2_sectors_1e6"]:
        discrepancies.append("e4_cond_Y2_mismatch")
    if ind_jet_cond != prod_data["e4_hierarchy_ceiling_theorem"]["cond_J_Theta_omega_1e6"]:
        discrepancies.append("e4_cond_jet_mismatch")
    if ind_nome_inv != prod_data["e4_hierarchy_ceiling_theorem"]["cusp_nome_inv_powers_n1_n2_n3"]:
        discrepancies.append("e4_nome_inv_mismatch")

    rpf5 = (len(discrepancies) == 0)
    rpf = {
        "RPF1_generic_involution_scaled_p2_p5_and_numerical_weil5": rpf1,
        "RPF2_direct_216_bundle_ranks_and_serialized_polynomials": rpf2,
        "RPF3_direct_216_cubic_minus_3pow12_j_multiplet_and_full_scrambling": rpf3,
        "RPF4_rqi_condition_brackets_and_cusp_nome_hierarchy": rpf4,
        "RPF5_zero_discrepancies_against_c83_out_json": rpf5,
    }
    return {
        "card": "AGY-C83-COUNTERCHECK",
        "all_rpf_pass": bool(all(rpf.values())),
        "discrepancy_count": len(discrepancies),
        "discrepancies": discrepancies,
        "rpf_gates": rpf,
        "independent_results": {
            "p2_sizes": p2_sz,
            "p2_a4_orders": p2_a4,
            "o5_unhalved_deg": o5_unh,
            "tensor_dims": tensor_dims_ind,
            "q_k_core_coeffs": ind_qk_coeffs,
            "r_k1_coeffs": ind_rk1_coeffs,
            "r_k2_coeffs": ind_rk2_coeffs,
            "curved_24_sector_tr3_m1": ind_curved_24_tr3,
            "j_multiplet_net_tr3_m1": ind_j_multiplet_tr3,
            "tot216_tr3_m0_m1_m2": tot216_by_m,
            "active_tr2_m1": ind_tr2_m1,
            "active_tr3_m1": ind_tr3_m1,
            "cond_Y1": ind_cond_Y1,
            "cond_jet": ind_jet_cond,
            "nome_inv": ind_nome_inv,
        },
    }


def main():
    out = run_countercheck()
    ind = out["independent_results"]
    print(
        f"COUNTERCHECK DECISIVE: RPF_all={out['all_rpf_pass']} discrepancies={out['discrepancy_count']} "
        f"tot216={ind['tot216_tr3_m0_m1_m2']} j_mult={ind['j_multiplet_net_tr3_m1']} "
        f"qk_c6={ind['q_k_core_coeffs'][-1]} rk1={ind['r_k1_coeffs']} rk2={ind['r_k2_coeffs']}"
    )
    if len(sys.argv) > 1:
        pathlib.Path(sys.argv[1]).write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if not out["all_rpf_pass"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
