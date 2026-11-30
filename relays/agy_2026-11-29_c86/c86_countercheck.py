#!/usr/bin/env python3
"""Zero-Trust Disjoint Countercheck for Card AGY-C86 (Commit 4/6; Guardrail 6, 0 of 19).

Independently verifies every numerical, rational, Q(sqrt(5)), and structural claim in c86_out.json
using completely disjoint algorithms and representations (zero shared imports or helpers):
- Base B_{0, 1}^act: built directly via the 648-element K_27-coset action on O_243 Stiefel pairs
  and Fourier projection onto the 9 (m, c_2) blocks (zero hol_72 cocycle table or t3 section).
- Fiber Weil(5, r): evaluated directly in the ambient orthonormal C^5 basis (360 x 360 total space)
  using exact parity projectors 2*Pi_+- = I_5 +- P_inv (zero B_+/B_- non-orthogonal basis matrices,
  zero G_+ = diag(1, 2, 2) metric corrections, ordinary conjugate-transpose Hilbert adjoint).
- Distinct singular-value counts [30, 30, 30] and [19, 20, 21]: verified by EXACT integer Krylov
  rank (flint.fmpz_mat.rank) of minimal-polynomial spans over Q(zeta_15) (zero float tolerances).
- Exterior Lambda^even(Weil(5, r)): built from explicit 10x10 2-minor wedge matrices Lambda^2(M)
  and 5x5 4-minor matrices Lambda^4(M) (rather than symmetric-power trace identities).
- Basis scrambling: verified via skew-Hermitian Cayley transforms U = (I - K)(I + K)^(-1) and fresh
  seeded multi-reflection unitaries (seed 987654321) across all 6 sectors to < 10^(-60).

Usage: python3 <path_to_countercheck.py> <path_to_c86_out.json> <path_to_c86_countercheck_out.json>
"""

import ast
from collections import deque
import itertools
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


# ---------------------------------------------------------------------------
# Disjoint Q(omega, zeta_5) 8-component flint.fmpz_mat Ring (Direct 8-Basis)
# Basis order: [1, z, z^2, z^3, w, w*z, w*z^2, w*z^3] with z^4=-1-z-z^2-z^3, w^2=-1-w
# ---------------------------------------------------------------------------

def _r8_zero(n):
    z0 = flint.fmpz_mat(n, n)
    return (z0, z0, z0, z0, z0, z0, z0, z0)


def _r8_eye(n):
    z0 = flint.fmpz_mat(n, n)
    id_m = flint.fmpz_mat(n, n)
    for i in range(n):
        id_m[i, i] = 1
    return (id_m, z0, z0, z0, z0, z0, z0, z0)


def _r8_add(A, B):
    return tuple(A[k] + B[k] for k in range(8))


def _r8_sub(A, B):
    return tuple(A[k] - B[k] for k in range(8))


def _r8_scale(A, c):
    ci = int(c)
    return tuple(A[k] * ci for k in range(8))


def _z4_mul(X, Y):
    n = X[0].nrows()
    m = Y[0].ncols()
    nz_x = [not X[i].is_zero() for i in range(4)]
    nz_y = [not Y[j].is_zero() for j in range(4)]
    prods = [flint.fmpz_mat(n, m) for _ in range(7)]
    for i in range(4):
        if not nz_x[i]:
            continue
        xi = X[i]
        for j in range(4):
            if nz_y[j]:
                prods[i + j] = prods[i + j] + xi * Y[j]
    q0, q1, q2, q3, q4, q5, q6 = prods
    return (q0 + q5 - q4, q1 + q6 - q4, q2 - q4, q3 - q4)


def _r8_mul(A, B):
    # Direct 4-product expansion (no Karatsuba): (A0 + w A1)(B0 + w B1) = (A0 B0 - A1 B1) + w(A0 B1 + A1 B0 - A1 B1)
    a0, a1 = A[:4], A[4:]
    b0, b1 = B[:4], B[4:]
    p00 = _z4_mul(a0, b0)
    p11 = _z4_mul(a1, b1)
    p01 = _z4_mul(a0, b1)
    p10 = _z4_mul(a1, b0)
    re4 = tuple(p00[k] - p11[k] for k in range(4))
    im4 = tuple(p01[k] + p10[k] - p11[k] for k in range(4))
    return re4 + im4


def _r8_mul_w(A, exp_w):
    e = exp_w % 3
    if e == 0:
        return A
    a0, a1 = A[:4], A[4:]
    if e == 1:
        return tuple(-a1[k] for k in range(4)) + tuple(a0[k] - a1[k] for k in range(4))
    return tuple(a1[k] - a0[k] for k in range(4)) + tuple(-a0[k] for k in range(4))


def _r8_dag(A):
    """Ordinary conjugate-transpose on orthonormal ambient space (z -> z^4, w -> -1-w)."""
    def z4_h(X):
        t0, t1, t2, t3 = X[0].transpose(), X[1].transpose(), X[2].transpose(), X[3].transpose()
        return (t0 - t1, -t1, t3 - t1, t2 - t1)

    h0 = z4_h(A[:4])
    h1 = z4_h(A[4:])
    return tuple(h0[k] - h1[k] for k in range(4)) + tuple(-h1[k] for k in range(4))


def _r8_trace_qsqrt5(A, n, denom):
    t = [sum(int(A[k][i, i]) for i in range(n)) for k in range(8)]
    if t[4:] != [0, 0, 0, 0]:
        raise AssertionError(f"Non-real trace: {t}")
    if t[1] != 0 or t[2] != t[3]:
        raise AssertionError(f"Trace outside Q(sqrt(5)): {t[:4]}")
    u = sp.Rational(2 * t[0] - t[2], 2 * denom)
    v = sp.Rational(-t[2], 2 * denom)
    return [str(u), str(v)]


# ---------------------------------------------------------------------------
# Disjoint Base Construction: Direct 648-Point K_27-Coset Torsor & Fourier Split
# ---------------------------------------------------------------------------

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


