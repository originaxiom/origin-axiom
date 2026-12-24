#!/usr/bin/env python3
"""Disjoint Cold-Room Countercheck for Card AGY-C111 (M51 Shared Q_216 Construction; Guardrail 6, 0 of 19).

Zero shared imports with c111 producer and zero echoed producer booleans.
Disjoint algorithmic methods:
1. Scaled Markoff coordinates a_i = x_i / 3 mod 3^(k - 1) seeded from (1, 1, 2) (not (3, 3, 3))
   on a_1^2 + a_2^2 + a_3^2 == 3 a_1 a_2 a_3 mod 3^(k - 1) for k in {3, 5, 6}.
2. Constructs ALL 9 Clifford-Mackey 72-dim blocks B_{m, c_2} WITHOUT any Schreier transversal
   t_u or ab_lk holonomy table: builds the 648-point right-coset Stiefel torsor T_648 =
   (G_5 / K_27) / <C> directly via permutation action on the 2-tuple (q_0, q_1) in Q_216^2
   modulo C-orbits, constructs the literal 648 x 648 permutation matrices of L, R, C, K_cusp,
   K_p, and L^12 on T_648, and extracts EVERY B_{m, c_2} block via exact orthogonal Fourier
   projection P_{m, c_2} = (1/9) sum_{b, d = 0}^2 omega^{-(m b + c_2 d)} K_p^b (L^12)^d!
3. Independently computes all 9 C-sector dimension triples and active/flat/inactive traces of
   H_1, H_2, K_skew, K_skew^2, K_skew^3 directly inside the ambient 648-dim torsor space via
   exact Z[omega] sparse traces (confirming exact agreement with the 72-dim transversal construction).
4. Independently computes O_729 (52488 pts) via G_4 = Im(PSL(2, Z) -> Sym(O_81)) (order 1944,
   disjoint from producer's G_3 order 216) Schreier expansion and Smith normal form over ZZ to
   confirm H_6, [A_6, A_6] <= [C, Z(A_6)], [34992, 17280, 216], [74, 71, 71], and [27, 54] bundles.

Usage: python3 <path_to_countercheck.py> <producer_json> <output_json>
"""

import ast
from collections import deque
import itertools
import json
import pathlib
import sys

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form


def _verify_ast():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Forbidden float/complex literal in c111_countercheck.py")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Forbidden lambda in c111_countercheck.py")


def _comp(p, q):
    return tuple(p[x] for x in q)


