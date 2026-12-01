#!/usr/bin/env python3
"""Independent Blind Cold-Read Verification of AGY-C107 (refiles Q0154) per Main's M68.

Built strictly from the 94-line markdown Claim Card text of AGY-C107 (c7c79fb59) alone,
with ZERO inspection of any .py or .json file on agy's branch (0 of 19, zero AST floats).
"""

from __future__ import annotations

from collections import deque
from fractions import Fraction
import hashlib
import json
import sys

import flint
import mpmath as mp
import sympy as sp


def build_level_orbit(k: int):
    mod = 3 ** k

    def m_c(u):
        return (u[1], u[2], u[0])

    def m_sig(u):
        return (u[1], u[0], (u[0] * u[1] - u[2]) % mod)

    def m_l(u):
        return (u[0], u[2], (u[0] * u[2] - u[1]) % mod)

    def m_r(u):
        return (u[2], u[1], (u[1] * u[2] - u[0]) % mod)

    def m_li(u):
        return (u[0], (u[0] * u[1] - u[2]) % mod, u[1])

    def m_ri(u):
        return ((u[0] * u[1] - u[2]) % mod, u[1], u[0])

    def m_x(u):
        return (u[1], (u[1] * u[2] - u[0]) % mod, u[2])

    def m_xi(u):
        return ((u[0] * u[2] - u[1]) % mod, u[0], u[2])

    seed = (3, 3, 3)
    seen = {seed}
    q = deque([seed])
    while q:
        u = q.popleft()
        for nxt in (m_l(u), m_r(u), m_li(u), m_ri(u)):
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    orb = sorted(seen)
    idx = {u: i for i, u in enumerate(orb)}

    # Check composition identities on all u in orb
    for u in orb:
        c2u = m_c(m_c(u))
        assert m_sig(c2u) == m_l(u)
        assert m_sig(m_c(u)) == m_r(u)
        assert m_c(m_sig(m_c(u))) == m_x(u)
        assert m_c(m_l(c2u)) == m_x(u)
        assert m_l(m_li(u)) == u and m_li(m_l(u)) == u
        assert m_r(m_ri(u)) == u and m_ri(m_r(u)) == u
        assert m_x(m_xi(u)) == u and m_xi(m_x(u)) == u

    perms = {
        "C": [idx[m_c(u)] for u in orb],
        "sig": [idx[m_sig(u)] for u in orb],
        "L": [idx[m_l(u)] for u in orb],
        "R": [idx[m_r(u)] for u in orb],
        "Li": [idx[m_li(u)] for u in orb],
        "Ri": [idx[m_ri(u)] for u in orb],
        "X": [idx[m_x(u)] for u in orb],
        "Xi": [idx[m_xi(u)] for u in orb],
    }
    return orb, idx, perms


def comp_perm(p_f, p_g):
    """Composition (f o g)(i) = f(g(i))."""
    return [p_f[p_g[i]] for i in range(len(p_f))]


def inv_perm(p_f):
    out = [0] * len(p_f)
    for i, v in enumerate(p_f):
        out[v] = i
    return out


def pow_perm(p_f, e: int):
    n = len(p_f)
    res = list(range(n))
    base = inv_perm(p_f) if e < 0 else list(p_f)
    k = abs(e)
    while k:
        if k & 1:
            res = comp_perm(res, base)
        base = comp_perm(base, base)
        k >>= 1
    return res


def bfs_dist_from_set(n: int, srcs: list[int], move_perms: list[list[int]]) -> list[int]:
    dist = [-1] * n
    q = deque()
    for s in srcs:
        dist[s] = 0
        q.append(s)
    while q:
        u = q.popleft()
        du = dist[u]
        for mp_p in move_perms:
            v = mp_p[u]
            if dist[v] == -1:
                dist[v] = du + 1
                q.append(v)
    assert all(d >= 0 for d in dist)
    return dist