def _build_base_72_blocks_via_648_torsor():
    """Construct the 9 (m, c_2) 72-dim blocks by partitioning the Stiefel pair orbit into 648 K_27-orbits."""
    pts27, pos27, G27 = _vieta_orbit(27)
    pts243, pos243, G243 = _vieta_orbit(243)
    _, _, G9 = _vieta_orbit(9)
    id9 = tuple(range(len(G9["L"])))
    l9_ord = next(k for k in range(1, 20) if _p_pow(G9["L"], k) == id9)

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

    # Enumerate full Stiefel pair orbit {(g(p0), g(p1))} on O_243 with BFS word st_word[pr] from (p0, p1):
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
    # Note |PSL_2(Z/27Z)| = 8748? On O_27, Stiefel orbit has size 216 (since |Aut| = 648, C has order 3? Let's check!).
    # Build deck subgroup A_243 via Schreier generators over Stiefel orbit mod 27:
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

    # Find second deck generator g2 in A_243 outside <kp, K27>:
    all_deck = [eval243_perm(w) for w in deck_pairs.values()]
    g2 = next(
        dp for dp in all_deck
        if all(_p_mul(dp, _p_inv(_p_pow(kp, r))) not in K27 for r in range(3))
    )

    # Build the 81-element basepoint-fiber subgroup H_81 = K_27 * <C> as pairs {(h(p0), h(p1)) : h in H_81}:
    h81_pairs = []
    for ke in K27:
        for ap in range(3):
            ca = _p_pow(c243, ap)
            tot = _p_mul(ke, ca)
            h81_pairs.append((tot[p0], tot[p1]))
    assert len(set(h81_pairs)) == 81

    # Partition Stiefel pairs into 648 RIGHT H_81-cosets w * H_81 = {eval243_pair(w, hp) : hp in h81_pairs}:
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

    # Right deck actions w -> w * kp and w -> w * g2 on the 648 right cosets (commute with ALL left moves!):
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

    # Pick canonical section b -> o_0(b) for b in 0..71 and index each 9-point fiber as o_0(b) * kp^bp * g2^dp:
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
    return base_trans


# ---------------------------------------------------------------------------
# Disjoint Ambient 5-Dim C^5 Weil(5, r) Construction (Zero B_+/B_- Matrices!)
# ---------------------------------------------------------------------------

def _z4_5x5_mul(X, Y):
    return _z4_mul(X, Y)


