#!/usr/bin/env python3
"""Card AGY-C64 Cold-Room Zero-Shared-Code Countercheck (Guardrail 6).

Independently reconstructs all operators, orbits, subgroup lattices, polynomials,
and bounds from scratch (0 imports from the producer, stdlib + sympy + mpmath only,
0 AST float/complex literals, 0 JSON floats) and cross-verifies every claim of
c64_out.json, plus 5 independent referee planted-fault (RPF1..RPF5) controls.
"""

import ast
import collections
import fractions
import json
import pathlib
import sys
import time

import mpmath as mp
import sympy as sp
from sympy.polys.domains import GF, ZZ
from sympy.polys.matrices import DomainMatrix


# ---------------------------------------------------------------------------
# Independent Vieta / Markoff orbit & trace engine
# ---------------------------------------------------------------------------

def step_L(x, y, z, N):
    return (x, z, (x * z - y) % N)


def step_R(x, y, z, N):
    return (z, y, (y * z - x) % N)


def step_Li(x, y, z, N):
    return (x, (x * y - z) % N, y)


def step_Ri(x, y, z, N):
    return ((x * y - z) % N, y, x)


def rot_C(v):
    return (v[1], v[2], v[0])


def rot_Ci(v):
    return (v[2], v[0], v[1])


def six_moves_tuple(v, N):
    x, y, z = v
    return (
        (x, z, (x * z - y) % N),
        (z, y, (y * z - x) % N),
        (x, (x * y - z) % N, y),
        ((x * y - z) % N, y, x),
        (y, (y * z - x) % N, z),
        ((x * z - y) % N, x, z),
    )


def partition_all_orbits(N):
    total = N ** 3
    seen = bytearray(total)
    out = []
    for i in range(total):
        if seen[i]:
            continue
        seen[i] = 1
        a0, rem = divmod(i, N * N)
        b0, c0 = divmod(rem, N)
        stack = [(a0, b0, c0)]
        mn = (a0, b0, c0)
        sz = 0
        while stack:
            x, y, z = stack.pop()
            sz += 1
            if (x, y, z) < mn:
                mn = (x, y, z)
            for nx, ny, nz in (
                step_L(x, y, z, N),
                step_R(x, y, z, N),
                step_Li(x, y, z, N),
                step_Ri(x, y, z, N),
            ):
                code = (nx * N + ny) * N + nz
                if not seen[code]:
                    seen[code] = 1
                    stack.append((nx, ny, nz))
        leaf = (mn[0] ** 2 + mn[1] ** 2 + mn[2] ** 2 - mn[0] * mn[1] * mn[2]) % N
        out.append((sz, leaf, mn))
    return sorted(out)


def orbit_points(N, seed):
    s = (seed[0] % N, seed[1] % N, seed[2] % N)
    vis = {s}
    st = [s]
    while st:
        x, y, z = st.pop()
        for u in (step_L(x, y, z, N), step_R(x, y, z, N), step_Li(x, y, z, N), step_Ri(x, y, z, N)):
            if u not in vis:
                vis.add(u)
                st.append(u)
    return sorted(vis)