def schur_complement_fmpq(n: int, fix_idx: list[int], adj_cols: list[list[int]], mu: int):
    """Exact rational 3x3 Schur complement Sigma(mu I - A) = L_FF - L_FB L_BB^-1 L_BF via flint.fmpq_mat."""
    # Note: (P_M)_{M(u), u} = 1 => column u has +1 at row M(u) for each move M!
    fix_set = set(fix_idx)
    bulk_idx = [i for i in range(n) if i not in fix_set]
    b_len = len(bulk_idx)
    f_pos = {v: i for i, v in enumerate(fix_idx)}
    b_pos = {v: i for i, v in enumerate(bulk_idx)}

    l_ff = flint.fmpq_mat(3, 3)
    l_fb = flint.fmpq_mat(3, b_len)
    l_bf = flint.fmpq_mat(b_len, 3)
    l_bb = flint.fmpq_mat(b_len, b_len)

    for r in range(3):
        l_ff[r, r] = mu
    for r in range(b_len):
        l_bb[r, r] = mu

    for u_col in range(n):
        u_in_f = u_col in f_pos
        c_loc = f_pos[u_col] if u_in_f else b_pos[u_col]
        for v_row in adj_cols[u_col]:
            v_in_f = v_row in f_pos
            r_loc = f_pos[v_row] if v_in_f else b_pos[v_row]
            if v_in_f and u_in_f:
                l_ff[r_loc, c_loc] -= 1
            elif v_in_f and not u_in_f:
                l_fb[r_loc, c_loc] -= 1
            elif not v_in_f and u_in_f:
                l_bf[r_loc, c_loc] -= 1
            else:
                l_bb[r_loc, c_loc] -= 1

    x_sol = l_bb.solve(l_bf)
    sig = l_ff - l_fb * x_sol
    return [[Fraction(int(sig[r, c].p), int(sig[r, c].q)) for c in range(3)] for r in range(3)]


