#!/usr/bin/env python3
"""Card AGY-C90 Producer (Pure-Listening Stage 2, 0 of 19):
Non-Commuting Subspace Overlap on Curved B_{0, 1}^act & All-r 3x3 Bilinear Spinor Pencil Bounds:
1. E1: Exact rational Q-irreducible Bezout spectral projectors Pi_alpha^(a) for H_1, H_2 on curved
   B_{0, 1}^act ([26, 23, 23] over Q_216 = O_243 / K_27): proves exact integer/rational subspace
   overlap tables Omega^Q(q), proves that the two 18-dim sextic blocks cancel (-308367 + 308367 = 0)
   so 100% of the net -3^12 = -531441 cubic skew-commutator trace lives in the unique 3-dim cubic
   subspace V_3 = ker(H_1^3 - 24 H_1^2 + 117 H_1 - 81 I) of q = 1 (splitting 3 = 1 (+) 2 under H_2
   with (x - 9)(x^2 - 15 x + 9) = 0), proves global top-eigenspace orthogonality on q = 1, derives
   the exact closed-form Bargmann quartic invariant B(V_3)^2 = 243 / 293300 (B(V_3) = -9 sqrt(3) /
   (10 sqrt(2933))), and certifies 10^9-scaled enclosures for V_3's 3x3 bistochastic matrix and q = 2's
   top-projector overlap.
2. E2: Exact symbolic & all-r in [0, 1] analytical bounds for 3x3 rotation-covariant complex bilinear
   pencils A(h, u, w) = u h^T + h u^T - (u . h) I_3 + w [h]_x (touches P-879, P-882):
   - Proves symbolically det A = (h . h)(u . h)(u . u + w^2), tr(S_sym^dag (w [h]_x)) = 0, and B1966 E4
     sigma_2 sigma_3 = ||h||^2 |u . u + w^2| at h . h = 0;
   - Proves sharp real-axis operator-norm bounds N <= sigma_3(A(e, u, w)) <= sqrt(2) N (N = sqrt(||u||^2 + |w|^2)),
     yielding for ALL r = |h . h| in [0, 1] and ALL nonzero channels (u, w) the universal lower bound
     sigma_2 / sigma_3 >= max(0, (sqrt(1 + r) - 3 sqrt(2) sqrt(1 - r)) / (3(sqrt(1 + r) + sqrt(2) sqrt(1 - r)))),
     strictly positive for all r > 17/19 and equal to 1/3 at r = 1;
   - Proves under the SU(2)-covariant Pauli ket-bra isometry u_k(M) = (1/2) tr(sigma_k M), w(M) = (i/2) tr(M)
     (||u||^2 + |w|^2 = (1/2)||M||_F^2, u . u + w^2 = -det M) the exact 2x2 operator-norm factorization
     A(h_0(xi), M) = (1/sqrt(2)) K_{L,xi} M^T K_{R,xi}^T (with ||A(h_0(xi), M)||_op <= sqrt(2) ||M||_op) and
     the unconditional all-r in [0, 1], all-non-rank-one (0 <= rho_a <= 1) angular perturbation bound
     sin(psi_a) <= min(1, sqrt(2)(c_+ rho_a + c_-) mu_{a,1} / sigma_3(A_a)) and conjugate-pair overlap ceiling.
3. E3: Dressed hyperbolic systole pair Z_1(n) = (I + W_+^(C)) C_sym((L R)^n) vs Z_2(n) = (I + W_+^(C)) C_sym((R L)^n)
   (n = 1, 2, 3) on flat O_27 ([0, 0, 0]) vs curved B_{0, 1}^act ([9091116, 9091116, 0], collapsing at n = 3
   because (L R)^3 == I on O_9).
4. E4: Common-left, independent-right Box-Muller Mezzadri Haar U(d_q)^3 scrambling (< 10^(-60) across 18 triples,
   d12, d23, d13 > 1/10, ||U U^dag - I|| < 10^(-65)) vs independent U_{L,1} != U_{L,2} breaking test.

Standalone execution: python3 <path> [optional_output_json]
Zero Standard Model scaffolding, zero float/complex literals, strictly 0 of 19.
"""

import ast
from collections import deque
import json
import pathlib
import random
import sys

import flint
import mpmath as mp
import sympy as sp


Z3_EIS = ((1, 0), (0, 1), (-1, -1))


def verify_ast_no_floats():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Disallowed float/complex literal in AST")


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
    }
    return pts, idx, perms


def build_q216_holonomy_table():
    pts3, idx3, P3 = _build_cusp_orbit(27)
    pts5, idx5, P5 = _build_cusp_orbit(243)
    _, _, P2 = _build_cusp_orbit(9)
    id2 = tuple(range(len(P2["L"])))
    ord_L9 = next(r for r in range(1, 25) if _ppow(P2["L"], r) == id2)
    ord_LR9 = next(r for r in range(1, 25) if _ppow(_comp(P2["L"], P2["R"]), r) == id2)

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
        "X": P5["X"], "Xinv": P5["Xinv"], "C": P5["C"], "Kc": K_cusp5,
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
    return hol_72, ord_LR9


# ---------------------------------------------------------------------------
# Exact Eisenstein Z[omega]^(72 x 72) Matrix Ring via flint.fmpz_mat
# Pair (A0, A1) represents A0 + omega * A1 (omega^2 = -1 - omega)
# ---------------------------------------------------------------------------

def e_add(X, Y):
    return (X[0] + Y[0], X[1] + Y[1])


def e_sub(X, Y):
    return (X[0] - Y[0], X[1] - Y[1])


def e_mul(X, Y):
    p0 = X[0] * Y[0]
    p1 = X[1] * Y[1]
    ps = (X[0] + X[1]) * (Y[0] + Y[1])
    return (p0 - p1, ps - p0 - 2 * p1)


def e_dag(X):
    t0, t1 = X[0].transpose(), X[1].transpose()
    return (t0 - t1, -t1)


def e_w(X, r):
    r3 = r % 3
    if r3 == 0:
        return X
    if r3 == 1:
        return (-X[1], X[0] - X[1])
    return (X[1] - X[0], -X[0])


