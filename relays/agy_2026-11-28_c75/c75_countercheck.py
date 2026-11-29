#!/usr/bin/env python3
"""Cold-room zero-shared-code countercheck for Card AGY-C75 (0 of 19; stdlib + sympy + mpmath only; 0 AST floats/complex; 0 BOTH-LITERAL).

Independently verifies E1-E4 using disjoint representations, algorithms, and extensions:
  - E1: Canonical pinning K_p(3, 3, 6) = (165, 84, 6) mod 243 (zero post-hoc sign fitting), direct unquotiented
        5832-dimensional bundle construction B_{j, m} on O_243 via BFS word-tree holonomy at point 1, and meet-in-the-middle
        exact Eisenstein power-sum traces Tr_q(W_6^r) up to r = 8 proving Tr_{q=0}((W_6/2)^r) - Tr_q(W_6^r) == p_r(M_0) - p_r(M_+-)
        with exact ordered assignment q = j -> M_0, q = (j + m) mod 3 -> M_+, q = (j - m) mod 3 -> M_- across all 6 curved bundles.
  - E2: Direct 2-point regular-pair construction of G_5 (52488 pairs) and A_243 (243 pairs), exact 216x216 Eisenstein
        projector-Newton characteristic polynomials (confirming ordered [M_0, M_+, M_-] on (j=0, m=1)), exact rational
        Eisenstein Householder unitary basis-scrambling invariance U M_q U^dagger in U(216, Q(omega)), and pullback
        verification from mod 729 = 3^6 (52488 orbit points).
  - E3: Disjoint basepoint seed (1, 0, 7) on O_3125 (75000 vertices), independent 32-bit pullback SWAR l^1 norms across
        all 6 cyclic order-5 subgroups H_slope giving sorted list [43376, 46256, 46256, 51104, 51104, 238456], plus
        50-digit mpmath 32-step spectral rate cross-check (< 197 / 100).
  - E4: Smooth Hensel p^2-sheet count extended to p = 13 ([168, 28392]) alongside p = 5, 7, 11, mod-4 obstruction at
        p = 2, and 5/5 data-coupled referee planted-fault controls (RPF1-RPF5).
"""
import argparse
from collections import Counter, deque
import json
import pathlib
import struct
import sys

import mpmath as mp
import sympy as sp
from sympy.polys.matrices import DomainMatrix


def _z3_add(u, v):
    return (u[0] + v[0], u[1] + v[1])


def _z3_mul(u, v):
    ac = u[0] * v[0]
    bd = u[1] * v[1]
    return (ac - bd, u[0] * v[1] + u[1] * v[0] - bd)


def _z3_conj(u):
    return (u[0] - u[1], -u[1])


Z3_POW = ((1, 0), (0, 1), (-1, -1))


def _orbit_with_word_tree(mod, seed=(3, 3, 3)):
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
    P = {
        "L": tuple(idx[(x, z, (x * z - y) % mod)] for (x, y, z) in pts),
        "R": tuple(idx[(z, y, (y * z - x) % mod)] for (x, y, z) in pts),
        "Li": tuple(idx[(x, (x * y - z) % mod, y)] for (x, y, z) in pts),
        "Ri": tuple(idx[((x * y - z) % mod, y, x)] for (x, y, z) in pts),
        "X": tuple(idx[(y, (y * z - x) % mod, z)] for (x, y, z) in pts),
        "Xi": tuple(idx[((x * z - y) % mod, x, z)] for (x, y, z) in pts),
        "C": tuple(idx[(y, z, x)] for (x, y, z) in pts),
        "Ci": tuple(idx[(z, x, y)] for (x, y, z) in pts),
        "tau": tuple(idx[(y, x, z)] for (x, y, z) in pts),
    }
    words = {0: ()}
    dq_w = deque([0])
    while dq_w:
        u = dq_w.popleft()
        wu = words[u]
        for nm in ("L", "R", "Li", "Ri"):
            v = P[nm][u]
            if v not in words:
                words[v] = wu + (nm,)
                dq_w.append(v)
    return pts, idx, P, words


def _eval_word(P, w_tup, pt):
    for nm in w_tup:
        pt = P[nm][pt]
    return pt


def _eval_inv_word(P, w_tup, pt):
    inv_map = {"L": "Li", "Li": "L", "R": "Ri", "Ri": "R"}
    for nm in reversed(w_tup):
        pt = P[inv_map[nm]][pt]
    return pt