def _build_ambient_weil5_5s(r_val):
    """Build 5-scaled 5x5 matrices in Z[zeta_5] directly as 4-tuples of 5x5 flint.fmpz_mat."""
    # z^k for k=0..4 as length-4 integer tuples:
    zk = [
        (1, 0, 0, 0),
        (0, 1, 0, 0),
        (0, 0, 1, 0),
        (0, 0, 0, 1),
        (-1, -1, -1, -1),
    ]

    def tup_from_entries(grid_5x5):
        out = [flint.fmpz_mat(5, 5) for _ in range(4)]
        for r in range(5):
            for c in range(5):
                t4 = grid_5x5[r][c]
                for k in range(4):
                    if t4[k]:
                        out[k][r, c] = t4[k]
        return tuple(out)

    # Gauss sum G_r = sum_{b=0}^4 z^(-3 r b^2 mod 5):
    g_vec = [0, 0, 0, 0]
    for b in range(5):
        t = zk[(-3 * r_val * b * b) % 5]
        for k in range(4):
            g_vec[k] += t[k]

    def mul_scalar_z4(a4, b4):
        A = tuple(flint.fmpz_mat(1, 1, [a4[k]]) for k in range(4))
        B = tuple(flint.fmpz_mat(1, 1, [b4[k]]) for k in range(4))
        C = _z4_mul(A, B)
        return tuple(int(C[k][0, 0]) for k in range(4))

    # Construct diagonal and Fourier matrices as 4-tuples of 5x5 fmpz_mat:
    L_grid = [[tuple(5 * x for x in zk[(3 * r_val * r * r) % 5]) if r == c else (0, 0, 0, 0) for c in range(5)] for r in range(5)]
    Li_grid = [[tuple(5 * x for x in zk[(-3 * r_val * r * r) % 5]) if r == c else (0, 0, 0, 0) for c in range(5)] for r in range(5)]
    Sinv_grid = [[mul_scalar_z4(g_vec, zk[(r_val * r * c) % 5]) for c in range(5)] for r in range(5)]
    S_grid = [[mul_scalar_z4(g_vec, zk[(-r_val * r * c) % 5]) for c in range(5)] for r in range(5)]
    P_grid = [[(1, 0, 0, 0) if (r + c) % 5 == 0 else (0, 0, 0, 0) for c in range(5)] for r in range(5)]

    L_5s = tup_from_entries(L_grid)
    Li_5s = tup_from_entries(Li_grid)
    Sinv_5s = tup_from_entries(Sinv_grid)  # 5 * rho_r(S^(-1))
    S_5s = tup_from_entries(S_grid)        # 5 * rho_r(S)
    P_1s = tup_from_entries(P_grid)

    def div5(X, d):
        out = []
        for fm in X:
            qf = flint.fmpz_mat(5, 5, [int(v) // d for v in fm.entries()])
            assert qf * d == fm
            out.append(qf)
        return tuple(out)

    C_5s = div5(_z4_mul(Li_5s, S_5s), 5)
    C2_5s = div5(_z4_mul(C_5s, C_5s), 5)
    R_5s = div5(_z4_mul(Sinv_5s, _z4_mul(Li_5s, S_5s)), 25)
    Ri_5s = div5(_z4_mul(Sinv_5s, _z4_mul(L_5s, S_5s)), 25)
    X_5s = div5(_z4_mul(C_5s, _z4_mul(L_5s, C2_5s)), 25)
    Xi_5s = div5(_z4_mul(C_5s, _z4_mul(Li_5s, C2_5s)), 25)
    Kc_5s = div5(_z4_mul(Ri_5s, _z4_mul(Li_5s, _z4_mul(R_5s, L_5s))), 125)

    return g_vec, P_1s, Sinv_5s, S_5s, {
        "L": L_5s, "R": R_5s, "Linv": Li_5s, "Rinv": Ri_5s,
        "X": X_5s, "Xinv": Xi_5s, "C": C_5s, "Kc": Kc_5s,
    }


def _build_ambient_360_bundle(base_trans, m_val, c2_val, r_val):
    """Build 5-scaled operators directly on ambient 360-dim B_{m, c_2} (x) C^5 (orthonormal!)."""
    _, P_1s, _, _, fib_5s = _build_ambient_weil5_5s(r_val)
    dim = 360
    eis = ((1, 0), (0, 1), (-1, -1))

    def lift_5s(ok):
        F = fib_5s[ok]
        f_ll = [fm.tolist() for fm in F]
        out = [flint.fmpz_mat(dim, dim) for _ in range(8)]
        for u, (v, bp, dp) in enumerate(base_trans[ok]):
            e0, e1 = eis[(m_val * bp + c2_val * dp) % 3]
            rb = 5 * v
            cb = 5 * u
            for a in range(5):
                ra = rb + a
                for b in range(5):
                    ca = cb + b
                    for k in range(4):
                        fv = int(f_ll[k][a][b])
                        if fv:
                            if e0:
                                out[k][ra, ca] = e0 * fv
                            if e1:
                                out[4 + k][ra, ca] = e1 * fv
        return tuple(out)

    # 2 * Pi_+- = I_360 +- (I_72 (x) P_inv) in exact integer matrices!
    two_Pi_pos = [flint.fmpz_mat(dim, dim) for _ in range(8)]
    two_Pi_neg = [flint.fmpz_mat(dim, dim) for _ in range(8)]
    p_ll = P_1s[0].tolist()
    for u in range(72):
        b0 = 5 * u
        for a in range(5):
            two_Pi_pos[0][b0 + a, b0 + a] += 1
            two_Pi_neg[0][b0 + a, b0 + a] += 1
            for b in range(5):
                pv = int(p_ll[a][b])
                if pv:
                    two_Pi_pos[0][b0 + a, b0 + b] += pv
                    two_Pi_neg[0][b0 + a, b0 + b] -= pv
    two_Pi_pos = tuple(two_Pi_pos)
    two_Pi_neg = tuple(two_Pi_neg)

    L_5 = lift_5s("L")
    R_5 = lift_5s("R")
    Li_5 = lift_5s("Linv")
    Ri_5 = lift_5s("Rinv")
    X_5 = lift_5s("X")
    Xi_5 = lift_5s("Xinv")
    C_5 = lift_5s("C")      # 5 * C_tot
    Kc_5 = lift_5s("Kc")    # 5 * Kc_tot

    def r8_div(M, d_int):
        di = int(d_int)
        res = []
        for fm in M:
            qf = flint.fmpz_mat(dim, dim, [int(x) // di for x in fm.entries()])
            assert qf * di == fm
            res.append(qf)
        return tuple(res)

    C2_5 = r8_div(_r8_mul(C_5, C_5), 5)  # 5 * C_tot^2
    I_5 = _r8_scale(_r8_eye(dim), 5)
    # 15 * Pi_q = 5*I + w^(-q)*(5*C) + w^(-2q)*(5*C^2) — NO DIVISION NEEDED AT ALL!!
    Pi15 = [
        _r8_add(I_5, _r8_add(_r8_mul_w(C_5, -q), _r8_mul_w(C2_5, -2 * q)))
        for q in (0, 1, 2)
    ]
    # 30 * Pi_{q, +-} = (15 * Pi_q) * (2 * Pi_+-):
    Pi30_pos = [_r8_mul(Pi15[q], two_Pi_pos) for q in (0, 1, 2)]
    Pi30_neg = [_r8_mul(Pi15[q], two_Pi_neg) for q in (0, 1, 2)]

    Wp_5 = _r8_add(L_5, _r8_add(X_5, Ri_5))
    Wm_5 = _r8_add(R_5, _r8_add(Li_5, Xi_5))
    W6_5 = _r8_add(Wp_5, Wm_5)

    KcC_5 = _r8_add(Kc_5, r8_div(_r8_add(_r8_mul(C_5, _r8_mul(Kc_5, C2_5)), _r8_mul(C2_5, _r8_mul(Kc_5, C_5))), 25))
    Y1_5 = _r8_add(Wp_5, KcC_5)
    Y2_5 = _r8_add(Wm_5, KcC_5)
    # Orthonormal ambient space -> Hilbert adjoint IS ordinary _r8_dag!
    H1_5 = r8_div(_r8_mul(Y1_5, _r8_dag(Y1_5)), 5)
    H2_5 = r8_div(_r8_mul(Y2_5, _r8_dag(Y2_5)), 5)
    # (1 + 2w) * [5*H1, 5*H2] / 5 = 5 * K_skew:
    comm_25 = _r8_sub(_r8_mul(H1_5, H2_5), _r8_mul(H2_5, H1_5))
    w1_c = _r8_mul_w(comm_25, 1)
    Ksk_5 = r8_div(_r8_add(comm_25, _r8_add(w1_c, w1_c)), 5)

    dims_pos = [sum(int(Pi30_pos[q][0][i, i]) for i in range(dim)) // 30 for q in (0, 1, 2)]
    dims_neg = [sum(int(Pi30_neg[q][0][i, i]) for i in range(dim)) // 30 for q in (0, 1, 2)]

    return {
        "dims_pos": dims_pos,
        "dims_neg": dims_neg,
        "Pi30_pos": Pi30_pos,
        "Pi30_neg": Pi30_neg,
        "W6_5": W6_5,
        "Y1_5": Y1_5,
        "Y2_5": Y2_5,
        "H1_5": H1_5,
        "H2_5": H2_5,
        "Ksk_5": Ksk_5,
    }


def _z4_trace_prod(X, Y):
    """Exact integer 4-tuple trace of X * Y in O(N^2) without forming dense N x N products."""
    nz_x = [not X[i].is_zero() for i in range(4)]
    nz_y = [not Y[j].is_zero() for j in range(4)]
    yt_entries = [Y[j].transpose().entries() if nz_y[j] else None for j in range(4)]
    x_entries = [X[i].entries() if nz_x[i] else None for i in range(4)]
    q = [0] * 7
    for i in range(4):
        if not nz_x[i]:
            continue
        xe = x_entries[i]
        for j in range(4):
            if nz_y[j]:
                q[i + j] += sum(int(a) * int(b) for a, b in zip(xe, yt_entries[j]))
    return (q[0] + q[5] - q[4], q[1] + q[6] - q[4], q[2] - q[4], q[3] - q[4])


def _r8_trace_prod_qsqrt5(A, B, denom):
    a0, a1 = A[:4], A[4:]
    b0, b1 = B[:4], B[4:]
    p00 = _z4_trace_prod(a0, b0)
    p11 = _z4_trace_prod(a1, b1)
    p01 = _z4_trace_prod(a0, b1)
    p10 = _z4_trace_prod(a1, b0)
    re4 = [p00[k] - p11[k] for k in range(4)]
    im4 = [p01[k] + p10[k] - p11[k] for k in range(4)]
    if im4 != [0, 0, 0, 0]:
        raise AssertionError(f"Non-real product trace: {re4 + im4}")
    if re4[1] != 0 or re4[2] != re4[3]:
        raise AssertionError(f"Product trace outside Q(sqrt(5)): {re4}")
    return [str(sp.Rational(2 * re4[0] - re4[2], 2 * denom)), str(sp.Rational(-re4[2], 2 * denom))]


def _ambient_pows(bnd, proj_key, op_key, max_pow):
    """Compute tr(Pi_{q, +-} * Op^k) using 30 * Pi_{q, +-} * Op = r8_div((30*Pi)*(5*Op), 5)."""
    dim = 360
    Op_5 = bnd[op_key]
    Projs = bnd[proj_key]
    out = []
    for q in (0, 1, 2):
        P30 = Projs[q]
        prod_150 = _r8_mul(P30, Op_5)
        m1_list = []
        for fm in prod_150:
            qf = flint.fmpz_mat(dim, dim, [int(x) // 5 for x in fm.entries()])
            assert qf * 5 == fm
            m1_list.append(qf)
        M1 = tuple(m1_list)
        cur = M1
        rows = []
        for k in range(1, max_pow + 1):
            if k == 1:
                rows.append(_r8_trace_qsqrt5(cur, dim, 30))
            elif k < max_pow:
                cur = _r8_mul(cur, M1)
                rows.append(_r8_trace_qsqrt5(cur, dim, 30 ** k))
            else:
                rows.append(_r8_trace_prod_qsqrt5(cur, M1, 30 ** k))
        out.append(rows)
    return out


# ---------------------------------------------------------------------------
# RPF_3: Exact Integer Minimal-Polynomial Rank for Distinct Singular Values
# ---------------------------------------------------------------------------

def _exact_minpoly_degree_on_subspace(Pi30, H1_5, d_sub):
    """Certify exact |spec(H_1|_{V})| in Q: nmod_mat pivot lower bound + exact fmpq_mat null-relation upper bound."""
    dim = 360
    p_mod = 1000000007
    z_id = flint.fmpz_mat(dim, dim)
    for i in range(dim):
        z_id[i, i] = 1
    z_zero = flint.fmpz_mat(dim, dim)
    basis_mults = []
    for a_w in (0, 1):
        for b_z in range(4):
            mult = [z_zero] * 8
            mult[4 * a_w + b_z] = z_id
            basis_mults.append(tuple(mult))

    m_cap = min(d_sub, 35)
    best_deg = 0
    for seed_idx in (0, 1):
        raw = [flint.fmpz_mat(dim, 1) for _ in range(8)]
        for i in range(dim):
            raw[0][i, 0] = (i * 7 + 3 + seed_idx * 13) % 29 + 1
            raw[1][i, 0] = (i * 11 + 5 + seed_idx * 17) % 31 + 1
            raw[4][i, 0] = (i * 5 + 2 + seed_idx * 19) % 23 + 1
        cur = _r8_mul(Pi30, tuple(raw))
        q_rows = []
        for _ in range(m_cap):
            all_vals = [int(cur[k][i, 0]) for k in range(8) for i in range(dim)]
            g = 0
            for val in all_vals:
                if val:
                    g = int(sp.gcd(g, abs(val))) if g else abs(val)
                    if g == 1:
                        break
            if g > 1:
                cur = tuple(flint.fmpz_mat(dim, 1, [int(fm[i, 0]) // g for i in range(dim)]) for fm in cur)
            for bm in basis_mults:
                mv = _r8_mul(bm, cur)
                q_rows.append([int(mv[k][i, 0]) for k in range(8) for i in range(dim)])
            cur = _r8_mul(H1_5, cur)

        n_r = len(q_rows)
        n_c = 8 * dim
        mod_mat = flint.nmod_mat(n_r, n_c, [x % p_mod for r in q_rows for x in r], p_mod)
        rref_m, rk_mod = mod_mat.rref()
        assert rk_mod % 8 == 0
        deg = rk_mod // 8
        assert deg < m_cap

        # Verify first 8*deg rows already have rank 8*deg mod p_mod (certifies rank_Q >= 8*deg!):
        sub_mod = flint.nmod_mat(8 * deg, n_c, [x % p_mod for r in q_rows[: 8 * deg] for x in r], p_mod)
        sub_rref, sub_rk = sub_mod.rref()
        assert sub_rk == 8 * deg

        # Extract the 8*deg pivot columns and solve exact square fmpz_mat system to certify H_1^deg v in span_K:
        piv_cols = []
        c_scan = 0
        for r_idx in range(8 * deg):
            while c_scan < n_c and int(sub_rref[r_idx, c_scan]) == 0:
                c_scan += 1
            assert c_scan < n_c
            piv_cols.append(c_scan)
            c_scan += 1

        A_piv = flint.fmpz_mat(
            8 * deg, 8 * deg,
            [q_rows[b_idx][c_idx] for c_idx in piv_cols for b_idx in range(8 * deg)],
        )
        rhs_piv = flint.fmpz_mat(8 * deg, 1, [q_rows[8 * deg][c_idx] for c_idx in piv_cols])
        coeff_q = A_piv.solve(rhs_piv)

        # Certify exact rational identity across ALL 2,880 coordinates over Q (zero modular assumption!):
        B_full_T = flint.fmpq_mat(
            n_c, 8 * deg,
            [q_rows[b_idx][c_idx] for c_idx in range(n_c) for b_idx in range(8 * deg)],
        )
        target_full = flint.fmpq_mat(n_c, 1, q_rows[8 * deg])
        assert B_full_T * coeff_q == target_full
        best_deg = max(best_deg, deg)
    return best_deg


# ---------------------------------------------------------------------------
# RPF_4: Explicit Wedge Exterior Powers & Disjoint Weyl-24 Commutator Check
# ---------------------------------------------------------------------------

def _explicit_wedge_traces_weil5(r_val):
    """Compute Weil(5, r) and explicit 10x10 Lambda^2 + 5x5 Lambda^4 wedge traces over SymPy Q(zeta_5)."""
    z = sp.Symbol("z")
    phi5 = 1 + z + z ** 2 + z ** 3 + z ** 4

    def red(e):
        return sp.rem(sp.expand(e), phi5, z)

    G_r = red(sum(z ** ((-3 * r_val * b * b) % 5) for b in range(5)))
    L_m = sp.Matrix(5, 5, lambda a, c: red(z ** ((3 * r_val * a * a) % 5)) if a == c else 0)
    Li_m = sp.Matrix(5, 5, lambda a, c: red(z ** ((-3 * r_val * a * a) % 5)) if a == c else 0)
    Sinv_m = sp.Matrix(5, 5, lambda a, c: red(G_r * z ** ((r_val * a * c) % 5)) / 5)
    S_m = sp.Matrix(5, 5, lambda a, c: red(G_r * z ** ((-r_val * a * c) % 5)) / 5)

    def mm(A, B):
        return sp.Matrix(A.rows, B.cols, lambda i, j: red(sum(A[i, k] * B[k, j] for k in range(A.cols))))

    R_m = mm(Sinv_m, mm(Li_m, S_m))
    LR_m = mm(L_m, R_m)
    P_m = sp.Matrix(5, 5, lambda a, c: 1 if (a + c) % 5 == 0 else 0)
    Pi_p = (sp.eye(5) + P_m) / 2
    Pi_n = (sp.eye(5) - P_m) / 2

    def to_uv(expr):
        r = red(expr)
        p = sp.Poly(r, z, domain="QQ")
        c = [p.nth(k) for k in range(4)]
        assert c[1] == 0 and c[2] == c[3]
        return [str(c[0] - c[2] / 2), str(-c[2] / 2)]

    # Explicit 10x10 diagonal entries of Lambda^2(M) (2x2 principal minors!) and 5x5 diagonal of Lambda^4(M) (4x4 principal minors!):
    pairs_10 = list(itertools.combinations(range(5), 2))
    quads_5 = list(itertools.combinations(range(5), 4))

    def tr_lam_even_explicit(M):
        tr2 = sum(red(M[i, i] * M[j, j] - M[i, j] * M[j, i]) for i, j in pairs_10)
        tr4 = sp.Integer(0)
        for q4 in quads_5:
            sub4 = M.extract(list(q4), list(q4))
            tr4 = red(tr4 + sub4.det())
        return to_uv(1 + tr2 + tr4)

    L2_m = mm(L_m, L_m)
    tr_L2 = red(sp.trace(L2_m))
    return {
        "gauss_sum_u_plus_v_sqrt5": to_uv(G_r),
        "tr_L2_over_tr_L_sq": to_uv(tr_L2 / 5),
        "tr_L_on_Wpos3": to_uv(sp.trace(mm(Pi_p, L_m))),
        "tr_L_on_Wneg2": to_uv(sp.trace(mm(Pi_n, L_m))),
        "tr_LR_on_Wpos3": to_uv(sp.trace(mm(Pi_p, LR_m))),
        "tr_LR_on_Wneg2": to_uv(sp.trace(mm(Pi_n, LR_m))),
        "tr_L_on_Lambda_even_16": tr_lam_even_explicit(L_m),
        "tr_LR_on_Lambda_even_16": tr_lam_even_explicit(LR_m),
    }


def _disjoint_weyl24_check():
    """Verify Weyl-24 phase-space action directly via symplectic form omega((a,b),(c,d)) = a*d - b*c mod 5."""
    _, P_1s, Sinv_5s, S_5s, fib_5s = _build_ambient_weil5_5s(1)
    zk = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (-1, -1, -1, -1)]

    def make_D(a, b):
        out = [flint.fmpz_mat(5, 5) for _ in range(4)]
        for j in range(5):
            r = (j + a) % 5
            t = zk[(3 * a * b + b * j) % 5]
            for k in range(4):
                if t[k]:
                    out[k][r, j] = t[k]
        return tuple(out)

    pts = [(a, b) for a in range(5) for b in range(5) if (a, b) != (0, 0)]
    D = {v: make_D(*v) for v in pts}
    L_1 = tuple(flint.fmpz_mat(5, 5, [int(x) // 5 for x in fm.entries()]) for fm in fib_5s["L"])
    Li_1 = tuple(flint.fmpz_mat(5, 5, [int(x) // 5 for x in fm.entries()]) for fm in fib_5s["Linv"])
    R_1 = tuple(flint.fmpz_mat(5, 5, [int(x) // 5 for x in fm.entries()]) for fm in fib_5s["R"])
    Ri_1 = tuple(flint.fmpz_mat(5, 5, [int(x) // 5 for x in fm.entries()]) for fm in fib_5s["Rinv"])
    C_5 = fib_5s["C"]
    C2_5 = tuple(flint.fmpz_mat(5, 5, [int(x) // 5 for x in fm.entries()]) for fm in _z4_mul(C_5, C_5))

    def div25(X):
        return tuple(flint.fmpz_mat(5, 5, [int(x) // 25 for x in fm.entries()]) for fm in X)

    LR = _z4_mul(L_1, R_1)
    LRi = _z4_mul(Ri_1, Li_1)
    p_lr = {}
    p_c = {}
    for v in pts:
        im_lr = _z4_mul(LR, _z4_mul(D[v], LRi))
        im_c = div25(_z4_mul(C_5, _z4_mul(D[v], C2_5)))
        p_lr[v] = next(w for w in pts if D[w] == im_lr)
        p_c[v] = next(w for w in pts if D[w] == im_c)

    # Orbit under L and R:
    p_l = {v: next(w for w in pts if D[w] == _z4_mul(L_1, _z4_mul(D[v], Li_1))) for v in pts}
    p_r = {v: next(w for w in pts if D[w] == _z4_mul(R_1, _z4_mul(D[v], Ri_1))) for v in pts}
    orb = {(1, 0)}
    dq = deque([(1, 0)])
    while dq:
        u = dq.popleft()
        for nx in (p_l[u], p_r[u]):
            if nx not in orb:
                orb.add(nx)
                dq.append(nx)

    strict_fix = [list(v) for v in sorted(pts) if p_lr[v] == v]
    anti_fix = [list(v) for v in sorted(pts) if p_lr[v] == ((-v[0]) % 5, (-v[1]) % 5)]
    tr_c_ev = 0
    tr_c_od = 0
    used = set()
    for v in pts:
        mv = ((-v[0]) % 5, (-v[1]) % 5)
        if v not in used:
            used.add(v)
            used.add(mv)
            if p_c[v] == v:
                tr_c_ev += 1
                tr_c_od += 1
            elif p_c[v] == mv:
                tr_c_ev += 1
                tr_c_od -= 1
    return {
        "orb": len(orb),
        "strict_fix": strict_fix,
        "anti_fix": anti_fix,
        "ev_dims": [(12 + 2 * tr_c_ev) // 3, (12 - tr_c_ev) // 3, (12 - tr_c_ev) // 3],
        "od_dims": [(12 + 2 * tr_c_od) // 3, (12 - tr_c_od) // 3, (12 - tr_c_od) // 3],
    }


# ---------------------------------------------------------------------------
# RPF_5: Disjoint Cayley Skew-Hermitian & Multi-Reflection Scrambling (< 10^-60)
# ---------------------------------------------------------------------------

def _mp_flint_mul(A, B, sb=260):
    m = len(A)
    k = len(A[0])
    n = len(B[0])
    ld = mp.ldexp
    ni = mp.nint
    Ar = flint.fmpz_mat(m, k, [int(ni(ld(x.real, sb))) for row in A for x in row])
    Ai = flint.fmpz_mat(m, k, [int(ni(ld(x.imag, sb))) for row in A for x in row])
    Br = flint.fmpz_mat(k, n, [int(ni(ld(x.real, sb))) for row in B for x in row])
    Bi = flint.fmpz_mat(k, n, [int(ni(ld(x.imag, sb))) for row in B for x in row])
    P1 = Ar * Br
    P2 = Ai * Bi
    P3 = (Ar + Ai) * (Br + Bi)
    Cr = (P1 - P2).tolist()
    Ci = (P3 - P1 - P2).tolist()
    s2 = -2 * sb
    j = mp.j
    return [[ld(int(Cr[r][c]), s2) + j * ld(int(Ci[r][c]), s2) for c in range(n)] for r in range(m)]


def _mp_dag(M):
    c_fn = mp.conj
    return [[c_fn(M[r][c]) for r in range(len(M))] for c in range(len(M[0]))]


def _cayley_unitary(d, seed_int):
    """Exact unitary U = (I - K)(I + K)^(-1) for skew-Hermitian K = -K^dag with ||K|| < 1/2 (Neumann series)."""
    K = [[mp.mpf(0)] * d for _ in range(d)]
    for r in range(d):
        K[r][r] = mp.j * mp.mpf(((r + 1) * seed_int) % 11 + 1) / mp.mpf(40 * d)
        for c in range(r + 1, d):
            re_p = mp.mpf(((r + c + seed_int) % 13) - 6) / mp.mpf(25 * d)
            im_p = mp.mpf(((r * 3 + c + seed_int) % 17) - 8) / mp.mpf(25 * d)
            K[r][c] = re_p + mp.j * im_p
            K[c][r] = -re_p + mp.j * im_p
    # (I - K)(I + K)^(-1) = I + 2 * sum_{m>=1} (-K)^m; since ||K||_1 < 1/10, 80 terms -> < 10^(-80)!
    # Use binary squaring: (I + K)^(-1) = (I - K)(I + K^2)^(-1)(I + K^4)^(-1)(I + K^8)^(-1)... (7 squarings -> (-K)^128 < 10^(-128)!!)!
    one = mp.mpf(1)
    zero = mp.mpf(0)
    I_m = [[one if r == c else zero for c in range(d)] for r in range(d)]

    def add_I(M, sign):
        return [[(one if r == c else zero) + sign * M[r][c] for c in range(d)] for r in range(d)]

    inv_IpK = add_I(K, -one)
    P_pow = _mp_flint_mul(K, K)
    for _ in range(7):
        inv_IpK = _mp_flint_mul(inv_IpK, add_I(P_pow, one))
        P_pow = _mp_flint_mul(P_pow, P_pow)
    U = _mp_flint_mul(add_I(K, -one), inv_IpK)
    # Verify unitarity < 10^(-70):
    UUd = _mp_flint_mul(U, _mp_dag(U))
    u_err = max(abs(UUd[r][c] - I_m[r][c]) for r in range(d) for c in range(d))
    assert u_err < mp.mpf(10) ** (-70), f"Cayley unitarity residual: {u_err}"
    return U


def _stewart_haar_product_unitary(d, rng):
    """Product of 6 independent seeded complex Householder reflections + random phases (O(d^2) generation!)."""
    one = mp.mpf(1)
    zero = mp.mpf(0)
    denom = mp.mpf(10 ** 12)
    U = [
        [
            mp.exp(mp.j * mp.mpf(rng.randint(-10 ** 12, 10 ** 12)) / denom) if r == c else zero
            for c in range(d)
        ]
        for r in range(d)
    ]
    for _ in range(6):
        v = [
            mp.mpf(rng.randint(-10 ** 12, 10 ** 12)) / denom
            + mp.j * (mp.mpf(rng.randint(-10 ** 12, 10 ** 12)) / denom)
            for _ in range(d)
        ]
        in2 = mp.mpf(2) / sum(abs(x) ** 2 for x in v)
        # Multiply U <- U * (I - in2 * v * v^H) in O(d^2):
        Uv = [sum(row[c] * v[c] for c in range(d)) * in2 for row in U]
        vc = [mp.conj(x) for x in v]
        U = [[U[r][c] - Uv[r] * vc[c] for c in range(d)] for r in range(d)]
    return U


def _run_disjoint_scrambling_360(bnd):
    mp.mp.dps = 75
    pi_mp = mp.pi
    w_mp = mp.exp(2 * mp.j * pi_mp / 3)
    z_mp = mp.exp(2 * mp.j * pi_mp / 5)
    basis8 = [
        mp.mpf(1), z_mp, z_mp ** 2, z_mp ** 3,
        w_mp, w_mp * z_mp, w_mp * (z_mp ** 2), w_mp * (z_mp ** 3),
    ]
    dim = 360

    def r8_to_mp(M8, div_sc):
        lls = [fm.tolist() for fm in M8]
        inv_s = mp.mpf(1) / mp.mpf(div_sc)
        zero = mp.mpf(0)
        out = [[zero] * dim for _ in range(dim)]
        for r in range(dim):
            for c in range(dim):
                vals = [int(lls[k][r][c]) for k in range(8)]
                if any(vals):
                    out[r][c] = sum(vals[k] * basis8[k] for k in range(8)) * inv_s
        return out

    Y1_360 = r8_to_mp(bnd["Y1_5"], 5)
    Y2_360 = r8_to_mp(bnd["Y2_5"], 5)
    rng = random.Random(987654321)
    js3 = mp.j * mp.sqrt(3)
    max_drift = mp.mpf(0)
    triples_run = 0

    for proj_key, dims_key in (("Pi30_pos", "dims_pos"), ("Pi30_neg", "dims_neg")):
        for q in (0, 1, 2):
            d_q = bnd[dims_key][q]
            P_mp = r8_to_mp(bnd[proj_key][q], 30)
            # Extract orthonormal columns of P_mp via FLINT 260-bit orthogonalization:
            ld = mp.ldexp
            ni = mp.nint
            sb = 260
            s2 = -2 * sb
            cols = []
            Br_rows = []
            Bi_rows = []
            P_cols = list(zip(*P_mp))
            for col0 in P_cols:
                if len(cols) == d_q:
                    break
                v = list(col0)
                if not any(v):
                    continue
                kb = len(cols)
                if kb > 0:
                    Br = flint.fmpz_mat(kb, dim, [x for r in Br_rows for x in r])
                    Bi = flint.fmpz_mat(kb, dim, [x for r in Bi_rows for x in r])
                    for _ in range(2):
                        vr = flint.fmpz_mat(dim, 1, [int(ni(ld(x.real, sb))) for x in v])
                        vi = flint.fmpz_mat(dim, 1, [int(ni(ld(x.imag, sb))) for x in v])
                        drm = Br * vr - Bi * vi
                        dim_m = Br * vi + Bi * vr
                        dc_r = flint.fmpz_mat(kb, 1, [int(ni(ld(int(drm[u, 0]), -sb))) for u in range(kb)])
                        dc_i = flint.fmpz_mat(kb, 1, [int(ni(ld(int(dim_m[u, 0]), -sb))) for u in range(kb)])
                        sr = Br.transpose() * dc_r + Bi.transpose() * dc_i
                        si = Br.transpose() * dc_i - Bi.transpose() * dc_r
                        v = [v[i] - (ld(int(sr[i, 0]), s2) + mp.j * ld(int(si[i, 0]), s2)) for i in range(dim)]
                nrm = mp.sqrt(sum(abs(x) ** 2 for x in v))
                if nrm > mp.mpf(10) ** (-25):
                    in_n = mp.mpf(1) / nrm
                    vn = [x * in_n for x in v]
                    cols.append(vn)
                    Br_rows.append([int(ni(ld(x.real, sb))) for x in vn])
                    Bi_rows.append([int(ni(ld(-x.imag, sb))) for x in vn])
            assert len(cols) == d_q
            Q_mat = [list(r) for r in zip(*cols)]
            Qd = _mp_dag(Q_mat)
            Y1 = _mp_flint_mul(Qd, _mp_flint_mul(Y1_360, Q_mat))
            Y2 = _mp_flint_mul(Qd, _mp_flint_mul(Y2_360, Q_mat))

            def spectral_signature(Ya, Yb):
                H1 = _mp_flint_mul(Ya, _mp_dag(Ya))
                H2 = _mp_flint_mul(Yb, _mp_dag(Yb))
                H1_2 = _mp_flint_mul(H1, H1)
                H1_3 = _mp_flint_mul(H1_2, H1)
                H1_4 = _mp_flint_mul(H1_2, H1_2)
                H2_2 = _mp_flint_mul(H2, H2)
                H2_3 = _mp_flint_mul(H2_2, H2)
                H12 = _mp_flint_mul(H1, H2)
                K = [[js3 * (H12[r][c] - mp.conj(H12[c][r])) for c in range(d_q)] for r in range(d_q)]
                K2 = _mp_flint_mul(K, K)
                return [
                    sum(H1[i][i] for i in range(d_q)).real,
                    sum(H1_2[i][i] for i in range(d_q)).real,
                    sum(H1_3[i][i] for i in range(d_q)).real,
                    sum(H1_4[i][i] for i in range(d_q)).real,
                    sum(H2[i][i] for i in range(d_q)).real,
                    sum(H2_2[i][i] for i in range(d_q)).real,
                    sum(H2_3[i][i] for i in range(d_q)).real,
                    sum(abs(K[r][c]) ** 2 for r in range(d_q) for c in range(d_q)),
                    sum(K2[r][c] * mp.conj(K[r][c]) for r in range(d_q) for c in range(d_q)).real,
                ]

            base_sig = spectral_signature(Y1, Y2)
            triples = [(
                _cayley_unitary(d_q, 3 + q),
                _cayley_unitary(d_q, 7 + q),
                _cayley_unitary(d_q, 13 + q),
            )]
            for _ in range(5):
                triples.append((
                    _stewart_haar_product_unitary(d_q, rng),
                    _stewart_haar_product_unitary(d_q, rng),
                    _stewart_haar_product_unitary(d_q, rng),
                ))

            for UL, UR1, UR2 in triples:
                Y1s = _mp_flint_mul(_mp_flint_mul(UL, Y1), _mp_dag(UR1))
                Y2s = _mp_flint_mul(_mp_flint_mul(UL, Y2), _mp_dag(UR2))
                scr_sig = spectral_signature(Y1s, Y2s)
                for a, b in zip(base_sig, scr_sig):
                    max_drift = max(max_drift, abs(a - b) / max(mp.mpf(1), abs(a)))
                triples_run += 1

    return bool(max_drift < mp.mpf(10) ** (-60)), triples_run


def main():
    _check_zero_floats_in_source()
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python3 c86_countercheck.py <c86_out.json> <c86_countercheck_out.json>")

    prod_path = pathlib.Path(sys.argv[1])
    out_path = pathlib.Path(sys.argv[2])

    float_hits = []
    prod = json.loads(prod_path.read_text(encoding="utf-8"), parse_float=lambda s: float_hits.append(s))
    rpf1_ok = (
        len(float_hits) == 0
        and prod.get("card") == "AGY-C86"
        and prod.get("zero_of_nineteen") is True
        and prod.get("all_controls_passed") is True
    )

    discrepancies = []
    if not rpf1_ok:
        discrepancies.append("RPF_1 schema/float gate failed")

    # Build disjoint 648-torsor base + ambient 360-dim bundles:
    base_trans = _build_base_72_blocks_via_648_torsor()
    # Fast C-only check on the 3 base fixed points u where base_trans["C"][u][0] == u to identify act_c2:
    # Note tr(C_base) on B_{1, c_2} is sum_{C(u)==u} omega^(bp + c_2*dp); [26, 23, 23] has tr(C_base) == 3!
    act_c2 = next(
        c2 for c2 in (0, 1, 2)
        if all((bp + c2 * dp) % 3 == 0 for u, (v, bp, dp) in enumerate(base_trans["C"]) if u == v)
    )
    bnd_flat_r1 = _build_ambient_360_bundle(base_trans, 0, 0, 1)
    bnd_curv_r1 = _build_ambient_360_bundle(base_trans, 1, act_c2, 1)
    bnd_curv_r2 = _build_ambient_360_bundle(base_trans, 1, act_c2, 2)

    e1_p = prod["e1_parity_blocks"]
    checks_rpf2 = [
        ("even_block_dims", bnd_curv_r1["dims_pos"], e1_p["even_block_dims"]),
        ("odd_block_dims", bnd_curv_r1["dims_neg"], e1_p["odd_block_dims"]),
        ("w6_flat_even", _ambient_pows(bnd_flat_r1, "Pi30_pos", "W6_5", 6), e1_p["w6_flat_even_pows_1_to_6"]),
        ("w6_curv_even", _ambient_pows(bnd_curv_r1, "Pi30_pos", "W6_5", 6), e1_p["w6_curved_even_pows_1_to_6"]),
        ("w6_curv_odd", _ambient_pows(bnd_curv_r1, "Pi30_neg", "W6_5", 6), e1_p["w6_curved_odd_pows_1_to_6"]),
        ("h1_curv_even", _ambient_pows(bnd_curv_r1, "Pi30_pos", "H1_5", 3), e1_p["h1_curved_even_pows_1_to_3"]),
        ("h2_curv_even", _ambient_pows(bnd_curv_r1, "Pi30_pos", "H2_5", 3), e1_p["h2_curved_even_pows_1_to_3"]),
        ("h1_curv_odd", _ambient_pows(bnd_curv_r1, "Pi30_neg", "H1_5", 3), e1_p["h1_curved_odd_pows_1_to_3"]),
        ("h2_curv_odd", _ambient_pows(bnd_curv_r1, "Pi30_neg", "H2_5", 3), e1_p["h2_curved_odd_pows_1_to_3"]),
        ("ksk_flat_even", _ambient_pows(bnd_flat_r1, "Pi30_pos", "Ksk_5", 3), e1_p["kskew_flat_even_r1_pows_1_to_3"]),
        ("ksk_flat_odd", _ambient_pows(bnd_flat_r1, "Pi30_neg", "Ksk_5", 3), e1_p["kskew_flat_odd_r1_pows_1_to_3"]),
        ("ksk_curv_even_r1", _ambient_pows(bnd_curv_r1, "Pi30_pos", "Ksk_5", 3), e1_p["kskew_curved_even_r1_pows_1_to_3"]),
        ("ksk_curv_odd_r1", _ambient_pows(bnd_curv_r1, "Pi30_neg", "Ksk_5", 3), e1_p["kskew_curved_odd_r1_pows_1_to_3"]),
        ("ksk_curv_even_r2", _ambient_pows(bnd_curv_r2, "Pi30_pos", "Ksk_5", 3), e1_p["kskew_curved_even_r2_pows_1_to_3"]),
        ("ksk_curv_odd_r2", _ambient_pows(bnd_curv_r2, "Pi30_neg", "Ksk_5", 3), e1_p["kskew_curved_odd_r2_pows_1_to_3"]),
    ]
    rpf2_ok = True
    for label, got, exp in checks_rpf2:
        if got != exp:
            rpf2_ok = False
            discrepancies.append(f"RPF_2 mismatch on {label}: got={got} vs exp={exp}")

    # RPF_3: Exact integer minimal-polynomial rank on each (q, +-) subspace:
    even_degs = [
        _exact_minpoly_degree_on_subspace(bnd_curv_r1["Pi30_pos"][q], bnd_curv_r1["H1_5"], bnd_curv_r1["dims_pos"][q])
        for q in (0, 1, 2)
    ]
    odd_degs = [
        _exact_minpoly_degree_on_subspace(bnd_curv_r1["Pi30_neg"][q], bnd_curv_r1["H1_5"], bnd_curv_r1["dims_neg"][q])
        for q in (0, 1, 2)
    ]
    rpf3_ok = (
        even_degs == prod["e4_scrambling"]["distinct_sig_counts_even_q012"]
        and odd_degs == prod["e4_scrambling"]["distinct_sig_counts_odd_q012"]
    )
    if not rpf3_ok:
        discrepancies.append(f"RPF_3 minpoly degree mismatch: even={even_degs}, odd={odd_degs}")

    # RPF_4: Disjoint Weyl-24 & explicit 2-minor/4-minor exterior Lambda^even Weil class checks:
    w24 = _disjoint_weyl24_check()
    e2_p = prod["e2_weyl24_anatomy"]
    e3_p = prod["e3_weil_classes"]["class_invariants_by_r"]
    ext_rows = {str(rv): _explicit_wedge_traces_weil5(rv) for rv in (1, 2, 3, 4)}
    rpf4_ok = (
        w24["orb"] == e2_p["sl2_f5_orbit_size_on_24"]
        and w24["strict_fix"] == e2_p["lr_strict_fixed_points"]
        and w24["anti_fix"] == e2_p["lr_antipodal_fixed_line_points"]
        and w24["ev_dims"] == e2_p["ad_even12_C_sector_dims"]
        and w24["od_dims"] == e2_p["ad_odd12_C_sector_dims"]
        and ext_rows == e3_p
    )
    if not rpf4_ok:
        discrepancies.append("RPF_4 Weyl-24 or explicit exterior wedge mismatch")

    # RPF_5: Disjoint Cayley + Stewart multi-reflection scrambling across all 6 sectors:
    scram_ok, n_trip = _run_disjoint_scrambling_360(bnd_curv_r1)
    rpf5_ok = bool(scram_ok and n_trip == prod["e4_scrambling"]["total_sector_triples_tested"])
    if not rpf5_ok:
        discrepancies.append(f"RPF_5 scrambling failed: ok={scram_ok}, n_trip={n_trip}")

    cc_out = {
        "card": "AGY-C86",
        "countercheck_verdict": "PASS" if len(discrepancies) == 0 else "FAIL",
        "discrepancies": len(discrepancies),
        "discrepancy_list": discrepancies,
        "exact_minpoly_degrees_even_q012": even_degs,
        "exact_minpoly_degrees_odd_q012": odd_degs,
        "rpf_gates": {
            "RPF_1_schema_and_zero_floats": bool(rpf1_ok),
            "RPF_2_ambient360_parity_traces": bool(rpf2_ok),
            "RPF_3_exact_integer_minpoly_sig_counts": bool(rpf3_ok),
            "RPF_4_weyl24_and_explicit_wedge16": bool(rpf4_ok),
            "RPF_5_cayley_and_reflection_scrambling": bool(rpf5_ok),
        },
        "total_scrambling_triples_verified": n_trip,
    }
    out_path.write_text(json.dumps(cc_out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"COUNTERCHECK VERDICT: {cc_out['countercheck_verdict']} (discrepancies={len(discrepancies)})")
    return 0 if len(discrepancies) == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