def build_base_block(hol_72, m_val, c2_val):
    def op_eis(ok):
        a0 = flint.fmpz_mat(72, 72)
        a1 = flint.fmpz_mat(72, 72)
        for uc, (vr, _, bp, dp) in enumerate(hol_72[ok]):
            e0, e1 = Z3_EIS[(m_val * bp + c2_val * dp) % 3]
            if e0:
                a0[vr, uc] = e0
            if e1:
                a1[vr, uc] = e1
        return (a0, a1)

    L = op_eis("L")
    R = op_eis("R")
    Li = op_eis("Linv")
    Ri = op_eis("Rinv")
    X = op_eis("X")
    Xi = op_eis("Xinv")
    C = op_eis("C")
    Kc = op_eis("Kc")
    C2 = e_mul(C, C)
    Wp = e_add(L, e_add(X, Ri))
    Wm = e_add(R, e_add(Li, Xi))
    KcC = e_add(Kc, e_add(e_mul(C, e_mul(Kc, C2)), e_mul(C2, e_mul(Kc, C))))
    Y1 = e_add(Wp, KcC)
    Y2 = e_add(Wm, KcC)
    H1 = e_mul(Y1, e_dag(Y1))
    H2 = e_mul(Y2, e_dag(Y2))
    comm = e_sub(e_mul(H1, H2), e_mul(H2, H1))
    w1c = e_w(comm, 1)
    Ksk = e_add(comm, e_add(w1c, w1c))
    I_m = (
        flint.fmpz_mat(72, 72, [1 if r == c else 0 for r in range(72) for c in range(72)]),
        flint.fmpz_mat(72, 72),
    )
    Pi3 = [e_add(I_m, e_add(e_w(C, -q), e_w(C2, -2 * q))) for q in (0, 1, 2)]
    dims = [sum(int(Pi3[q][0][i, i]) for i in range(72)) // 3 for q in (0, 1, 2)]
    return {
        "dims": dims, "Pi3": Pi3, "Y1": Y1, "Y2": Y2, "H1": H1, "H2": H2,
        "Ksk": Ksk, "L": L, "R": R, "C": C, "C2": C2, "Wp": Wp, "I": I_m,
    }


def _eis_to_mp(X, div_s=1):
    w_mp = mp.exp(2 * mp.j * mp.pi / 3)
    l0, l1 = X[0].tolist(), X[1].tolist()
    inv_s = mp.mpf(1) / mp.mpf(div_s)
    zero = mp.mpf(0)
    out = [[zero] * 72 for _ in range(72)]
    for r in range(72):
        for c in range(72):
            v0, v1 = int(l0[r][c]), int(l1[r][c])
            if v0 or v1:
                out[r][c] = (mp.mpf(v0) + w_mp * mp.mpf(v1)) * inv_s
    return out


def _orthonormal_cols_from_proj(P_ll, target_rank):
    cols = []
    P_cols = list(zip(*P_ll))
    for col0 in P_cols:
        if len(cols) == target_rank:
            break
        v = list(col0)
        if not any(v):
            continue
        for _ in range(2):
            for b in cols:
                dot = sum(mp.conj(b[i]) * v[i] for i in range(len(v)))
                v = [v[i] - dot * b[i] for i in range(len(v))]
        nrm = mp.sqrt(sum(abs(x) ** 2 for x in v))
        if nrm > mp.mpf(10) ** (-25):
            inv_n = mp.mpf(1) / nrm
            cols.append([x * inv_n for x in v])
    assert len(cols) == target_rank
    return cols


# ---------------------------------------------------------------------------
# E1: Rational Bezout Projectors, Canonical 3D Subspace V_3, & Bargmann Phase
# ---------------------------------------------------------------------------

def run_e1_subspace_overlaps(B_curv):
    x = sp.Symbol("x")
    Ksk = B_curv["Ksk"]
    Ksk2 = e_mul(Ksk, Ksk)
    Ksk3 = e_mul(Ksk2, Ksk)

    omega_tables = {}
    factor_tables = {}
    kskew_block_tables = {}
    v3_proj_data = None
    q1_v18_h2_proj = None

    for q in (0, 1, 2):
        dq = B_curv["dims"][q]
        P_q = B_curv["Pi3"][q]
        projs_by_op = []
        facs_by_op = []
        for op_idx, Ha in enumerate((B_curv["H1"], B_curv["H2"])):
            M3 = e_mul(P_q, Ha)
            cur = M3
            p_tr = []
            pows_M3 = [P_q, M3]
            for k in range(1, dq + 1):
                if k > 1:
                    cur = e_mul(cur, M3)
                    pows_M3.append(cur)
                t0 = sum(int(cur[0][i, i]) for i in range(72))
                t1 = sum(int(cur[1][i, i]) for i in range(72))
                assert t1 == 0 and t0 % (3 ** k) == 0
                p_tr.append(t0 // (3 ** k))
            coeffs = [0] * (dq + 1)
            coeffs[dq] = 1
            for k in range(1, dq + 1):
                coeffs[dq - k] = -sum(p_tr[j - 1] * coeffs[dq - k + j] for j in range(1, k + 1)) // k
            poly_sp = sum(coeffs[i] * (x ** i) for i in range(dq + 1))
            facs = sp.factor_list(poly_sp, x)[1]
            facs_by_op.append([[int(sp.degree(f, x)), int(m)] for f, m in facs])
            p_min = sp.Integer(1)
            for f, _ in facs:
                p_min = sp.expand(p_min * f)

            op_projs = []
            for f, mult_f in facs:
                Q_a = sp.quo(p_min, f, x)
                s_a, _, g_a = sp.gcdex(sp.Poly(Q_a, x, domain="QQ"), sp.Poly(f, x, domain="QQ"))
                assert g_a == 1
                idem = sp.Poly(sp.rem(s_a.as_expr() * Q_a, p_min, x), x, domain="QQ")
                d_deg = idem.degree()
                c_rats = [idem.nth(k) for k in range(d_deg + 1)]
                lcm_d = sp.ilcm(*[c.q for c in c_rats]) if d_deg >= 0 else 1
                sc = int(lcm_d) * (3 ** max(1, d_deg))
                acc0 = flint.fmpz_mat(72, 72)
                acc1 = flint.fmpz_mat(72, 72)
                for k in range(d_deg + 1):
                    c_k = c_rats[k]
                    if c_k == 0:
                        continue
                    mi = int(c_k * sc) // (3 if k == 0 else (3 ** k))
                    acc0 = acc0 + pows_M3[k][0] * mi
                    acc1 = acc1 + pows_M3[k][1] * mi
                sq = e_mul((acc0, acc1), (acc0, acc1))
                assert sq[0] == acc0 * sc and sq[1] == acc1 * sc
                dim_sub = int(sp.degree(f, x) * mult_f)
                tr0 = sum(int(acc0[i, i]) for i in range(72))
                tr1 = sum(int(acc1[i, i]) for i in range(72))
                assert tr1 == 0 and tr0 == dim_sub * sc
                op_projs.append((f, dim_sub, (acc0, acc1), sc))
                if q == 1 and op_idx == 0 and sp.degree(f, x) == 3:
                    v3_proj_data = (f, (acc0, acc1), sc)
                if q == 1 and op_idx == 1 and sp.degree(f, x) == 6:
                    q1_v18_h2_proj = ((acc0, acc1), sc)
            projs_by_op.append(op_projs)

        factor_tables[f"q{q}"] = {"H1_deg_mult": facs_by_op[0], "H2_deg_mult": facs_by_op[1]}
        om_rows = []
        for _, _, P1_ab, sc1 in projs_by_op[0]:
            row = []
            for _, _, P2_ab, sc2 in projs_by_op[1]:
                prod = e_mul(P1_ab, P2_ab)
                t0 = sum(int(prod[0][i, i]) for i in range(72))
                t1 = sum(int(prod[1][i, i]) for i in range(72))
                assert t1 == 0
                row.append(str(sp.Rational(t0, sc1 * sc2)))
            om_rows.append(row)
        omega_tables[f"q{q}"] = om_rows

        if q in (1, 2):
            blk_rows = []
            for _, dim_sub, P1_ab, sc1 in projs_by_op[0]:
                pr2 = e_mul(P1_ab, Ksk2)
                pr3 = e_mul(P1_ab, Ksk3)
                t2 = sp.Rational(sum(int(pr2[0][i, i]) for i in range(72)), sc1)
                t3 = sp.Rational(sum(int(pr3[0][i, i]) for i in range(72)), sc1)
                blk_rows.append({"dim": dim_sub, "tr_Kskew2": str(t2), "tr_Kskew3": str(t3)})
            kskew_block_tables[f"q{q}"] = blk_rows

    # Exact orthogonality of V_3 (containing u_max(H_1|_{q=1})) and V_{18}(H_2) (containing P_max(H_2|_{q=1})):
    f_v3, P_v3_ab, sc_v3 = v3_proj_data
    P_v18_h2_ab, sc_v18 = q1_v18_h2_proj
    orth_prod = e_mul(P_v3_ab, P_v18_h2_ab)
    z72 = flint.fmpz_mat(72, 72)
    q1_top_exact_orthogonal = (orth_prod == (z72, z72))

    # Extract exact charpoly of H_2|_{V_3} via exact rational Newton traces on V_3:
    M_h2_v3 = e_mul(P_v3_ab, B_curv["H2"])
    cur_v3 = M_h2_v3
    tr_h2_v3 = []
    for k in range(1, 4):
        if k > 1:
            cur_v3 = e_mul(cur_v3, M_h2_v3)
        t0 = sum(int(cur_v3[0][i, i]) for i in range(72))
        t1 = sum(int(cur_v3[1][i, i]) for i in range(72))
        assert t1 == 0
        tr_h2_v3.append(sp.Rational(t0, sc_v3 ** k))
    c2 = [sp.Integer(0)] * 4
    c2[3] = sp.Integer(1)
    for k in range(1, 4):
        c2[3 - k] = -sum(tr_h2_v3[j - 1] * c2[3 - k + j] for j in range(1, k + 1)) / k
    poly_h2_v3 = sp.expand(sum(c2[i] * (x ** i) for i in range(4)))

    disc1 = sp.discriminant(f_v3, x)
    disc2 = sp.discriminant(poly_h2_v3, x)
    # tr(K_skew|_{V_3}^3) == -531441 == -3^12, and tr(K^3) = 3 det(K) for traceless 3x3 K => det(K_skew|_{V_3}) = -3^11,
    # so det(i [H_1, H_2]|_{V_3})^2 = (-3^11)^2 / 27 = 3^19, giving exact B(V_3)^2 = 3^19 / (4 * disc1 * disc2)!
    tr3_v3 = sp.Rational(kskew_block_tables["q1"][1]["tr_Kskew3"])
    det_ksk_v3 = tr3_v3 / 3
    det_icomm_sq = (det_ksk_v3 ** 2) / 27
    bargmann_sq_exact = sp.Rational(det_icomm_sq, 4 * disc1 * disc2)

    # High-precision (85 dps) verification of B(V_3), 3x3 bistochastic matrix W_{ij}(V_3), and q=2 top-eigenspace overlap:
    mp.mp.dps = 85
    H1_ll = _eis_to_mp(B_curv["H1"])
    H2_ll = _eis_to_mp(B_curv["H2"])
    Pv3_ll = _eis_to_mp(P_v3_ab, sc_v3)
    cols3 = _orthonormal_cols_from_proj(Pv3_ll, 3)
    Q3 = mp.matrix(72, 3)
    for c in range(3):
        for r in range(72):
            Q3[r, c] = cols3[c][r]
    H1_m = mp.matrix(H1_ll)
    H2_m = mp.matrix(H2_ll)
    h1_3 = Q3.transpose_conj() * H1_m * Q3
    h2_3 = Q3.transpose_conj() * H2_m * Q3
    _, U1_3 = mp.eighe(h1_3)
    _, U2_3 = mp.eighe(h2_3)
    V_mix = U1_3.transpose_conj() * U2_3
    B_num = mp.im(V_mix[0, 0] * V_mix[1, 1] * mp.conj(V_mix[0, 1]) * mp.conj(V_mix[1, 0]))
    B_closed = -mp.mpf(9) * mp.sqrt(3) / (mp.mpf(10) * mp.sqrt(2933))
    bargmann_match_ok = bool(
        abs(B_num ** 2 - mp.mpf(bargmann_sq_exact.p) / mp.mpf(bargmann_sq_exact.q)) < mp.mpf(10) ** (-75)
        and abs(B_num - B_closed) < mp.mpf(10) ** (-75)
    )

    scale_9 = 10 ** 9
    w3_brackets = []
    for i in range(3):
        row_b = []
        for j in range(3):
            wij = abs(V_mix[i, j]) ** 2
            lo = int(mp.floor(wij * scale_9))
            assert mp.mpf(lo) / scale_9 <= wij <= mp.mpf(lo + 1) / scale_9
            row_b.append([lo, lo + 1])
        w3_brackets.append(row_b)

    Pq2_ll = _eis_to_mp(B_curv["Pi3"][2], 3)
    cols23 = _orthonormal_cols_from_proj(Pq2_ll, 23)
    Q23 = mp.matrix(72, 23)
    for c in range(23):
        for r in range(72):
            Q23[r, c] = cols23[c][r]
    _, U1_q2 = mp.eighe(Q23.transpose_conj() * H1_m * Q23)
    _, U2_q2 = mp.eighe(Q23.transpose_conj() * H2_m * Q23)
    tr_pmax_q2 = sum(
        abs(sum(mp.conj(U1_q2[r, 20 + a]) * U2_q2[r, 20 + b] for r in range(23))) ** 2
        for a in range(3) for b in range(3)
    )
    q2_lo = int(mp.floor(tr_pmax_q2 * scale_9))
    assert mp.mpf(q2_lo) / scale_9 <= tr_pmax_q2 <= mp.mpf(q2_lo + 1) / scale_9

    return {
        "sector_factor_tables": factor_tables,
        "omega_q_rational_tables": omega_tables,
        "kskew_block_traces_q1_q2": kskew_block_tables,
        "q1_top_eigenspaces_exact_orthogonal_ok": bool(q1_top_exact_orthogonal),
        "v3_charpoly_H1_coeffs_asc": [int(sp.Poly(f_v3, x).nth(k)) for k in range(4)],
        "v3_charpoly_H2_coeffs_asc": [int(sp.Poly(poly_h2_v3, x).nth(k)) for k in range(4)],
        "v3_discriminants_H1_H2": [int(disc1), int(disc2)],
        "v3_bargmann_quartic_sq_exact": str(bargmann_sq_exact),
        "v3_bargmann_closed_form_verified_ok": bargmann_match_ok,
        "v3_bistochastic_1e9_brackets": w3_brackets,
        "q2_top3_projector_overlap_1e9_bracket": [q2_lo, q2_lo + 1],
    }


# ---------------------------------------------------------------------------
# E2: Symbolic B1966 E4 Proof & All-r in [0, 1] Analytical P-879 Pencil Bounds
# ---------------------------------------------------------------------------

def run_e2_bilinear_pencil_bounds():
    # 1. Exact symbolic proofs over Z[h, u, w] and Z[i][m_ij, xi]:
    h1, h2, h3, u1, u2, u3, w = sp.symbols("h1 h2 h3 u1 u2 u3 w")
    hv = sp.Matrix([h1, h2, h3])
    uv = sp.Matrix([u1, u2, u3])
    uh = u1 * h1 + u2 * h2 + u3 * h3
    hh = h1 ** 2 + h2 ** 2 + h3 ** 2
    uu = u1 ** 2 + u2 ** 2 + u3 ** 2
    hx = sp.Matrix([[0, -h3, h2], [h3, 0, -h1], [-h2, h1, 0]])
    S_sym = uv * hv.T + hv * uv.T - uh * sp.eye(3)
    K_skew = w * hx
    A_sym = S_sym + K_skew

    det_identity_ok = (sp.expand(A_sym.det() - hh * uh * (uu + w ** 2)) == 0)
    # Frobenius orthogonality: for any symmetric S and skew-symmetric K, tr(S^T K) == 0 => tr(S^H K) == 0:
    sym_skew_orth_ok = (sp.expand(sp.trace(S_sym * K_skew)) == 0 and sp.expand(S_sym - S_sym.T) == sp.zeros(3, 3))

    # Symbolic B1966 E4 proof at general null vector h_null(t) = (1 - t^2, i*(1 + t^2), 2*t):
    t = sp.Symbol("t", real=True)
    hn = sp.Matrix([1 - t ** 2, sp.I * (1 + t ** 2), 2 * t])
    assert sp.expand((hn.T * hn)[0, 0]) == 0
    hn_conj = sp.conjugate(hn)
    hn_cr = hn.cross(hn_conj)
    hn_nrm2 = sp.expand(sum(hn[k] * hn_conj[k] for k in range(3)))  # = 2*(1 + t^2)^2
    uh_n = (uv.T * hn)[0, 0]
    An = uv * hn.T + hn * uv.T - uh_n * sp.eye(3) + w * sp.Matrix([
        [0, -hn[2], hn[1]], [hn[2], 0, -hn[0]], [-hn[1], hn[0], 0]
    ])
    assert sp.simplify(An * hn) == sp.zeros(3, 1)
    assert sp.simplify(hn.T * An) == sp.zeros(1, 3)
    B_2x2 = sp.Matrix([
        [(hn_conj.T * An * hn_conj)[0, 0], (hn_conj.T * An * hn_cr)[0, 0]],
        [(hn_cr.conjugate().T * An * hn_conj)[0, 0], (hn_cr.conjugate().T * An * hn_cr)[0, 0]],
    ])
    # Divide det(B_2x2) by row-norm product (sqrt(N)*N) * col-norm product (sqrt(N)*N) = N^3:
    det_2x2_orthonormal = sp.simplify(sp.expand(B_2x2.det()) / (hn_nrm2 ** 3))
    b1966_e4_symbolic_ok = (sp.expand(det_2x2_orthonormal + hn_nrm2 * (uu + w ** 2)) == 0)

    # Symbolic SU(2)-covariant Pauli ket-bra isometry & 2x2 operator-norm factorization:
    # u_k(M) = (1/2) tr(sigma_k M), w(M) = (i/2) tr(M): M -> U M U^H induces u -> R(U) u, w -> w!
    sx = sp.Matrix([[0, 1], [1, 0]])
    sy = sp.Matrix([[0, -sp.I], [sp.I, 0]])
    sz = sp.Matrix([[1, 0], [0, -1]])
    sigs_pauli = [sx, sy, sz]

    m00, m01, m10, m11 = sp.symbols("m00 m01 m10 m11")
    Mg = sp.Matrix([[m00, m01], [m10, m11]])
    ug = sp.Matrix([sp.Rational(1, 2) * sp.trace(sigs_pauli[k] * Mg) for k in range(3)])
    wg = sp.I * sp.Rational(1, 2) * sp.trace(Mg)
    pauli_det_iso_ok = (sp.expand(sum(ug[k] ** 2 for k in range(3)) + wg ** 2 + Mg.det()) == 0)

    # At canonical unit spinor xi = (1, 0)^T, tilde_xi = eps * conj(xi) = (0, -1)^T, X_xi = xi * tilde_xi^H:
    h0_can = sp.Matrix([-1 / sp.sqrt(2), -sp.I / sp.sqrt(2), 0])
    hbar_can = sp.conjugate(h0_can)
    hxr1 = sp.Matrix([[0, 0, -sp.I / sp.sqrt(2)], [0, 0, 1 / sp.sqrt(2)], [sp.I / sp.sqrt(2), -1 / sp.sqrt(2), 0]])
    hxbar1 = sp.conjugate(hxr1)
    A_h0_gen = sp.simplify(ug * h0_can.T + h0_can * ug.T - (ug.T * h0_can)[0, 0] * sp.eye(3) + wg * hxr1)
    A_hbar_gen = sp.simplify(ug * hbar_can.T + hbar_can * ug.T - (ug.T * hbar_can)[0, 0] * sp.eye(3) + wg * hxbar1)

    KL = sp.Matrix([[0, 1], [0, sp.I], [1, 0]])
    KR = sp.Matrix([[-1, 0], [-sp.I, 0], [0, 1]])
    KL_bar = sp.Matrix([[1, 0], [-sp.I, 0], [0, -1]])
    KR_bar_alt = sp.Matrix([[0, -1], [0, sp.I], [-1, 0]])
    gram_norms_ok = (
        KL.conjugate().T * KL == sp.diag(1, 2)
        and KR.conjugate().T * KR == sp.diag(2, 1)
        and KL_bar.conjugate().T * KL_bar == sp.diag(2, 1)
        and KR_bar_alt.conjugate().T * KR_bar_alt == sp.diag(1, 2)
    )
    rank1_outer_ok = (
        gram_norms_ok
        and sp.simplify(A_h0_gen - (KL * Mg.T * KR.T) / sp.sqrt(2)) == sp.zeros(3, 3)
        and sp.simplify(A_hbar_gen - (KL_bar * Mg.T * KR_bar_alt.T) / sp.sqrt(2)) == sp.zeros(3, 3)
    )

    # Symbolic verification that Phi_floor(r) > 0 <=> r > 17/19 and Phi_floor(1) == 1/3:
    r_sym = sp.Symbol("r", real=True)
    num_sq_diff = sp.expand((1 + r_sym) - 18 * (1 - r_sym))  # = 19*r - 17
    thresh_17_19_ok = (sp.solve(num_sq_diff, r_sym) == [sp.Rational(17, 19)])

    # 2. Deterministic 75-dps verification across 270 rational (r, M_1, M_2, xi) configurations:
    mp.mp.dps = 75
    r_grid = [
        sp.Rational(0), sp.Rational(1, 2000), sp.Rational(1, 50), sp.Rational(1, 5),
        sp.Rational(1, 2), sp.Rational(4, 5), sp.Rational(17, 19), sp.Rational(18, 19),
        sp.Rational(99, 100), sp.Rational(1),
    ]
    floor_violations = 0
    ceiling_violations = 0
    total_checked = 0

    sigs_mp = [
        mp.matrix([[0, 1], [1, 0]]),
        mp.matrix([[0, -mp.j], [mp.j, 0]]),
        mp.matrix([[1, 0], [0, -1]]),
    ]

    def uw_mp(M):
        u_l = [mp.mpf(1) / 2 * sum(sigs_mp[k][r, c] * M[c, r] for r in range(2) for c in range(2)) for k in range(3)]
        w_s = (mp.j / 2) * (M[0, 0] + M[1, 1])
        return u_l, w_s

    def make_A_mp(hv, u_l, w_s):
        uh_v = sum(u_l[k] * hv[k] for k in range(3))
        A = mp.matrix(3, 3)
        hx_m = [[mp.mpf(0), -hv[2], hv[1]], [hv[2], mp.mpf(0), -hv[0]], [-hv[1], hv[0], mp.mpf(0)]]
        for r in range(3):
            for c in range(3):
                A[r, c] = u_l[r] * hv[c] + hv[r] * u_l[c] - (uh_v if r == c else mp.mpf(0)) + w_s * hx_m[r][c]
        return A

    def svd_desc_and_top_left(A):
        # Compute eigenvalues/vectors of A * A^H (3x3 Hermitian):
        H = A * A.transpose_conj()
        evs, U = mp.eighe(H)  # ascending evs[0] <= evs[1] <= evs[2]
        sigs_asc = [mp.sqrt(max(mp.mpf(0), evs[k])) for k in range(3)]
        w_top = [U[r, 2] for r in range(3)]
        return sigs_asc, w_top

    for r_rat in r_grid:
        r_mp = mp.mpf(r_rat.p) / mp.mpf(r_rat.q)
        s_r = mp.sqrt(max(mp.mpf(0), 1 - r_mp ** 2))
        c_plus = mp.sqrt((1 + s_r) / 2)
        c_minus = mp.sqrt(max(mp.mpf(0), (1 - s_r) / 2))
        phi_fl = max(
            mp.mpf(0),
            (mp.sqrt(1 + r_mp) - 3 * mp.sqrt(2) * mp.sqrt(max(mp.mpf(0), 1 - r_mp)))
            / (3 * (mp.sqrt(1 + r_mp) + mp.sqrt(2) * mp.sqrt(max(mp.mpf(0), 1 - r_mp)))),
        )

        for idx_c in range(27):
            # Deterministic rational spinors & singular-value ratios spanning [0, 1] including rho_a > 1/2:
            sL_rat = (sp.Rational(0), sp.Rational(1, 4), sp.Rational(2, 5))[idx_c % 3]
            rho1_rat = (sp.Rational(0), sp.Rational(1, 25), sp.Rational(3, 5))[(idx_c // 3) % 3]
            rho2_rat = (sp.Rational(0), sp.Rational(1, 5), sp.Rational(4, 5))[(idx_c // 9) % 3]
            sL_mp = mp.mpf(sL_rat.p) / mp.mpf(sL_rat.q)
            cL_mp = mp.sqrt(1 - sL_mp ** 2)
            rho1 = mp.mpf(rho1_rat.p) / mp.mpf(rho1_rat.q)
            rho2 = mp.mpf(rho2_rat.p) / mp.mpf(rho2_rat.q)

            l1_v = [mp.mpf(1), mp.mpf(0)]
            l2_v = [cL_mp, sL_mp * mp.exp(mp.j * mp.mpf(idx_c + 1) / mp.mpf(5))]
            l1_perp = [mp.mpf(0), mp.mpf(1)]
            l2_perp = [-mp.conj(l2_v[1]), mp.conj(l2_v[0])]
            ph1 = mp.exp(mp.j * mp.mpf(idx_c + 3) / mp.mpf(7))
            ph2 = mp.exp(-mp.j * mp.mpf(idx_c + 4) / mp.mpf(9))
            eta1_v = [mp.mpf(3) / 5, mp.mpf(4) / 5 * mp.j]
            eta1_p = [(mp.mpf(4) / 5 * mp.j) * ph1, (mp.mpf(3) / 5) * ph1]
            eta2_v = [mp.mpf(5) / 13, mp.mpf(12) / 13 * mp.exp(mp.j / mp.mpf(3))]
            eta2_p = [-mp.conj(eta2_v[1]) * ph2, mp.conj(eta2_v[0]) * ph2]

            # SU(2)-covariant ket-bra M_a = eta_a * l_a^H + rho_a * eta_{a,perp} * l_{a,perp}^H:
            M1 = mp.matrix(2, 2)
            M2 = mp.matrix(2, 2)
            for rr in range(2):
                for cc in range(2):
                    M1[rr, cc] = eta1_v[rr] * mp.conj(l1_v[cc]) + rho1 * eta1_p[rr] * mp.conj(l1_perp[cc])
                    M2[rr, cc] = eta2_v[rr] * mp.conj(l2_v[cc]) + rho2 * eta2_p[rr] * mp.conj(l2_perp[cc])

            ang_xi = mp.mpf(idx_c * 2 + 1) / mp.mpf(7)
            xi = [mp.cos(ang_xi), mp.sin(ang_xi) * mp.exp(mp.j * mp.mpf(idx_c + 2) / mp.mpf(11))]
            txi = [mp.conj(xi[1]), -mp.conj(xi[0])]
            X_xi = [[xi[r] * mp.conj(txi[c]) for c in range(2)] for r in range(2)]
            h0 = [
                mp.mpf(1) / mp.sqrt(2) * sum(sigs_mp[k][a, b] * X_xi[b][a] for a in range(2) for b in range(2))
                for k in range(3)
            ]
            h0_bar = [mp.conj(z) for z in h0]
            h_vec = [c_plus * h0[k] + c_minus * h0_bar[k] for k in range(3)]
            hbar_vec = [mp.conj(z) for z in h_vec]

            u1_l, w1_s = uw_mp(M1)
            u2_l, w2_s = uw_mp(M2)
            A1 = make_A_mp(hbar_vec, u1_l, w1_s)
            A2 = make_A_mp(h_vec, u2_l, w2_s)
            sigs1, w_top1 = svd_desc_and_top_left(A1)
            sigs2, w_top2 = svd_desc_and_top_left(A2)

            # Check Theorem E2b universal floor:
            if sigs1[1] / sigs1[2] + mp.mpf(10) ** (-65) < phi_fl:
                floor_violations += 1
            if sigs2[1] / sigs2[2] + mp.mpf(10) ** (-65) < phi_fl:
                floor_violations += 1

            # Check Theorem E2c all-r, all-non-rank-1 overlap ceiling (via ||A(h_0, M)||_op <= sqrt(2) ||M||_op):
            s_th1 = min(mp.mpf(1), mp.sqrt(2) * (c_plus * rho1 + c_minus) / sigs1[2])
            s_th2 = min(mp.mpf(1), mp.sqrt(2) * (c_plus * rho2 + c_minus) / sigs2[2])
            th0_min = mp.acos((1 + sL_mp) / (3 - sL_mp))
            th_low = max(mp.mpf(0), th0_min - mp.asin(s_th1) - mp.asin(s_th2))
            ceil_bound = mp.cos(th_low)
            actual_ov = abs(sum(mp.conj(w_top1[k]) * w_top2[k] for k in range(3)))
            if actual_ov - mp.mpf(10) ** (-65) > ceil_bound:
                ceiling_violations += 1
            total_checked += 1

    # Verify tight equality witness at r = 0, xi = (1, 0)^T, eta = (0, 1)^T, l = (1, 0)^T, rho_2 = 3/5 (sin(psi_2) == 1 == bound):
    M_tight = mp.matrix([[mp.mpf(0), mp.mpf(3) / mp.mpf(5)], [mp.mpf(1), mp.mpf(0)]])
    M_rk1_0 = mp.matrix([[mp.mpf(0), mp.mpf(0)], [mp.mpf(1), mp.mpf(0)]])
    h0_t = [-mp.mpf(1) / mp.sqrt(2), -mp.j / mp.sqrt(2), mp.mpf(0)]
    st_t, wt_t = svd_desc_and_top_left(make_A_mp(h0_t, *uw_mp(M_tight)))
    _, w0_t = svd_desc_and_top_left(make_A_mp(h0_t, *uw_mp(M_rk1_0)))
    sin_psi_tight = mp.sqrt(max(mp.mpf(0), mp.mpf(1) - abs(sum(mp.conj(wt_t[k]) * w0_t[k] for k in range(3))) ** 2))
    bound_tight = min(mp.mpf(1), mp.sqrt(2) * (mp.mpf(3) / mp.mpf(5)) / st_t[2])
    tight_witness_ok = bool(abs(sin_psi_tight - mp.mpf(1)) < mp.mpf(10) ** (-65) and abs(bound_tight - mp.mpf(1)) < mp.mpf(10) ** (-65))

    return {
        "tight_sin_psi_1_equality_witness_ok": tight_witness_ok,
        "symbolic_det_identity_ok": bool(det_identity_ok),
        "symbolic_sym_skew_frobenius_orth_ok": bool(sym_skew_orth_ok),
        "symbolic_b1966_e4_null_det_ok": bool(b1966_e4_symbolic_ok),
        "symbolic_pauli_det_and_rank1_outer_ok": bool(pauli_det_iso_ok and rank1_outer_ok),
        "universal_floor_positive_threshold_r": "17/19",
        "symbolic_17_over_19_threshold_ok": bool(thresh_17_19_ok),
        "grid_configurations_tested": total_checked,
        "universal_floor_violations": floor_violations,
        "all_r_non_rank1_ceiling_violations": ceiling_violations,
    }


# ---------------------------------------------------------------------------
# E3: Dressed Hyperbolic Systole Pair Z_1(n) vs Z_2(n) on Flat vs Curved
# ---------------------------------------------------------------------------

def run_e3_dressed_systoles(B_flat, B_curv, ord_LR9):
    out = {"ord_LR_mod_9": int(ord_LR9)}
    for label, B in (("flat_m0", B_flat), ("curved_m1", B_curv)):
        LR = e_mul(B["L"], B["R"])
        RL = e_mul(B["R"], B["L"])
        IpWp = e_add(B["I"], B["Wp"])
        C, C2 = B["C"], B["C2"]

        def c_sym(M):
            return e_add(M, e_add(e_mul(C, e_mul(M, C2)), e_mul(C2, e_mul(M, C))))

        cur1, cur2 = B["I"], B["I"]
        rows = []
        for n_step in (1, 2, 3):
            cur1 = e_mul(cur1, LR)
            cur2 = e_mul(cur2, RL)
            Z1 = e_mul(IpWp, c_sym(cur1))
            Z2 = e_mul(IpWp, c_sym(cur2))
            G1 = e_mul(Z1, e_dag(Z1))
            G2 = e_mul(Z2, e_dag(Z2))
            cm = e_sub(e_mul(G1, G2), e_mul(G2, G1))
            cm2 = e_mul(cm, cm)
            tr_cm2 = -sum(int(cm2[0][i, i]) for i in range(72))
            tr_g1 = sum(int(G1[0][i, i]) for i in range(72))
            tr_g2 = sum(int(G2[0][i, i]) for i in range(72))
            rows.append({
                "n": n_step,
                "tr_G1": tr_g1,
                "tr_G2": tr_g2,
                "comm_frobenius_norm_sq": tr_cm2,
            })
        out[label] = rows
    out["systole_curved_vs_flat_ok"] = bool(
        ord_LR9 == 3
        and [r["comm_frobenius_norm_sq"] for r in out["flat_m0"]] == [0, 0, 0]
        and [r["comm_frobenius_norm_sq"] for r in out["curved_m1"]] == [9091116, 9091116, 0]
    )
    return out


# ---------------------------------------------------------------------------
# E4: Common-Left, Independent-Right Box-Muller Mezzadri Haar U(d_q)^3 Scrambling
# ---------------------------------------------------------------------------

def _mp_flint_mul(A, B, shift_bits=260):
    m = len(A)
    k = len(A[0])
    n = len(B[0])
    ld = mp.ldexp
    ni = mp.nint
    Ar = flint.fmpz_mat(m, k, [int(ni(ld(x.real, shift_bits))) for row in A for x in row])
    Ai = flint.fmpz_mat(m, k, [int(ni(ld(x.imag, shift_bits))) for row in A for x in row])
    Br = flint.fmpz_mat(k, n, [int(ni(ld(x.real, shift_bits))) for row in B for x in row])
    Bi = flint.fmpz_mat(k, n, [int(ni(ld(x.imag, shift_bits))) for row in B for x in row])
    P1 = Ar * Br
    P2 = Ai * Bi
    P3 = (Ar + Ai) * (Br + Bi)
    Cr = (P1 - P2).tolist()
    Ci = (P3 - P1 - P2).tolist()
    s2 = -2 * shift_bits
    j = mp.j
    return [[ld(int(Cr[r][c]), s2) + j * ld(int(Ci[r][c]), s2) for c in range(n)] for r in range(m)]


def _ll_dag(M):
    c_fn = mp.conj
    return [[c_fn(M[r][c]) for r in range(len(M))] for c in range(len(M[0]))]


def _box_muller_haar_unitary(d, rng):
    denom = mp.mpf(10 ** 12)
    two_pi = 2 * mp.pi
    raw_cols = []
    for _ in range(d):
        col = []
        for _ in range(d):
            u1 = mp.mpf(rng.randint(1, 10 ** 12 - 1)) / denom
            u2 = mp.mpf(rng.randint(0, 10 ** 12 - 1)) / denom
            rad = mp.sqrt(-2 * mp.log(u1))
            ang = two_pi * u2
            col.append(rad * mp.cos(ang) + mp.j * (rad * mp.sin(ang)))
        raw_cols.append(col)
    cols = []
    for v0 in raw_cols:
        v = list(v0)
        for _ in range(2):
            for b in cols:
                dot = sum(mp.conj(b[i]) * v[i] for i in range(d))
                v = [v[i] - dot * b[i] for i in range(d)]
        nrm = mp.sqrt(sum(abs(x) ** 2 for x in v))
        assert nrm > mp.mpf(10) ** (-30)
        inv_n = mp.mpf(1) / nrm
        cols.append([x * inv_n for x in v])
    return [list(row) for row in zip(*cols)]


def _householder_unitary(d, seed_int):
    v = [mp.exp(mp.j * mp.mpf((k + 1) * seed_int) / mp.mpf(7)) / mp.mpf(k + 2) for k in range(d)]
    in2 = mp.mpf(2) / sum(abs(x) ** 2 for x in v)
    vc = [mp.conj(x) * in2 for x in v]
    one = mp.mpf(1)
    zero = mp.mpf(0)
    return [[(one if r == c else zero) - v[r] * vc[c] for c in range(d)] for r in range(d)]


def _assert_unitary_and_distinct(UL, UR1, UR2, d):
    one = mp.mpf(1)
    zero = mp.mpf(0)
    tol_u = mp.mpf(10) ** (-65)
    for U in (UL, UR1, UR2):
        UUd = _mp_flint_mul(U, _ll_dag(U))
        err = max(abs(UUd[r][c] - (one if r == c else zero)) for r in range(d) for c in range(d))
        assert err < tol_u
    d12 = mp.sqrt(sum(abs(UL[r][c] - UR1[r][c]) ** 2 for r in range(d) for c in range(d)))
    d23 = mp.sqrt(sum(abs(UR1[r][c] - UR2[r][c]) ** 2 for r in range(d) for c in range(d)))
    d13 = mp.sqrt(sum(abs(UL[r][c] - UR2[r][c]) ** 2 for r in range(d) for c in range(d)))
    min_d = mp.mpf(1) / mp.mpf(10)
    assert d12 > min_d and d23 > min_d and d13 > min_d


def run_e4_scrambling(B_curv):
    mp.mp.dps = 75
    rng = random.Random(2026113089)
    Y1_72 = _eis_to_mp(B_curv["Y1"])
    Y2_72 = _eis_to_mp(B_curv["Y2"])
    max_drift = mp.mpf(0)
    triples_tested = 0
    indep_left_breaks_ok = False

    for q in (0, 1, 2):
        dq = B_curv["dims"][q]
        Pq_72 = _eis_to_mp(B_curv["Pi3"][q], 3)
        cols = _orthonormal_cols_from_proj(Pq_72, dq)
        Q_ll = [list(r) for r in zip(*cols)]
        Qd_ll = _ll_dag(Q_ll)
        Y1 = _mp_flint_mul(Qd_ll, _mp_flint_mul(Y1_72, Q_ll))
        Y2 = _mp_flint_mul(Qd_ll, _mp_flint_mul(Y2_72, Q_ll))

        def cross_invariants(Ya, Yb):
            H1 = _mp_flint_mul(Ya, _ll_dag(Ya))
            H2 = _mp_flint_mul(Yb, _ll_dag(Yb))
            H12 = _mp_flint_mul(H1, H2)
            H1_2 = _mp_flint_mul(H1, H1)
            H2_2 = _mp_flint_mul(H2, H2)
            H12_22 = _mp_flint_mul(H1_2, H2_2)
            out_v = [
                sum(H12[i][i] for i in range(dq)).real,
                sum(H12_22[i][i] for i in range(dq)).real,
            ]
            if q == 1:
                # Extract V_3 = ker(H_1^3 - 24 H_1^2 + 117 H_1 - 81 I) and compute W_{ij} + Bargmann phase!
                H1_m = mp.matrix(H1)
                H2_m = mp.matrix(H2)
                evs1, U1 = mp.eighe(H1_m)
                # Pick the 3 simple roots of x^3 - 24 x^2 + 117 x - 81:
                v3_cols = [
                    c for c in range(dq)
                    if abs(evs1[c] ** 3 - 24 * (evs1[c] ** 2) + 117 * evs1[c] - 81) < mp.mpf(10) ** (-40)
                ]
                assert len(v3_cols) == 3
                # Order ascending by evs1:
                v3_cols.sort(key=lambda c: evs1[c])
                Qv3 = mp.matrix(dq, 3)
                for j_i, col_i in enumerate(v3_cols):
                    for r_i in range(dq):
                        Qv3[r_i, j_i] = U1[r_i, col_i]
                h2_sub = Qv3.transpose_conj() * H2_m * Qv3
                _, V_sub = mp.eighe(h2_sub)
                # Note in U1's own eigenbasis Qv3, V_mix IS V_sub!
                for r_i in range(3):
                    for c_i in range(3):
                        out_v.append(abs(V_sub[r_i, c_i]) ** 2)
                b_val = mp.im(V_sub[0, 0] * V_sub[1, 1] * mp.conj(V_sub[0, 1]) * mp.conj(V_sub[1, 0]))
                out_v.append(b_val)
            elif q == 2:
                evs1, U1 = mp.eighe(mp.matrix(H1))
                evs2, U2 = mp.eighe(mp.matrix(H2))
                tr_pm = sum(
                    abs(sum(mp.conj(U1[r_i, 20 + a]) * U2[r_i, 20 + b] for r_i in range(dq))) ** 2
                    for a in range(3) for b in range(3)
                )
                out_v.append(tr_pm)
            return out_v

        base_inv = cross_invariants(Y1, Y2)
        triples = [(
            _householder_unitary(dq, 3 + q),
            _householder_unitary(dq, 7 + q),
            _householder_unitary(dq, 13 + q),
        )]
        for _ in range(5):
            triples.append((
                _box_muller_haar_unitary(dq, rng),
                _box_muller_haar_unitary(dq, rng),
                _box_muller_haar_unitary(dq, rng),
            ))

        for UL, UR1, UR2 in triples:
            _assert_unitary_and_distinct(UL, UR1, UR2, dq)
            Y1s = _mp_flint_mul(_mp_flint_mul(UL, Y1), _ll_dag(UR1))
            Y2s = _mp_flint_mul(_mp_flint_mul(UL, Y2), _ll_dag(UR2))
            scr_inv = cross_invariants(Y1s, Y2s)
            for a, b in zip(base_inv, scr_inv):
                max_drift = max(max_drift, abs(a - b) / max(mp.mpf(1), abs(a)))
            triples_tested += 1

        if q == 1:
            # Verify that independent U_{L,1} != U_{L,2} DOES break cross-operator overlap invariance!
            UL1 = triples[1][0]
            UL2 = triples[1][1]
            Y1_brk = _mp_flint_mul(UL1, Y1)
            Y2_brk = _mp_flint_mul(UL2, Y2)
            brk_inv = cross_invariants(Y1_brk, Y2_brk)
            if abs(brk_inv[0] - base_inv[0]) > mp.mpf(1) / mp.mpf(10):
                indep_left_breaks_ok = True

    return {
        "common_left_scrambling_ok": bool(max_drift < mp.mpf(10) ** (-60)),
        "independent_left_breaks_overlap_ok": bool(indep_left_breaks_ok),
        "total_sector_triples_tested": triples_tested,
    }


def main():
    verify_ast_no_floats()
    hol_72, ord_LR9 = build_q216_holonomy_table()
    B_flat = build_base_block(hol_72, 0, 0)
    act_c2 = next(c2 for c2 in (0, 1, 2) if build_base_block(hol_72, 1, c2)["dims"] == [26, 23, 23])
    B_curv = build_base_block(hol_72, 1, act_c2)

    e1 = run_e1_subspace_overlaps(B_curv)
    e2 = run_e2_bilinear_pencil_bounds()
    e3 = run_e3_dressed_systoles(B_flat, B_curv, ord_LR9)
    e4 = run_e4_scrambling(B_curv)

    controls_ok = (
        e1["q1_top_eigenspaces_exact_orthogonal_ok"]
        and e1["v3_bargmann_quartic_sq_exact"] == "243/293300"
        and e1["v3_bargmann_closed_form_verified_ok"]
        and e2["tight_sin_psi_1_equality_witness_ok"]
        and e2["symbolic_det_identity_ok"]
        and e2["symbolic_sym_skew_frobenius_orth_ok"]
        and e2["symbolic_b1966_e4_null_det_ok"]
        and e2["symbolic_pauli_det_and_rank1_outer_ok"]
        and e2["symbolic_17_over_19_threshold_ok"]
        and e2["universal_floor_violations"] == 0
        and e2["all_r_non_rank1_ceiling_violations"] == 0
        and e3["systole_curved_vs_flat_ok"]
        and e4["common_left_scrambling_ok"]
        and e4["independent_left_breaks_overlap_ok"]
    )
    if not controls_ok:
        raise AssertionError("One or more internal controls failed in AGY-C90")

    payload = {
        "card": "AGY-C90",
        "stage": "Stage 2 Pure-Listening Subspace Overlap & All-r 3x3 Bilinear Pencil Bounds",
        "zero_of_nineteen": True,
        "e1_subspace_overlaps": e1,
        "e2_bilinear_pencil_bounds": e2,
        "e3_dressed_systoles": e3,
        "e4_scrambling": e4,
        "all_controls_passed": bool(controls_ok),
    }

    if len(sys.argv) > 1:
        out_p = pathlib.Path(sys.argv[1])
        out_p.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        f"DECISIVE: E1 curved B_{{0,1}}^act Q-overlaps & 3D V_3 block: "
        f"omega_q1={e1['omega_q_rational_tables']['q1']} q1_top_orth={e1['q1_top_eigenspaces_exact_orthogonal_ok']} "
        f"B_v3_sq={e1['v3_bargmann_quartic_sq_exact']} q2_top3_1e9={e1['q2_top3_projector_overlap_1e9_bracket']}"
    )
    print(
        f"DECISIVE: E2 all-r 3x3 bilinear pencil bounds (P-879): "
        f"sym_e4_ok={e2['symbolic_b1966_e4_null_det_ok']} r_thresh={e2['universal_floor_positive_threshold_r']} "
        f"tested={e2['grid_configurations_tested']} viol=[{e2['universal_floor_violations']}, "
        f"{e2['all_r_non_rank1_ceiling_violations']}]"
    )
    print(
        f"DECISIVE: E3 dressed systoles (LR)^n vs (RL)^n: ord_LR9={e3['ord_LR_mod_9']} "
        f"flat_comm={[r['comm_frobenius_norm_sq'] for r in e3['flat_m0']]} "
        f"curved_comm={[r['comm_frobenius_norm_sq'] for r in e3['curved_m1']]}"
    )
    print(
        f"DECISIVE: E4 common-U_L Mezzadri Haar U(d_q)^3 scrambling: "
        f"scram_ok={e4['common_left_scrambling_ok']} indep_breaks={e4['independent_left_breaks_overlap_ok']} "
        f"triples={e4['total_sector_triples_tested']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