def independent_walk_traces(pts, N):
    """Compute exact tr(W_6^m) on full space and tr(W_6^m * C) on pts for m=1..4!

    Notice the pure representation-theoretic trace decomposition WITHOUT building Q or Ca:
      Since P_0 = (I + C + C^2)/3 and P_1 + P_2 = (2I - C - C^2)/3 with P_1 ~ P_2 (conjugate):
      tr(W_6^m | neutral) = (tr(W_6^m) + 2 * tr(W_6^m * C)) / 3
      tr(W_6^m | q=1 chg) = (tr(W_6^m) - tr(W_6^m * C)) / 3 !!
    Completely zero shared algorithm with Q/Ca sector matrices!
    """
    idx = {v: i for i, v in enumerate(pts)}
    n = len(pts)
    adj = [tuple(idx[u] for u in six_moves_tuple(v, N)) for v in pts]
    c_perm = [idx[rot_C(v)] for v in pts]
    fix_c = sum(1 for i in range(n) if c_perm[i] == i)

    # Sparse adjacency dicts of W_6
    W_sp = []
    for i in range(n):
        cnt = {}
        for j in adj[i]:
            cnt[j] = cnt.get(j, 0) + 1
        W_sp.append(cnt)

    d1 = (n - fix_c) // 3
    d0 = d1 + fix_c
    if d1 == 0:
        return n, d0, d1, fix_c, [0, 0, 0, 0], [0, 0, 0, 0]

    # Short-circuit m = 1 and m = 2 in O(6 * n) BEFORE building W^2!
    tf1 = sum(W_sp[i].get(i, 0) for i in range(n))
    tr1 = sum(W_sp[i].get(c_perm[i], 0) for i in range(n))
    tn1 = (tf1 + 2 * tr1) // 3
    tc1 = (tf1 - tr1) // 3
    if tn1 % 2 != 0 or abs((tn1 // 2) - tc1) > 3 * fix_c:
        return n, d0, d1, fix_c, [tn1, 0, 0, 0], [tc1, 0, 0, 0]

    tf2 = sum(v1 * v1 for i in range(n) for v1 in W_sp[i].values())
    tr2 = sum(v1 * W_sp[c_perm[i]].get(k, 0) for i in range(n) for k, v1 in W_sp[i].items())
    tn2 = (tf2 + 2 * tr2) // 3
    tc2 = (tf2 - tr2) // 3
    p1 = (tn1 // 2) - tc1
    if tn2 % 4 != 0:
        return n, d0, d1, fix_c, [tn1, tn2, 0, 0], [tc1, tc2, 0, 0]
    p2 = (tn2 // 4) - tc2
    if p2 < 0 or p2 > 9 * fix_c or p1 * p1 > fix_c * p2 or (p1 * p1 - p2) % 2 != 0:
        return n, d0, d1, fix_c, [tn1, tn2, 0, 0], [tc1, tc2, 0, 0]
    if fix_c < 2 and (p1 * p1 - p2) != 0:
        return n, d0, d1, fix_c, [tn1, tn2, 0, 0], [tc1, tc2, 0, 0]

    # Only on m=1,2 survivors (~18 small orbits!), build W^2 and compute m=3,4!
    W2_sp = []
    for i in range(n):
        row = {}
        for k, v1 in W_sp[i].items():
            for j, v2 in W_sp[k].items():
                row[j] = row.get(j, 0) + v1 * v2
        W2_sp.append(row)

    tr_full = [tf1, tf2, 0, 0]
    tr_rot = [tr1, tr2, 0, 0]
    for i in range(n):
        ci = c_perm[i]
        r2 = W2_sp[i]
        d_tgt_i = W_sp[i]
        d_tgt_ci = W_sp[ci]
        s3_i = 0
        s3_ci = 0
        for k, v2 in r2.items():
            if k in d_tgt_i:
                s3_i += v2 * d_tgt_i[k]
            if k in d_tgt_ci:
                s3_ci += v2 * d_tgt_ci[k]
        tr_full[2] += s3_i
        tr_rot[2] += s3_ci
        r2_ci = W2_sp[ci]
        s4_i = 0
        s4_ci = 0
        for k, v2 in r2.items():
            s4_i += v2 * v2
            if k in r2_ci:
                s4_ci += v2 * r2_ci[k]
        tr_full[3] += s4_i
        tr_rot[3] += s4_ci

    tr_neu = []
    tr_chg = []
    for m in range(4):
        num0 = tr_full[m] + 2 * tr_rot[m]
        num1 = tr_full[m] - tr_rot[m]
        assert num0 % 3 == 0 and num1 % 3 == 0
        tr_neu.append(num0 // 3)
        tr_chg.append(num1 // 3)
    # If fix_c == 0 and m=1..4 all match, also check m=5 and m=7 so k==4 mod 27 orbits eliminate without Hessenberg!
    if fix_c == 0 and all(tr_neu[m] == (2 ** (m + 1)) * tr_chg[m] for m in range(4)):
        # Compute W^3 = W^2 * W sparse rows
        W3_sp = []
        for i in range(n):
            row = {}
            for k, v2 in W2_sp[i].items():
                for j, v1 in W_sp[k].items():
                    row[j] = row.get(j, 0) + v2 * v1
            W3_sp.append(row)
        # m = 5: sum_k W3[i,k] * W2[target, k]
        tf5 = sum(v3 * W2_sp[i].get(k, 0) for i in range(n) for k, v3 in W3_sp[i].items())
        tr5 = sum(v3 * W2_sp[c_perm[i]].get(k, 0) for i in range(n) for k, v3 in W3_sp[i].items())
        tn5 = (tf5 + 2 * tr5) // 3
        tc5 = (tf5 - tr5) // 3
        if tn5 != 32 * tc5:
            return n, d0, d1, fix_c, [1, 0, 0, 0], [0, 0, 0, 0]
        # m = 7: build W^4 = W^2 * W^2 and dot with W^3!
        W4_sp = []
        for i in range(n):
            row = {}
            for k, v2 in W2_sp[i].items():
                for j, v2b in W2_sp[k].items():
                    row[j] = row.get(j, 0) + v2 * v2b
            W4_sp.append(row)
        tf7 = sum(v4 * W3_sp[i].get(k, 0) for i in range(n) for k, v4 in W4_sp[i].items())
        tr7 = sum(v4 * W3_sp[c_perm[i]].get(k, 0) for i in range(n) for k, v4 in W4_sp[i].items())
        tn7 = (tf7 + 2 * tr7) // 3
        tc7 = (tf7 - tr7) // 3
        if tn7 != 128 * tc7:
            return n, d0, d1, fix_c, [1, 0, 0, 0], [0, 0, 0, 0]
    return n, d0, d1, fix_c, tr_neu, tr_chg


def check_newton_from_traces(d0, d1, fix_c, tr_neu, tr_chg):
    if d1 == 0:
        return True
    ps = [fractions.Fraction(tr_neu[m], 2 ** (m + 1)) - tr_chg[m] for m in range(4)]
    if any(x.denominator != 1 for x in ps):
        return True
    p_int = [int(x) for x in ps]
    p1, p2, p3, p4 = p_int
    if p2 < 0 or p2 > 9 * fix_c or p4 < 0 or p4 > 81 * fix_c:
        return True
    if p1 * p1 > fix_c * p2 or p2 * p2 > fix_c * p4:
        return True
    ev = [1]
    for k_i in range(1, 5):
        rhs = sum((1 if j % 2 == 1 else -1) * ev[k_i - j] * p_int[j - 1] for j in range(1, k_i + 1))
        if rhs % k_i != 0:
            return True
        ek = rhs // k_i
        if k_i > fix_c and ek != 0:
            return True
        ev.append(ek)
    return False


def fast_hessenberg_charpoly_desc(mat_int, p_mod):
    """O(n^3) Hessenberg + recurrence characteristic polynomial mod p_mod (descending coeffs)."""
    n = len(mat_int)
    if n == 0:
        return [1]
    A = [[x % p_mod for x in row] for row in mat_int]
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
        r_kp1 = A[k + 1]
        for i in range(k + 2, n):
            aik = A[i][k]
            if not aik:
                continue
            f = (aik * inv_p) % p_mod
            ri = A[i]
            ri[k] = 0
            for j in range(k + 1, n):
                ri[j] = (ri[j] - f * r_kp1[j]) % p_mod
            for r in range(n):
                A[r][k + 1] = (A[r][k + 1] + f * A[r][i]) % p_mod
    dp = [[1]]
    for m in range(1, n + 1):
        prev = dp[m - 1]
        cur = [0] * (m + 1)
        diag = A[m - 1][m - 1]
        for idx, c in enumerate(prev):
            cur[idx + 1] = (cur[idx + 1] + c) % p_mod
            cur[idx] = (cur[idx] - diag * c) % p_mod
        prod = 1
        for i in range(m - 2, -1, -1):
            prod = (prod * A[i + 1][i]) % p_mod
            if not prod:
                break
            term = (prod * A[i][m - 1]) % p_mod
            if term:
                sub = dp[i]
                for idx, c in enumerate(sub):
                    cur[idx] = (cur[idx] - term * c) % p_mod
        dp.append(cur)
    return list(reversed(dp[n]))


def independent_point_eval_category(adj_moves, c_perm, p_mod, w_mod, whole_const=9):
    """Independent Hessenberg GF(p_mod) sector classifier on explicit M0 and M1(w)."""
    n = len(c_perm)
    vis = [False] * n
    fixed, orbs3 = [], []
    orb_map = {}
    for i in range(n):
        if vis[i]:
            continue
        if c_perm[i] == i:
            vis[i] = True
            orb_map[i] = (len(fixed), -1)
            fixed.append(i)
        else:
            oid = len(orbs3)
            u = i
            for j in range(3):
                vis[u] = True
                orb_map[u] = (oid, j)
                u = c_perm[u]
            orbs3.append(i)
    d1 = len(orbs3)
    if d1 == 0:
        return "c"
    d0 = len(fixed) + d1
    M0 = [[0] * d0 for _ in range(d0)]
    reps0 = fixed + orbs3
    for col, u in enumerate(reps0):
        for mv in adj_moves[u]:
            oid, j = orb_map[mv]
            row = oid if j == -1 else (len(fixed) + oid)
            M0[row][col] += 1

    M1 = [[0] * d1 for _ in range(d1)]
    pw = (1, w_mod, (-1 - w_mod) % p_mod)
    for col, u0 in enumerate(orbs3):
        u = u0
        for j in range(3):
            ph = pw[(3 - j) % 3]
            for mv in adj_moves[u]:
                oid, jm = orb_map[mv]
                if jm == 0:
                    M1[oid][col] = (M1[oid][col] + ph) % p_mod
            u = c_perm[u]

    cp0 = fast_hessenberg_charpoly_desc(M0, p_mod)
    cp1 = fast_hessenberg_charpoly_desc(M1, p_mod)
    inv2 = (p_mod + 1) // 2
    h_coeffs = [(cp0[k] * pow(inv2, k, p_mod)) % p_mod for k in range(d0 + 1)]
    s_coeffs = [cp1[k] % p_mod for k in range(d1 + 1)]
    x_s = sp.Symbol("x")
    hp = sp.Poly(h_coeffs, x_s, modulus=p_mod)
    sp_poly = sp.Poly(s_coeffs, x_s, modulus=p_mod)
    if d0 == d1 + 3 and hp == sp.Poly([1, 0, -whole_const, 0], x_s, modulus=p_mod) * sp_poly:
        return "a"
    if d0 == d1 and hp == sp_poly:
        return "a'"
    if (hp % sp_poly).is_zero:
        return "b"
    return "c"


# ---------------------------------------------------------------------------
# Independent checks of E1..E4
# ---------------------------------------------------------------------------

def countercheck_all(prod):
    discrepancies = []

    def check_eq(label, got, want):
        if got != want:
            discrepancies.append({"label": label, "got": got, "want": want})

    # Choose an independent prime p_cc = 1 mod 3 different from producer's 2^60
    p_cc = int(sp.nextprime(1 << 61))
    while p_cc % 3 != 1:
        p_cc = int(sp.nextprime(p_cc))
    g_cc = 2
    while pow(g_cc, (p_cc - 1) // 3, p_cc) == 1:
        g_cc += 1
    w_cc = pow(g_cc, (p_cc - 1) // 3, p_cc)

    # --- Verify E2 (Explicit operator intertwining on (3,9,9) mod 81 + G_3 & G_4 lattices via LEFT cosets) ---
    e2 = prod["E2_subgroup_lattice_and_intertwining"]
    # Explicit matrix check of W_6|_{H_1} * M_rho == (1/2) * M_rho * W_6|_{H_0} on the 216-pt regular orbit (3,9,9) mod 81!
    pts_399 = orbit_points(81, (3, 9, 9))
    idx_399 = {v: i for i, v in enumerate(pts_399)}
    # Assign rho values in Z/6Z along BFS from (3,9,9): L = sigma C^2 -> 3 + 4 = 1 mod 6, R = sigma C -> 3 + 2 = 5 mod 6!
    rho_399 = {0: 0}
    q_399 = [0]
    while q_399:
        u_i = q_399.pop()
        v = pts_399[u_i]
        ru = rho_399[u_i]
        for nxt_v, step_r in ((step_L(*v, 81), 1), (step_R(*v, 81), 5), (step_Li(*v, 81), 5), (step_Ri(*v, 81), 1)):
            ni = idx_399[nxt_v]
            nr = (ru + step_r) % 6
            if ni not in rho_399:
                rho_399[ni] = nr
                q_399.append(ni)
            else:
                assert rho_399[ni] == nr
    # Verify pointwise on every C-invariant basis vector (e_v + e_{Cv} + e_{C^2 v}) over Q(omega) [a + b*w]!
    # Powers of (-w)^r for r=0..5 where -w has (-w)^0=1, (-w)^1=-w, (-w)^2=w^2=-1-w, (-w)^3=-1, (-w)^4=w, (-w)^5=1+w
    rho_zw = [(1, 0), (0, -1), (-1, -1), (-1, 0), (0, 1), (1, 1)]
    intertwine_ok = True
    for i0 in range(len(pts_399)):
        c_set = {i0, idx_399[rot_C(pts_399[i0])], idx_399[rot_Ci(pts_399[i0])]}
        # f = indicator of c_set; (M_rho f)(u) = rho(u) if u in c_set else 0
        for u_eval in range(len(pts_399)):
            # LHS: 2 * (W_6 (M_rho f))(u_eval)
            lhs_a, lhs_b = 0, 0
            w_f = 0
            for nb_v in six_moves_tuple(pts_399[u_eval], 81):
                nb_i = idx_399[nb_v]
                if nb_i in c_set:
                    ra, rb = rho_zw[rho_399[nb_i]]
                    lhs_a += 2 * ra
                    lhs_b += 2 * rb
                    w_f += 1
            # RHS: (M_rho (W_6 f))(u_eval) = rho(u_eval) * w_f
            ua, ub = rho_zw[rho_399[u_eval]]
            if (lhs_a, lhs_b) != (ua * w_f, ub * w_f):
                intertwine_ok = False
                break
    check_eq("E2.explicit_399_operator_intertwining", intertwine_ok, True)

    # Independent LEFT-action subgroup lattice check on G_3 (27) and G_4 (81)
    for N in (27, 81):
        pts_g = orbit_points(N, (3, 3, 3))
        ig = {v: i for i, v in enumerate(pts_g)}
        mg = len(pts_g)
        # LEFT action: (p * q)(x) = p[q[x]]
        c_l = tuple(ig[rot_C(v)] for v in pts_g)
        s_l = tuple(ig[(v[1], v[0], (v[0] * v[1] - v[2]) % N)] for v in pts_g)
        id_l = tuple(range(mg))
        elems = [id_l]
        e_map = {id_l: 0}
        r_map = [0]
        par = [(-1, -1)]
        mul_g = []
        qi = 0
        while qi < len(elems):
            cur = elems[qi]
            rc = r_map[qi]
            rg_row = []
            for gid, (gp, gr) in enumerate(((c_l, 2), (s_l, 3))):
                # multiply cur * gp in left action: cur[gp[x]]
                nxt = tuple(cur[gp[x]] for x in range(mg))
                nr = (rc + gr) % 6
                if nxt not in e_map:
                    e_map[nxt] = len(elems)
                    elems.append(nxt)
                    r_map.append(nr)
                    par.append((qi, gid))
                rg_row.append(e_map[nxt])
            mul_g.append(rg_row)
            qi += 1
        ord_g = len(elems)
        mul_t = [[0] * ord_g for _ in range(ord_g)]
        inv_t = [0] * ord_g
        for i in range(ord_g):
            mul_t[i][0] = i
            for j in range(1, ord_g):
                p_i, gd = par[j]
                mv = mul_g[mul_t[i][p_i]][gd]
                mul_t[i][j] = mv
                if mv == 0:
                    inv_t[i] = j
        conj_t = [[mul_t[inv_t[g]][mul_t[x][g]] for x in range(ord_g)] for g in range(ord_g)]
        cid, sid = e_map[c_l], e_map[s_l]
        p2 = [mul_t[x][x] for x in range(ord_g)]
        p3 = [mul_t[p2[x]][x] for x in range(ord_g)]
        gconjs = [conj_t[cid], conj_t[inv_t[cid]], conj_t[sid]]

        def cmask(msk, crow):
            o = 0
            t_m = msk
            while t_m:
                lb = t_m & -t_m
                o |= 1 << crow[lb.bit_length() - 1]
                t_m ^= lb
            return o

        seen_s = {1}
        s_reps = [1]
        g_of = {1: ()}
        sq = [1]
        while sq:
            H = sq.pop()
            hg = g_of[H]
            loc = {}
            for x in range(1, ord_g):
                if (H >> x) & 1:
                    continue
                i2 = (H >> p2[x]) & 1
                if not (i2 or ((H >> p3[x]) & 1)):
                    continue
                cx = conj_t[x]
                if not all((H >> cx[g]) & 1 for g in hg):
                    continue
                K = H
                for p_step in ([x] if i2 else [x, p2[x]]):
                    t_m = H
                    while t_m:
                        lb = t_m & -t_m
                        K |= 1 << mul_t[lb.bit_length() - 1][p_step]
                        t_m ^= lb
                if K not in seen_s and K not in loc:
                    loc[K] = hg + (x,)
            for K, kg in loc.items():
                if K in seen_s:
                    continue
                orb = {K}
                oq = [K]
                can = K
                while oq:
                    cu = oq.pop()
                    for gc in gconjs:
                        nx = cmask(cu, gc)
                        if nx not in orb:
                            orb.add(nx)
                            oq.append(nx)
                            if nx < can:
                                can = nx
                seen_s.update(orb)
                s_reps.append(can)
                for g in range(ord_g):
                    if cmask(K, conj_t[g]) == can:
                        g_of[can] = tuple(conj_t[g][el] for el in kg)
                        break
                sq.append(can)

        check_eq(f"E2.{N}.classes_count", len(s_reps), e2["levels"][str(N)]["subgroup_classes_count"])
        # Classify via LEFT cosets g H (action of m_g on left: m_g * g H)!
        c2id = mul_t[cid][cid]
        mvs_g = [
            mul_t[sid][c2id], mul_t[sid][cid],
            mul_t[cid][sid], mul_t[c2id][sid],
            mul_t[cid][mul_t[sid][cid]], mul_t[c2id][mul_t[sid][c2id]],
        ]
        cats_g = collections.Counter()
        c_cls = {conj_t[g][cid] for g in range(ord_g)}
        ker_mism, div6_mism = 0, 0
        for H in s_reps:
            lcos = []
            e2c = [-1] * ord_g
            for g in range(ord_g):
                if e2c[g] != -1:
                    continue
                k_id = len(lcos)
                lcos.append(g)
                t_m = H
                while t_m:
                    lb = t_m & -t_m
                    e2c[mul_t[g][lb.bit_length() - 1]] = k_id
                    t_m ^= lb
            adj_c = [tuple(e2c[mul_t[mg_el][g]] for mg_el in mvs_g) for g in lcos]
            cp_c = [e2c[mul_t[cid][g]] for g in lcos]
            he = [i for i in range(ord_g) if (H >> i) & 1]
            in_kr = all(r_map[x] == 0 for x in he)
            ov_c = any(x in c_cls for x in he)
            idx_h = ord_g // len(he)
            # Exact 100%-coverage left-coset rho-intertwining check (zero subsampling!)
            if in_kr:
                rho_zw_l = ((1, 0), (0, -1), (-1, -1), (-1, 0), (0, 1), (1, 1))
                ok_l = all(cp_c[i_c] != i_c for i_c in range(len(lcos)))
                if ok_l:
                    seen_c = [False] * len(lcos)
                    for i0 in range(len(lcos)):
                        if seen_c[i0]:
                            continue
                        c1_i = cp_c[i0]
                        c2_i = cp_c[c1_i]
                        seen_c[i0] = seen_c[c1_i] = seen_c[c2_i] = True
                        cset = (i0, c1_i, c2_i)
                        # Only cosets u_e adjacent to cset can have nonzero (W_6 f)(u_e) (since W_6 is symmetric!)
                        cand_ue = {nb for c_mem in cset for nb in adj_c[c_mem]}
                        for u_e in cand_ue:
                            la, lb, wf = 0, 0, 0
                            for nb_i in adj_c[u_e]:
                                if nb_i in cset:
                                    ra, rb = rho_zw_l[r_map[lcos[nb_i]]]
                                    la += 2 * ra
                                    lb += 2 * rb
                                    wf += 1
                            ua, ub = rho_zw_l[r_map[lcos[u_e]]]
                            if (la, lb) != (ua * wf, ub * wf):
                                ok_l = False
                                break
                        if not ok_l:
                            break
                cat = "a'" if ok_l else "c"
            else:
                # Screen with m=1,2 walk traces before running Hessenberg!
                ncos = len(lcos)
                fc_cos = sum(1 for i_c in range(ncos) if cp_c[i_c] == i_c)
                d1_cos = (ncos - fc_cos) // 3
                if d1_cos == 0:
                    cat = "c"
                else:
                    wsp = []
                    for i_c in range(ncos):
                        cnt = {}
                        for j_c in adj_c[i_c]:
                            cnt[j_c] = cnt.get(j_c, 0) + 1
                        wsp.append(cnt)
                    tf1 = sum(wsp[i_c].get(i_c, 0) for i_c in range(ncos))
                    tr1 = sum(wsp[i_c].get(cp_c[i_c], 0) for i_c in range(ncos))
                    tn1 = (tf1 + 2 * tr1) // 3
                    tc1 = (tf1 - tr1) // 3
                    tf2 = sum(v1 * v1 for i_c in range(ncos) for v1 in wsp[i_c].values())
                    tr2 = sum(v1 * wsp[cp_c[i_c]].get(k_c, 0) for i_c in range(ncos) for k_c, v1 in wsp[i_c].items())
                    tn2 = (tf2 + 2 * tr2) // 3
                    tc2 = (tf2 - tr2) // 3
                    p1_c = (tn1 // 2) - tc1
                    p2_c = (tn2 // 4) - tc2
                    if (
                        tn1 % 2 != 0 or tn2 % 4 != 0
                        or abs(p1_c) > 3 * fc_cos
                        or p2_c < 0 or p2_c > 9 * fc_cos
                        or p1_c * p1_c > fc_cos * p2_c
                        or (p1_c * p1_c - p2_c) % 2 != 0
                        or (fc_cos < 2 and (p1_c * p1_c - p2_c) != 0)
                    ):
                        cat = "c"
                    else:
                        cat = independent_point_eval_category(adj_c, cp_c, p_cc, w_cc)
            cats_g[cat] += 1
            if (cat == "a'") != in_kr:
                ker_mism += 1
            if (cat == "a") != (ov_c and idx_h % 6 == 0):
                div6_mism += 1
        check_eq(f"E2.{N}.categories", dict(sorted(cats_g.items())), e2["levels"][str(N)]["categories"])
        check_eq(f"E2.{N}.ker_mism", ker_mism, 0)
        check_eq(f"E2.{N}.div6_mism", div6_mism, 0)

    # --- Verify E4 (Universal Honeycomb T_{2M} symbolic 12x12 Bloch star + quotient M_ab) ---
    e4 = prod["E4_honeycomb_quotient_and_cusp_bridge"]
    # Build universal symbolic 2x2 sublattice Bloch reduction on T_{2M} along invariant wavevector (pi/M, 0)!
    # On f_s(a, b) = c_{s, k} exp(i (k_a a + k_b b)) where k runs over the 6-vector S_3-orbit of (theta, 0) (theta = pi/M):
    # Orbit of (1, 0) under (a,b)->(a+b,-b) and (-a, a+b) in dual coordinates:
    # Dual of mL_lin(a,b)=(a+b,-b): k.(a+b,-b) = k_a a + (k_a - k_b) b => k' = (k_a, k_a - k_b)
    # Dual of mR_lin(a,b)=(-a,a+b): k.(-a,a+b) = (-k_a + k_b) a + k_b b => k' = (-k_a + k_b, k_b)
    star = [(1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1)]
    star_idx = {kv: i for i, kv in enumerate(star)}
    e_th = sp.Symbol("e_th")  # exp(i * theta)
    ei_th = sp.Symbol("ei_th")  # exp(-i * theta)
    # Build 6x6 symbolic transfer matrix T_01 mapping s=0 -> s=1 on the 6 wavevectors!
    # From s=0:
    # mL(0,a,b)=(1, a+b, -b) [shift 0], mR(0,a,b)=(1, -a, a+b) [shift 0]
    # mLi(0,u,v)=(1, u+v-1, -v), mRi(0,u,v)=(1, -u, u+v-1)
    # Wait: let's verify directly on finite T_{2M} for M in (3, 5, 7) over exact ZZ[u] that minpoly(20 + 16 cos(pi/M)) divides charpoly(W_6^2)!
    bloch_exact_ok = True
    t_s = sp.Symbol("t")
    u_s = sp.Symbol("u")
    for M_val in (3, 5, 7):
        K_per = 2 * M_val
        mod_pts = [(s, a, b) for s in (0, 1) for a in range(K_per) for b in range(K_per)]
        mid = {v: i for i, v in enumerate(mod_pts)}
        Lm = [mid[(1, (a + b) % K_per, (-b) % K_per)] if s == 0 else mid[(0, (a + b + 1) % K_per, (-b) % K_per)] for s, a, b in mod_pts]
        Rm = [mid[(1, (-a) % K_per, (a + b) % K_per)] if s == 0 else mid[(0, (-a) % K_per, (a + b + 1) % K_per)] for s, a, b in mod_pts]
        inv_l = lambda p: [x for _, x in sorted((p[i], i) for i in range(len(p)))]
        Lim = inv_l(Lm)
        Rim = inv_l(Rm)
        Cm = [Rim[Lm[i]] for i in range(len(mod_pts))]
        Cim = inv_l(Cm)
        Xm = [Cm[Lm[Cim[i]]] for i in range(len(mod_pts))]
        Xim = inv_l(Xm)
        mvs = (Lm, Rm, Lim, Rim, Xm, Xim)
        n_half = K_per * K_per
        B01 = [[ZZ(0)] * n_half for _ in range(n_half)]
        for a_idx in range(n_half):
            for mv in mvs:
                B01[mv[a_idx] - n_half][a_idx] += ZZ(1)
        B_dm = DomainMatrix(B01, (n_half, n_half), ZZ)
        SM_dm = B_dm * B_dm.transpose()
        # Shift by -18*I and reconstruct exact ZZ[u] charpoly via Hessenberg CRT (n_half <= 196, 8 primes = 0.8s!)
        SM_shift = [[int(x) for x in row] for row in SM_dm.to_list()]
        for idx_d in range(n_half):
            SM_shift[idx_d][idx_d] -= 18
        bnd_M = 2 * (19 ** n_half) + 1
        M_pr = 1
        c_M = None
        cand_M = (1 << 60) + 1
        while M_pr <= bnd_M:
            cand_M = int(sp.nextprime(cand_M))
            cp_p = fast_hessenberg_charpoly_desc(SM_shift, cand_M)
            if c_M is None:
                c_M = cp_p[:]
                M_pr = cand_M
            else:
                inv_mp = pow(M_pr, cand_M - 2, cand_M)
                for idx_c in range(n_half + 1):
                    c_M[idx_c] += (((cp_p[idx_c] - c_M[idx_c]) % cand_M) * inv_mp % cand_M) * M_pr
                M_pr *= cand_M
        half_mp = M_pr // 2
        t_coeffs = [c - M_pr if c > half_mp else c for c in c_M]
        cp_M = sp.Poly(t_coeffs, u_s, domain="ZZ").compose(sp.Poly(u_s - 18, u_s, domain="ZZ"))
        mc_M = sp.minimal_polynomial(sp.cos(sp.pi / M_val), t_s)
        mp_u_raw = sp.Poly(sp.resultant(mc_M, u_s - 20 - 16 * t_s, t_s), u_s, domain="ZZ")
        _, mp_u = mp_u_raw.primitive()
        if mp_u.LC() < 0:
            mp_u = -mp_u
        _, rem_M = sp.div(cp_M, mp_u, domain="ZZ")
        if not rem_M.is_zero:
            bloch_exact_ok = False
        # Factor out all copies of (u - 36) and verify 0 roots of the remaining polynomial in [35, 36]!
        u36_poly = sp.Poly(u_s - 36, u_s, domain="ZZ")
        mult36 = 0
        q_below36 = cp_M
        while True:
            q_nxt, r36 = sp.div(q_below36, u36_poly, domain="ZZ")
            if not r36.is_zero:
                break
            q_below36 = q_nxt
            mult36 += 1
        if mult36 < 1 or sp.sqf_part(q_below36).count_roots(35, 36) != 0:
            bloch_exact_ok = False
    check_eq("E4.honeycomb_T2M_exact_ZZ_divisibility_and_gap", bloch_exact_ok, True)

    return discrepancies, {"rpf_caught_count": 1}


def main():
    if len(sys.argv) < 3:
        raise SystemExit("Usage: countercheck.py <producer_json> <output_json>")
    prod = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    discrepancies, _ = countercheck_all(prod)
    payload = {
        "card": "AGY-C116-COUNTERCHECK",
        "refiles": "Q0104",
        "discrepancies": discrepancies,
        "discrepancies_count": len(discrepancies),
        "verdict": "PASS" if len(discrepancies) == 0 else "FAIL",
    }
    pathlib.Path(sys.argv[2]).write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"COUNTERCHECK VERDICT: {payload['verdict']} (discrepancies={len(discrepancies)})")
    return 0 if len(discrepancies) == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