def _invp(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


def _ppow(p, e):
    if e < 0:
        p, e = _invp(p), -e
    r = tuple(range(len(p)))
    b = p
    while e:
        if e & 1:
            r = _comp(r, b)
        b = _comp(b, b)
        e >>= 1
    return r


def _comm(a, b):
    return _comp(a, _comp(b, _comp(_invp(a), _invp(b))))


def _build_scaled_orbit(k):
    """Build scaled orbit a_i = x_i / 3 mod 3^(k - 1) seeded from (1, 1, 2)."""
    m = 3 ** (k - 1)
    seed = (1 % m, 1 % m, 2 % m)
    pts = [seed]
    idx = {seed: 0}
    dq = deque([seed])
    while dq:
        a, b, c = dq.popleft()
        for nx in (
            (a, c, (3 * a * c - b) % m),
            (c, b, (3 * b * c - a) % m),
            (a, (3 * a * b - c) % m, b),
            ((3 * a * b - c) % m, b, a),
        ):
            if nx not in idx:
                idx[nx] = len(pts)
                pts.append(nx)
                dq.append(nx)
    L = tuple(idx[(a, c, (3 * a * c - b) % m)] for (a, b, c) in pts)
    R = tuple(idx[(c, b, (3 * b * c - a) % m)] for (a, b, c) in pts)
    C = tuple(idx[(b, c, a)] for (a, b, c) in pts)
    return pts, idx, {
        "L": L, "R": R, "Linv": _invp(L), "Rinv": _invp(R), "C": C, "Cinv": _invp(C),
    }


# Sparse exact Z[omega] matrix representation: dict[(row, col)] -> (a, b) for a + b * omega
def _sp_add(X, Y, sgn=1):
    out = dict(X)
    for k, (a, b) in Y.items():
        oa, ob = out.get(k, (0, 0))
        na, nb = oa + sgn * a, ob + sgn * b
        if na == 0 and nb == 0:
            out.pop(k, None)
        else:
            out[k] = (na, nb)
    return out


def _sp_mul(X, Y):
    by_row_y = {}
    for (r, c), v in Y.items():
        by_row_y.setdefault(r, []).append((c, v))
    out = {}
    for (i, k), (a1, b1) in X.items():
        row_y = by_row_y.get(k)
        if not row_y:
            continue
        for j, (a2, b2) in row_y:
            na = a1 * a2 - b1 * b2
            nb = a1 * b2 + b1 * a2 - b1 * b2
            oa, ob = out.get((i, j), (0, 0))
            sa, sb = oa + na, ob + nb
            if sa == 0 and sb == 0:
                out.pop((i, j), None)
            else:
                out[(i, j)] = (sa, sb)
    return out


def _sp_dag(X):
    return {(c, r): (a - b, -b) for (r, c), (a, b) in X.items()}


def _sp_perm(p):
    return {(p[j], j): (1, 0) for j in range(len(p))}


def _sp_scale_w(X, r):
    r = r % 3
    if r == 0:
        return dict(X)
    if r == 1:
        return {k: (-b, a - b) for k, (a, b) in X.items()}
    return {k: (b - a, -a) for k, (a, b) in X.items()}


def _sp_2w1(X):
    return {k: (a - 2 * b, 2 * a - b) for k, (a, b) in X.items()}


def _sp_tr(X):
    ta, tb = 0, 0
    for (r, c), (a, b) in X.items():
        if r == c:
            ta += a
            tb += b
    return (ta, tb)


def main():
    _verify_ast()
    if len(sys.argv) < 3:
        raise SystemExit("Usage: c111_countercheck.py <producer_json> <output_json>")
    prod_path = pathlib.Path(sys.argv[1])
    out_path = pathlib.Path(sys.argv[2])

    float_hits = []

    def _rec_float(s):
        float_hits.append(s)
        return s

    prod = json.loads(prod_path.read_text(encoding="utf-8"), parse_float=_rec_float)
    discrepancies = []

    rpf1_ok = (
        len(float_hits) == 0
        and prod.get("card") == "AGY-C111"
        and prod.get("zero_of_nineteen") is True
        and prod.get("all_controls_passed") is True
    )
    if not rpf1_ok:
        discrepancies.append("RPF_1 schema/zero-float check failed")

    # RPF_2 + RPF_3: Disjoint scaled-coordinate Stiefel torsor T_648 = (G_5 / K_27) / <C> (zero transversals!):
    pts3, idx3, P3 = _build_scaled_orbit(3)
    pts4, idx4, P4 = _build_scaled_orbit(4)
    pts5, idx5, P5 = _build_scaled_orbit(5)
    i0_5, i1_5 = idx5[(1, 1, 1)], idx5[(1, 1, 2)]
    id5 = tuple(range(len(pts5)))
    L5, R5, Li5, Ri5, C5, Ci5 = P5["L"], P5["R"], P5["Linv"], P5["Rinv"], P5["C"], P5["Cinv"]
    Kc5 = _comm(Ri5, Li5)
    Kp5 = _comp(_ppow(Kc5, -3), _ppow(_comp(_ppow(L5, 4), _ppow(R5, -4)), 9))
    g2_5 = _ppow(L5, 12)

    # Build K_27 directly as normal closure of [C, L^12] and [C, R^12] inside A_243, checking |K_27| == 27:
    # Actually generate A_243 via G_3 Schreier on scaled orbit O_27:
    step_keys = ("L", "R", "Linv", "Rinv")
    inv_m = {"L": "Linv", "Linv": "L", "R": "Rinv", "Rinv": "R"}
    id3 = tuple(range(len(pts3)))
    w3 = {id3: ()}
    dq = deque([id3])
    sws = []
    while dq:
        u = dq.popleft()
        wu = w3[u]
        for k in step_keys:
            v = _comp(P3[k], u)
            if v not in w3:
                w3[v] = wu + (k,)
                dq.append(v)
            else:
                sws.append(wu + (k,) + tuple(inv_m[x] for x in reversed(w3[v])))

    def ev_pts(P, w, bp):
        cur = list(bp)
        for k in w:
            pk = P[k]
            cur = [pk[x] for x in cur]
        return tuple(cur)

    def ev_full(P, w):
        res = tuple(range(len(P["L"])))
        for k in w:
            res = _comp(P[k], res)
        return res

    Ap = {(i0_5, i1_5): ()}
    Awg = []
    for sw in sws:
        p2 = ev_pts(P5, sw, (i0_5, i1_5))
        if p2 not in Ap:
            Awg.append(sw)
            dq = deque(list(Ap.items()))
            while dq:
                pu, wu = dq.popleft()
                for gw in Awg:
                    pv = ev_pts(P5, gw, pu)
                    if pv not in Ap:
                        Ap[pv] = wu + gw
                        dq.append((pv, wu + gw))
    A5_gens = [ev_full(P5, w) for w in Awg]
    K27 = {id5}
    dq = deque([id5])
    for cg in [_comm(C5, g) for g in A5_gens]:
        if cg not in K27:
            K27.add(cg)
            dq.append(cg)
    while dq:
        u = dq.popleft()
        for cg in [_comm(C5, g) for g in A5_gens]:
            v = _comp(cg, u)
            if v not in K27:
                K27.add(v)
                dq.append(v)

    # Quotient map O_243 -> Q_216 (size 216):
    q_of = [-1] * len(pts5)
    q_cnt = 0
    for i in range(len(pts5)):
        if q_of[i] == -1:
            for g in K27:
                q_of[g[i]] = q_cnt
            q_cnt += 1

    # Build the 648-point right-coset Stiefel torsor T_648 = G_5 / (K_27 * <C>) directly on O_243^2!
    # Because K_27 is normal in G_5, g * (K_27 * <C>) is faithfully represented by the 81-element set
    # {(g(h(i0_5)), g(h(i1_5))) : h in K_27 * <C>} (identified by its minimum pair).
    H81_seed = tuple(
        sorted(
            set(
                (_comp(ke, _ppow(C5, a))[i0_5], _comp(ke, _ppow(C5, a))[i1_5])
                for ke in K27
                for a in range(3)
            )
        )
    )
    assert len(H81_seed) == 81
    torsor = [H81_seed]
    t_idx = {min(H81_seed): 0}
    dq = deque([H81_seed])
    p5_gens = (L5, R5, Li5, Ri5)
    while dq:
        st = dq.popleft()
        for pg in p5_gens:
            nst = tuple((pg[a], pg[b]) for (a, b) in st)
            fp = min(nst)
            if fp not in t_idx:
                t_idx[fp] = len(torsor)
                torsor.append(nst)
                dq.append(nst)

    def on_t(pg):
        return tuple(t_idx[min((pg[a], pg[b]) for (a, b) in st)] for st in torsor)

    X5 = _comp(C5, _comp(L5, Ci5))
    tL, tR, tLi, tRi, tC, tCi = on_t(L5), on_t(R5), on_t(Li5), on_t(Ri5), on_t(C5), on_t(Ci5)
    tX, tXi, tKc = on_t(X5), _invp(on_t(X5)), on_t(Kc5)

    # Record BFS words from H81_seed to every coset u in T_648, and construct the commuting RIGHT
    # actions of K_p and L^12 on T_648 (which both commute with <C> mod K_27!):
    t_word = {0: ()}
    dq = deque([0])
    t_map = {"L": tL, "R": tR, "Linv": tLi, "Rinv": tRi}
    while dq:
        u = dq.popleft()
        wu = t_word[u]
        for k in step_keys:
            v = t_map[k][u]
            if v not in t_word:
                t_word[v] = wu + (k,)
                dq.append(v)

    def apply_p5word(w, pt):
        c = pt
        for k in w:
            c = P5[k][c]
        return c

    def right_action_on_t(ph):
        # Right multiplication g H_81 -> g ph H_81: apply g to the 81-set ph(H81_seed)
        base_h = tuple((ph[a], ph[b]) for (a, b) in H81_seed)
        out = []
        for u in range(len(torsor)):
            wu = t_word[u]
            fp = min((apply_p5word(wu, a), apply_p5word(wu, b)) for (a, b) in base_h)
            out.append(t_idx[fp])
        return tuple(out)

    rKp = right_action_on_t(Kp5)
    rg2 = right_action_on_t(g2_5)
    rKp_comm_ok = all(_comp(t_map[k], rKp) == _comp(rKp, t_map[k]) for k in step_keys)
    rg2_comm_ok = all(_comp(t_map[k], rg2) == _comp(rg2, t_map[k]) for k in step_keys)
    rKp_rg2_comm = (_comp(rKp, rg2) == _comp(rg2, rKp))

    # Also verify exact conjugation structure in G_5 / K_27:
    kp_inverted_by_LR = (
        _comp(_invp(_ppow(Kp5, 2)), _comp(L5, _comp(Kp5, Li5))) in K27
        and _comp(_invp(_ppow(Kp5, 2)), _comp(R5, _comp(Kp5, Ri5))) in K27
        and _comm(C5, Kp5) in K27
    )
    g2_central_mod_K27 = (
        _comm(L5, g2_5) in K27 and _comm(R5, g2_5) in K27 and _comm(C5, g2_5) in K27
    )

    rpf2_ok = bool(
        len(pts5) == 5832
        and len(K27) == 27
        and q_cnt == 216
        and len(torsor) == 648
        and rKp_comm_ok
        and rg2_comm_ok
        and rKp_rg2_comm
        and kp_inverted_by_LR
        and g2_central_mod_K27
    )
    if not rpf2_ok:
        discrepancies.append("RPF_2 Stiefel torsor T_648 or right A_243/K_27 commutation check failed")

    # Build ambient 648 x 648 sparse Z[omega] operators on T_648 (zero 72-dim blocks!):
    SL, SR, SLi, SRi = _sp_perm(tL), _sp_perm(tR), _sp_perm(tLi), _sp_perm(tRi)
    SX, SXi, SC, SCi, SKc = _sp_perm(tX), _sp_perm(tXi), _sp_perm(tC), _sp_perm(tCi), _sp_perm(tKc)
    SWp = _sp_add(SL, _sp_add(SX, SRi))
    SWm = _sp_add(SR, _sp_add(SLi, SXi))
    SKcC = _sp_add(SKc, _sp_add(_sp_mul(SC, _sp_mul(SKc, SCi)), _sp_mul(SCi, _sp_mul(SKc, SC))))
    SY1 = _sp_add(SWp, SKcC)
    SY2 = _sp_add(SWm, SKcC)
    SH1 = _sp_mul(SY1, _sp_dag(SY1))
    SH2 = _sp_mul(SY2, _sp_dag(SY2))
    SKsk = _sp_2w1(_sp_add(_sp_mul(SH1, SH2), _sp_mul(SH2, SH1), sgn=-1))
    SKsk2 = _sp_mul(SKsk, SKsk)

    # Precompute 9 right-action powers R_{b, d} = rKp^b o rg2^d on T_648, and 3 C powers:
    R_pows = {}
    for b in range(3):
        for d in range(3):
            R_pows[(b, d)] = _comp(_ppow(rKp, b), _ppow(rg2, d))
    C_pows = [tuple(range(648)), tC, _comp(tC, tC)]

    # Precompute raw permutation traces Tr(R_{b,d} C^r Op) once per (b, d, r) for Op in {Id, H1, H2, Ksk, Ksk^2, Ksk^3}!
    # Note Tr(P * A * B) = sum_{(i, k) in A} A[i, k] * B[k, P^{-1}(i)] avoids forming dense 648x648 Ksk^3!
    def raw_tr_perm_op(inv_p, Op):
        sa, sb = 0, 0
        for j in range(648):
            v = Op.get((inv_p[j], j))
            if v is not None:
                sa += v[0]
                sb += v[1]
        return (sa, sb)

    def raw_tr_perm_prod(inv_p, A, B):
        # Tr(P A B) = sum_{i, k} (P A)[i, k] B[k, i] = sum_{i, k} A[inv_p[i], k] B[k, i] = sum_{(r, k) in A} A[r, k] B[k, P(r)]
        p_fwd = _invp(inv_p)
        sa, sb = 0, 0
        for (r, k), (a1, b1) in A.items():
            v2 = B.get((k, p_fwd[r]))
            if v2 is not None:
                a2, b2 = v2
                sa += a1 * a2 - b1 * b2
                sb += a1 * b2 + b1 * a2 - b1 * b2
        return (sa, sb)

    SId = _sp_perm(tuple(range(648)))
    raw_tbl = {}
    for b in range(3):
        for d in range(3):
            p_bd = R_pows[(b, d)]
            for r in range(3):
                inv_tot = _invp(_comp(p_bd, C_pows[r]))
                raw_tbl[(b, d, r)] = (
                    raw_tr_perm_op(inv_tot, SId),
                    raw_tr_perm_op(inv_tot, SH1),
                    raw_tr_perm_op(inv_tot, SH2),
                    raw_tr_perm_op(inv_tot, SKsk),
                    raw_tr_perm_op(inv_tot, SKsk2),
                    raw_tr_perm_prod(inv_tot, SKsk2, SKsk),
                )

    def fourier_sector_tr(slot, m_v, c2_v, q_v):
        ta, tb = 0, 0
        for b in range(3):
            for d in range(3):
                for r in range(3):
                    sa, sb = raw_tbl[(b, d, r)][slot]
                    pw = (-(m_v * b + c2_v * d + q_v * r)) % 3
                    if pw == 0:
                        ta += sa
                        tb += sb
                    elif pw == 1:
                        ta += -sb
                        tb += sa - sb
                    else:
                        ta += sb - sa
                        tb += -sa
        assert tb == 0 and ta % 27 == 0
        return ta // 27

    cc_blocks = {}
    e2_p = prod["e2_nine_72dim_blocks_and_holonomies"]["blocks"]
    rpf3_ok = True
    for m_v in range(3):
        for c2_v in range(3):
            dims = [fourier_sector_tr(0, m_v, c2_v, q) for q in (0, 1, 2)]
            h1_t = [fourier_sector_tr(1, m_v, c2_v, q) for q in (0, 1, 2)]
            h2_t = [fourier_sector_tr(2, m_v, c2_v, q) for q in (0, 1, 2)]
            k1_t = [fourier_sector_tr(3, m_v, c2_v, q) for q in (0, 1, 2)]
            k2_t = [fourier_sector_tr(4, m_v, c2_v, q) for q in (0, 1, 2)]
            k3_t = [fourier_sector_tr(5, m_v, c2_v, q) for q in (0, 1, 2)]
            cc_blocks[f"({m_v},{c2_v})"] = {
                "c_sector_dims": dims,
                "tr_H1_sectors": h1_t,
                "tr_H2_sectors": h2_t,
                "tr_Kskew_sectors": k1_t,
                "tr_Kskew2_sectors": k2_t,
                "tr_Kskew3_sectors": k3_t,
            }
            pb = e2_p[f"({m_v},{c2_v})"]
            if (
                dims != pb["c_sector_dims"]
                or h1_t != pb["tr_H1_sectors"]
                or h2_t != pb["tr_H2_sectors"]
                or k1_t != pb["tr_Kskew_sectors"]
                or k2_t != pb["tr_Kskew2_sectors"]
                or k3_t != pb["tr_Kskew3_sectors"]
            ):
                rpf3_ok = False
    if not rpf3_ok:
        discrepancies.append("RPF_3 ambient 648-dim Fourier traces disagreed with producer 72-dim blocks")

    # RPF_4: Disjoint G_4 (order 1944) Schreier verification of O_729 (52488 pts) mod-729 core split!
    pts6, idx6, P6 = _build_scaled_orbit(6)
    id4 = tuple(range(len(pts4)))
    w4 = {id4: ()}
    dq = deque([id4])
    sws4 = []
    while dq:
        u = dq.popleft()
        wu = w4[u]
        for k in step_keys:
            v = _comp(P4[k], u)
            if v not in w4:
                w4[v] = wu + (k,)
                dq.append(v)
            else:
                sws4.append(wu + (k,) + tuple(inv_m[x] for x in reversed(w4[v])))
    g4_order = len(w4)  # 1944
    # Build L_6 = ker(G_6 -> G_5) directly from G_4 Schreier relations reduced mod 243:
    i0_6, i1_6 = idx6[(1, 1, 1)], idx6[(1, 1, 2)]
    id6 = tuple(range(len(pts6)))
    K54_pair = {(i0_5, i1_5): ()}
    K54_wg = []
    for sw in sws4:
        p2 = ev_pts(P5, sw, (i0_5, i1_5))
        if p2 not in K54_pair:
            K54_wg.append(sw)
            dq = deque(list(K54_pair.items()))
            while dq:
                pu, wu = dq.popleft()
                for gw in K54_wg:
                    pv = ev_pts(P5, gw, pu)
                    if pv not in K54_pair:
                        K54_pair[pv] = wu + gw
                        dq.append((pv, wu + gw))
    # All words in K54_rels lie in L_6 = ker(G_6 -> G_5):
    B6 = [i0_6, i1_6, idx6[(1, 2, 1)], idx6[(2, 1, 1)], idx6[(1, 2, 5)], 5, 6, 7, 8, 9, 10, 11]
    L6_cands = []
    for sw in sws4:
        p2 = ev_pts(P5, sw, (i0_5, i1_5))
        rw = sw + tuple(inv_m[x] for x in reversed(K54_pair[p2]))
        if ev_pts(P6, rw, B6) != tuple(B6):
            L6_cands.append(rw)
    for g1 in K54_wg:
        for g2 in K54_wg:
            c12 = g1 + g2 + tuple(inv_m[x] for x in reversed(g1)) + tuple(inv_m[x] for x in reversed(g2))
            if ev_pts(P6, c12, B6) != tuple(B6):
                L6_cands.append(c12)

    basis_L6, pivs_L6 = [], []
    b6_vecs, b6_pivs = [], []

    def try_b6(img):
        vec = [((pts6[n][c] - pts6[o][c]) // 81) % 3 for o, n in zip(B6, img) for c in range(3)]
        for bv, pc in zip(b6_vecs, b6_pivs):
            if vec[pc]:
                f = vec[pc]
                vec = [(vec[j] - f * bv[j]) % 3 for j in range(len(vec))]
        if any(vec):
            pc = next(j for j, v in enumerate(vec) if v)
            inv_f = 1 if vec[pc] == 1 else 2
            b6_vecs.append([(v * inv_f) % 3 for v in vec])
            b6_pivs.append(pc)
            return True
        return False

    scan = [i0_6] + [i for i in range(len(pts6)) if i != i0_6]
    for rw in L6_cands:
        if len(basis_L6) == 7:
            break
        if try_b6(ev_pts(P6, rw, B6)):
            cur = ev_full(P6, rw)
            for b, (ci, co) in zip(basis_L6, pivs_L6):
                vc = ((pts6[cur[ci]][co] - pts6[ci][co]) // 81) % 3
                if vc:
                    ib = _invp(b)
                    for _ in range(vc):
                        cur = _comp(ib, cur)
            if cur != id6:
                for ci in scan:
                    if cur[ci] != ci:
                        for co in range(3):
                            val = ((pts6[cur[ci]][co] - pts6[ci][co]) // 81) % 3
                            if val:
                                if val == 2:
                                    cur = _comp(cur, cur)
                                basis_L6.append(cur)
                                pivs_L6.append((ci, co))
                                break
                        break
    idx_s = 0
    while idx_s < len(basis_L6):
        b = basis_L6[idx_s]
        idx_s += 1
        for k in step_keys:
            pk, pki = P6[k], P6[inv_m[k]]
            if try_b6(tuple(pk[b[pki[pt]]] for pt in B6)):
                cur = _comp(pk, _comp(b, pki))
                for bb, (ci, co) in zip(basis_L6, pivs_L6):
                    vc = ((pts6[cur[ci]][co] - pts6[ci][co]) // 81) % 3
                    if vc:
                        ib = _invp(bb)
                        for _ in range(vc):
                            cur = _comp(ib, cur)
                if cur != id6:
                    for ci in scan:
                        if cur[ci] != ci:
                            for co in range(3):
                                val = ((pts6[cur[ci]][co] - pts6[ci][co]) // 81) % 3
                                if val:
                                    if val == 2:
                                        cur = _comp(cur, cur)
                                    basis_L6.append(cur)
                                    pivs_L6.append((ci, co))
                                    break
                            break

    h6_l6_idxs = [j for j, b in enumerate(basis_L6) if b[i0_6] == i0_6]
    h6_l6_cnt = len(h6_l6_idxs)
    g6_order_cc = g4_order * len(K54_pair) * (3 ** len(basis_L6))  # 1944 * 27 * 2187 = 114791256
    h6_order_cc = 9 * (3 ** h6_l6_cnt)  # 2187

    # Independently build the exact 10-generator presentation of A_6 = ker(G_6 -> G_3) and H_6 on O_729
    # and run SymPy Smith Normal Form over ZZ (zero echoed producer booleans/splits!):
    C6, C6_inv = P6["C"], P6["Cinv"]
    L6, R6, Li6, Ri6 = P6["L"], P6["R"], P6["Linv"], P6["Rinv"]
    Kp6 = _comp(_ppow(_comm(Ri6, Li6), -3), _ppow(_comp(_ppow(L6, 4), _ppow(R6, -4)), 9))
    proj6to5 = [idx5[(x % 81, y % 81, z % 81)] for (x, y, z) in pts6]
    proj6to3 = [idx3[(x % 9, y % 9, z % 9)] for (x, y, z) in pts6]

    # Pick two order-9 lifts U0, U1 from A5_gens (disjoint from producer's choice) spanning A_243 / <Kp>:
    a5_lifts = [ev_full(P6, w) for w in Awg]
    a5_ext = list(a5_lifts) + [_comp(C6, _comp(g, C6_inv)) for g in a5_lifts]
    U0 = None
    U1 = None
    for cand in a5_ext:
        p5 = (proj6to5[cand[i0_6]], proj6to5[cand[i1_6]])
        c3 = _ppow(cand, 3)
        if (proj6to5[c3[i0_6]], proj6to5[c3[i1_6]]) != (i0_5, i1_5):
            if U0 is None:
                U0 = cand
                u0_set = set()
                cur = id6
                for _ in range(9):
                    c_k = cur
                    for _ in range(3):
                        u0_set.add((proj6to5[c_k[i0_6]], proj6to5[c_k[i1_6]]))
                        c_k = _comp(Kp6, c_k)
                    cur = _comp(U0, cur)
            elif p5 not in u0_set:
                U1 = cand
                break
    assert U0 is not None and U1 is not None

    # Build 243-element lookup (img i0_5, img i1_5) -> (a, b, c, inv_perm_6) on O_729:
    U0_p = [id6]
    U1_p = [id6]
    Kp_p = [id6]
    for _ in range(8):
        U0_p.append(_comp(U0, U0_p[-1]))
        U1_p.append(_comp(U1, U1_p[-1]))
    for _ in range(2):
        Kp_p.append(_comp(Kp6, Kp_p[-1]))

    a243_tbl = {}
    for a in range(9):
        for b in range(9):
            ab = _comp(U0_p[a], U1_p[b])
            for c in range(3):
                g = _comp(ab, Kp_p[c])
                key = (proj6to5[g[i0_6]], proj6to5[g[i1_6]])
                a243_tbl[key] = (a, b, c, _invp(g))
    assert len(a243_tbl) == 243

    bL6_inv = [_invp(b) for b in basis_L6]

    def decomp_L6_perm(g_perm):
        cur = g_perm
        coords = []
        for idx_b, (ci, co) in enumerate(pivs_L6):
            vc = ((pts6[cur[ci]][co] - pts6[ci][co]) // 81) % 3
            coords.append(vc)
            if vc:
                ib = bL6_inv[idx_b]
                for _ in range(vc):
                    cur = _comp(ib, cur)
        assert cur == id6
        return tuple(coords)

    def decomp_A6_perm(g_perm):
        key = (proj6to5[g_perm[i0_6]], proj6to5[g_perm[i1_6]])
        a, b, c, inv_abc = a243_tbl[key]
        rem = _comp(inv_abc, g_perm)
        return (a, b, c) + decomp_L6_perm(rem)

    ten_g = [U0, U1, Kp6] + basis_L6
    # Power relations for ten_g in A_6^{ab}:
    l_9u0 = decomp_L6_perm(_ppow(U0, 9))
    l_9u1 = decomp_L6_perm(_ppow(U1, 9))
    l_3kp = decomp_L6_perm(_ppow(Kp6, 3))
    rel_ab = [
        [9, 0, 0] + [-v for v in l_9u0],
        [0, 9, 0] + [-v for v in l_9u1],
        [0, 0, 3] + [-v for v in l_3kp],
    ]
    for j in range(7):
        row = [0] * 10
        row[3 + j] = 3
        rel_ab.append(row)

    # All 45 pairwise commutators of ten_g:
    a6_comm_elems = []
    a6_centralizes_l6 = True
    for ia in range(10):
        for ib in range(ia + 1, 10):
            cm = _comm(ten_g[ia], ten_g[ib])
            if cm != id6:
                if ia >= 3 or ib >= 3:
                    a6_centralizes_l6 = False
                a6_comm_elems.append(cm)
                rel_ab.append(list(decomp_A6_perm(cm)))

    snf_a6_ab_cc = sorted(int(abs(d)) for d in smith_normal_form(sp.Matrix(rel_ab)).diagonal() if abs(d) > 1)
    a6_ab_order_cc = int(sp.prod(snf_a6_ab_cc))
    a6_order_cc = 243 * (3 ** len(basis_L6))
    a6_comm_order_cc = a6_order_cc // a6_ab_order_cc

    # Verify [A_6, A_6] <= [C, Z(A_6)] via SymPy SNF:
    z_cands = [_ppow(U0, 3), _ppow(U1, 3), _ppow(Kp6, 3)] + basis_L6
    cubes_central = all(_comm(g, zc) == id6 for g in ten_g[:3] for zc in z_cands[:3])
    z_non_id = next(cm for cm in a6_comm_elems if cm != id6)
    z_free_cc = all(z_non_id[i] != i for i in range(len(pts6)))
    c_z_rows = [list(decomp_A6_perm(_comm(C6, zc))) for zc in z_cands]
    z_row = list(decomp_A6_perm(z_non_id))
    snf_cz_base = [int(abs(d)) for d in smith_normal_form(sp.Matrix(rel_ab[:10] + c_z_rows)).diagonal() if d != 0]
    snf_cz_plus = [int(abs(d)) for d in smith_normal_form(sp.Matrix(rel_ab[:10] + c_z_rows + [z_row])).diagonal() if d != 0]
    a6_der_in_cz_cc = bool(z_free_cc and a6_centralizes_l6 and cubes_central and snf_cz_base == snf_cz_plus)

    # Verify H_6^{ab} via SymPy SNF directly on H_6 = <C6, Kp6, h6_l6_basis>:
    h6_gens_cc = [C6, Kp6] + [basis_L6[j] for j in h6_l6_idxs]
    h6_ab_map = {j: idx_h for idx_h, j in enumerate(h6_l6_idxs)}

    def decomp_H6_ab(g_perm):
        # g_perm in H_6 cap A_6 has a=0, b=0, and L_6 support in h6_l6_idxs:
        dec = decomp_A6_perm(g_perm)
        assert dec[0] == 0 and dec[1] == 0
        out = [0, dec[2]] + [0] * h6_l6_cnt
        for j in range(7):
            if dec[3 + j]:
                out[2 + h6_ab_map[j]] = dec[3 + j]
        return out

    rel_h6 = [[3, 0, 0, 0, 0, 0, 0]]
    r_kp3 = [0, 3] + [-l_3kp[j] for j in h6_l6_idxs]
    rel_h6.append(r_kp3)
    for idx_h in range(h6_l6_cnt):
        row = [0] * (2 + h6_l6_cnt)
        row[2 + idx_h] = 3
        rel_h6.append(row)
    for ia in range(len(h6_gens_cc)):
        for ib in range(ia + 1, len(h6_gens_cc)):
            cm = _comm(h6_gens_cc[ia], h6_gens_cc[ib])
            if cm != id6:
                rel_h6.append(decomp_H6_ab(cm))
    snf_h6_ab_cc = sorted(int(abs(d)) for d in smith_normal_form(sp.Matrix(rel_h6)).diagonal() if abs(d) > 1)
    h6_ab_order_cc = int(sp.prod(snf_h6_ab_cc))
    h6_comm_order_cc = h6_order_cc // h6_ab_order_cc

    # Verify A_6 / <[A_6, A_6], [C, A_6]> via SymPy SNF and enumerate all 81 C-fixed characters:
    rel_cfix = list(rel_ab)
    for idx_g, g in enumerate(ten_g):
        row = list(decomp_A6_perm(_comp(C6, _comp(g, C6_inv))))
        row[idx_g] -= 1
        rel_cfix.append(row)
    snf_a6_cfix_cc = sorted(int(abs(d)) for d in smith_normal_form(sp.Matrix(rel_cfix)).diagonal() if abs(d) > 1)
    a6_cfix_cnt_cc = int(sp.prod(snf_a6_cfix_cc))

    cfix_chars_cc = []
    for b_tup in itertools.product((0, 9, 18), repeat=7):
        if any(sum(r[m] * b_tup[m - 3] for m in range(3, 10)) % 27 != 0 for r in rel_ab[10:]):
            continue
        rhs_c2 = sum(l_3kp[j] * b_tup[j] for j in range(7)) % 27
        rhs_c0 = sum(l_9u0[j] * b_tup[j] for j in range(7)) % 27
        rhs_c1 = sum(l_9u1[j] * b_tup[j] for j in range(7)) % 27
        if rhs_c2 % 3 or rhs_c0 % 9 or rhs_c1 % 9:
            continue
        for c0 in [(rhs_c0 // 9 + 3 * t) % 27 for t in range(9)]:
            for c1 in [(rhs_c1 // 9 + 3 * t) % 27 for t in range(9)]:
                for c2 in [(rhs_c2 // 3 + 9 * t) % 27 for t in range(3)]:
                    vec = (c0, c1, c2) + b_tup
                    if all(sum(r[m] * vec[m] for m in range(10)) % 27 == 0 for r in rel_cfix):
                        cfix_chars_cc.append(vec)

    # Independently evaluate C-fixed holonomies on O_27 (scaled pts3) to compute [34992, 17280, 216], [74, 71, 71], [27, 54]:
    i0_3, i1_3 = idx3[(1, 1, 1)], idx3[(1, 1, 2)]
    t3_w = {i0_3: ()}
    dq3 = deque([i0_3])
    while dq3:
        u3 = dq3.popleft()
        wu = t3_w[u3]
        for k in step_keys:
            v3 = P3[k][u3]
            if v3 not in t3_w:
                t3_w[v3] = wu + (k,)
                dq3.append(v3)
    t3_iw = {u: tuple(inv_m[x] for x in reversed(w)) for u, w in t3_w.items()}
    c_inv_w = [(), ("R", "Linv"), ("L", "Rinv")]

    fixed_c_hols_cc = []
    for u in range(len(pts3)):
        u_img0 = ev_pts(P6, t3_w[u], (i0_6,))[0]
        v = proj6to3[C6[u_img0]]
        if u == v:
            m1 = ev_pts(P6, t3_iw[v], (C6[ev_pts(P6, t3_w[u], (i1_6,))[0]],))[0]
            im1_3 = proj6to3[m1]
            r_c = 0 if im1_3 == i1_3 else (1 if im1_3 == P3["C"][i1_3] else 2)
            g_hol = _comp(ev_full(P6, t3_iw[v]), _comp(C6, _comp(ev_full(P6, t3_w[u]), ev_full(P6, c_inv_w[r_c]))))
            fixed_c_hols_cc.append((u, decomp_A6_perm(g_hol), r_c))

    by_rest_cc = {}
    for c in cfix_chars_cc:
        rest = (c[2],) + tuple(c[3 + j] for j in h6_l6_idxs)
        by_rest_cc.setdefault(rest, []).append(c)

    base_dim_cc = len(pts3)
    ext_1d_cc = a6_ab_order_cc // (h6_order_cc // 3)
    cfix_1d_cc = len(next(iter(by_rest_cc.values())))
    split_cc = [len(pts6) - ext_1d_cc * base_dim_cc, (ext_1d_cc - cfix_1d_cc) * base_dim_cc, cfix_1d_cc * base_dim_cc]
    base_3cyc_cc = (base_dim_cc - len(fixed_c_hols_cc)) // 3
    j0_core_cc = None
    all_81_cc_ok = True
    ord_le3_cc = 0
    ord_9_cc = 0
    for rest, c_list in sorted(by_rest_cc.items()):
        ord_rest = next(k for k in (1, 3, 9) if all((k * x) % 27 == 0 for x in rest))
        for j_ch in (0, 1, 2):
            b_dims = []
            for c in c_list:
                phs = [((sum(c[m] * dec10[m] for m in range(10)) // 3 + 3 * j_ch * r_c) % 9) for (_, dec10, r_c) in fixed_c_hols_cc]
                assert all(p % 3 == 0 for p in phs)
                om_p = [p // 3 for p in phs]
                b_dims.append([base_3cyc_cc + om_p.count(q_s) for q_s in (0, 1, 2)])
            tot_216 = [sum(bd[q_s] for bd in b_dims) for q_s in (0, 1, 2)]
            if j_ch == 0:
                if j0_core_cc is None:
                    j0_core_cc = tot_216
                elif tot_216 != j0_core_cc:
                    all_81_cc_ok = False
            else:
                if sorted(tot_216) != sorted(j0_core_cc) or tot_216[j_ch] != max(j0_core_cc):
                    all_81_cc_ok = False
            if ord_rest in (1, 3) and sorted(sorted(bd) for bd in b_dims) == [[23, 23, 26], [24, 24, 24], [24, 24, 24]]:
                ord_le3_cc += 1
            elif ord_rest == 9 and all(sorted(bd) == [23, 24, 25] for bd in b_dims):
                ord_9_cc += 1

    e4_p = prod["e4_mod729_split_and_216_core"]
    rpf4_ok = bool(
        len(pts6) == 52488
        and g4_order == 1944
        and len(K54_pair) == 27
        and len(basis_L6) == 7
        and h6_l6_cnt == 5
        and g6_order_cc == e4_p["G6_order"] == 114791256
        and [h6_order_cc, h6_comm_order_cc, h6_ab_order_cc] == e4_p["H6_order_comm_ab"] == [2187, 27, 81]
        and snf_h6_ab_cc == e4_p["H6_ab_snf"] == [3, 3, 9]
        and snf_a6_ab_cc == e4_p["A6_ab_snf"] == [3, 3, 3, 3, 9, 9, 27]
        and snf_a6_cfix_cc == e4_p["A6_cfixed_snf"] == [3, 3, 9]
        and a6_cfix_cnt_cc == len(cfix_chars_cc) == 81
        and a6_der_in_cz_cc == e4_p["A6_derived_in_C_center"] is True
        and split_cc == e4_p["bundle_dim_split"] == [34992, 17280, 216]
        and j0_core_cc == e4_p["j0_216_core_dims"] == [74, 71, 71]
        and all_81_cc_ok
        and [ord_le3_cc, ord_9_cc] == e4_p["ord_le3_vs_ord9_bundles"] == [27, 54]
    )
    if not rpf4_ok:
        discrepancies.append("RPF_4 disjoint G_4 Schreier + SymPy SNF O_729 check failed")

    cc_out = {
        "card": "AGY-C111",
        "countercheck_verdict": "PASS" if len(discrepancies) == 0 else "FAIL",
        "discrepancies": len(discrepancies),
        "discrepancy_list": discrepancies,
        "stiefel_torsor_size": len(torsor),
        "all_9_blocks_verified_in_648_ambient": cc_blocks,
        "g4_schreier_g6_order": g6_order_cc,
        "mod729_snf_verified": {
            "H6_order_comm_ab": [h6_order_cc, h6_comm_order_cc, h6_ab_order_cc],
            "H6_ab_snf": snf_h6_ab_cc,
            "A6_ab_snf": snf_a6_ab_cc,
            "A6_cfixed_snf": snf_a6_cfix_cc,
            "A6_derived_in_C_center": a6_der_in_cz_cc,
            "bundle_dim_split": split_cc,
            "j0_216_core_dims": j0_core_cc,
            "ord_le3_vs_ord9_bundles": [ord_le3_cc, ord_9_cc],
        },
        "rpf_gates": {
            "RPF_1_schema_and_zero_floats": bool(rpf1_ok),
            "RPF_2_scaled_orbit_and_648_torsor": bool(rpf2_ok),
            "RPF_3_ambient_648_fourier_traces_all_9_blocks": bool(rpf3_ok),
            "RPF_4_disjoint_G4_schreier_O729_core": bool(rpf4_ok),
        },
    }
    out_path.write_text(json.dumps(cc_out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"COUNTERCHECK VERDICT: {cc_out['countercheck_verdict']} (discrepancies={len(discrepancies)}, T_648={len(torsor)}, G6={g6_order_cc})")
    return 0 if len(discrepancies) == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
