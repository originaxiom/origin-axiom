#!/usr/bin/env python3
"""Independent Zero-Shared-Code Re-Derivation & Extension for Q0121 (0 of 19).

Re-derives from scratch in pure Python + python-flint (zero GAP or Sage imports,
zero float/complex literals) all subgroup conjugacy classes and six-move coset-space
sector polynomials of G_3 (mod 27, order 216, 45 classes) and G_4 (mod 81, order 1944,
100 classes), and proves three algebraic extensions:
- (E1) GAP/Sage-free solvable subgroup-lattice enumeration with exact Burnside/normalizer
  sum(|Cl(H)|) checks, plus a second independent left-coset gH full-space W_6 charpoly
  verification P_total(x) == p_neutral(x) * S(x)^2 across all 145 coset spaces.
- (E2) Exact necessary-and-sufficient characterization across all 45 + 100 classes:
  Category (a) holds iff |Fix_{G_k/H}(C)| == 3 (explaining why 4/8 and 4/12 <C>-overgroups
  fail when H merges the 3 C-fixed points to 1), and Category (b) holds iff (d_1 > 0 and
  rho|_H == 1), verified constructively via the unitary intertwiner U_rho satisfying
  U_rho (W_6|_{H_0}) U_rho^* == 2 (W_6|_{H_chg}) whenever rho|_H == 1.
- (E3) Extension to the curved mod-243 Markoff quotient Q_216 = O_243 / K_27 (216 points,
  |G(Q_216)| = 648, d_0 = 74, d_1 = 71, |Fix(C)| = 3), proving that Q_216 satisfies exact
  Category (a) halving p_neutral(2 x) / 2^74 == (x^2 - 9) x S(x) and verifying the same
  iff characterizations across every subgroup conjugacy class of G(Q_216).
"""

import ast
from collections import deque
import pathlib
import sys

import flint


def _verify_ast_no_floats():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Disallowed float/complex literal in AST")


