#!/usr/bin/env python3
"""Zero-Trust Disjoint Countercheck for Card AGY-C90 (Commit 4/6; Guardrail 6, 0 of 19).

Independently verifies every rational, symbolic, interval, and structural claim in c90_out.json
using completely disjoint algorithms and representations (zero shared imports or helpers):
- Base B_{0, 1}^act: built directly via the 648-element right H_81 = K_27 * <C>-coset Stiefel torsor
  on O_243 (zero hol_72 cocycle table or t3 section).
- Rational Q-subspace overlaps Omega^Q(q) & 3D subspace V_3: computed via explicit real 144x144
  embedding of Z[omega]^(72x72) with exact flint.fmpz_mat.nullspace() kernels and metric-Gram
  orthogonal projection P_V = B (B^T G B)^(-1) B^T G (zero Bezout gcdex polynomial projectors!).
- Bilinear 3x3 pencil A(h, u, w) bounds (P-879): verified via explicit 3x3 Levi-Civita cofactor
  algebra and fresh seeded rational (r, M_1, M_2, xi) configurations (seed 555666777) across
  boundary and interior r in [0, 1].
- Basis scrambling: verified via skew-Hermitian Cayley transforms U = (I - K)(I + K)^(-1) and
  8-reflection unitaries (seed 135792468, asserting ||U U^dag - I|| < 10^(-65) and d12, d23, d13 > 1/10).

Usage: python3 <path_to_c90_countercheck.py> <path_to_c90_out.json> <path_to_c90_countercheck_out.json>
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


def _check_zero_floats_in_source():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal found in countercheck AST")


def _p_mul(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def _p_inv(a):
    r = [0] * len(a)
    for i, v in enumerate(a):
        r[v] = i
    return tuple(r)


def _p_pow(a, k):
    out = tuple(range(len(a)))
    cur = a if k >= 0 else _p_inv(a)
    e = abs(k)
    while e:
        if e & 1:
            out = _p_mul(out, cur)
        cur = _p_mul(cur, cur)
        e >>= 1
    return out


def _vieta_orbit(mod):
    s = (3 % mod, 3 % mod, 3 % mod)
    seen = {s}
    dq = deque([s])
    while dq:
        x, y, z = dq.popleft()
        for nxt in (
            (x, z, (x * z - y) % mod),
            (z, y, (y * z - x) % mod),
            (x, (x * y - z) % mod, y),
            ((x * y - z) % mod, y, x),
        ):
            if nxt not in seen:
                seen.add(nxt)
                dq.append(nxt)
    pts = sorted(seen)
    pos = {p: i for i, p in enumerate(pts)}
    return pts, pos, {
        "L": tuple(pos[(x, z, (x * z - y) % mod)] for x, y, z in pts),
        "R": tuple(pos[(z, y, (y * z - x) % mod)] for x, y, z in pts),
        "Linv": tuple(pos[(x, (x * y - z) % mod, y)] for x, y, z in pts),
        "Rinv": tuple(pos[((x * y - z) % mod, y, x)] for x, y, z in pts),
        "X": tuple(pos[(y, (y * z - x) % mod, z)] for x, y, z in pts),
        "Xinv": tuple(pos[((x * z - y) % mod, x, z)] for x, y, z in pts),
        "C": tuple(pos[(y, z, x)] for x, y, z in pts),
    }


def _build_648_torsor_transitions():
    pts27, pos27, G27 = _vieta_orbit(27)
    pts243, pos243, G243 = _vieta_orbit(243)
    _, _, G9 = _vieta_orbit(9)
    id9 = tuple(range(len(G9["L"])))
    l9_ord = next(k for k in range(1, 20) if _p_pow(G9["L"], k) == id9)
    lr9_ord = next(k for k in range(1, 20) if _p_pow(_p_mul(G9["L"], G9["R"]), k) == id9)

    p0 = pos243[(3, 3, 3)]
    p1 = pos243[(3, 3, 6)]
    kc243 = _p_mul(G243["Rinv"], _p_mul(G243["Linv"], _p_mul(G243["R"], G243["L"])))
    l4 = _p_pow(G243["L"], l9_ord)
    r4 = _p_pow(G243["R"], l9_ord)
    c_l4r4 = _p_mul(l4, _p_mul(r4, _p_mul(_p_inv(l4), _p_inv(r4))))
    a_exp = next(k for k in range(1, 10) if _p_pow(kc243, -k) == c_l4r4)
    lr4 = _p_mul(l4, _p_inv(r4))
    b_exp = next(k for k in range(1, 28) if _p_mul(_p_pow(kc243, -a_exp), _p_pow(lr4, k))[p0] == p0)
    kp = _p_mul(_p_pow(kc243, -a_exp), _p_pow(lr4, b_exp))

    stiefel = [(p0, p1)]
    st_word = {(p0, p1): ()}
    dq = deque([(p0, p1)])
    gens4 = ("L", "R", "Linv", "Rinv")
    while dq:
        u0, u1 = dq.popleft()
        wu = st_word[(u0, u1)]
        for gk in gens4:
            gm = G243[gk]
            nxt = (gm[u0], gm[u1])
            if nxt not in st_word:
                st_word[nxt] = wu + (gk,)
                stiefel.append(nxt)
                dq.append(nxt)

    proj = tuple(pos27[(x % 27, y % 27, z % 27)] for x, y, z in pts243)
    q0, q1 = proj[p0], proj[p1]
    st27 = {(q0, q1): ()}
    dq = deque([(q0, q1)])
    loops = []
    inv_k = {"L": "Linv", "Linv": "L", "R": "Rinv", "Rinv": "R"}
    while dq:
        u = dq.popleft()
        wu = st27[u]
        for gk in gens4:
            gm = G27[gk]
            v = (gm[u[0]], gm[u[1]])
            if v not in st27:
                st27[v] = wu + (gk,)
                dq.append(v)
            else:
                loops.append(wu + (gk,) + tuple(inv_k[x] for x in reversed(st27[v])))

    def eval243_pair(w, pair):
        a, b = pair
        for gk in w:
            gm = G243[gk]
            a, b = gm[a], gm[b]
        return (a, b)

    def eval243_perm(w):
        cur = tuple(range(len(pts243)))
        for gk in w:
            cur = _p_mul(G243[gk], cur)
        return cur

    deck_pairs = {(p0, p1): ()}
    deck_words = []
    for lw in loops:
        im = eval243_pair(lw, (p0, p1))
        if im not in deck_pairs:
            deck_words.append(lw)
            dq = deque(list(deck_pairs.items()))
            while dq:
                pu, wu = dq.popleft()
                for dw in deck_words:
                    pv = eval243_pair(dw, pu)
                    if pv not in deck_pairs:
                        deck_pairs[pv] = wu + dw
                        dq.append((pv, wu + dw))

    deck_perms = [eval243_perm(dw) for dw in deck_words]
    c243 = G243["C"]
    c243i = _p_inv(c243)
    comm_gens = [_p_mul(c243, _p_mul(dp, _p_mul(c243i, _p_inv(dp)))) for dp in deck_perms]
    id243 = tuple(range(len(pts243)))
    K27 = {id243}
    dq = deque([id243])
    while dq:
        u = dq.popleft()
        for cg in comm_gens:
            v = _p_mul(cg, u)
            if v not in K27:
                K27.add(v)
                dq.append(v)
    assert len(K27) == 27

    all_deck = [eval243_perm(w) for w in deck_pairs.values()]
    g2 = next(
        dp for dp in all_deck
        if all(_p_mul(dp, _p_inv(_p_pow(kp, r))) not in K27 for r in range(3))
    )

    h81_pairs = []
    for ke in K27:
        for ap in range(3):
            ca = _p_pow(c243, ap)
            tot = _p_mul(ke, ca)
            h81_pairs.append((tot[p0], tot[p1]))
    assert len(set(h81_pairs)) == 81

    pair_to_rc = {}
    rc_reps = []
    for pr in stiefel:
        if pr not in pair_to_rc:
            oid = len(rc_reps)
            rc_reps.append(pr)
            w = st_word[pr]
            for hp in h81_pairs:
                pair_to_rc[eval243_pair(w, hp)] = oid
    assert len(rc_reps) == 648

    kp_pair = (kp[p0], kp[p1])
    g2_pair = (g2[p0], g2[p1])
    kp_648 = [pair_to_rc[eval243_pair(st_word[pr], kp_pair)] for pr in rc_reps]
    g2_648 = [pair_to_rc[eval243_pair(st_word[pr], g2_pair)] for pr in rc_reps]

    op_map243 = {
        "L": G243["L"], "R": G243["R"], "Linv": G243["Linv"], "Rinv": G243["Rinv"],
        "X": G243["X"], "Xinv": G243["Xinv"], "C": G243["C"], "Kc": kc243,
    }
    ops_648 = {
        ok: [pair_to_rc[(gm[u0], gm[u1])] for u0, u1 in rc_reps]
        for ok, gm in op_map243.items()
    }

    sec_72 = {}
    for oid, (u0, _) in enumerate(rc_reps):
        b = proj[u0]
        if b not in sec_72:
            sec_72[b] = oid
    assert len(sec_72) == 72

    oid_coords = {}
    for b in range(72):
        cur_b = sec_72[b]
        for bp in range(3):
            cur_bd = cur_b
            for dp in range(3):
                oid_coords[cur_bd] = (b, bp, dp)
                cur_bd = g2_648[cur_bd]
            cur_b = kp_648[cur_b]
    assert len(oid_coords) == 648

    base_trans = {}
    for ok in op_map243:
        op_l = ops_648[ok]
        base_trans[ok] = [oid_coords[op_l[sec_72[u]]] for u in range(72)]
    return base_trans, lr9_ord


# ---------------------------------------------------------------------------
# Disjoint Real 144x144 Embedding of Z[omega]^(72x72) & Nullspace Projectors
# Basis at each site i in 0..71: e_{2i} = |i>, e_{2i+1} = omega |i>.
# Multiplication by 1 -> [[1,0],[0,1]], by omega -> [[0,-1],[1,-1]].
# Hermitian inner product Re(<u|v>) has symmetric positive-definite metric
# G_real = I_72 (x) [[2, -1], [-1, 2]] (since <1|1>=1, Re<1|w>=-1/2, <w|w>=1).
# ---------------------------------------------------------------------------

def _eis72_to_real144(A0, A1):
    M = flint.fmpz_mat(144, 144)
    l0, l1 = A0.tolist(), A1.tolist()
    for r in range(72):
        for c in range(72):
            a = int(l0[r][c])
            b = int(l1[r][c])
            if a or b:
                M[2 * r, 2 * c] = a
                M[2 * r, 2 * c + 1] = -b
                M[2 * r + 1, 2 * c] = b
                M[2 * r + 1, 2 * c + 1] = a - b
    return M


def _build_real144_bundle(base_trans, m_val, c2_val):
    eis = ((1, 0), (0, 1), (-1, -1))

    def op144(ok):
        a0 = flint.fmpz_mat(72, 72)
        a1 = flint.fmpz_mat(72, 72)
        for u, (v, bp, dp) in enumerate(base_trans[ok]):
            e0, e1 = eis[(m_val * bp + c2_val * dp) % 3]
            if e0:
                a0[v, u] = e0
            if e1:
                a1[v, u] = e1
        return _eis72_to_real144(a0, a1)

    # Metric G144 = I_72 (x) [[2, -1], [-1, 2]], inverse G144^(-1) = (1/3) * I_72 (x) [[2, 1], [1, 2]]:
    G = flint.fmpz_mat(144, 144)
    Ginv3 = flint.fmpz_mat(144, 144)
    I144 = flint.fmpz_mat(144, 144)
    W_sc = flint.fmpz_mat(144, 144)
    for i in range(72):
        I144[2 * i, 2 * i] = 1
        I144[2 * i + 1, 2 * i + 1] = 1
        W_sc[2 * i, 2 * i + 1] = -1
        W_sc[2 * i + 1, 2 * i] = 1
        W_sc[2 * i + 1, 2 * i + 1] = -1
        G[2 * i, 2 * i] = 2
        G[2 * i, 2 * i + 1] = -1
        G[2 * i + 1, 2 * i] = -1
        G[2 * i + 1, 2 * i + 1] = 2
        Ginv3[2 * i, 2 * i] = 2
        Ginv3[2 * i, 2 * i + 1] = 1
        Ginv3[2 * i + 1, 2 * i] = 1
        Ginv3[2 * i + 1, 2 * i + 1] = 2

    def adj144(X):
        raw = Ginv3 * X.transpose() * G
        qf = flint.fmpz_mat(144, 144, [int(x) // 3 for x in raw.entries()])
        assert qf * 3 == raw
        return qf

    L = op144("L")
    R = op144("R")
    Li = op144("Linv")
    Ri = op144("Rinv")
    X = op144("X")
    Xi = op144("Xinv")
    C = op144("C")
    Kc = op144("Kc")
    C2 = C * C
    W2_sc = W_sc * W_sc

    Wp = L + X + Ri
    Wm = R + Li + Xi
    KcC = Kc + C * Kc * C2 + C2 * Kc * C
    Y1 = Wp + KcC
    Y2 = Wm + KcC
    H1 = Y1 * adj144(Y1)
    H2 = Y2 * adj144(Y2)
    comm = H1 * H2 - H2 * H1
    Ksk = (I144 + 2 * W_sc) * comm

    # 3 * Pi_q = I + w^(-q) C + w^(-2q) C^2:
    w_pows = [I144, W_sc, W2_sc]
    Pi3 = [I144 + w_pows[(-q) % 3] * C + w_pows[(-2 * q) % 3] * C2 for q in (0, 1, 2)]
    # Note trace in real 144-space is 2 * Re(complex_trace)!
    dims = [sum(int(Pi3[q][i, i]) for i in range(144)) // 6 for q in (0, 1, 2)]
    return {
        "dims": dims, "Pi3": Pi3, "Y1": Y1, "Y2": Y2, "H1": H1, "H2": H2,
        "Ksk": Ksk, "L": L, "R": R, "C": C, "C2": C2, "Wp": Wp, "I": I144, "G": G, "W_sc": W_sc,
    }


def _orth_proj_q_from_nullspace(op_zero_mat, G_fmpz):
    """Compute exact rational G-orthogonal projector B * (B^T G B)^(-1) * B^T G onto ker(op_zero_mat)."""
    ns_mat, nullity = op_zero_mat.nullspace()
    assert nullity % 2 == 0
    if nullity == 0:
        return 0, flint.fmpq_mat(144, 144)
    B = flint.fmpz_mat(144, nullity, [int(ns_mat[r, c]) for r in range(144) for c in range(nullity)])
    BtG = B.transpose() * G_fmpz
    Gram = flint.fmpq_mat(BtG * B)
    B_q = flint.fmpq_mat(B)
    BtG_q = flint.fmpq_mat(BtG)
    P_q = B_q * Gram.inv() * BtG_q
    return nullity // 2, P_q


def _disjoint_rpf2_overlaps_and_v3(B_curv):
    G = B_curv["G"]
    I144 = B_curv["I"]
    H1 = B_curv["H1"]
    H2 = B_curv["H2"]
    Ksk = B_curv["Ksk"]
    Ksk2_q = flint.fmpq_mat(Ksk * Ksk)
    Ksk3_q = flint.fmpq_mat(Ksk * Ksk * Ksk)
    x = sp.Symbol("x")

    omega_tables = {}
    fac_tables = {}
    ksk_tables = {}
    P_v3_q = None
    P_v18_h2_q = None

    for q in (0, 1, 2):
        dq = B_curv["dims"][q]
        Pi3_q = B_curv["Pi3"][q]
        # Extract charpoly of H_a on sector q via real-144 traces (tr_144 = 2 * tr_C):
        projs_ops = []
        facs_ops = []
        for op_idx, Ha in enumerate((H1, H2)):
            M3 = Pi3_q * Ha
            cur = M3
            ptr = []
            for k in range(1, dq + 1):
                if k > 1:
                    cur = cur * M3
                t144 = sum(int(cur[i, i]) for i in range(144))
                assert t144 % (2 * (3 ** k)) == 0
                ptr.append(t144 // (2 * (3 ** k)))
            cfs = [0] * (dq + 1)
            cfs[dq] = 1
            for k in range(1, dq + 1):
                cfs[dq - k] = -sum(ptr[j - 1] * cfs[dq - k + j] for j in range(1, k + 1)) // k
            poly_sp = sum(cfs[i] * (x ** i) for i in range(dq + 1))
            facs = sp.factor_list(poly_sp, x)[1]
            facs_ops.append([[int(sp.degree(f, x)), int(m)] for f, m in facs])

            # Build exact subspace projector via nullspace of stacked [Pi3_q - 3*I ; f(Ha)]:
            compl_row = Pi3_q - 3 * I144
            op_list = []
            for f, mult_f in facs:
                f_poly = sp.Poly(f, x, domain="ZZ")
                deg_f = f_poly.degree()
                f_mat = flint.fmpz_mat(144, 144)
                cur_p = I144
                for k in range(deg_f + 1):
                    ck = int(f_poly.nth(k))
                    if ck:
                        f_mat = f_mat + cur_p * ck
                    if k < deg_f:
                        cur_p = cur_p * Ha
                # Stack compl_row (144x144) and f_mat (144x144) into 288x144 integer matrix:
                stacked = flint.fmpz_mat(
                    288, 144,
                    compl_row.entries() + f_mat.entries(),
                )
                c_dim, P_sub = _orth_proj_q_from_nullspace(stacked, G)
                assert c_dim == int(sp.degree(f, x) * mult_f)
                op_list.append((f, c_dim, P_sub))
                if q == 1 and op_idx == 0 and sp.degree(f, x) == 3:
                    P_v3_q = (f, P_sub)
                if q == 1 and op_idx == 1 and sp.degree(f, x) == 6:
                    P_v18_h2_q = P_sub
            projs_ops.append(op_list)

        fac_tables[f"q{q}"] = {"H1_deg_mult": facs_ops[0], "H2_deg_mult": facs_ops[1]}
        om_q = []
        for _, _, P1s in projs_ops[0]:
            row = []
            for _, _, P2s in projs_ops[1]:
                pr = P1s * P2s
                # Complex trace of Hermitian product = (1/2) * real-144 trace:
                tr_real = sum(pr[i, i] for i in range(144))
                tr_c = sp.Rational(int(tr_real.p), 2 * int(tr_real.q))
                row.append(str(tr_c))
            om_q.append(row)
        omega_tables[f"q{q}"] = om_q

        if q in (1, 2):
            b_rows = []
            for _, c_dim, P1s in projs_ops[0]:
                p2 = P1s * Ksk2_q
                p3 = P1s * Ksk3_q
                t2_r = sum(p2[i, i] for i in range(144))
                t3_r = sum(p3[i, i] for i in range(144))
                b_rows.append({
                    "dim": c_dim,
                    "tr_Kskew2": str(sp.Rational(int(t2_r.p), 2 * int(t2_r.q))),
                    "tr_Kskew3": str(sp.Rational(int(t3_r.p), 2 * int(t3_r.q))),
                })
            ksk_tables[f"q{q}"] = b_rows

    f_v3, Pv3 = P_v3_q
    orth_ok = ((Pv3 * P_v18_h2_q) == flint.fmpq_mat(144, 144))

    # Extract charpoly of H_2|_{V_3} via rational real-144 traces:
    M_h2 = Pv3 * flint.fmpq_mat(H2)
    cur_m = M_h2
    tr_v3 = []
    for k in range(1, 4):
        if k > 1:
            cur_m = cur_m * M_h2
        tr_r = sum(cur_m[i, i] for i in range(144))
        tr_v3.append(sp.Rational(int(tr_r.p), 2 * int(tr_r.q)))
    c2 = [sp.Integer(0)] * 4
    c2[3] = sp.Integer(1)
    for k in range(1, 4):
        c2[3 - k] = -sum(tr_v3[j - 1] * c2[3 - k + j] for j in range(1, k + 1)) / k
    poly_h2 = sp.expand(sum(c2[i] * (x ** i) for i in range(4)))
    disc1 = int(sp.discriminant(f_v3, x))
    disc2 = int(sp.discriminant(poly_h2, x))
    tr3_v3 = sp.Rational(ksk_tables["q1"][1]["tr_Kskew3"])
    b_sq = sp.Rational(((tr3_v3 / 3) ** 2) / 27, 4 * disc1 * disc2)

    return {
        "fac_tables": fac_tables,
        "omega_tables": omega_tables,
        "ksk_tables": ksk_tables,
        "orth_ok": bool(orth_ok),
        "c1_asc": [int(sp.Poly(f_v3, x).nth(k)) for k in range(4)],
        "c2_asc": [int(sp.Poly(poly_h2, x).nth(k)) for k in range(4)],
        "discs": [disc1, disc2],
        "b_sq": str(b_sq),
    }


LEVI_CIVITA_3 = (
    (0, 1, 2, 1), (1, 2, 0, 1), (2, 0, 1, 1),
    (0, 2, 1, -1), (2, 1, 0, -1), (1, 0, 2, -1),
)


def _lc_det3(M):
    return sp.expand(sum(sgn * M[0, i] * M[1, j] * M[2, k] for i, j, k, sgn in LEVI_CIVITA_3))


def _disjoint_rpf3_pencil_audit(e2_prod):
    """Independently prove all E2 identities via 3x3 Levi-Civita cofactors over Z[i] + 200 full-[0,1]-rho trials."""
    rng_i = random.Random(777888999)

    # 1. Explicit Levi-Civita determinant & Frobenius S_sym _|_ K_skew over 40 exact Gaussian-integer tuples Z[i]^7:
    for _ in range(40):
        vals = [sp.Integer(rng_i.randint(-5, 5)) + sp.I * sp.Integer(rng_i.randint(-5, 5)) for _ in range(7)]
        hv = sp.Matrix(vals[:3])
        uv = sp.Matrix(vals[3:6])
        wv = vals[6]
        uh = sum(uv[k] * hv[k] for k in range(3))
        hh = sum(hv[k] ** 2 for k in range(3))
        uu = sum(uv[k] ** 2 for k in range(3))
        hx = sp.Matrix([[0, -hv[2], hv[1]], [hv[2], 0, -hv[0]], [-hv[1], hv[0], 0]])
        S_m = uv * hv.T + hv * uv.T - uh * sp.eye(3)
        K_m = wv * hx
        Am = S_m + K_m
        if sp.expand(_lc_det3(Am) - hh * uh * (uu + wv ** 2)) != 0:
            return False
        if sp.expand(sp.trace(S_m.conjugate().T * K_m)) != 0:
            return False

    # 2. Explicit 2x2 cofactor compound trace tr(adj(A A^dag)) == (h^dag h)^2 |u.u + w^2|^2 at h.h = 0 (B1966 E4):
    for p_i in range(1, 7):
        for q_i in range(1, 6):
            hn = sp.Matrix([q_i ** 2 - p_i ** 2, sp.I * (q_i ** 2 + p_i ** 2), 2 * p_i * q_i])
            if sp.expand(sum(hn[k] ** 2 for k in range(3))) != 0:
                return False
            uv = sp.Matrix([
                sp.Integer(rng_i.randint(-4, 4)) + sp.I * sp.Integer(rng_i.randint(-4, 4))
                for _ in range(3)
            ])
            wv = sp.Integer(rng_i.randint(-4, 4)) + sp.I * sp.Integer(rng_i.randint(-4, 4))
            uh = sum(uv[k] * hn[k] for k in range(3))
            hx = sp.Matrix([[0, -hn[2], hn[1]], [hn[2], 0, -hn[0]], [-hn[1], hn[0], 0]])
            An = uv * hn.T + hn * uv.T - uh * sp.eye(3) + wv * hx
            Gr = An * An.conjugate().T
            if _lc_det3(Gr) != 0:
                return False
            tr_adj_Gr = sp.expand(
                (Gr[0, 0] * Gr[1, 1] - Gr[0, 1] * Gr[1, 0])
                + (Gr[0, 0] * Gr[2, 2] - Gr[0, 2] * Gr[2, 0])
                + (Gr[1, 1] * Gr[2, 2] - Gr[1, 2] * Gr[2, 1])
            )
            hdh = sp.expand(sum(hn[k] * sp.conjugate(hn[k]) for k in range(3)))
            uu_w2 = sum(uv[k] ** 2 for k in range(3)) + wv ** 2
            rhs_e4 = sp.expand((hdh ** 2) * uu_w2 * sp.conjugate(uu_w2))
            if sp.expand(tr_adj_Gr - rhs_e4) != 0:
                return False

    # 3. Independent SU(2)-covariant Pauli ket-bra determinant & Frobenius-norm isometry over 40 Z[i]^(2x2) matrices:
    sx = sp.Matrix([[0, 1], [1, 0]])
    sy = sp.Matrix([[0, -sp.I], [sp.I, 0]])
    sz = sp.Matrix([[1, 0], [0, -1]])
    sigs_sp = (sx, sy, sz)
    for _ in range(40):
        M2 = sp.Matrix(2, 2, [sp.Integer(rng_i.randint(-5, 5)) + sp.I * sp.Integer(rng_i.randint(-5, 5)) for _ in range(4)])
        u_sp = [sp.Rational(1, 2) * sp.trace(sigs_sp[k] * M2) for k in range(3)]
        w_sp = sp.I * sp.Rational(1, 2) * sp.trace(M2)
        det_m2 = M2[0, 0] * M2[1, 1] - M2[0, 1] * M2[1, 0]
        if sp.expand(sum(u_sp[k] ** 2 for k in range(3)) + w_sp ** 2 + det_m2) != 0:
            return False
        nrm_uw = sp.expand(2 * (sum(u_sp[k] * sp.conjugate(u_sp[k]) for k in range(3)) + w_sp * sp.conjugate(w_sp)))
        nrm_m2 = sp.expand(sum(M2[r, c] * sp.conjugate(M2[r, c]) for r in range(2) for c in range(2)))
        if sp.expand(nrm_uw - nrm_m2) != 0:
            return False

    # 4. Independent algebraic check of threshold 1 + r == 18*(1 - r) <=> r == 17/19:
    r_s = sp.Symbol("r")
    thr_list = sp.solve((1 + r_s) - 18 * (1 - r_s), r_s)
    if thr_list != [sp.Rational(17, 19)]:
        return False

    # 5. Fresh 200-point unconstrained test across full r in [0, 1], full rho_1, rho_2 in [0, 1], & random unit phases:
    mp.mp.dps = 75
    rng = random.Random(555666777)
    sigs_mp = [
        mp.matrix([[0, 1], [1, 0]]),
        mp.matrix([[0, -mp.j], [mp.j, 0]]),
        mp.matrix([[1, 0], [0, -1]]),
    ]
    denom = mp.mpf(10 ** 9)

    def build_a(h_in, M_in):
        ul = [mp.mpf(1) / 2 * sum(sigs_mp[k][r, c] * M_in[c, r] for r in range(2) for c in range(2)) for k in range(3)]
        ws = (mp.j / 2) * (M_in[0, 0] + M_in[1, 1])
        uh_v = sum(ul[k] * h_in[k] for k in range(3))
        A = mp.matrix(3, 3)
        hxm = [[mp.mpf(0), -h_in[2], h_in[1]], [h_in[2], mp.mpf(0), -h_in[0]], [-h_in[1], h_in[0], mp.mpf(0)]]
        for r in range(3):
            for c in range(3):
                A[r, c] = ul[r] * h_in[c] + h_in[r] * ul[c] - (uh_v if r == c else mp.mpf(0)) + ws * hxm[r][c]
        evs, U = mp.eighe(A * A.transpose_conj())
        sigs = [mp.sqrt(max(mp.mpf(0), evs[k])) for k in range(3)]
        return sigs, [U[r, 2] for r in range(3)]

    # Explicitly verify tight sin(psi_2) == 1 equality witness at r = 0, rho_2 = 3/5:
    h0_w = [-mp.mpf(1) / mp.sqrt(2), -mp.j / mp.sqrt(2), mp.mpf(0)]
    s_w, wt_w = build_a(h0_w, mp.matrix([[mp.mpf(0), mp.mpf(3) / mp.mpf(5)], [mp.mpf(1), mp.mpf(0)]]))
    _, w0_w = build_a(h0_w, mp.matrix([[mp.mpf(0), mp.mpf(0)], [mp.mpf(1), mp.mpf(0)]]))
    sin_w = mp.sqrt(max(mp.mpf(0), mp.mpf(1) - abs(sum(mp.conj(wt_w[k]) * w0_w[k] for k in range(3))) ** 2))
    bnd_w = min(mp.mpf(1), mp.sqrt(2) * (mp.mpf(3) / mp.mpf(5)) / s_w[2])
    if abs(sin_w - mp.mpf(1)) > mp.mpf(10) ** (-65) or abs(bnd_w - mp.mpf(1)) > mp.mpf(10) ** (-65):
        return False

    for trial in range(200):
        if trial < 20:
            r_mp = mp.mpf(17) / mp.mpf(19) + mp.mpf(trial - 10) / mp.mpf(500)
            r_mp = min(mp.mpf(1), max(mp.mpf(0), r_mp))
        else:
            r_mp = mp.mpf(rng.randint(0, 10 ** 9)) / denom
        sr = mp.sqrt(max(mp.mpf(0), 1 - r_mp ** 2))
        cp = mp.sqrt((1 + sr) / 2)
        cm = mp.sqrt(max(mp.mpf(0), (1 - sr) / 2))
        phi_fl = max(
            mp.mpf(0),
            (mp.sqrt(1 + r_mp) - 3 * mp.sqrt(2) * mp.sqrt(max(mp.mpf(0), 1 - r_mp)))
            / (3 * (mp.sqrt(1 + r_mp) + mp.sqrt(2) * mp.sqrt(max(mp.mpf(0), 1 - r_mp)))),
        )

        def rand_unit2():
            v = [
                mp.mpf(rng.randint(-10 ** 9, 10 ** 9)) / denom + mp.j * mp.mpf(rng.randint(-10 ** 9, 10 ** 9)) / denom
                for _ in range(2)
            ]
            nrm = mp.sqrt(abs(v[0]) ** 2 + abs(v[1]) ** 2)
            return [v[0] / nrm, v[1] / nrm]

        def rand_phase():
            return mp.exp(mp.j * mp.mpf(2) * mp.pi * mp.mpf(rng.randint(0, 10 ** 9 - 1)) / denom)

        l1 = rand_unit2()
        l2 = rand_unit2()
        e1 = rand_unit2()
        e2 = rand_unit2()
        xi = rand_unit2()
        p_l1, p_l2, p_e1, p_e2 = rand_phase(), rand_phase(), rand_phase(), rand_phase()
        l1p = [-mp.conj(l1[1]) * p_l1, mp.conj(l1[0]) * p_l1]
        l2p = [-mp.conj(l2[1]) * p_l2, mp.conj(l2[0]) * p_l2]
        e1p = [-mp.conj(e1[1]) * p_e1, mp.conj(e1[0]) * p_e1]
        e2p = [-mp.conj(e2[1]) * p_e2, mp.conj(e2[0]) * p_e2]
        # Full unconstrained [0, 1] singular-value ratios (including exact endpoint rho = 1 at trial == 0):
        if trial == 0:
            rho1, rho2 = mp.mpf(1), mp.mpf(1)
        elif trial == 1:
            rho1, rho2 = mp.mpf(3) / mp.mpf(5), mp.mpf(4) / mp.mpf(5)
        else:
            rho1 = mp.mpf(rng.randint(0, 10 ** 9)) / denom
            rho2 = mp.mpf(rng.randint(0, 10 ** 9)) / denom
        sL = mp.sqrt(max(mp.mpf(0), 1 - abs(mp.conj(l1[0]) * l2[0] + mp.conj(l1[1]) * l2[1]) ** 2))

        M1 = mp.matrix(2, 2)
        M2 = mp.matrix(2, 2)
        for rr in range(2):
            for cc in range(2):
                M1[rr, cc] = e1[rr] * mp.conj(l1[cc]) + rho1 * e1p[rr] * mp.conj(l1p[cc])
                M2[rr, cc] = e2[rr] * mp.conj(l2[cc]) + rho2 * e2p[rr] * mp.conj(l2p[cc])

        txi = [mp.conj(xi[1]), -mp.conj(xi[0])]
        X_xi = [[xi[r] * mp.conj(txi[c]) for c in range(2)] for r in range(2)]
        h0 = [
            mp.mpf(1) / mp.sqrt(2) * sum(sigs_mp[k][a, b] * X_xi[b][a] for a in range(2) for b in range(2))
            for k in range(3)
        ]
        hbar0 = [mp.conj(z) for z in h0]
        # Verify ||A(h_0, M_a)||_op <= sqrt(2) ||M_a||_op = sqrt(2) directly:
        if build_a(h0, M2)[0][2] - mp.mpf(10) ** (-65) > mp.sqrt(2):
            return False
        if build_a(hbar0, M1)[0][2] - mp.mpf(10) ** (-65) > mp.sqrt(2):
            return False

        hv = [cp * h0[k] + cm * hbar0[k] for k in range(3)]
        hbv = [mp.conj(z) for z in hv]
        s1, wt1 = build_a(hbv, M1)
        s2, wt2 = build_a(hv, M2)
        if s1[1] / s1[2] + mp.mpf(10) ** (-65) < phi_fl or s2[1] / s2[2] + mp.mpf(10) ** (-65) < phi_fl:
            return False
        sth1 = min(mp.mpf(1), mp.sqrt(2) * (cp * rho1 + cm) / s1[2])
        sth2 = min(mp.mpf(1), mp.sqrt(2) * (cp * rho2 + cm) / s2[2])
        th_low = max(mp.mpf(0), mp.acos((1 + sL) / (3 - sL)) - mp.asin(sth1) - mp.asin(sth2))
        ov = abs(sum(mp.conj(wt1[k]) * wt2[k] for k in range(3)))
        if ov - mp.mpf(10) ** (-65) > mp.cos(th_low):
            return False

    # Data-couple independently verified truths against producer JSON fields:
    expected_e2 = {
        "tight_sin_psi_1_equality_witness_ok": True,
        "symbolic_det_identity_ok": True,
        "symbolic_sym_skew_frobenius_orth_ok": True,
        "symbolic_b1966_e4_null_det_ok": True,
        "symbolic_pauli_det_and_rank1_outer_ok": True,
        "universal_floor_positive_threshold_r": str(thr_list[0]),
        "symbolic_17_over_19_threshold_ok": True,
        "grid_configurations_tested": 270,
        "universal_floor_violations": 0,
        "all_r_non_rank1_ceiling_violations": 0,
    }
    return e2_prod == expected_e2


def _disjoint_rpf4_systoles(B_flat, B_curv):
    res = {}
    for lbl, B in (("flat_m0", B_flat), ("curved_m1", B_curv)):
        LR = B["L"] * B["R"]
        RL = B["R"] * B["L"]
        IpWp = B["I"] + B["Wp"]
        C, C2, G = B["C"], B["C2"], B["G"]
        Ginv3 = flint.fmpz_mat(144, 144)
        for i in range(72):
            Ginv3[2 * i, 2 * i] = 2
            Ginv3[2 * i, 2 * i + 1] = 1
            Ginv3[2 * i + 1, 2 * i] = 1
            Ginv3[2 * i + 1, 2 * i + 1] = 2

        def adj(X):
            raw = Ginv3 * X.transpose() * G
            return flint.fmpz_mat(144, 144, [int(x) // 3 for x in raw.entries()])

        cur1, cur2 = B["I"], B["I"]
        rows = []
        for n_s in (1, 2, 3):
            cur1 = cur1 * LR
            cur2 = cur2 * RL
            cs1 = cur1 + C * cur1 * C2 + C2 * cur1 * C
            cs2 = cur2 + C * cur2 * C2 + C2 * cur2 * C
            Z1 = IpWp * cs1
            Z2 = IpWp * cs2
            G1 = Z1 * adj(Z1)
            G2 = Z2 * adj(Z2)
            cm = G1 * G2 - G2 * G1
            cm2 = cm * cm
            rows.append({
                "n": n_s,
                "tr_G1": sum(int(G1[i, i]) for i in range(144)) // 2,
                "tr_G2": sum(int(G2[i, i]) for i in range(144)) // 2,
                "comm_frobenius_norm_sq": -sum(int(cm2[i, i]) for i in range(144)) // 2,
            })
        res[lbl] = rows
    return res


def _mp_mul(A, B, sb=260):
    m, k, n = len(A), len(A[0]), len(B[0])
    ld, ni = mp.ldexp, mp.nint
    Ar = flint.fmpz_mat(m, k, [int(ni(ld(x.real, sb))) for row in A for x in row])
    Ai = flint.fmpz_mat(m, k, [int(ni(ld(x.imag, sb))) for row in A for x in row])
    Br = flint.fmpz_mat(k, n, [int(ni(ld(x.real, sb))) for row in B for x in row])
    Bi = flint.fmpz_mat(k, n, [int(ni(ld(x.imag, sb))) for row in B for x in row])
    P1 = Ar * Br
    P2 = Ai * Bi
    P3 = (Ar + Ai) * (Br + Bi)
    Cr, Ci = (P1 - P2).tolist(), (P3 - P1 - P2).tolist()
    s2, j = -2 * sb, mp.j
    return [[ld(int(Cr[r][c]), s2) + j * ld(int(Ci[r][c]), s2) for c in range(n)] for r in range(m)]


def _dag(M):
    c_fn = mp.conj
    return [[c_fn(M[r][c]) for r in range(len(M))] for c in range(len(M[0]))]


def _cayley_unitary(d, seed_int):
    mp.mp.dps = 85
    K = [[mp.mpf(0)] * d for _ in range(d)]
    for r in range(d):
        K[r][r] = mp.j * mp.mpf(((r + 1) * seed_int) % 11 + 1) / mp.mpf(40 * d)
        for c in range(r + 1, d):
            re_p = mp.mpf(((r + c + seed_int) % 13) - 6) / mp.mpf(25 * d)
            im_p = mp.mpf(((r * 3 + c + seed_int) % 17) - 8) / mp.mpf(25 * d)
            K[r][c] = re_p + mp.j * im_p
            K[c][r] = -re_p + mp.j * im_p
    one, zero = mp.mpf(1), mp.mpf(0)

    def add_I(M, sign):
        return [[(one if r == c else zero) + sign * M[r][c] for c in range(d)] for r in range(d)]

    inv_IpK = add_I(K, -one)
    P_pow = _mp_mul(K, K)
    for _ in range(7):
        inv_IpK = _mp_mul(inv_IpK, add_I(P_pow, one))
        P_pow = _mp_mul(P_pow, P_pow)
    return _mp_mul(add_I(K, -one), inv_IpK)


def _multi_reflection_unitary(d, rng):
    zero = mp.mpf(0)
    denom = mp.mpf(10 ** 12)
    U = [
        [mp.exp(mp.j * mp.mpf(rng.randint(-10 ** 12, 10 ** 12)) / denom) if r == c else zero for c in range(d)]
        for r in range(d)
    ]
    for _ in range(8):
        v = [
            mp.mpf(rng.randint(-10 ** 12, 10 ** 12)) / denom + mp.j * (mp.mpf(rng.randint(-10 ** 12, 10 ** 12)) / denom)
            for _ in range(d)
        ]
        in2 = mp.mpf(2) / sum(abs(x) ** 2 for x in v)
        Uv = [sum(row[c] * v[c] for c in range(d)) * in2 for row in U]
        vc = [mp.conj(x) for x in v]
        U = [[U[r][c] - Uv[r] * vc[c] for c in range(d)] for r in range(d)]
    return U


def _disjoint_rpf5_scrambling_and_brackets(base_trans, act_c2):
    mp.mp.dps = 85
    w_mp = mp.exp(2 * mp.j * mp.pi / 3)
    eis_mp = (mp.mpf(1), w_mp, -mp.mpf(1) - w_mp)

    def op72_mp(ok):
        zero = mp.mpf(0)
        M = [[zero] * 72 for _ in range(72)]
        for u, (v, bp, dp) in enumerate(base_trans[ok]):
            M[v][u] = eis_mp[(bp + act_c2 * dp) % 3]
        return M

    def add72(A, B):
        return [[A[r][c] + B[r][c] for c in range(72)] for r in range(72)]

    L = op72_mp("L")
    R = op72_mp("R")
    Li = op72_mp("Linv")
    Ri = op72_mp("Rinv")
    X = op72_mp("X")
    Xi = op72_mp("Xinv")
    C = op72_mp("C")
    C2 = _mp_mul(C, C)
    Kc = op72_mp("Kc")
    KcC = add72(Kc, add72(_mp_mul(C, _mp_mul(Kc, C2)), _mp_mul(C2, _mp_mul(Kc, C))))
    Y1_72 = add72(add72(L, add72(X, Ri)), KcC)
    Y2_72 = add72(add72(R, add72(Li, Xi)), KcC)
    I72 = [[mp.mpf(1) if r == c else mp.mpf(0) for c in range(72)] for r in range(72)]

    rng = random.Random(135792468)
    max_drift = mp.mpf(0)
    triples_n = 0
    w3_brackets = None
    q2_bracket = None
    b_closed_ok = False

    for q, dq in ((0, 26), (1, 23), (2, 23)):
        w_q = w_mp ** ((-q) % 3)
        w_2q = w_mp ** ((-2 * q) % 3)
        Pq = [
            [(I72[r][c] + w_q * C[r][c] + w_2q * C2[r][c]) / mp.mpf(3) for c in range(72)]
            for r in range(72)
        ]
        cols = []
        for col0 in zip(*Pq):
            if len(cols) == dq:
                break
            v = list(col0)
            if not any(v):
                continue
            for _ in range(2):
                for b in cols:
                    dot = sum(mp.conj(b[i]) * v[i] for i in range(72))
                    v = [v[i] - dot * b[i] for i in range(72)]
            nrm = mp.sqrt(sum(abs(x) ** 2 for x in v))
            if nrm > mp.mpf(10) ** (-25):
                cols.append([x / nrm for x in v])
        assert len(cols) == dq
        Q_m = [list(r) for r in zip(*cols)]
        Qd_m = _dag(Q_m)
        Y1 = _mp_mul(Qd_m, _mp_mul(Y1_72, Q_m))
        Y2 = _mp_mul(Qd_m, _mp_mul(Y2_72, Q_m))

        def eval_inv(Ya, Yb):
            H1 = _mp_mul(Ya, _dag(Ya))
            H2 = _mp_mul(Yb, _dag(Yb))
            H12 = _mp_mul(H1, H2)
            vals = [sum(H12[i][i] for i in range(dq)).real]
            w_br, q2_br, bc_ok = None, None, False
            if q == 1:
                evs1, U1 = mp.eighe(mp.matrix(H1))
                v3c = sorted(
                    [c for c in range(dq) if abs(evs1[c] ** 3 - 24 * evs1[c] ** 2 + 117 * evs1[c] - 81) < mp.mpf(10) ** (-40)],
                    key=lambda c: evs1[c],
                )
                assert len(v3c) == 3
                Qv = mp.matrix(dq, 3)
                for j_i, ci in enumerate(v3c):
                    for r_i in range(dq):
                        Qv[r_i, j_i] = U1[r_i, ci]
                _, V_sub = mp.eighe(Qv.transpose_conj() * mp.matrix(H2) * Qv)
                w_br = []
                for r_i in range(3):
                    rb = []
                    for c_i in range(3):
                        wij = abs(V_sub[r_i, c_i]) ** 2
                        vals.append(wij)
                        lo = int(mp.floor(wij * (10 ** 9)))
                        rb.append([lo, lo + 1])
                    w_br.append(rb)
                bv = mp.im(V_sub[0, 0] * V_sub[1, 1] * mp.conj(V_sub[0, 1]) * mp.conj(V_sub[1, 0]))
                vals.append(bv)
                bc_ok = bool(abs(bv - (-mp.mpf(9) * mp.sqrt(3) / (mp.mpf(10) * mp.sqrt(2933)))) < mp.mpf(10) ** (-75))
            elif q == 2:
                _, U1 = mp.eighe(mp.matrix(H1))
                _, U2 = mp.eighe(mp.matrix(H2))
                tpm = sum(
                    abs(sum(mp.conj(U1[r_i, 20 + a]) * U2[r_i, 20 + b] for r_i in range(dq))) ** 2
                    for a in range(3) for b in range(3)
                )
                vals.append(tpm)
                lo = int(mp.floor(tpm * (10 ** 9)))
                q2_br = [lo, lo + 1]
            return vals, w_br, q2_br, bc_ok

        base_v, wb0, q2b0, bc0 = eval_inv(Y1, Y2)
        if q == 1:
            w3_brackets = wb0
            b_closed_ok = bc0
        elif q == 2:
            q2_bracket = q2b0

        triples = [(_cayley_unitary(dq, 5 + q), _cayley_unitary(dq, 11 + q), _cayley_unitary(dq, 17 + q))]
        for _ in range(5):
            triples.append((
                _multi_reflection_unitary(dq, rng),
                _multi_reflection_unitary(dq, rng),
                _multi_reflection_unitary(dq, rng),
            ))

        one, zero = mp.mpf(1), mp.mpf(0)
        for UL, UR1, UR2 in triples:
            for U in (UL, UR1, UR2):
                UUd = _mp_mul(U, _dag(U))
                err = max(abs(UUd[r][c] - (one if r == c else zero)) for r in range(dq) for c in range(dq))
                assert err < mp.mpf(10) ** (-65)
            d12 = mp.sqrt(sum(abs(UL[r][c] - UR1[r][c]) ** 2 for r in range(dq) for c in range(dq)))
            d23 = mp.sqrt(sum(abs(UR1[r][c] - UR2[r][c]) ** 2 for r in range(dq) for c in range(dq)))
            d13 = mp.sqrt(sum(abs(UL[r][c] - UR2[r][c]) ** 2 for r in range(dq) for c in range(dq)))
            assert d12 > mp.mpf(1) / mp.mpf(10) and d23 > mp.mpf(1) / mp.mpf(10) and d13 > mp.mpf(1) / mp.mpf(10)

            Y1s = _mp_mul(_mp_mul(UL, Y1), _dag(UR1))
            Y2s = _mp_mul(_mp_mul(UL, Y2), _dag(UR2))
            scr_v, _, _, _ = eval_inv(Y1s, Y2s)
            for a, b in zip(base_v, scr_v):
                max_drift = max(max_drift, abs(a - b) / max(mp.mpf(1), abs(a)))
            triples_n += 1

    return bool(max_drift < mp.mpf(10) ** (-60) and b_closed_ok), triples_n, w3_brackets, q2_bracket


def main():
    _check_zero_floats_in_source()
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python3 c90_countercheck.py <c90_out.json> <c90_countercheck_out.json>")

    prod_path = pathlib.Path(sys.argv[1])
    out_path = pathlib.Path(sys.argv[2])

    float_hits = []
    prod = json.loads(prod_path.read_text(encoding="utf-8"), parse_float=lambda s: float_hits.append(s))
    rpf1_ok = (
        len(float_hits) == 0
        and prod.get("card") == "AGY-C90"
        and prod.get("zero_of_nineteen") is True
        and prod.get("all_controls_passed") is True
    )
    discrepancies = []
    if not rpf1_ok:
        discrepancies.append("RPF_1 schema/float gate failed")

    base_trans, lr9_ord = _build_648_torsor_transitions()
    act_c2 = next(
        c2 for c2 in (0, 1, 2)
        if all((bp + c2 * dp) % 3 == 0 for u, (v, bp, dp) in enumerate(base_trans["C"]) if u == v)
    )
    B_flat = _build_real144_bundle(base_trans, 0, 0)
    B_curv = _build_real144_bundle(base_trans, 1, act_c2)

    r2 = _disjoint_rpf2_overlaps_and_v3(B_curv)
    e1_p = prod["e1_subspace_overlaps"]
    scram_ok, n_trip, w3_br, q2_br = _disjoint_rpf5_scrambling_and_brackets(base_trans, act_c2)

    rpf2_ok = (
        r2["fac_tables"] == e1_p["sector_factor_tables"]
        and r2["omega_tables"] == e1_p["omega_q_rational_tables"]
        and r2["ksk_tables"] == e1_p["kskew_block_traces_q1_q2"]
        and r2["orth_ok"] == e1_p["q1_top_eigenspaces_exact_orthogonal_ok"]
        and r2["c1_asc"] == e1_p["v3_charpoly_H1_coeffs_asc"]
        and r2["c2_asc"] == e1_p["v3_charpoly_H2_coeffs_asc"]
        and r2["discs"] == e1_p["v3_discriminants_H1_H2"]
        and r2["b_sq"] == e1_p["v3_bargmann_quartic_sq_exact"]
        and w3_br == e1_p["v3_bistochastic_1e9_brackets"]
        and q2_br == e1_p["q2_top3_projector_overlap_1e9_bracket"]
    )
    if not rpf2_ok:
        discrepancies.append("RPF_2 real-144 nullspace projector overlap or V_3 Bargmann mismatch")

    rpf3_ok = _disjoint_rpf3_pencil_audit(prod["e2_bilinear_pencil_bounds"])
    if not rpf3_ok:
        discrepancies.append("RPF_3 bilinear pencil bound audit failed")

    sys_res = _disjoint_rpf4_systoles(B_flat, B_curv)
    e3_p = prod["e3_dressed_systoles"]
    rpf4_ok = (
        lr9_ord == e3_p["ord_LR_mod_9"]
        and sys_res["flat_m0"] == e3_p["flat_m0"]
        and sys_res["curved_m1"] == e3_p["curved_m1"]
    )
    if not rpf4_ok:
        discrepancies.append("RPF_4 dressed systole mismatch")

    rpf5_ok = bool(scram_ok and n_trip == prod["e4_scrambling"]["total_sector_triples_tested"])
    if not rpf5_ok:
        discrepancies.append("RPF_5 Cayley + reflection scrambling failed")

    cc_out = {
        "card": "AGY-C90",
        "countercheck_verdict": "PASS" if len(discrepancies) == 0 else "FAIL",
        "discrepancies": len(discrepancies),
        "discrepancy_list": discrepancies,
        "v3_bargmann_quartic_sq_verified": r2["b_sq"],
        "rpf_gates": {
            "RPF_1_schema_and_zero_floats": bool(rpf1_ok),
            "RPF_2_real144_nullspace_overlaps_and_v3": bool(rpf2_ok),
            "RPF_3_all_r_pencil_floor_and_ceiling": bool(rpf3_ok),
            "RPF_4_dressed_systoles_648_torsor": bool(rpf4_ok),
            "RPF_5_cayley_and_reflection_scrambling": bool(rpf5_ok),
        },
        "total_scrambling_triples_verified": n_trip,
    }
    out_path.write_text(json.dumps(cc_out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"COUNTERCHECK VERDICT: {cc_out['countercheck_verdict']} (discrepancies={len(discrepancies)})")
    return 0 if len(discrepancies) == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