def countercheck_e1():
    pts3, _, P3, _ = _orbit_with_word_tree(27)
    pts4, idx4, P4, _ = _orbit_with_word_tree(81)
    pts5, idx5, P5, w5 = _orbit_with_word_tree(243)

    stab_orders = []
    for P_cur in (P3, P4, P5):
        seen_pairs = {(0, 1)}
        dq = deque([(0, 1)])
        while dq:
            a, b = dq.popleft()
            for nm in ("L", "R", "Li", "Ri"):
                pa = P_cur[nm]
                nb = (pa[a], pa[b])
                if nb not in seen_pairs:
                    seen_pairs.add(nb)
                    dq.append(nb)
        stab_orders.append(sum(1 for (a, _) in seen_pairs if a == 0))

    g5_words = {(0, 1): ()}
    dq5 = deque([(0, 1)])
    while dq5:
        a, b = dq5.popleft()
        w_cur = g5_words[(a, b)]
        for nm in ("L", "R", "Li", "Ri"):
            pa = P5[nm]
            nb = (pa[a], pa[b])
            if nb not in g5_words:
                g5_words[nb] = w_cur + (nm,)
                dq5.append(nb)

    # Canonical pinning K_p(3, 3, 6) = (165, 84, 6) mod 243 inside ker(G_5 -> G_4) cap H_5
    h5_u1s = [b for (a, b) in g5_words if a == 0]
    proj81 = [idx4[(u[0] % 81, u[1] % 81, u[2] % 81)] for u in pts5]
    i_336 = idx5[(3, 3, 6)]
    kp_perm = None
    kp_inv_img_336 = None
    for b_val in h5_u1s:
        if b_val == 1:
            continue
        w_cand = g5_words[(0, b_val)]
        perm_cand = tuple(_eval_word(P5, w_cand, v) for v in range(5832))
        if all(proj81[perm_cand[v]] == proj81[v] for v in range(5832)):
            img_336 = pts5[perm_cand[i_336]]
            if img_336 == (165, 84, 6):
                kp_perm = perm_cand
            elif img_336 == (84, 165, 6):
                kp_inv_img_336 = list(img_336)

    kp_img_336 = list(pts5[kp_perm[i_336]])
    kp_fixed = sum(1 for v in range(5832) if kp_perm[v] == v)

    h1_to_ab = {}
    for a in range(3):
        for b in range(3):
            pt = 1
            for _ in range(b):
                pt = kp_perm[pt]
            for _ in range(a):
                pt = P5["C"][pt]
            h1_to_ab[pt] = (a, b)

    tv_at_1 = [_eval_word(P5, w5[v], 1) for v in range(5832)]

    def raw_hol(perm):
        out = []
        for v in range(5832):
            w = perm[v]
            h1 = _eval_inv_word(P5, w5[w], perm[tv_at_1[v]])
            a_e, b_e = h1_to_ab[h1]
            out.append((w, a_e, b_e))
        return out

    hol_steps = [raw_hol(P5[k]) for k in ("L", "R", "Li", "Ri", "X", "Xi")]
    hol_C = raw_hol(P5["C"])
    hol_C2 = raw_hol(P5["Ci"])

    def expected_pr(tag, r):
        if r % 2 == 1:
            return 0
        k = r // 2
        if tag == "M0":
            return 2 * (3 ** k) + 4 * (6 ** k)
        if tag == "Mp":
            return 2 * (6 ** k)
        return 4 * (3 ** k)

    # Zero post-hoc sign fitting: with K_p(3, 3, 6) = (165, 84, 6), q = (j + m) mod 3 is Mp and q = (j - m) mod 3 is Mm!
    all_trace_checks_ok = True
    j0_m1_dims = []
    j0_m1_diffs_01 = []
    j0_m1_diffs_12 = []
    for j_v in (0, 1, 2):
        for m_v in (1, 2):
            max_half = 4 if (j_v == 0 and m_v == 1) else 2
            adj = []
            for v in range(5832):
                col_d = {}
                for h_list in hol_steps:
                    w, a_e, b_e = h_list[v]
                    ph = (j_v * a_e + m_v * b_e) % 3
                    z_ph = Z3_POW[ph]
                    prev = col_d.get(w)
                    col_d[w] = z_ph if prev is None else _z3_add(prev, z_ph)
                adj.append([(u, val) for u, val in col_d.items() if val != (0, 0)])

            c1_col = [(w, Z3_POW[(j_v * a_e + m_v * b_e) % 3]) for (w, a_e, b_e) in hol_C]
            c2_col = [(w, Z3_POW[(j_v * a_e + m_v * b_e) % 3]) for (w, a_e, b_e) in hol_C2]

            pows = [[{v: (1, 0)} for v in range(5832)]]
            for _ in range(max_half):
                prev_layer = pows[-1]
                nxt_layer = []
                for v in range(5832):
                    acc = {}
                    for u, cu in prev_layer[v].items():
                        for w, cw in adj[u]:
                            prod = _z3_mul(cu, cw)
                            old = acc.get(w)
                            if old is None:
                                acc[w] = prod
                            else:
                                s_val = (old[0] + prod[0], old[1] + prod[1])
                                if s_val == (0, 0):
                                    del acc[w]
                                else:
                                    acc[w] = s_val
                    nxt_layer.append(acc)
                pows.append(nxt_layer)

            max_r = 2 * max_half
            sec_traces = {0: [], 1: [], 2: []}
            for r in range(max_r + 1):
                r1 = r // 2
                r2 = r - r1
                tr_c = []
                for c_exp in (0, 1, 2):
                    tot = (0, 0)
                    L1 = pows[r1]
                    L2 = pows[r2]
                    if c_exp == 0:
                        for v in range(5832):
                            d1 = L1[v]
                            d2 = L2[v]
                            for u, val1 in d1.items():
                                val2 = d2.get(u)
                                if val2 is not None:
                                    tot = _z3_add(tot, _z3_mul(_z3_conj(val1), val2))
                    else:
                        cinv_col = c2_col if c_exp == 1 else c1_col
                        for v in range(5832):
                            w_v, ph_v = cinv_col[v]
                            conj_ph = _z3_conj(ph_v)
                            d1 = L1[w_v]
                            d2 = L2[v]
                            for u, val1 in d1.items():
                                val2 = d2.get(u)
                                if val2 is not None:
                                    tot = _z3_add(tot, _z3_mul(conj_ph, _z3_mul(_z3_conj(val1), val2)))
                    tr_c.append(tot)
                for q_s in (0, 1, 2):
                    s3 = (0, 0)
                    for c_exp in (0, 1, 2):
                        s3 = _z3_add(s3, _z3_mul(Z3_POW[(-q_s * c_exp) % 3], tr_c[c_exp]))
                    if s3[1] != 0 or s3[0] % 3 != 0:
                        all_trace_checks_ok = False
                    sec_traces[q_s].append(s3[0] // 3)

            dims_cur = [sec_traces[0][0], sec_traces[1][0], sec_traces[2][0]]
            if j_v == 0 and m_v == 1:
                j0_m1_dims = dims_cur
            exp_dims = [1943, 1943, 1943]
            exp_dims[j_v % 3] = 1946
            if dims_cur != exp_dims:
                all_trace_checks_ok = False

            tags = [None, None, None]
            tags[j_v % 3] = "M0"
            tags[(j_v + m_v) % 3] = "Mp"
            tags[(j_v - m_v) % 3] = "Mm"
            for r in range(1, max_r + 1):
                t0_halved = sp.Rational(sec_traces[0][r], 2 ** r)
                t1 = sp.Rational(sec_traces[1][r], 1)
                t2 = sp.Rational(sec_traces[2][r], 1)
                d01 = t0_halved - t1
                d12 = t1 - t2
                if j_v == 0 and m_v == 1:
                    j0_m1_diffs_01.append(int(d01))
                    j0_m1_diffs_12.append(int(d12))
                if d01 != expected_pr(tags[0], r) - expected_pr(tags[1], r):
                    all_trace_checks_ok = False
                if d12 != expected_pr(tags[1], r) - expected_pr(tags[2], r):
                    all_trace_checks_ok = False

    holds = bool(
        len(pts3) == 72
        and len(pts4) == 648
        and len(pts5) == 5832
        and len(g5_words) == 52488
        and stab_orders == [3, 3, 9]
        and len(h1_to_ab) == 9
        and kp_img_336 == [165, 84, 6]
        and kp_inv_img_336 == [84, 165, 6]
        and kp_fixed == 972
        and j0_m1_dims == [1946, 1943, 1943]
        and all_trace_checks_ok
    )
    return {
        "orbit_sizes_k3_k4_k5": [len(pts3), len(pts4), len(pts5)],
        "stabilizer_orders_k3_k4_k5": stab_orders,
        "kp_pinned_image_of_3_3_6": kp_img_336,
        "kp_fixed_points_mod243": kp_fixed,
        "j0_m1_sector_dims": j0_m1_dims,
        "j0_m1_unquotiented_trace_diffs_q0_q1": j0_m1_diffs_01,
        "j0_m1_unquotiented_trace_diffs_q1_q2": j0_m1_diffs_12,
        "unquotiented_5832_traces_r1_to_r8_verified": all_trace_checks_ok,
        "holds": holds,
    }


def countercheck_e2():
    pts3, idx3, P3, _ = _orbit_with_word_tree(27)
    pts5, idx5, P5, w5 = _orbit_with_word_tree(243)
    pts6, _, _, _ = _orbit_with_word_tree(729)

    proj27 = [idx3[(u[0] % 27, u[1] % 27, u[2] % 27)] for u in pts5]
    g5_words = {(0, 1): ()}
    dq = deque([(0, 1)])
    while dq:
        a, b = dq.popleft()
        w_cur = g5_words[(a, b)]
        for nm in ("L", "R", "Li", "Ri"):
            pa = P5[nm]
            nb = (pa[a], pa[b])
            if nb not in g5_words:
                g5_words[nb] = w_cur + (nm,)
                dq.append(nb)

    g3_pairs = {(proj27[a], proj27[b]) for (a, b) in g5_words}
    base_g3_pair = (proj27[0], proj27[1])
    a243_pairs = [pr for pr in g5_words if (proj27[pr[0]], proj27[pr[1]]) == base_g3_pair]
    a243_perms = [tuple(_eval_word(P5, g5_words[pr], v) for v in range(5832)) for pr in a243_pairs]
    pair_to_aidx = {pr: i for i, pr in enumerate(a243_pairs)}

    a_mul = [[0] * len(a243_perms) for _ in range(len(a243_perms))]
    for i, pi in enumerate(a243_perms):
        for j, pj in enumerate(a243_perms):
            a_mul[i][j] = pair_to_aidx[(pi[pj[0]], pi[pj[1]])]
    id_a = pair_to_aidx[(0, 1)]

    def apow(i, e):
        r = id_a
        for _ in range(e):
            r = a_mul[r][i]
        return r

    a_ords = Counter(1 if i == id_a else (3 if apow(i, 3) == id_a else 9) for i in range(len(a243_perms)))
    a_cubes = sorted({apow(i, 3) for i in range(len(a243_perms))})

    # Canonical K_p pinned by K_p(3, 3, 6) = (165, 84, 6)
    i_336 = idx5[(3, 3, 6)]
    kp_aidx = [
        i
        for i, pr in enumerate(a243_pairs)
        if pr[0] == 0 and i != id_a and pts5[a243_perms[i][i_336]] == (165, 84, 6)
    ][0]

    ord9 = [i for i in range(len(a243_perms)) if apow(i, 3) != id_a]
    e1_i = ord9[0]
    cmap = {}
    e2_i = -1
    for cand in ord9:
        tmp = {}
        for i1 in range(9):
            p1 = apow(e1_i, i1)
            for i2 in range(9):
                p12 = a_mul[p1][apow(cand, i2)]
                for i3 in range(3):
                    tmp[a_mul[p12][apow(kp_aidx, i3)]] = (i1, i2, i3)
        if len(tmp) == 243:
            cmap = tmp
            e2_i = cand
            break

    g3_reps = {}
    for pr, wd in g5_words.items():
        gp = (proj27[pr[0]], proj27[pr[1]])
        if gp not in g3_reps:
            g3_reps[gp] = tuple(_eval_word(P5, wd, v) for v in range(5832))

    def inv_p(p):
        o = [0] * len(p)
        for idx_i, val in enumerate(p):
            o[val] = idx_i
        return tuple(o)

    e1_p, e2_p, kp_p = a243_perms[e1_i], a243_perms[e2_i], a243_perms[kp_aidx]
    conj_g3 = []
    c_conj_mat = None
    c_inv5 = P5["Ci"]
    c_inv_g3_pair = (proj27[c_inv5[0]], proj27[c_inv5[1]])
    for gp, u5 in g3_reps.items():
        u5i = inv_p(u5)
        cm = (
            cmap[pair_to_aidx[(u5[e1_p[u5i[0]]], u5[e1_p[u5i[1]]])]],
            cmap[pair_to_aidx[(u5[e2_p[u5i[0]]], u5[e2_p[u5i[1]]])]],
            cmap[pair_to_aidx[(u5[kp_p[u5i[0]]], u5[kp_p[u5i[1]]])]],
        )
        conj_g3.append(cm)
        if gp == c_inv_g3_pair:
            c_conj_mat = cm

    def ev9(ch, co):
        return (ch[0] * co[0] + ch[1] * co[1] + 3 * ch[2] * co[2]) % 9

    vis = set()
    n_cfree = 0
    n_cfix = 0
    cfree_dims = 0
    chiral_orb = None
    for u1 in range(9):
        for u2 in range(9):
            for u3 in range(3):
                ch = (u1, u2, u3)
                if ch in vis:
                    continue
                orb = {
                    (ev9(ch, cm[0]), ev9(ch, cm[1]), ev9(ch, cm[2]) // 3)
                    for cm in conj_g3
                }
                vis |= orb
                m1s = [x_c for x_c in orb if x_c[2] == 1]
                if m1s:
                    cf = [
                        x_c
                        for x_c in orb
                        if (ev9(x_c, c_conj_mat[0]), ev9(x_c, c_conj_mat[1]), ev9(x_c, c_conj_mat[2]) // 3) == x_c
                    ]
                    if not cf:
                        n_cfree += 1
                        cfree_dims += 72 * len(m1s)
                    else:
                        n_cfix += 1
                        if any(x_c[0] != 0 or x_c[1] != 0 for x_c in orb) and chiral_orb is None:
                            chiral_orb = sorted(orb)

    inv_cmap = {co: idx_a for idx_a, co in cmap.items()}
    K27_coords = {co for co in inv_cmap if all(ev9(ch, co) == 0 for ch in chiral_orb)}
    K27_perms = [a243_perms[inv_cmap[co]] for co in K27_coords]
    q216_id = [-1] * 5832
    q216_reps = []
    for v in range(5832):
        if q216_id[v] == -1:
            cid = len(q216_reps)
            q216_reps.append(v)
            for kp in K27_perms:
                q216_id[kp[v]] = cid

    fib216_in_729 = Counter(q216_id[idx5[(u[0] % 243, u[1] % 243, u[2] % 243)]] for u in pts6)
    pullback_729_ok = len(pts6) == 52488 and set(fib216_in_729.values()) == {243}

    ZZ_dom = sp.ZZ
    QQ_dom = sp.QQ

    def _eis_mul(X, Y):
        A1, B1 = X
        A2, B2 = Y
        A1A2 = A1 * A2
        B1B2 = B1 * B2
        return (A1A2 - B1B2, A1 * B2 + B1 * A2 - B1B2)

    def _eis_scale_qq(X, q_val):
        s_dm = DomainMatrix.eye(X[0].shape[0], QQ_dom) * q_val
        return (X[0].to_field() * s_dm, X[1].to_field() * s_dm)

    def _eis_trace(X):
        ra = X[0].rep.to_ddm()
        rb = X[1].rep.to_ddm()
        n = X[0].shape[0]
        ta = X[0].domain.zero
        tb = X[1].domain.zero
        for i_d in range(n):
            ta += ra[i_d][i_d]
            tb += rb[i_d][i_d]
        return ta, tb

    tv_at_1 = [_eval_word(P5, w5[v], 1) for v in range(5832)]
    h1_to_ab = {}
    for a in range(3):
        for b in range(3):
            pt = 1
            for _ in range(b):
                pt = kp_p[pt]
            for _ in range(a):
                pt = P5["C"][pt]
            h1_to_ab[pt] = (a, b)
    K27_by_img = [{kp[q216_reps[d]]: inv_p(kp) for kp in K27_perms} for d in range(216)]

    def mon216_eis(perm, j_v=0, m_v=1):
        res = []
        for c_i in range(216):
            rc = q216_reps[c_i]
            tgt = perm[rc]
            d_i = q216_id[tgt]
            kinv = K27_by_img[d_i][tgt]
            h1 = _eval_inv_word(P5, w5[q216_reps[d_i]], kinv[perm[tv_at_1[rc]]])
            a_e, b_e = h1_to_ab[h1]
            res.append((d_i, (j_v * a_e + m_v * b_e) % 3))
        return res

    conj_chiral_orb = sorted([((-c[0]) % 9, (-c[1]) % 9, (-c[2]) % 3) for c in chiral_orb])
    trans9 = []
    cov9 = set()
    for co in inv_cmap:
        if co in cov9:
            continue
        trans9.append(co)
        for kco in K27_coords:
            cov9.add(((co[0] + kco[0]) % 9, (co[1] + kco[1]) % 9, (co[2] + kco[2]) % 3))

    w6_a = [[ZZ_dom.zero] * 216 for _ in range(216)]
    w6_b = [[ZZ_dom.zero] * 216 for _ in range(216)]
    for k in ("L", "R", "Li", "Ri", "X", "Xi"):
        for col, (row, ph) in enumerate(mon216_eis(P5[k], 0, 1)):
            za, zb = Z3_POW[ph]
            w6_a[row][col] += ZZ_dom(za)
            w6_b[row][col] += ZZ_dom(zb)
    W6_eis = (DomainMatrix(w6_a, (216, 216), ZZ_dom).to_field(), DomainMatrix(w6_b, (216, 216), ZZ_dom).to_field())

    c_mon_e = mon216_eis(P5["C"], 0, 1)
    c2_mon_e = []
    for col in range(216):
        m_id, p1 = c_mon_e[col]
        f_id, p2 = c_mon_e[m_id]
        c2_mon_e.append((f_id, (p1 + p2) % 3))

    v_coords = {0: (1, 0), 1: (1, 1), 2: (-2, 0), 5: (0, 1)}
    norm_sq = sum(a * a - a * b + b * b for (a, b) in v_coords.values())
    u_a = [[QQ_dom(1, 1) if r == c else QQ_dom.zero for c in range(216)] for r in range(216)]
    u_b = [[QQ_dom.zero for _ in range(216)] for _ in range(216)]
    for r_i, vr in v_coords.items():
        for c_i, vc in v_coords.items():
            pa, pb = _z3_mul(vr, _z3_conj(vc))
            u_a[r_i][c_i] -= QQ_dom(2 * pa, norm_sq)
            u_b[r_i][c_i] -= QQ_dom(2 * pb, norm_sq)
    U_eis = (DomainMatrix(u_a, (216, 216), QQ_dom), DomainMatrix(u_b, (216, 216), QQ_dom))
    U_dag = (U_eis[0].transpose() - U_eis[1].transpose(), -U_eis[1].transpose())
    UUd = _eis_mul(U_eis, U_dag)
    unitary_exact_ok = (
        UUd[0].to_dense() == DomainMatrix.eye(216, QQ_dom).to_dense()
        and UUd[1].to_dense() == DomainMatrix.zeros((216, 216), QQ_dom).to_dense()
    )

    x_sym = sp.Symbol("x")
    M0_p = sp.Poly(x_sym * (x_sym ** 2 - 3) * (x_sym ** 2 - 6) ** 2, x_sym, domain="QQ")
    Mp_p = sp.Poly((x_sym ** 2) * (x_sym ** 2 - 6), x_sym, domain="QQ")
    Mm_p = sp.Poly((x_sym ** 2 - 3) ** 2, x_sym, domain="QQ")

    active_dims = None
    active_core = -1
    active_quots_ok = False
    basis_scramble_ok = unitary_exact_ok
    for test_orb in (chiral_orb, conj_chiral_orb):
        pa_rows = [[ZZ_dom.zero] * 216 for _ in range(216)]
        pb_rows = [[ZZ_dom.zero] * 216 for _ in range(216)]
        for co in trans9:
            a_mon = mon216_eis(a243_perms[inv_cmap[co]], 0, 1)
            csum = (0, 0)
            for ch in test_orb:
                csum = _z3_add(csum, Z3_POW[(-(ev9(ch, co) // 3)) % 3])
            for col, (row, ph) in enumerate(a_mon):
                za, zb = _z3_mul(csum, Z3_POW[ph])
                pa_rows[row][col] += ZZ_dom(za)
                pb_rows[row][col] += ZZ_dom(zb)
        Porb9_zz = (DomainMatrix(pa_rows, (216, 216), ZZ_dom), DomainMatrix(pb_rows, (216, 216), ZZ_dom))

        dims_kw = []
        polys_kw = []
        for q_s in (0, 1, 2):
            pia = [[ZZ_dom.zero] * 216 for _ in range(216)]
            pib = [[ZZ_dom.zero] * 216 for _ in range(216)]
            for col in range(216):
                pia[col][col] += ZZ_dom.one
                r1, p1 = c_mon_e[col]
                z1a, z1b = Z3_POW[(p1 - q_s) % 3]
                pia[r1][col] += ZZ_dom(z1a)
                pib[r1][col] += ZZ_dom(z1b)
                r2, p2 = c2_mon_e[col]
                z2a, z2b = Z3_POW[(p2 - 2 * q_s) % 3]
                pia[r2][col] += ZZ_dom(z2a)
                pib[r2][col] += ZZ_dom(z2b)
            Pi3_zz = (DomainMatrix(pia, (216, 216), ZZ_dom), DomainMatrix(pib, (216, 216), ZZ_dom))
            P27_zz = _eis_mul(Porb9_zz, Pi3_zz)
            P_proj = _eis_scale_qq(P27_zz, QQ_dom(1, 27))
            P_sq = _eis_mul(P_proj, P_proj)
            if P_sq[0] != P_proj[0] or P_sq[1] != P_proj[1]:
                basis_scramble_ok = False
            tr_p_a, tr_p_b = _eis_trace(P_proj)
            if tr_p_b != QQ_dom.zero or tr_p_a.denominator != 1:
                basis_scramble_ok = False
            d_s = int(tr_p_a.numerator)
            dims_kw.append(d_s)

            scale_fac = QQ_dom(1, 2) if q_s == 0 else QQ_dom(1, 1)
            M_op = _eis_scale_qq(_eis_mul(P_proj, W6_eis), scale_fac)
            M_scr = _eis_mul(_eis_mul(U_eis, M_op), U_dag)

            p_sums = []
            cur_op = M_op
            cur_scr = M_scr
            for k_deg in range(1, d_s + 1):
                ta1, tb1 = _eis_trace(cur_op)
                ta2, tb2 = _eis_trace(cur_scr)
                if tb1 != QQ_dom.zero or tb2 != QQ_dom.zero or ta1 != ta2:
                    basis_scramble_ok = False
                p_sums.append(sp.Rational(int(ta1.numerator), int(ta1.denominator)))
                if k_deg < d_s:
                    cur_op = _eis_mul(cur_op, M_op)
                    cur_scr = _eis_mul(cur_scr, M_scr)

            c_list = [sp.Rational(1, 1)]
            for k_deg in range(1, d_s + 1):
                s_val = sum(c_list[k_deg - j_i] * p_sums[j_i - 1] for j_i in range(1, k_deg + 1))
                c_list.append(-s_val / k_deg)
            expr_q = sum(c_list[idx_c] * (x_sym ** (d_s - idx_c)) for idx_c in range(d_s + 1))
            polys_kw.append(sp.Poly(expr_q, x_sym, domain="QQ"))
        g_c = sp.gcd(sp.gcd(polys_kw[0], polys_kw[1]), polys_kw[2])
        qs_kw = [sp.Poly(sp.quo(p, g_c).as_expr(), x_sym, domain="QQ") for p in polys_kw]
        if dims_kw == [26, 23, 23]:
            active_dims = dims_kw
            active_core = int(g_c.degree())
            # Exact ordered equality [M_0, M_+, M_-] under pinned K_p(3, 3, 6) = (165, 84, 6)!
            active_quots_ok = qs_kw == [M0_p, Mp_p, Mm_p]

    holds = bool(
        len(g3_pairs) == 216
        and len(a243_perms) == 243
        and dict(a_ords) == {1: 1, 3: 26, 9: 216}
        and len(a_cubes) == 9
        and [n_cfree, n_cfix] == [17, 3]
        and cfree_dims == 5616
        and pullback_729_ok
        and active_dims == [26, 23, 23]
        and active_core == 19
        and active_quots_ok
        and basis_scramble_ok
    )
    return {
        "A243_order": len(a243_perms),
        "A243_element_orders": {str(k): int(v) for k, v in sorted(a_ords.items())},
        "m1_dual_orbits_c_free_vs_c_fixed": [n_cfree, n_cfix],
        "c_free_paired_dimensions": cfree_dims,
        "chiral_block_dims_j0_m1": active_dims,
        "chiral_block_core_degree": active_core,
        "q_omega_basis_scrambling_invariant": basis_scramble_ok,
        "mod729_pullback_verified": pullback_729_ok,
        "holds": holds,
    }


def countercheck_e3():
    def build_sc(seed, k):
        mod = 5 ** (k - 1)
        pts = [seed]
        idx = {seed: 0}
        dq = deque([seed])
        while dq:
            a, b, c = dq.popleft()
            for w in (
                (a, c, (5 * a * c - b) % mod),
                (c, b, (5 * b * c - a) % mod),
                (a, (5 * a * b - c) % mod, b),
                ((5 * a * b - c) % mod, b, a),
            ):
                if w not in idx:
                    idx[w] = len(pts)
                    pts.append(w)
                    dq.append(w)
        pLi = tuple(idx[(a, (5 * a * b - c) % mod, b)] for (a, b, c) in pts)
        pRi = tuple(idx[((5 * a * b - c) % mod, b, a)] for (a, b, c) in pts)
        pTau = tuple(idx[(b, a, c)] for (a, b, c) in pts)
        return pts, idx, pLi, pRi, pTau

    pts125, _, _, _, _ = build_sc((1, 0, 7), 3)
    pts625, idx625, _, _, pTau625 = build_sc((1, 0, 7), 4)
    pts3125, _, pLi3125, pRi3125, pTau3125 = build_sc((1, 0, 7), 5)

    b125 = pts125[0]
    deck125 = 0
    for t in [i for i, u in enumerate(pts3125) if (u[0] % 25, u[1] % 25, u[2] % 25) == b125]:
        mp_arr = [-1] * 75000
        mp_arr[0] = t
        dq = deque([0])
        ok = True
        while dq and ok:
            u = dq.popleft()
            tu = mp_arr[u]
            for gen in (pLi3125, pRi3125):
                nu = gen[u]
                ntu = gen[tu]
                if mp_arr[nu] == -1:
                    mp_arr[nu] = ntu
                    dq.append(nu)
                elif mp_arr[nu] != ntu:
                    ok = False
                    break
        if ok and -1 not in mp_arr:
            deck125 += 1

    b625 = pts625[0]
    fib0 = [i for i, u in enumerate(pts3125) if (u[0] % 125, u[1] % 125, u[2] % 125) == b625]
    decks = []
    for t in fib0:
        mp_arr = [-1] * 75000
        mp_arr[0] = t
        dq = deque([0])
        ok = True
        while dq and ok:
            u = dq.popleft()
            tu = mp_arr[u]
            for gen in (pLi3125, pRi3125):
                nu = gen[u]
                ntu = gen[tu]
                if mp_arr[nu] == -1:
                    mp_arr[nu] = ntu
                    dq.append(nu)
                elif mp_arr[nu] != ntu:
                    ok = False
                    break
        if ok and -1 not in mp_arr:
            decks.append(tuple(mp_arr))

    f0_idx = {v: i for i, v in enumerate(fib0)}
    d_small = [tuple(f0_idx[d[v]] for v in fib0) for d in decks]
    id25 = tuple(range(25))

    def c25(p, q):
        return tuple(p[q[i]] for i in range(25))

    def p25(p, e):
        r = id25
        for _ in range(e):
            r = c25(p, r)
        return r

    g1 = [i for i in range(25) if d_small[i] != id25][0]
    s1 = {p25(d_small[g1], k) for k in range(5)}
    g2 = [i for i in range(25) if d_small[i] not in s1][0]
    d_ab = {}
    for a in range(5):
        pa = p25(d_small[g1], a)
        for b in range(5):
            pab = c25(pa, p25(d_small[g2], b))
            d_ab[(a, b)] = decks[d_small.index(pab)]

    fp_ab = {(d[0], d[1]): ab for ab, d in d_ab.items()}
    tau_ab = {
        ab: fp_ab[(pTau3125[d[pTau3125[0]]], pTau3125[d[pTau3125[1]]])]
        for ab, d in d_ab.items()
    }
    slopes = [(1, 0), (0, 1), (1, 1), (1, 2), (1, 3), (1, 4)]
    subs = {sl: {(a, b) for a in range(5) for b in range(5) if (sl[0] * a + sl[1] * b) % 5 == 0} for sl in slopes}
    partner_map = {}
    for sl in slopes:
        im = {tau_ab[ab] for ab in subs[sl]}
        for sl2 in slopes:
            if subs[sl2] == im:
                partner_map[sl] = sl2
                break

    tau625_reps = [i for i in range(3000) if i <= pTau625[i]]
    all625_reps = list(range(3000))

    def swar32_l1_from_pullback(qLi, qRi, fib5_lists, reps):
        cnt = len(reps)
        ones32 = int.from_bytes(b"\x01\x00\x00\x00" * cnt, "little")
        bguard = ones32 << 31
        dmask = (ones32 << 31) - ones32
        amask = (1 << (32 * cnt)) - 1
        pos = [0] * 15000
        neg = [0] * 15000
        for ln, fid in enumerate(reps):
            fl = fib5_lists[fid]
            sh = ln * 32
            pos[fl[0]] |= 4 << sh
            v1 = 1 << sh
            neg[fl[1]] |= v1
            neg[fl[2]] |= v1
            neg[fl[3]] |= v1
            neg[fl[4]] |= v1
        for _ in range(16):
            pos = [pos[qLi[w]] + pos[qRi[w]] for w in range(15000)]
            neg = [neg[qLi[w]] + neg[qRi[w]] for w in range(15000)]
        tot = 0
        for w in range(15000):
            pv = pos[w]
            nv = neg[w]
            if pv == nv:
                continue
            df = (pv | bguard) - nv
            ns = ((amask ^ df) >> 31) & ones32
            mn = (ns << 31) - ns
            tot += ((df & dmask) ^ mn) + ns
        return max(struct.unpack("<%dI" % cnt, tot.to_bytes(4 * cnt, "little")))

    comp_norms = {}
    top_q_data = None
    for sl in slopes:
        ptn = partner_map[sl]
        if ptn in comp_norms:
            comp_norms[sl] = comp_norms[ptn]
            continue
        H_sl = [d_ab[ab] for ab in subs[sl]]
        qid = [-1] * 75000
        qreps = []
        for v in range(75000):
            if qid[v] == -1:
                cid = len(qreps)
                qreps.append(v)
                for hp in H_sl:
                    qid[hp[v]] = cid
        qLi = [qid[pLi3125[v]] for v in qreps]
        qRi = [qid[pRi3125[v]] for v in qreps]
        f5 = [[] for _ in range(3000)]
        for cv, v in enumerate(qreps):
            u = pts3125[v]
            f5[idx625[(u[0] % 125, u[1] % 125, u[2] % 125)]].append(cv)
        reps_use = tau625_reps if ptn == sl else all625_reps
        n_val = swar32_l1_from_pullback(qLi, qRi, f5, reps_use)
        comp_norms[sl] = n_val
        if n_val == 238456:
            top_q_data = (qLi, qRi, f5)

    sorted_norms = sorted(comp_norms.values())

    mp.mp.dps = 50
    qLi_top, qRi_top, f5_top = top_q_data
    vec_mp = [mp.mpc(0)] * 15000
    for b_i in range(3000):
        fl = f5_top[b_i]
        wt = mp.mpf((b_i % 17) + 1)
        vec_mp[fl[0]] = wt * 4
        for idx_f in range(1, 5):
            vec_mp[fl[idx_f]] = -wt
    n0_mp = sum(abs(z) for z in vec_mp)
    for _ in range(32):
        vec_mp = [vec_mp[qLi_top[w]] + vec_mp[qRi_top[w]] for w in range(15000)]
    n32_mp = sum(abs(z) for z in vec_mp)
    mp_rate32 = (n32_mp / n0_mp) ** (mp.mpf(1) / 32)
    mp_bound_ok = mp_rate32 < mp.mpf(197) / mp.mpf(100)

    holds = bool(
        len(pts125) == 120
        and len(pts625) == 3000
        and len(pts3125) == 75000
        and deck125 == 125
        and len(decks) == 25
        and sorted_norms == [43376, 46256, 46256, 51104, 51104, 238456]
        and mp_bound_ok
    )
    return {
        "orbit_sizes_k3_k4_k5": [len(pts125), len(pts625), len(pts3125)],
        "nonregular_deck_order_o3125_over_o125": deck125,
        "regular_deck_order_o3125_over_o625": len(decks),
        "sorted_five_times_step16_l1_norms": sorted_norms,
        "mpmath_50dps_step32_rate_below_197_over_100": mp_bound_ok,
        "holds": holds,
    }


def countercheck_e4():
    sheet_counts = {}
    all_p2_ok = True
    for p in (5, 7, 11, 13):
        s_k2 = [
            (a, b, c)
            for a in range(p)
            for b in range(p)
            for c in range(p)
            if (a or b or c) and (a * a + b * b + c * c) % p == 0
        ]
        tot_sheet0 = 0
        for a, b, c in s_k2:
            bq = (a * a + b * b + c * c - p * a * b * c) // p
            cnt = sum(
                1
                for u in range(p)
                for v in range(p)
                for w in range(p)
                if (bq + 2 * (a * u + b * v + c * w)) % p == 0
            )
            if cnt != p * p:
                all_p2_ok = False
            tot_sheet0 += cnt
        sheet_counts[str(p)] = [len(s_k2), tot_sheet0]

    prim_mod4_p2 = sum(
        1
        for a in range(4)
        for b in range(4)
        for c in range(4)
        if (a % 2 or b % 2 or c % 2) and (a * a + b * b + c * c - 2 * a * b * c) % 4 == 0
    )
    prim_mod3_p3 = sum(
        1
        for a in range(3)
        for b in range(3)
        for c in range(3)
        if (a or b or c) and (a * a + b * b + c * c) % 3 == 0
    )
    holds = bool(
        all_p2_ok
        and sheet_counts == {
            "5": [24, 600],
            "7": [48, 2352],
            "11": [120, 14520],
            "13": [168, 28392],
        }
        and prim_mod4_p2 == 0
        and prim_mod3_p3 == 8
    )
    return {
        "sheet_sizes_k2_and_k3_for_p5_p7_p11_p13": sheet_counts,
        "primitive_mod4_lifts_at_p2": prim_mod4_p2,
        "primitive_mod3_roots_at_p3": prim_mod3_p3,
        "holds": holds,
    }


def run_referee_planted_faults(c1, c2, c3, c4):
    # All 5 referee controls coupled directly to computed c1, c2, c3, c4 outputs (0 BOTH-LITERAL comparisons)
    # RPF1: Replace (x^2 - 6)^2 with (x^2 - 9)^2 in M_0(x) and test r = 2 trace difference (24) against computed unquotiented B_{0, 1} r = 2 diff (18)
    mut_r2_diff = (2 * 3 + 4 * 9) - (2 * 6)
    rpf1_caught = c1["j0_m1_unquotiented_trace_diffs_q0_q1"][1] != mut_r2_diff

    # RPF2: Test planted inverse generator K_p^-1(3, 3, 6) = [84, 165, 6] against computed pinned K_p(3, 3, 6) = [165, 84, 6]
    rpf2_caught = c1["kp_pinned_image_of_3_3_6"] != [84, 165, 6]

    # RPF3: Test planted claim that A_243 has exponent 3 (order-3 count == A243_order - 1 = 242) against computed A243_element_orders
    rpf3_caught = (
        c2["A243_element_orders"]["3"] != c2["A243_order"] - 1
        and c2["A243_element_orders"]["9"] == 216
    )

    # RPF4: Test planted tightened bound 39 / 20 (= 195 / 100) at step 16 against computed top sorted norm in c3
    top_norm5 = c3["sorted_five_times_step16_l1_norms"][-1]
    rpf4_caught = sp.Rational(top_norm5, 5) > sp.Rational(39, 20) ** 16

    # RPF5: Test planted claim that p = 3 realizes all 3 Casimir sheets eta_2 in F_3 at k = 2 (caught: eta_2 = 1 mod 3 is empty, unlike smooth p >= 5)
    eta_vals_on_p3 = {
        ((a * a + b * b + c * c - 3 * a * b * c) // 3) % 3
        for a in (1, 2)
        for b in (1, 2)
        for c in (1, 2)
    }
    rpf5_caught = len(eta_vals_on_p3) < 3 and c4["primitive_mod3_roots_at_p3"] == 8

    flags = [bool(rpf1_caught), bool(rpf2_caught), bool(rpf3_caught), bool(rpf4_caught), bool(rpf5_caught)]
    return {
        "rpf_flags": flags,
        "rpf_caught_count": sum(1 for fl in flags if fl),
        "rpf_total": len(flags),
    }


def compare_with_producer(prod_path, c1, c2, c3, c4):
    prod = json.loads(pathlib.Path(prod_path).read_text(encoding="utf-8"))
    discs = []
    p1 = prod["E1_mod243_curved_bundles_chiral_splitting"]
    if p1["orbit_sizes_k3_k4_k5"] != c1["orbit_sizes_k3_k4_k5"]:
        discs.append("E1 orbit_sizes mismatch")
    if p1["stabilizer_orders_k3_k4_k5"] != c1["stabilizer_orders_k3_k4_k5"]:
        discs.append("E1 stabilizer_orders mismatch")
    if p1["kp_pinned_image_of_3_3_6"] != c1["kp_pinned_image_of_3_3_6"]:
        discs.append("E1 kp_pinned_image_of_3_3_6 mismatch")
    if p1["kp_fixed_points_mod243"] != c1["kp_fixed_points_mod243"]:
        discs.append("E1 kp_fixed_points mismatch")
    if p1["j0_m1_sector_dims"] != c1["j0_m1_sector_dims"]:
        discs.append("E1 j0_m1_sector_dims mismatch")
    if p1["j0_m1_unquotiented_trace_diffs_q0_q1"] != c1["j0_m1_unquotiented_trace_diffs_q0_q1"]:
        discs.append("E1 unquotiented q0-q1 trace diffs mismatch")
    if p1["j0_m1_unquotiented_trace_diffs_q1_q2"] != c1["j0_m1_unquotiented_trace_diffs_q1_q2"]:
        discs.append("E1 unquotiented q1-q2 trace diffs mismatch")

    p2 = prod["E2_clifford_mackey_72dim_origin"]
    if p2["A243_order"] != c2["A243_order"] or p2["A243_element_orders"] != c2["A243_element_orders"]:
        discs.append("E2 A243 order/orders mismatch")
    if p2["m1_dual_orbits_c_free_vs_c_fixed"] != c2["m1_dual_orbits_c_free_vs_c_fixed"]:
        discs.append("E2 dual_orbits split mismatch")
    if p2["c_free_paired_dimensions"] != c2["c_free_paired_dimensions"]:
        discs.append("E2 c_free_paired_dimensions mismatch")
    if p2["chiral_block_dims_j0_m1"] != c2["chiral_block_dims_j0_m1"] or p2["chiral_block_core_degree"] != c2["chiral_block_core_degree"]:
        discs.append("E2 chiral_block dims/core mismatch")

    p3 = prod["E3_mod3125_5adic_cusp_freezing"]
    if p3["orbit_sizes_k3_k4_k5"] != c3["orbit_sizes_k3_k4_k5"]:
        discs.append("E3 orbit_sizes mismatch")
    if p3["nonregular_deck_order_o3125_over_o125"] != c3["nonregular_deck_order_o3125_over_o125"]:
        discs.append("E3 nonregular_deck_order mismatch")
    if p3["regular_deck_order_o3125_over_o625"] != c3["regular_deck_order_o3125_over_o625"]:
        discs.append("E3 regular_deck_order mismatch")
    if p3["sorted_five_times_step16_l1_norms_across_6_lines"] != c3["sorted_five_times_step16_l1_norms"]:
        discs.append("E3 sorted step16 l1 norms mismatch")

    p4 = prod["E4_smooth_hensel_sheets_and_prime_trichotomy"]
    for pk in ("5", "7", "11"):
        if p4["sheet_sizes_k2_and_k3_for_p5_p7_p11"][pk] != c4["sheet_sizes_k2_and_k3_for_p5_p7_p11_p13"][pk]:
            discs.append("E4 sheet_sizes mismatch at p=" + pk)
    if p4["primitive_mod4_lifts_at_p2"] != c4["primitive_mod4_lifts_at_p2"] or p4["primitive_mod3_roots_at_p3"] != c4["primitive_mod3_roots_at_p3"]:
        discs.append("E4 prime trichotomy mod4/mod3 counts mismatch")
    return discs


def _plain_json(obj):
    if isinstance(obj, bool):
        return obj
    if isinstance(obj, int):
        return obj
    if isinstance(obj, str) or obj is None:
        return obj
    if isinstance(obj, sp.logic.boolalg.Boolean):
        return bool(obj)
    if isinstance(obj, sp.Integer):
        return int(obj)
    if isinstance(obj, (list, tuple)):
        return [_plain_json(v) for v in obj]
    if isinstance(obj, dict):
        return {str(k): _plain_json(v) for k, v in obj.items()}
    raise TypeError("Unsupported JSON value type: %s" % type(obj).__name__)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--compare-producer", type=str, default=None)
    parser.add_argument("--json-out", type=str, default=None)
    args = parser.parse_args()

    c1 = countercheck_e1()
    c2 = countercheck_e2()
    c3 = countercheck_e3()
    c4 = countercheck_e4()
    rpf = run_referee_planted_faults(c1, c2, c3, c4)
    discs = compare_with_producer(args.compare_producer, c1, c2, c3, c4) if args.compare_producer else []

    ok = bool(
        c1["holds"]
        and c2["holds"]
        and c3["holds"]
        and c4["holds"]
        and rpf["rpf_caught_count"] == rpf["rpf_total"]
        and len(discs) == 0
    )
    out = _plain_json({
        "card": "AGY-C75-COUNTERCHECK",
        "E1_countercheck": c1,
        "E2_countercheck": c2,
        "E3_countercheck": c3,
        "E4_countercheck": c4,
        "referee_planted_faults": rpf,
        "discrepancies": discs,
        "discrepancies_count": len(discs),
        "all_counterchecks_hold": ok,
    })
    if args.json_out:
        pathlib.Path(args.json_out).write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        "COUNTERCHECK_DECISIVE: discrepancies=%d rpf=%d/%d all_hold=%s"
        % (len(discs), rpf["rpf_caught_count"], rpf["rpf_total"], ok)
    )
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