def main() -> int:
    # 1. Build O_{3^k} for k = 3, 4, 5, 6
    levels = {}
    for k in (3, 4, 5, 6):
        levels[k] = build_level_orbit(k)

    sizes = [len(levels[k][0]) for k in (3, 4, 5, 6)]
    assert sizes == [72, 648, 5832, 52488], sizes

    fix_coords = {}
    for k in (3, 4, 5, 6):
        orb, _, perms = levels[k]
        fix_u = [orb[i] for i in range(len(orb)) if perms["C"][i] == i]
        exp_u = [(3 + m * (3 ** (k - 1)),) * 3 for m in (0, 1, 2)]
        assert fix_u == exp_u, (k, fix_u, exp_u)
        fix_coords[k] = [u[0] for u in fix_u]
    assert fix_coords == {3: [3, 12, 21], 4: [3, 30, 57], 5: [3, 84, 165], 6: [3, 246, 489]}

    # 2. Verify <L, R> order 216 on O_27 and construct K_27 on O_243 by BOTH definitions on the card!
    orb27, idx27, p27 = levels[3]
    id27 = tuple(range(72))
    g27_seen = {id27}
    q27 = deque([id27])
    while q27:
        g = q27.popleft()
        for mv in (p27["L"], p27["R"], p27["Li"], p27["Ri"]):
            ng = tuple(mv[g[i]] for i in range(72))
            if ng not in g27_seen:
                g27_seen.add(ng)
                q27.append(ng)
    assert len(g27_seen) == 216
    assert tuple(pow_perm(p27["L"], 12)) == id27
    assert tuple(pow_perm(p27["R"], 12)) == id27
    assert tuple(pow_perm(comp_perm(p27["L"], p27["R"]), 3)) == id27
    assert tuple(pow_perm(comp_perm(p27["R"], p27["L"]), 3)) == id27

    orb243, idx243, p243 = levels[5]
    n243 = len(orb243)
    c_243 = p243["C"]
    ci_243 = inv_perm(c_243)
    l12 = pow_perm(p243["L"], 12)
    l12i = inv_perm(l12)
    r12 = pow_perm(p243["R"], 12)
    r12i = inv_perm(r12)
    lr3i = pow_perm(comp_perm(p243["L"], p243["R"]), -3)
    rl3i = pow_perm(comp_perm(p243["R"], p243["L"]), -3)

    def comm_c(w):
        return tuple(comp_perm(comp_perm(c_243, w), comp_perm(ci_243, inv_perm(w))))

    g1 = comm_c(l12)
    g2 = comm_c(r12)

    # Generate K_27 from {g1, g2}
    id243 = tuple(range(n243))
    k27_a = {id243}
    qk = deque([id243])
    gens_a = [list(g1), list(g2), inv_perm(g1), inv_perm(g2)]
    while qk:
        cur = qk.popleft()
        for gn in gens_a:
            nx = tuple(gn[cur[i]] for i in range(n243))
            if nx not in k27_a:
                k27_a.add(nx)
                qk.append(nx)
    assert len(k27_a) == 27, len(k27_a)

    # Check K_27 is abelian ~= Z/9Z x Z/3Z
    assert all(comp_perm(a, b) == comp_perm(b, a) for a in k27_a for b in k27_a)
    orders_k27 = sorted(
        next(m for m in range(1, 28) if tuple(pow_perm(a, m)) == id243)
        for a in k27_a
    )
    assert orders_k27.count(1) == 1 and orders_k27.count(3) == 8 and orders_k27.count(9) == 18

    # Also build full D_{243->27} = < (LR)^-3, (RL)^-3, L^-12, R^-12 > (check order 243!) and check {[C, w] : w in D_{243->27}}
    d_gens = [lr3i, rl3i, l12i, r12i, inv_perm(lr3i), inv_perm(rl3i), l12, r12]
    d_sub = {id243}
    qd = deque([id243])
    while qd:
        cur = qd.popleft()
        for gn in d_gens:
            nx = tuple(gn[cur[i]] for i in range(n243))
            if nx not in d_sub:
                d_sub.add(nx)
                qd.append(nx)
    assert len(d_sub) == 243, f"|D_{{243->27}}| = {len(d_sub)}"
    # Verify every w in d_sub fixes ((3,3,3),(3,3,6)) mod 27!
    i_333 = idx243[(3, 3, 3)]
    i_336 = idx243[(3, 3, 6)]
    for w in d_sub:
        u1 = orb243[w[i_333]]
        u2 = orb243[w[i_336]]
        assert tuple(c % 27 for c in u1) == (3, 3, 3)
        assert tuple(c % 27 for c in u2) == (3, 3, 6)

    comms_all = [list(comm_c(list(w))) for w in d_sub]
    k27_b = {id243}
    qkb = deque([id243])
    while qkb:
        cur = qkb.popleft()
        for gn in comms_all:
            nx = tuple(gn[cur[i]] for i in range(n243))
            if nx not in k27_b:
                k27_b.add(nx)
                qkb.append(nx)
    assert k27_a == k27_b, "Two definitions of K_27 on AGY-C107 match 100%!"

    # Check normality of K_27 under L, R, C, sigma and free action (216 orbits of size 27)
    for m_name in ("L", "R", "C", "sig"):
        mp_p = p243[m_name]
        mp_i = inv_perm(mp_p)
        for k_el in k27_a:
            conj = tuple(comp_perm(comp_perm(mp_p, k_el), mp_i))
            assert conj in k27_a, f"K_27 not normal under {m_name}"

    vis_orb = [False] * n243
    q216_orbs = []
    for i in range(n243):
        if not vis_orb[i]:
            orb_i = sorted({k_el[i] for k_el in k27_a})
            assert len(orb_i) == 27
            for j in orb_i:
                vis_orb[j] = True
            q216_orbs.append((orb243[orb_i[0]], orb_i))
    q216_orbs.sort(key=lambda pair: pair[0])
    assert len(q216_orbs) == 216
    orb_of_243 = [0] * n243
    for q_idx, (_, members) in enumerate(q216_orbs):
        for m_i in members:
            orb_of_243[m_i] = q_idx

    p_q216 = {}
    for m_name in ("C", "sig", "L", "R", "Li", "Ri", "X", "Xi"):
        mp_p = p243[m_name]
        ind = []
        for q_idx, (_, members) in enumerate(q216_orbs):
            targets = {orb_of_243[mp_p[m_i]] for m_i in members}
            assert len(targets) == 1
            ind.append(next(iter(targets)))
        p_q216[m_name] = ind

    fix_q216_idx = [i for i in range(216) if p_q216["C"][i] == i]
    fix_q216_reps = [q216_orbs[i][0] for i in fix_q216_idx]
    assert fix_q216_idx == [0, 13, 24], fix_q216_idx
    assert fix_q216_reps == [(3, 3, 3), (3, 30, 219), (3, 57, 192)], fix_q216_reps

    # 3. Check diameters from Fix(C) AND from p_0 across O_27, O_81, O_243, O_729, Q_216
    spaces = [
        ("O_27", len(levels[3][0]), levels[3][2]),
        ("O_81", len(levels[4][0]), levels[4][2]),
        ("O_243", len(levels[5][0]), levels[5][2]),
        ("O_729", len(levels[6][0]), levels[6][2]),
        ("Q_216", 216, p_q216),
    ]
    diams_fix = []
    diams_p0 = []
    for nm, n_sz, pm in spaces:
        m6 = [pm["L"], pm["R"], pm["Li"], pm["Ri"], pm["X"], pm["Xi"]]
        f_idx = [i for i in range(n_sz) if pm["C"][i] == i]
        d_fix = bfs_dist_from_set(n_sz, f_idx, m6)
        d_p0 = bfs_dist_from_set(n_sz, [0], m6)
        diams_fix.append(max(d_fix))
        diams_p0.append(max(d_p0))
    print("diams_from_Fix(C):", diams_fix)
    print("diams_from_p0:", diams_p0)
    assert diams_fix == [4, 12, 24, 24, 8], diams_fix

    # 4. Check Neumann Green's bound 0 < (7 I - W_6)^(-1)_{x, p_0} <= (6/7)^dist(x, p_0) across 933 pairs
    greens_checked = 0
    greens_viol = 0
    for nm, n_sz, pm in (spaces[0], spaces[1], spaces[4]):
        m6 = [pm["L"], pm["R"], pm["Li"], pm["Ri"], pm["X"], pm["Xi"]]
        d_p0 = bfs_dist_from_set(n_sz, [0], m6)
        mat = flint.fmpq_mat(n_sz, n_sz)
        for i in range(n_sz):
            mat[i, i] = 7
            for mp_p in m6:
                mat[mp_p[i], i] -= 1
        rhs = flint.fmpq_mat(n_sz, 1)
        rhs[0, 0] = 1
        col0 = mat.solve(rhs)
        for x in range(1, n_sz):
            greens_checked += 1
            gx = Fraction(int(col0[x, 0].p), int(col0[x, 0].q))
            bnd = Fraction(6, 7) ** d_p0[x]
            if not (gx > 0 and gx <= bnd):
                greens_viol += 1
    assert greens_checked == 933 and greens_viol == 0

    # 5. Check ALL exact rational Schur complements on O_27, O_81, Q_216
    schur_results = {}
    for nm, n_sz, pm in (spaces[0], spaces[1], spaces[4]):
        f_idx = [i for i in range(n_sz) if pm["C"][i] == i]
        m6 = [pm["L"], pm["R"], pm["Li"], pm["Ri"], pm["X"], pm["Xi"]]
        w6_cols = [[mp_p[u] for mp_p in m6] for u in range(n_sz)]

        # K_cusp = R^-1 o L^-1 o R o L
        k_cusp = comp_perm(pm["Ri"], comp_perm(pm["Li"], comp_perm(pm["R"], pm["L"])))
        c1 = pm["C"]
        c2 = comp_perm(c1, c1)
        k_c1 = comp_perm(c1, comp_perm(k_cusp, c2))
        k_c2 = comp_perm(c2, comp_perm(k_cusp, c1))
        y1_moves = [pm["L"], pm["X"], pm["Ri"], k_cusp, k_c1, k_c2]
        y1_cols = [[mp_p[u] for mp_p in y1_moves] for u in range(n_sz)]

        sdn_w6 = schur_complement_fmpq(n_sz, f_idx, w6_cols, 6)
        seff7_w6 = schur_complement_fmpq(n_sz, f_idx, w6_cols, 7)
        sdn_y1 = schur_complement_fmpq(n_sz, f_idx, y1_cols, 6)
        seff10_y1 = schur_complement_fmpq(n_sz, f_idx, y1_cols, 10)
        schur_results[nm] = {
            "sdn_w6_row0": sdn_w6[0],
            "seff7_w6_row0": seff7_w6[0],
            "sdn_y1_row0": sdn_y1[0],
            "seff10_y1_row0": seff10_y1[0],
        }

    # Verify every single exact fraction named in AGY-C107's effect!
    assert -schur_results["O_27"]["sdn_w6_row0"][1] == Fraction(32, 33)
    assert -schur_results["O_81"]["sdn_w6_row0"][1] == Fraction(6988510688, 10378932597)
    assert -schur_results["Q_216"]["sdn_w6_row0"][1] == Fraction(177497, 223284)

    assert -schur_results["O_27"]["seff7_w6_row0"][1] == Fraction(130560, 3339181)
    assert -schur_results["O_81"]["seff7_w6_row0"][1] == Fraction(
        13798895964248556634429131452477079552,
        8893967191890339665071686597713960070758363,
    )
    assert -schur_results["Q_216"]["seff7_w6_row0"][1] == Fraction(1053323095740416, 1152200181167724465)

    assert schur_results["O_27"]["sdn_y1_row0"] == [
        Fraction(57486, 19391),
        Fraction(-28743, 19391),
        Fraction(-28743, 19391),
    ]
    assert schur_results["O_81"]["sdn_y1_row0"][1] == schur_results["O_81"]["sdn_y1_row0"][2]
    assert schur_results["Q_216"]["sdn_y1_row0"] == [
        Fraction(28472200650718928466, 11143813408942530379),
        Fraction(-13689579187899562595, 11143813408942530379),
        Fraction(-14782621462819365871, 11143813408942530379),
    ]
    vort_q216 = abs(schur_results["Q_216"]["sdn_y1_row0"][1] - schur_results["Q_216"]["sdn_y1_row0"][2])
    assert vort_q216 == Fraction(1093042274919803276, 11143813408942530379)

    c1_10, c2_10 = abs(schur_results["Q_216"]["seff10_y1_row0"][1]), abs(schur_results["Q_216"]["seff10_y1_row0"][2])
    asym_10 = max(c1_10, c2_10) / min(c1_10, c2_10)
    assert asym_10 == Fraction(
        15945645957636443157477050046095568726491,
        782434023953311476366082730840268452111,
    )
    assert asym_10 > 20

    # 6. Symbolic Q(sqrt(5)) verification of E3: Sym^2((LR)^n) and bidirectional Cesaro
    sq5 = sp.sqrt(5)
    phi = (1 + sq5) / 2
    u1 = sp.Matrix([[1, 1], [1, 2]])
    # Sym^2 orthonormal basis {E_11, (E_12 + E_21)/sqrt(2), E_22}
    rt2 = sp.sqrt(2)
    b_sym = [
        sp.Matrix([[1, 0], [0, 0]]),
        sp.Matrix([[0, 1 / rt2], [1 / rt2, 0]]),
        sp.Matrix([[0, 0], [0, 1]]),
    ]

    def rho_sym2(g):
        out = sp.zeros(3, 3)
        for j, bj in enumerate(b_sym):
            img = g * bj * g.T
            out[0, j] = sp.simplify(img[0, 0])
            out[1, j] = sp.simplify(rt2 * img[0, 1])
            out[2, j] = sp.simplify(img[1, 1])
        return out

    s_u1 = rho_sym2(u1)
    assert s_u1 == s_u1.T
    eigs_u1 = sorted([sp.simplify(ev) for ev in s_u1.eigenvals().keys()], key=lambda x: float(x.evalf()))
    assert sp.simplify(eigs_u1[0] - phi ** (-4)) == 0
    assert sp.simplify(eigs_u1[1] - 1) == 0
    assert sp.simplify(eigs_u1[2] - phi ** 4) == 0

    conds_exp = [
        (47 + 21 * sq5) / 2,
        (2207 + 987 * sq5) / 2,
        51841 + 23184 * sq5,
        (4870847 + 2178309 * sq5) / 2,
    ]
    for n_step, c_exp in enumerate(conds_exp, 1):
        assert sp.simplify(phi ** (8 * n_step) - c_exp) == 0

    # Check bidirectional Cesaro for N = 1..5
    for n_ces in range(1, 6):
        acc_c = sp.zeros(3, 3)
        for k_step in range(-n_ces, n_ces + 1):
            gk = (u1 ** k_step) if k_step >= 0 else ((u1.inv()) ** (-k_step))
            acc_c += rho_sym2(gk)
        acc_c = acc_c / (2 * n_ces + 1)
        ev_dict = acc_c.eigenvals()
        lam_n = (2 * n_ces + 1) + sum((phi ** (2 * k_s) - phi ** (-2 * k_s)) ** 2 for k_s in range(1, n_ces + 1))
        top_ev = sp.simplify(lam_n / (2 * n_ces + 1))
        assert ev_dict.get(top_ev, 0) == 2 or any(sp.simplify(k_ev - top_ev) == 0 and mult == 2 for k_ev, mult in ev_dict.items())
        assert ev_dict.get(sp.Integer(1), 0) == 1

    # 7. E4: 85-dps mpmath basis scrambling under U(3) x U(|B|) on Q_216
    mp.mp.dps = 85
    # Verify block transformation L_tilde = diag(U_F, U_B) L diag(U_F^H, U_B^H) => Sigma_tilde = U_F Sigma U_F^H!
    # Test directly on full 216x216 regularized inverse or direct block solve on O_27 (72x72) for 2 deterministic Cayley unitaries!
    n27 = 72
    f27 = [i for i in range(n27) if p27["C"][i] == i]
    b27 = [i for i in range(n27) if i not in set(f27)]
    perm_order = f27 + b27
    k_c27 = comp_perm(p27["Ri"], comp_perm(p27["Li"], comp_perm(p27["R"], p27["L"])))
    c1_27 = p27["C"]
    c2_27 = comp_perm(c1_27, c1_27)
    y1_27 = [p27["L"], p27["X"], p27["Ri"], k_c27, comp_perm(c1_27, comp_perm(k_c27, c2_27)), comp_perm(c2_27, comp_perm(k_c27, c1_27))]
    l_mat = mp.matrix(n27, n27)
    for r in range(n27):
        l_mat[r, r] = mp.mpf(6)
    for col_j, u_orig in enumerate(perm_order):
        for mv in y1_27:
            v_orig = mv[u_orig]
            row_i = perm_order.index(v_orig)
            l_mat[row_i, col_j] -= mp.mpf(1)

    # Cayley U_F (3x3) and U_B (69x69)
    def cayley_u(dim: int, seed_s: int):
        h = mp.matrix(dim, dim)
        i_u = mp.mpc(0, 1)
        for r in range(dim):
            h[r, r] = mp.mpf(((r + seed_s) % 7) + 1) / mp.mpf(11)
            for c in range(r + 1, min(dim, r + 4)):
                re_v = mp.mpf(((r * 3 + c * 5 + seed_s) % 9) - 4) / mp.mpf(17)
                im_v = mp.mpf(((r * 7 + c * 2 + seed_s) % 9) - 4) / mp.mpf(19)
                h[r, c] = re_v + i_u * im_v
                h[c, r] = re_v - i_u * im_v
        eye_d = mp.eye(dim)
        return (eye_d + i_u * h) * ((eye_d - i_u * h) ** -1)

    uf = cayley_u(3, 1)
    ub = cayley_u(69, 2)
    u_tot = mp.matrix(n27, n27)
    for r in range(3):
        for c in range(3):
            u_tot[r, c] = uf[r, c]
    for r in range(69):
        for c in range(69):
            u_tot[3 + r, 3 + c] = ub[r, c]

    l_scr = u_tot * l_mat * u_tot.H
    s_orig = l_mat[:3, :3] - l_mat[:3, 3:] * (l_mat[3:, 3:] ** -1) * l_mat[3:, :3]
    s_scr = l_scr[:3, :3] - l_scr[:3, 3:] * (l_scr[3:, 3:] ** -1) * l_scr[3:, :3]
    _, sv_orig, _ = mp.svd_c(s_orig)
    _, sv_scr, _ = mp.svd_c(s_scr)
    scram_drift = max(abs(sv_orig[j] - sv_scr[j]) for j in range(3))
    assert scram_drift < mp.mpf(10) ** (-75)

    out = {
        "cold_read_card": "CLAIM_2026-12-01_agy_c107_refile_q0154_fixc_schur_propagator_and_collar_scaling.md",
        "orbit_sizes": sizes,
        "fix_c_coords": fix_coords,
        "k27_order": len(k27_a),
        "k27_two_defs_identical": True,
        "q216_fix_indices": fix_q216_idx,
        "q216_fix_reps": [list(t) for t in fix_q216_reps],
        "diams_from_fix_c": diams_fix,
        "diams_from_p0": diams_p0,
        "greens_933_ok": True,
        "all_exact_schur_fractions_matched": True,
        "curved_q216_vorticity": f"{vort_q216.numerator}/{vort_q216.denominator}",
        "curved_q216_mu10_asym": f"{asym_10.numerator}/{asym_10.denominator}",
        "sym2_and_cesaro_ok": True,
        "u3_x_ub_scram_drift_lt_1e75": True,
    }
    sha = hashlib.sha256(json.dumps(out, sort_keys=True).encode("utf-8")).hexdigest()[:16]
    print(f"COLD_READ_AGY_C107_OK=True sha={sha}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