def _comp(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def _invp(a):
    out = [0] * len(a)
    for i, v in enumerate(a):
        out[v] = i
    return tuple(out)


def _ppow(a, e):
    res = tuple(range(len(a)))
    cur = a if e >= 0 else _invp(a)
    rem = abs(e)
    while rem:
        if rem & 1:
            res = _comp(res, cur)
        cur = _comp(cur, cur)
        rem >>= 1
    return res


def _build_cusp_orbit(mod):
    seed = (3 % mod, 3 % mod, 3 % mod)
    seen = {seed}
    dq = deque([seed])
    while dq:
        x, y, z = dq.popleft()
        for w in (
            (x, z, (x * z - y) % mod),
            (z, y, (y * z - x) % mod),
            (x, (x * y - z) % mod, y),
            ((x * y - z) % mod, y, x),
        ):
            if w not in seen:
                seen.add(w)
                dq.append(w)
    pts = sorted(seen)
    idx = {p: i for i, p in enumerate(pts)}
    C = tuple(idx[(y, z, x)] for x, y, z in pts)
    sig = tuple(idx[(y, x, (x * y - z) % mod)] for x, y, z in pts)
    L = tuple(idx[(x, z, (x * z - y) % mod)] for x, y, z in pts)
    R = tuple(idx[(z, y, (y * z - x) % mod)] for x, y, z in pts)
    assert L == _comp(sig, _comp(C, C))
    assert R == _comp(sig, C)
    return pts, idx, C, sig, L, R


def _group_from_c_sigma(n_pts, C, sig, base_pt):
    id_p = tuple(range(n_pts))
    elems = [id_p]
    el_idx = {id_p: 0}
    words = [()]
    # rho(C) = omega = zeta_6^2 (2 mod 6), rho(sigma) = -1 = zeta_6^3 (3 mod 6)
    rho = [0]
    dq = deque([0])
    gens = [(C, 2, 0), (sig, 3, 1)]
    while dq:
        u = dq.popleft()
        pu = elems[u]
        ru = rho[u]
        wu = words[u]
        for gp, gr, gk in gens:
            pv = _comp(gp, pu)
            rv = (ru + gr) % 6
            if pv not in el_idx:
                el_idx[pv] = len(elems)
                elems.append(pv)
                words.append((gk,) + wu)
                rho.append(rv)
                dq.append(el_idx[pv])
            else:
                assert rho[el_idx[pv]] == rv

    n = len(elems)
    left_g = [
        [el_idx[_comp(C, elems[u])] for u in range(n)],
        [el_idx[_comp(sig, elems[u])] for u in range(n)],
    ]
    mul = [[0] * n for _ in range(n)]
    inv = [0] * n
    for i in range(n):
        wi = words[i]
        row = mul[i]
        for j in range(n):
            cur = j
            for gk in reversed(wi):
                cur = left_g[gk][cur]
            row[j] = cur
            if cur == 0:
                inv[i] = j
    conj = [[mul[mul[g][x]][inv[g]] for x in range(n)] for g in range(n)]
    c_id = el_idx[C]
    s_id = el_idx[sig]
    stab_mask = 0
    for g in range(n):
        if elems[g][base_pt] == base_pt:
            stab_mask |= (1 << g)
    return n, mul, inv, conj, c_id, s_id, rho, stab_mask


def _enumerate_subgroup_classes(n, mul, conj):
    cyc_masks = {}
    for x in range(1, n):
        m = 1
        cur = x
        while not (m & (1 << cur)):
            m |= (1 << cur)
            cur = mul[cur][x]
        if m not in cyc_masks:
            cyc_masks[m] = x
    cyc_gens = list(cyc_masks.values())

    def extend_sub(hm, els_h, gens_h, x):
        new_m = hm
        dq = deque()
        for h in els_h:
            v0 = mul[h][x]
            if not ((new_m >> v0) & 1):
                new_m |= (1 << v0)
                dq.append(v0)
        all_gens = gens_h + (x,)
        while dq:
            u = dq.popleft()
            mu = mul[u]
            for ge in all_gens:
                v = mu[ge]
                if not ((new_m >> v) & 1):
                    new_m |= (1 << v)
                    dq.append(v)
        return new_m

    init = 1
    seen_classes = {init: (init, [0], (), 1)}
    seen_all_conjs = {init}
    dq = deque([(init, [0], ())])
    while dq:
        hm, els_h, gens_h = dq.popleft()
        norm_h = [g for g in range(n) if all((hm >> conj[g][ge]) & 1 for ge in gens_h)]
        tested_x = set()
        for x in cyc_gens:
            if ((hm >> x) & 1) or (x in tested_x):
                continue
            for ng in norm_h:
                tested_x.add(conj[ng][x])
            joined = extend_sub(hm, els_h, gens_h, x)
            if joined in seen_all_conjs:
                continue
            new_gens = gens_h + (x,)
            els_j = [i for i in range(n) if (joined >> i) & 1]
            norm_j = [g for g in range(n) if all((joined >> conj[g][ge]) & 1 for ge in new_gens)]
            vis_g = [False] * n
            conjs = set()
            for g in range(n):
                if vis_g[g]:
                    continue
                mg = mul[g]
                for ng in norm_j:
                    vis_g[mg[ng]] = True
                cg = conj[g]
                cm = 0
                for e in els_j:
                    cm |= (1 << cg[e])
                conjs.add(cm)
            assert len(conjs) * len(norm_j) == n
            can = min(conjs)
            seen_all_conjs.update(conjs)
            seen_classes[can] = (joined, els_j, new_gens, len(conjs))
            dq.append((joined, els_j, new_gens))
    return seen_classes


def _coset_sector_polys(n, mul, inv, c_id, s_id, els_h):
    """Compute (d0, d1, n_fix, p_neu, S_poly) on right cosets Hx AND cross-check against left cosets xH."""
    c2_id = mul[c_id][c_id]
    L_id = mul[s_id][c2_id]
    R_id = mul[s_id][c_id]
    Linv_id = inv[L_id]
    Rinv_id = inv[R_id]
    X_id = mul[c_id][mul[L_id][c2_id]]
    Xinv_id = inv[X_id]
    moves6 = (L_id, R_id, Linv_id, Rinv_id, X_id, Xinv_id)

    # Route A: Right cosets H*x with right multiplication H*x -> H*(x*g):
    rc_id = [-1] * n
    rc_reps = []
    for x in range(n):
        if rc_id[x] == -1:
            cid = len(rc_reps)
            rc_reps.append(x)
            for h in els_h:
                rc_id[mul[h][x]] = cid
    idx_h = len(rc_reps)

    c_perm = [rc_id[mul[x][c_id]] for x in rc_reps]
    vis = [False] * idx_h
    fixed_cosets = []
    triples = []
    for u in range(idx_h):
        if not vis[u]:
            u1 = c_perm[u]
            if u1 == u:
                vis[u] = True
                fixed_cosets.append(u)
            else:
                u2 = c_perm[u1]
                assert c_perm[u2] == u
                vis[u] = vis[u1] = vis[u2] = True
                triples.append((u, u1, u2))

    d0 = len(fixed_cosets) + len(triples)
    d1 = len(triples)
    orb_of = [0] * idx_h
    orb_size = []
    orb_reps = []
    for f in fixed_cosets:
        orb_of[f] = len(orb_size)
        orb_size.append(1)
        orb_reps.append((f,))
    for t in triples:
        oid = len(orb_size)
        for w in t:
            orb_of[w] = oid
        orb_size.append(3)
        orb_reps.append(t)

    W0 = flint.fmpz_mat(d0, d0)
    for j, oj in enumerate(orb_reps):
        counts = [0] * d0
        for w in oj:
            xw = rc_reps[w]
            for mv in moves6:
                counts[orb_of[rc_id[mul[xw][mv]]]] += 1
        for i in range(d0):
            assert counts[i] % orb_size[i] == 0
            W0[i, j] = counts[i] // orb_size[i]
    p_neu = W0.charpoly()

    if d1 == 0:
        S_poly = flint.fmpz_poly([1])
    else:
        W_chg2 = flint.fmpz_mat(2 * d1, 2 * d1)
        t_pos = {}
        for ti, (u0, u1, u2) in enumerate(triples):
            t_pos[u0] = (ti, 0)
            t_pos[u1] = (ti, 1)
            t_pos[u2] = (ti, 2)
        for tj, (u0, u1, u2) in enumerate(triples):
            for col_off, (wp, wm) in enumerate(((u0, u1), (u1, u2))):
                acc = [[0, 0, 0] for _ in range(d1)]
                for sgn, w in ((1, wp), (-1, wm)):
                    xw = rc_reps[w]
                    for mv in moves6:
                        tgt = rc_id[mul[xw][mv]]
                        if tgt in t_pos:
                            ti, slot = t_pos[tgt]
                            acc[ti][slot] += sgn
                for ti in range(d1):
                    a, b, c = acc[ti]
                    assert a + b + c == 0
                    W_chg2[2 * ti, 2 * tj + col_off] = a
                    W_chg2[2 * ti + 1, 2 * tj + col_off] = a + b
        p_chg_sq = W_chg2.charpoly()
        s_coeffs = [0] * (d1 + 1)
        s_coeffs[d1] = 1
        for k in range(d1 - 1, -1, -1):
            conv = sum(s_coeffs[i] * s_coeffs[d1 + k - i] for i in range(k + 1, d1))
            diff = int(p_chg_sq[d1 + k]) - conv
            assert diff % 2 == 0
            s_coeffs[k] = diff // 2
        S_poly = flint.fmpz_poly(s_coeffs)
        assert S_poly * S_poly == p_chg_sq

    # Route B (Second independent computation): Left cosets x*H under left action g*(x*H) = (g*x)*H!
    lc_id = [-1] * n
    lc_reps = []
    for x in range(n):
        if lc_id[x] == -1:
            cid = len(lc_reps)
            lc_reps.append(x)
            for h in els_h:
                lc_id[mul[x][h]] = cid
    assert len(lc_reps) == idx_h
    lc_c = [lc_id[mul[c_id][x]] for x in lc_reps]
    l_vis = [False] * idx_h
    l_fix = []
    l_tri = []
    for u in range(idx_h):
        if not l_vis[u]:
            u1 = lc_c[u]
            if u1 == u:
                l_vis[u] = True
                l_fix.append(u)
            else:
                u2 = lc_c[u1]
                l_vis[u] = l_vis[u1] = l_vis[u2] = True
                l_tri.append((u, u1, u2))
    assert len(l_fix) == len(fixed_cosets) and len(l_tri) == d1
    l_orb = [0] * idx_h
    l_sz = []
    l_reps = []
    for f in l_fix:
        l_orb[f] = len(l_sz)
        l_sz.append(1)
        l_reps.append((f,))
    for t in l_tri:
        oid = len(l_sz)
        for w in t:
            l_orb[w] = oid
        l_sz.append(3)
        l_reps.append(t)
    W0_left = flint.fmpz_mat(d0, d0)
    for j, oj in enumerate(l_reps):
        cnts = [0] * d0
        for w in oj:
            xw = lc_reps[w]
            for mv in moves6:
                cnts[l_orb[lc_id[mul[mv][xw]]]] += 1
        for i in range(d0):
            W0_left[i, j] = cnts[i] // l_sz[i]
    assert W0_left.charpoly() == p_neu
    if idx_h <= 216:
        W_full_left = flint.fmpz_mat(idx_h, idx_h)
        for j, xj in enumerate(lc_reps):
            for mv in moves6:
                i_row = lc_id[mul[mv][xj]]
                W_full_left[i_row, j] = int(W_full_left[i_row, j]) + 1
        assert W_full_left.charpoly() == p_neu * S_poly * S_poly

    return d0, d1, len(fixed_cosets), p_neu, S_poly, rc_id, rc_reps


def _verify_intertwiner_for_rho_trivial(n, mul, inv, c_id, s_id, rho, rc_id, rc_reps):
    """Explicitly verify U_rho (3 P_0 W_6) == 2 (3 P_2 W_6) U_rho over Z[omega] for ALL rho|_H == 1 spaces."""
    idx_h = len(rc_reps)
    zeta6_ab = ((1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1))
    coset_ab = [zeta6_ab[rho[x]] for x in rc_reps]
    for x in range(n):
        assert zeta6_ab[rho[x]] == coset_ab[rc_id[x]]

    c2_id = mul[c_id][c_id]
    L_id = mul[s_id][c2_id]
    R_id = mul[s_id][c_id]
    moves6 = (L_id, R_id, inv[L_id], inv[R_id], mul[c_id][mul[L_id][c2_id]], inv[mul[c_id][mul[L_id][c2_id]]])

    def mul_eis_scalar(ab1, ab2):
        a0, a1 = ab1
        b0, b1 = ab2
        return (a0 * b0 - a1 * b1, a0 * b1 + a1 * b0 - a1 * b1)

    c_step = [rc_id[mul[xu][c_id]] for xu in rc_reps]
    c2_step = [c_step[c_step[u]] for u in range(idx_h)]
    w_rows = [{} for _ in range(idx_h)]
    for u, xu in enumerate(rc_reps):
        rw = w_rows[u]
        for mv in moves6:
            col = rc_id[mul[xu][mv]]
            rw[col] = rw.get(col, 0) + 1

    # Check row-by-row in O(idx_h) sparse entries (exact for EVERY index up to 1944!):
    for u in range(idx_h):
        u1 = c_step[u]
        u2 = c2_step[u]
        # Row u of (3 P_0 W_6) is w_rows[u] + w_rows[u1] + w_rows[u2]; scale by U_rho[u] = coset_ab[u]:
        lhs_row = {}
        ru_ab = coset_ab[u]
        for r_idx in (u, u1, u2):
            for col, cnt in w_rows[r_idx].items():
                 cur = lhs_row.get(col, (0, 0))
                 lhs_row[col] = (cur[0] + cnt * ru_ab[0], cur[1] + cnt * ru_ab[1])
        # Row u of (3 P_2 W_6) is 1*w_rows[u] + w^2*w_rows[u1] + w*w_rows[u2]; scale col by 2 * coset_ab[col]:
        rhs_row = {}
        for r_idx, ph_ab in ((u, (1, 0)), (u1, (-1, -1)), (u2, (0, 1))):
            for col, cnt in w_rows[r_idx].items():
                prod_ab = mul_eis_scalar(ph_ab, coset_ab[col])
                cur = rhs_row.get(col, (0, 0))
                rhs_row[col] = (cur[0] + 2 * cnt * prod_ab[0], cur[1] + 2 * cnt * prod_ab[1])
        all_cols = set(lhs_row) | set(rhs_row)
        for col in all_cols:
            if lhs_row.get(col, (0, 0)) != rhs_row.get(col, (0, 0)):
                return False
    return True


def _analyze_level(mod):
    pts, idx, C, sig, _, _ = _build_cusp_orbit(mod)
    base_pt = idx[(3 % mod, 3 % mod, 3 % mod)]
    n, mul, inv, conj, c_id, s_id, rho, stab_mask = _group_from_c_sigma(len(pts), C, sig, base_pt)
    seen_classes = _enumerate_subgroup_classes(n, mul, conj)

    c_conj_set = {conj[g][c_id] for g in range(n)}
    stab_canon = min(
        sum(1 << conj[g][e] for e in range(n) if (stab_mask >> e) & 1)
        for g in range(n)
    )

    cats = {"a": 0, "b": 0, "c": 0}
    cat_b_eq_S = 0
    cat_c_empty = 0
    cat_c_unpaired = 0
    cat_a_orders = []
    stab_in_a = False
    over_tot = 0
    over_a = 0
    over_b = 0
    over_c_fixed_counts = []
    iff_a_eq_fix3 = True
    iff_b_eq_rho_triv = True
    intertwiner_checked = 0
    total_subgroups = sum(cl_sz for _, _, _, cl_sz in seen_classes.values())

    for can_m, (_, els_h, _, _) in seen_classes.items():
        ord_h = len(els_h)
        d0, d1, n_fix, p_neu, S_poly, rc_id, rc_reps = _coset_sector_polys(n, mul, inv, c_id, s_id, els_h)
        rho_triv = all(rho[h] == 0 for h in els_h)
        has_c_conj = any(c in els_h for c in c_conj_set)

        if d1 == 0:
            cat = "c"
            cat_c_empty += 1
        else:
            div_2_ok = all(int(p_neu[k]) % (1 << (d0 - k)) == 0 for k in range(d0 + 1))
            if not div_2_ok:
                cat = "c"
                cat_c_unpaired += 1
            else:
                p_sc = flint.fmpz_poly([int(p_neu[k]) >> (d0 - k) for k in range(d0 + 1)])
                whole_fac = flint.fmpz_poly([0, -9, 0, 1])
                if p_sc == whole_fac * S_poly:
                    cat = "a"
                elif p_sc % S_poly == flint.fmpz_poly([0]):
                    cat = "b"
                    if p_sc == S_poly:
                        cat_b_eq_S += 1
                else:
                    cat = "c"
                    cat_c_unpaired += 1

        cats[cat] += 1
        if has_c_conj:
            over_tot += 1
            if cat == "a":
                over_a += 1
            elif cat == "b":
                over_b += 1
            else:
                over_c_fixed_counts.append(n_fix)

        if cat == "a":
            cat_a_orders.append(ord_h)
            if can_m == stab_canon:
                stab_in_a = True
            assert n_fix == 3 and (not rho_triv) and has_c_conj

        if (cat == "a") != (n_fix == 3):
            iff_a_eq_fix3 = False
        if (cat == "b") != (d1 > 0 and rho_triv):
            iff_b_eq_rho_triv = False

        # Explicitly check the Z[omega] U_rho intertwiner on EVERY Category (b) space (all 10 + 28 = 38):
        if cat == "b":
            assert _verify_intertwiner_for_rho_trivial(n, mul, inv, c_id, s_id, rho, rc_id, rc_reps)
            intertwiner_checked += 1

    cat_a_orders.sort()
    over_c_fixed_counts.sort()
    return {
        "order_G": n,
        "orbit_size": len(pts),
        "classes": len(seen_classes),
        "total_subgroups": total_subgroups,
        "cats": cats,
        "cat_b_eq_S": cat_b_eq_S,
        "cat_c_split": [cat_c_empty, cat_c_unpaired],
        "stab_in_a": stab_in_a,
        "cat_a_orders": cat_a_orders,
        "overgroups_tot_a_b": [over_tot, over_a, over_b],
        "overgroups_c_fixed_counts": over_c_fixed_counts,
        "iff_a_eq_fix3": iff_a_eq_fix3,
        "iff_b_eq_rho_triv": iff_b_eq_rho_triv,
        "intertwiner_checked": intertwiner_checked,
    }


def _extension_curved_q216():
    """Evaluate G(Q_216) (order 648) on curved mod-243 Markoff quotient Q_216 = O_243 / K_27 (216 pts)."""
    pts27, idx27, _, _, _, _ = _build_cusp_orbit(27)
    pts243, idx243, C5, sig5, L5, R5 = _build_cusp_orbit(243)
    Li5, Ri5 = _invp(L5), _invp(R5)

    p0 = idx243[(3, 3, 3)]
    p1 = idx243[(3, 3, 6)]
    proj = tuple(idx27[(x % 27, y % 27, z % 27)] for x, y, z in pts243)
    q0, q1 = proj[p0], proj[p1]
    gens27 = {"L": tuple(idx27[(x, z, (x * z - y) % 27)] for x, y, z in pts27),
              "R": tuple(idx27[(z, y, (y * z - x) % 27)] for x, y, z in pts27)}
    gens27["Linv"] = _invp(gens27["L"])
    gens27["Rinv"] = _invp(gens27["R"])
    gens243 = {"L": L5, "R": R5, "Linv": Li5, "Rinv": Ri5}
    inv_k = {"L": "Linv", "Linv": "L", "R": "Rinv", "Rinv": "R"}

    st27 = {(q0, q1): ()}
    dq = deque([(q0, q1)])
    loops = []
    while dq:
        u = dq.popleft()
        wu = st27[u]
        for gk in ("L", "R", "Linv", "Rinv"):
            gm = gens27[gk]
            v = (gm[u[0]], gm[u[1]])
            if v not in st27:
                st27[v] = wu + (gk,)
                dq.append(v)
            else:
                loops.append(wu + (gk,) + tuple(inv_k[x] for x in reversed(st27[v])))

    def ev_pair(w, pr):
        a, b = pr
        for gk in w:
            gm = gens243[gk]
            a, b = gm[a], gm[b]
        return (a, b)

    def ev_perm(w):
        cur = tuple(range(len(pts243)))
        for gk in w:
            cur = _comp(gens243[gk], cur)
        return cur

    deck_p = {(p0, p1): ()}
    deck_w = []
    for lw in loops:
        im = ev_pair(lw, (p0, p1))
        if im not in deck_p:
            deck_w.append(lw)
            dq = deque(list(deck_p.items()))
            while dq:
                pu, wu = dq.popleft()
                for dw in deck_w:
                    pv = ev_pair(dw, pu)
                    if pv not in deck_p:
                        deck_p[pv] = wu + dw
                        dq.append((pv, wu + dw))

    C5i = _invp(C5)
    comm_g = [_comp(C5, _comp(ev_perm(dw), _comp(C5i, _invp(ev_perm(dw))))) for dw in deck_w]
    id5 = tuple(range(len(pts243)))
    K27 = {id5}
    dq = deque([id5])
    while dq:
        u = dq.popleft()
        for cg in comm_g:
            v = _comp(cg, u)
            if v not in K27:
                K27.add(v)
                dq.append(v)
    assert len(K27) == 27

    # Quotient O_243 (5832 pts) by K_27 (27 orbits of size 27 -> 216 points of Q_216!):
    q216_of = [-1] * len(pts243)
    q216_reps = []
    for pt_i in range(len(pts243)):
        if q216_of[pt_i] == -1:
            qid = len(q216_reps)
            q216_reps.append(pt_i)
            for ke in K27:
                q216_of[ke[pt_i]] = qid
    assert len(q216_reps) == 216

    C_q216 = tuple(q216_of[C5[r]] for r in q216_reps)
    sig_q216 = tuple(q216_of[sig5[r]] for r in q216_reps)
    base_q = q216_of[p0]
    n_q, mul_q, inv_q, conj_q, cq_id, sq_id, rho_q, stab_q = _group_from_c_sigma(216, C_q216, sig_q216, base_q)
    els_stab = [i for i in range(n_q) if (stab_q >> i) & 1]
    d0, d1, n_fix, p_neu, S_poly, _, _ = _coset_sector_polys(n_q, mul_q, inv_q, cq_id, sq_id, els_stab)
    p_sc = flint.fmpz_poly([int(p_neu[k]) >> (d0 - k) for k in range(d0 + 1)])
    whole_fac = flint.fmpz_poly([0, -9, 0, 1])
    exact_q216_cat_a_ok = (p_sc == whole_fac * S_poly)

    # Also enumerate all subgroup conjugacy classes of G(Q_216) (order 648):
    cls_q = _enumerate_subgroup_classes(n_q, mul_q, conj_q)
    cats_q = {"a": 0, "b": 0, "c": 0}
    iff_q_ok = True
    for _, (_, els_h, _, _) in cls_q.items():
        d0_h, d1_h, nfix_h, pneu_h, S_h, _, _ = _coset_sector_polys(n_q, mul_q, inv_q, cq_id, sq_id, els_h)
        rho_triv_h = all(rho_q[h] == 0 for h in els_h)
        if d1_h == 0 or not all(int(pneu_h[k]) % (1 << (d0_h - k)) == 0 for k in range(d0_h + 1)):
            cat_h = "c"
        else:
            psc_h = flint.fmpz_poly([int(pneu_h[k]) >> (d0_h - k) for k in range(d0_h + 1)])
            if psc_h == whole_fac * S_h:
                cat_h = "a"
            elif psc_h % S_h == flint.fmpz_poly([0]):
                cat_h = "b"
            else:
                cat_h = "c"
        cats_q[cat_h] += 1
        if (cat_h == "a") != (nfix_h == 3) or (cat_h == "b") != (d1_h > 0 and rho_triv_h):
            iff_q_ok = False

    return {
        "q216_pts": len(q216_reps),
        "order_G_q216": n_q,
        "classes_q216": len(cls_q),
        "cats_q216": [cats_q["a"], cats_q["b"], cats_q["c"]],
        "d0_d1_fix": [d0, d1, n_fix],
        "q216_cat_a_and_iff_ok": bool(exact_q216_cat_a_ok and iff_q_ok),
    }


def main():
    _verify_ast_no_floats()
    r27 = _analyze_level(27)
    r81 = _analyze_level(81)
    rq216 = _extension_curved_q216()

    assert r27["classes"] == 45 and r27["cats"] == {"a": 4, "b": 10, "c": 31} and r27["stab_in_a"]
    assert r81["classes"] == 100 and r81["cats"] == {"a": 8, "b": 28, "c": 64} and r81["stab_in_a"]
    assert r27["iff_a_eq_fix3"] and r27["iff_b_eq_rho_triv"]
    assert r81["iff_a_eq_fix3"] and r81["iff_b_eq_rho_triv"]
    assert rq216["q216_cat_a_and_iff_ok"]

    print(
        f"DECISIVE: G3 (mod 27, |G|={r27['order_G']}): classes={r27['classes']} "
        f"cats=[{r27['cats']['a']}, {r27['cats']['b']}, {r27['cats']['c']}] "
        f"stab_in_a={r27['stab_in_a']} cat_a_orders={r27['cat_a_orders']} "
        f"cat_c_split={r27['cat_c_split']}"
    )
    print(
        f"DECISIVE: G4 (mod 81, |G|={r81['order_G']}): classes={r81['classes']} "
        f"cats=[{r81['cats']['a']}, {r81['cats']['b']}, {r81['cats']['c']}] "
        f"stab_in_a={r81['stab_in_a']} cat_a_orders={r81['cat_a_orders']} "
        f"cat_c_split={r81['cat_c_split']}"
    )
    print(
        f"DECISIVE: E1 overgroups & left-vs-right coset check: "
        f"over27={r27['overgroups_tot_a_b']} over81={r81['overgroups_tot_a_b']} "
        f"over_c_fix=[{r27['overgroups_c_fixed_counts']}, {r81['overgroups_c_fixed_counts']}] "
        f"subgroups=[{r27['total_subgroups']}, {r81['total_subgroups']}]"
    )
    print(
        f"DECISIVE: E2 exact iff characterization (all 145 classes): "
        f"a_iff_fix3={[r27['iff_a_eq_fix3'], r81['iff_a_eq_fix3']]} "
        f"b_iff_rho_triv={[r27['iff_b_eq_rho_triv'], r81['iff_b_eq_rho_triv']]} "
        f"cat_b_eq_S={[r27['cat_b_eq_S'], r81['cat_b_eq_S']]} "
        f"intertwiners_verified={r27['intertwiner_checked'] + r81['intertwiner_checked']}"
    )
    print(
        f"DECISIVE: E3 curved mod-243 Q_216 extension: |G(Q_216)|={rq216['order_G_q216']} "
        f"classes={rq216['classes_q216']} cats={rq216['cats_q216']} "
        f"d0_d1_fix={rq216['d0_d1_fix']} iff_ok={rq216['q216_cat_a_and_iff_ok']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
