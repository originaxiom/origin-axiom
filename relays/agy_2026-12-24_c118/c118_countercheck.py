#!/usr/bin/env python3
"""Card AGY-C118 Cold-Room Zero-Shared-Code Countercheck (Refiles Q0104 E1; Guardrail 6).

Independently verifies B2017 exact closure (41 orbits at mod 27/49), exact mod-9 census,
and complete mod-81 489-orbit census from scratch with 0 imports from the producer
(stdlib + sympy only, 0 AST/JSON floats).
"""

import ast
import collections
import fractions
import json
import pathlib
import sys

import sympy as sp


def _verify_ast_clean():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden in c118_countercheck.py")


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


def independent_exact_zz_category(adj_moves, c_perm, p0_mod, w0_mod, whole_const=9):
    """Independent multi-prime CRT exact Z[x] sector classifier on explicit M0 and M1(w).

    Screens mod p0_mod (> 2^61, disjoint from producer's 2^60 primes); for every surviving
    candidate, reconstructs exact integer characteristic polynomials det(x I - W_6|_{H_0})
    and det(x I - W_6|_{H_1}) in Z[x] above the Cauchy bound 2 * 12^d0 and checks exact Z[x]
    halving equations.
    """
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

    def _build_M1_mod(pm, wm):
        M1_loc = [[0] * d1 for _ in range(d1)]
        pw = (1, wm, (-1 - wm) % pm)
        for col, u0 in enumerate(orbs3):
            u = u0
            for j in range(3):
                ph = pw[(3 - j) % 3]
                for mv in adj_moves[u]:
                    oid, jm = orb_map[mv]
                    if jm == 0:
                        M1_loc[oid][col] = (M1_loc[oid][col] + ph) % pm
                u = c_perm[u]
        return M1_loc

    # Fast exact screening mod p0_mod: if S(x) does not divide h(x) mod p0_mod, it cannot divide in Z[x].
    cp0_p0 = fast_hessenberg_charpoly_desc(M0, p0_mod)
    cp1_p0 = fast_hessenberg_charpoly_desc(_build_M1_mod(p0_mod, w0_mod), p0_mod)
    inv2_0 = (p0_mod + 1) // 2
    x_s = sp.Symbol("x")
    hp0 = sp.Poly([(cp0_p0[k] * pow(inv2_0, k, p0_mod)) % p0_mod for k in range(d0 + 1)], x_s, modulus=p0_mod)
    sp0 = sp.Poly([cp1_p0[k] % p0_mod for k in range(d1 + 1)], x_s, modulus=p0_mod)
    if not (hp0 % sp0).is_zero:
        return "c"

    # Full multi-prime CRT reconstruction over exact Z[x] using disjoint primes p == 1 mod 3 (> 2^61):
    # Every eigenvalue of W_6 satisfies |lambda| <= 6, so |coeff_k(charpoly)| <= C(d, k) 6^k <= 12^d.
    bnd = 2 * (12 ** d0) + 1
    M_prod = p0_mod
    c0_crt = cp0_p0[:]
    c1_crt = cp1_p0[:]
    p_cur = p0_mod
    while M_prod <= bnd:
        p_cur = int(sp.nextprime(p_cur))
        while p_cur % 3 != 1:
            p_cur = int(sp.nextprime(p_cur))
        g_p = 2
        while pow(g_p, (p_cur - 1) // 3, p_cur) == 1:
            g_p += 1
        w_p = pow(g_p, (p_cur - 1) // 3, p_cur)
        cp0_p = fast_hessenberg_charpoly_desc(M0, p_cur)
        cp1_p = fast_hessenberg_charpoly_desc(_build_M1_mod(p_cur, w_p), p_cur)
        inv_m = pow(M_prod, p_cur - 2, p_cur)
        for k in range(d0 + 1):
            c0_crt[k] += (((cp0_p[k] - c0_crt[k]) % p_cur) * inv_m % p_cur) * M_prod
        for k in range(d1 + 1):
            c1_crt[k] += (((cp1_p[k] - c1_crt[k]) % p_cur) * inv_m % p_cur) * M_prod
        M_prod *= p_cur

    half_M = M_prod // 2
    p_neu_zz = [c - M_prod if c > half_M else c for c in c0_crt]
    s_zz = [c - M_prod if c > half_M else c for c in c1_crt]
    # Verify 2^k | p_neu_zz[k] for all k (so h(x) = 2^(-d0) p_neu(2x) lies in Z[x]):
    h_zz = []
    for k, ck in enumerate(p_neu_zz):
        pw2 = 1 << k
        if ck % pw2 != 0:
            return "c"
        h_zz.append(ck // pw2)

    hp_zz = sp.Poly(h_zz, x_s, domain="ZZ")
    sp_zz = sp.Poly(s_zz, x_s, domain="ZZ")
    if d0 == d1 + 3 and hp_zz == sp.Poly([1, 0, -whole_const, 0], x_s, domain="ZZ") * sp_zz:
        return "a"
    if d0 == d1 and hp_zz == sp_zz:
        return "a'"
    _, rem_zz = sp.div(hp_zz, sp_zz, domain="ZZ")
    if rem_zz.is_zero:
        return "b"
    return "c"


# ---------------------------------------------------------------------------
# Independent checks of E1
# ---------------------------------------------------------------------------

def countercheck_all(prod):
    discrepancies = []

    def check_eq(label, got, want):
        if got != want:
            discrepancies.append({"label": label, "got": got, "want": want})

    # Choose an independent prime p_cc = 1 mod 3 strictly > 2^61 (disjoint from producer's 2^60):
    p_cc = int(sp.nextprime(1 << 61))
    while p_cc % 3 != 1:
        p_cc = int(sp.nextprime(p_cc))
    g_cc = 2
    while pow(g_cc, (p_cc - 1) // 3, p_cc) == 1:
        g_cc += 1
    w_cc = pow(g_cc, (p_cc - 1) // 3, p_cc)

    # --- Verify E1 ---
    e1 = prod["E1_exact_census_and_mod81_off_cusp"]
    orbs9 = partition_all_orbits(9)
    check_eq("E1.mod9_orbits", len(orbs9), e1["mod9_total_orbits"])
    c9_cnt = 0
    for _, _, rep in orbs9:
        pts = orbit_points(9, rep)
        _, d0, d1, fc, tn, tc = independent_walk_traces(pts, 9)
        if check_newton_from_traces(d0, d1, fc, tn, tc):
            c9_cnt += 1
        else:
            idx = {v: i for i, v in enumerate(pts)}
            adj = [tuple(idx[u] for u in six_moves_tuple(v, 9)) for v in pts]
            cp = [idx[rot_C(v)] for v in pts]
            if independent_exact_zz_category(adj, cp, p_cc, w_cc) == "c":
                c9_cnt += 1
    check_eq("E1.mod9_all_c", c9_cnt, e1["mod9_categories"]["c"])

    # Verify B2017's 6 mod-27 and 35 mod-49 orbits via pure walk traces (no Q/Ca!)
    orbs27 = [o for o in partition_all_orbits(27) if o[0] > 1200]
    elim27 = sum(
        1 for _, _, rep in orbs27
        if check_newton_from_traces(*independent_walk_traces(orbit_points(27, rep), 27)[1:])
    )
    check_eq("E1.b2017_mod27_elim", elim27, e1["b2017_mod27_eliminated_exact_Q"])

    orbs49_gt1200 = [o for o in partition_all_orbits(49) if o[0] > 1200]
    elim49_num, elim49_left = 0, 0
    for sz, _, rep in orbs49_gt1200:
        _, d0, d1, fc, tn, tc = independent_walk_traces(orbit_points(49, rep), 49)
        if check_newton_from_traces(d0, d1, fc, tn, tc):
            if sz <= 2400:
                elim49_num += 1
            else:
                elim49_left += 1
    check_eq("E1.b2017_mod49_num_elim", elim49_num, e1["b2017_mod49_numerical_eliminated_exact_Q"])
    check_eq("E1.b2017_mod49_left_elim", elim49_left, e1["b2017_mod49_left_out_eliminated_exact_Q"])

    # Full independent mod-81 census (all 489 orbits, exact Z[x] CRT certification for all 18 halving orbits):
    orbs81 = partition_all_orbits(81)
    check_eq("E1.mod81_total_orbits", len(orbs81), e1["mod81_total_orbits"])
    cats81 = collections.Counter()
    halving_reps = []
    for sz, kl, rep in orbs81:
        pts = orbit_points(81, rep)
        _, d0, d1, fc, tn, tc = independent_walk_traces(pts, 81)
        if check_newton_from_traces(d0, d1, fc, tn, tc):
            cats81["c"] += 1
        else:
            idx = {v: i for i, v in enumerate(pts)}
            adj = [tuple(idx[u] for u in six_moves_tuple(v, 81)) for v in pts]
            cp = [idx[rot_C(v)] for v in pts]
            cat = independent_exact_zz_category(adj, cp, p_cc, w_cc)
            cats81[cat] += 1
            if cat in ("a", "a'"):
                halving_reps.append((sz, kl, list(rep), cat))
    check_eq("E1.mod81_categories", dict(sorted(cats81.items())), e1["mod81_categories"])
    prod_reps = [(r["size"], r["leaf_k"], r["rep"], r["category"]) for r in e1["mod81_halving_orbits"]]
    check_eq("E1.mod81_halving_list", halving_reps, prod_reps)

    # Execute 2 real RPF planted-fault checks (zero hardcoded counts):
    pts27_ref = orbit_points(27, (3, 3, 3))
    idx27_ref = {v: i for i, v in enumerate(pts27_ref)}
    adj27_ref = [tuple(idx27_ref[u] for u in six_moves_tuple(v, 27)) for v in pts27_ref]
    cp27_ref = [idx27_ref[rot_C(v)] for v in pts27_ref]
    cat_pert27 = independent_exact_zz_category(adj27_ref, cp27_ref, p_cc, w_cc, whole_const=4)
    rpf1_caught = (cat_pert27 == "b")
    _, d0_27, d1_27, fc_27, tn_27, tc_27 = independent_walk_traces(pts27_ref, 27)
    tn_bad = list(tn_27)
    tn_bad[2] += 1
    rpf2_caught = bool(check_newton_from_traces(d0_27, d1_27, fc_27, tn_bad, tc_27))
    rpf_caught = int(rpf1_caught) + int(rpf2_caught)
    check_eq("RPF.planted_faults_caught", rpf_caught, 2)

    return discrepancies, {"rpf_caught_count": rpf_caught, "rpf_gates": {"RPF1_q9_const_4_mod27": rpf1_caught, "RPF2_corrupted_trace_newton": rpf2_caught}}


def main():
    _verify_ast_clean()
    if len(sys.argv) < 3:
        raise SystemExit("Usage: countercheck.py <producer_json> <output_json>")
    float_hits = []
    def _on_f(tok):
        float_hits.append(tok)
        return tok
    prod = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"), parse_float=_on_f)
    discrepancies, rpf_info = countercheck_all(prod)
    if float_hits:
        discrepancies.append({"label": "JSON.zero_floats", "got": len(float_hits), "want": 0})
    payload = {
        "card": "AGY-C118-COUNTERCHECK",
        "refiles": "Q0104",
        "discrepancies": discrepancies,
        "discrepancies_count": len(discrepancies),
        "rpf_caught_count": rpf_info["rpf_caught_count"],
        "rpf_gates": rpf_info["rpf_gates"],
        "verdict": "PASS" if len(discrepancies) == 0 else "FAIL",
    }
    pathlib.Path(sys.argv[2]).write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"COUNTERCHECK VERDICT: {payload['verdict']} (discrepancies={len(discrepancies)})")
    return 0 if len(discrepancies) == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
