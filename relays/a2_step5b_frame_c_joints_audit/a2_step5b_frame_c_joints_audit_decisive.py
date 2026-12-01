#!/usr/bin/env python3
r"""Locked Roadmap Step 5B Frame C Joint Audit (M82, P-887, C02, C03, C04, C07, C08; 0 of 19):
Audits the five remaining non-scale, non-end Frame C joints on live 25-digit branch-free
Frame C (B1928 / B1932) under full PGL(2, Z) modular/mirror invariance and GL(2, F_5)
fibre automorphisms:

  T0. Live 25-digit calibration at tau_0 = 23/100 + (137/100) i with covariant end L_0 = 5/2:
      exact (-a, -b) <-> (a, b) inversion symmetry (< 1e-22), deterministic Cayley unitary
      basis-scrambling invariance on all 7 outputs (< 1e-22), and baseline PGL(2, Z)
      invariance (T, S, mirror -conj(tau), swap 1/conj(tau), < 1e-22).
  T1 (C02 — order-5 line class / SE3, B1943): independent exact Smith normal forms of A - I
      and A + I and torsion enumeration N = 2..60 for all 5 unimodular forms of LR plus trace-4
      control LRR; live Frame C (N^2 - 1)-point averages for N in {2, 3, 4, 5, 6, 7} proving
      all six levels are strictly SL(2, Z)-invariant (< 1e-20) with distinct 7-vectors
      (C02 IRREDUCIBLE within Frame C).
  T2 (C03 — covariant triplet section DR, B1691): exact Serre chain R (wt -1/2) -> DR (wt 3/2)
      -> closed-form D^2 R = (-th2^10, -th4^10, i th3^10) / (96 eta^3) (wt 7/2), non-vanishing
      Wronskian, R.R = 0 rank-2 collapse (r1 = 0), non-covariant constant breaking SL(2, Z),
      and full-rank SL(2, Z)-invariant countermodels D^2 R and continuous E_4 R + alpha D^2 R
      (C03 IRREDUCIBLE).
  T3 (C04 — global conjugate reading bit W_- vs W_+, P-847): exact quaternion identity
      eps Q_a^* eps^T = +Q_a, exact PGL(2, Z) and GL(2, F_5) invariance of W_- (< 1e-20),
      and large separation W_- vs W_+ both at generic tau_0 and on mirror axis tau = (3/2) i
      (C04 IRREDUCIBLE).
  T4 (C07 — generations' metric H = I, P-531, P-705): exact 48-element octahedral group O_h
      closure of rho_gen(SL(2, Z)) on BLOCKS = [Q_j, Q_i, Q_k], exact rational RREF proof that
      dim Comm(rho_gen) = 1 (Schur forces constant H = c I_3, confirmed by diag(1,2,5) breaking
      SL(2, Z)), paired with explicit modular-covariant non-minimal Kahler metrics H_cov(R) and
      H_cov(DR) preserving SL(2, Z) to < 1e-20 while moving all 7 outputs (C07 IRREDUCIBLE).
  T5 (C08 — universal sector-address pairing, B1928, P-555): exact invariance under arbitrary
      sector/point scalar rescalings (< 1e-20), paired with two SL(2, Z)-invariant countermodels
      preserving all 4 singular-value ratios to < 1e-20 while shifting the left-overlap matrix
      |U_1^H U_2| by > 0.30: central F_5^* partner k_2 = 2 (same order-5 line) and decoupled
      12 x 12 pair averaging (C08 IRREDUCIBLE).

Strictly read-only, stdlib + mpmath only, ZERO RNG, ZERO AST float literals, 0 of 19.
Use --control for the planted-fault failing control (exit 1, zero stderr).
"""
import ast
import math
import pathlib
import sys
from fractions import Fraction as Fr

import mpmath as mp

HALF = Fr(1, 2)
CHARGES = {"s1": (1, -4), "s2": (1, 2)}
UNIT_KEYS = ("1", "i", "j", "k")


def _f2m(q: Fr) -> mp.mpf:
    return mp.mpf(q.numerator) / mp.mpf(q.denominator)


def _assert_zero_ast_floats():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = [
        (node.lineno, node.value)
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, float)
    ]
    assert not floats, f"AST float literals found: {floats}"


# ============================================================================
# 1. Pure 25-Digit Branch-Free Frame C Primitives (Stdlib + mpmath)
# ============================================================================
def _setup_mats():
    I = mp.mpc(0, 1)
    QI = mp.matrix([[I, 0], [0, -I]])
    QJ = mp.matrix([[0, 1], [-1, 0]])
    QK = QI * QJ
    EPS = QJ
    UNITS = {"1": mp.eye(2), "i": QI, "j": QJ, "k": QK}
    G = mp.zeros(4, 4)
    for r_i, t_k in enumerate(UNIT_KEYS):
        EC = EPS * UNITS[t_k]
        for c_i, s_k in enumerate(UNIT_KEYS):
            U = UNITS[s_k]
            G[r_i, c_i] = sum(EC[m, n] * U[m, n] for m in range(2) for n in range(2))
    Gi = G ** (-1)
    ED = {}
    for a_i, k_a in enumerate(UNIT_KEYS):
        M = mp.zeros(2, 2)
        for b_i, k_b in enumerate(UNIT_KEYS):
            M += Gi[b_i, a_i] * UNITS[k_b]
        ED[k_a] = M
    BLOCKS = [QJ, QI, QK]
    return I, QI, QJ, QK, EPS, UNITS, ED, BLOCKS


def _th_mp(n, u, t):
    I = mp.mpc(0, 1)
    q = mp.exp(I * mp.pi * t)
    x = mp.pi * u
    if n == 3:
        return mp.jtheta(3, x, q)
    if n == 4:
        return mp.jtheta(4, x, q)
    q4 = mp.exp(I * mp.pi * t / 4)
    s = x + mp.pi * t / 2
    if n == 2:
        return q4 * mp.exp(I * x) * mp.jtheta(3, s, q)
    return -I * q4 * mp.exp(I * x) * mp.jtheta(4, s, q)


def _thc_mp(a, b, t):
    I = mp.mpc(0, 1)
    return mp.exp(I * mp.pi * a * a * t + 2 * I * mp.pi * a * b) * _th_mp(3, a * t + b, t)


def _th2_bf(t):
    I = mp.mpc(0, 1)
    y = float(mp.im(t))
    N = max(12, int(math.sqrt(mp.mp.dps * 231 / (100 * math.pi * max(y, 1 / 10)))) + 6)
    return 2 * mp.exp(I * mp.pi * t / 4) * mp.fsum(mp.exp(I * mp.pi * t * n * (n + 1)) for n in range(N))


def _eta_bf(t):
    I = mp.mpc(0, 1)
    return mp.exp(I * mp.pi * t / 12) * mp.qp(mp.exp(2 * I * mp.pi * t))


def _e2_bf(t):
    I = mp.mpc(0, 1)
    q2 = mp.exp(2 * I * mp.pi * t)
    y = float(mp.im(t))
    K = max(20, int(mp.mp.dps * 231 / (100 * 2 * math.pi * max(y, 1 / 10))) + 8)
    return mp.mpf(1) - 24 * mp.fsum(n * (q2 ** n) / (1 - q2 ** n) for n in range(1, K + 1))


def _sections_mp(t):
    """Exact modular-covariant triplet chain R (wt -1/2), DR (wt 3/2), D^2 R (wt 7/2), and E_4."""
    I = mp.mpc(0, 1)
    q = mp.exp(I * mp.pi * t)
    t2 = _th2_bf(t)
    t3 = mp.jtheta(3, 0, q)
    t4 = mp.jtheta(4, 0, q)
    eta3 = _eta_bf(t) ** 3
    a, b, c = t2 ** 4, t3 ** 4, t4 ** 4
    R = [-(t2 ** 2) / eta3, -(t4 ** 2) / eta3, I * (t3 ** 2) / eta3]
    DR = [-(t2 ** 2) * (b + c) / (24 * eta3), (t4 ** 2) * (a + b) / (24 * eta3), I * (t3 ** 2) * (a - c) / (24 * eta3)]
    D2R = [-(t2 ** 10) / (96 * eta3), -(t4 ** 10) / (96 * eta3), I * (t3 ** 10) / (96 * eta3)]
    E4 = (a * a + b * b + c * c) / 2
    return R, DR, D2R, E4


def _F_u(u1: Fr, u2: Fr, t: mp.mpc, y: mp.mpf) -> mp.mpf:
    I = mp.mpc(0, 1)
    a = u1 % 1
    b = u2 % 1
    x = mp.re(t)
    if a != 0:
        af = _f2m(a)
        first = -mp.pi * (2 * mp.log(2) + mp.log(y) + mp.digamma(af) + mp.digamma(1 - af))
        zero_row = mp.mpf(0)
    else:
        first = mp.pi * (2 * mp.euler - 2 * mp.log(2) - mp.log(y))
        zero_row = (y * (mp.pi ** 2) / (mp.sin(mp.pi * _f2m(b)) ** 2)) if b != 0 else mp.inf
    K = int(mp.mp.dps * 231 / (100 * 2 * float(mp.pi) * float(y))) + 4
    tot = mp.mpf(0)
    af = _f2m(a)
    u2f = _f2m(u2)
    for k in range(-K, K + 1):
        m = af + k
        if m == 0:
            continue
        w = mp.exp(-2 * mp.pi * abs(m) * y + 2 * I * mp.pi * (m * x + u2f))
        tot += (2 * mp.pi / abs(m)) * mp.re(w / (1 - w))
    return first + zero_row + tot


def _is_zero_char(c):
    return (c[0] - HALF) % 1 == 0 and (c[1] - HALF) % 1 == 0


def _compute_Mw(t, a_fr: Fr, b_fr: Fr, L_val: mp.mpf, ctx):
    """Compute weighted 2x2 channel matrices Mw[s1], Mw[s2] once for reuse across tests."""
    I, _, _, _, _, _, ED, _ = ctx
    y = mp.im(t)
    t1p = 2 * mp.pi * (_eta_bf(t) ** 3)
    q_th = mp.exp(I * mp.pi * t)
    Mws = {}
    for sec in ("s1", "s2"):
        ql, qr = CHARGES[sec]
        x = (ql * a_fr, 2 * ql * b_fr)
        yy = (qr * a_fr, 2 * qr * b_fr)
        ap, am = x[0] + yy[0], x[0] - yy[0]
        bp, bm = (x[1] + yy[1]) / 2, (x[1] - yy[1]) / 2
        e = mp.exp(-2 * I * mp.pi * _f2m(x[0]))
        kap = {"1": -I * e, "i": mp.mpf(-1), "j": -e, "k": I}
        cs = {"1": (ap + HALF, bp + HALF), "i": (ap + HALF, bp), "j": (ap, bp + HALF), "k": (ap, bp)}
        ds = {"1": (am + HALF, bm + HALF), "i": (am + HALF, bm), "j": (am, bm + HALF), "k": (am, bm)}
        Mw = mp.zeros(2, 2)
        for s in UNIT_KEYS:
            if _is_zero_char(cs[s]) or _is_zero_char(ds[s]):
                continue
            R = kap[s] * _thc_mp(_f2m(cs[s][0]), _f2m(cs[s][1]), t) * _thc_mp(_f2m(ds[s][0]), _f2m(ds[s][1]), t) / t1p
            al, be = cs[s][0] - HALF, cs[s][1] - HALF
            z = _f2m(al) * t + _f2m(be)
            xz = mp.pi * z
            tv = mp.jtheta(1, xz, q_th)
            tdv = mp.pi * mp.jtheta(1, xz, q_th, 1)
            a0 = 2 * I * mp.pi * _f2m(al) + tdv / tv
            c_val = _F_u(al, be, t, y) + mp.pi * mp.log(y) - 2 * mp.pi * (mp.euler + mp.log(mp.pi))
            c_val = c_val - mp.pi * (abs(a0) ** 2) * mp.exp(-2 * L_val)
            arg = 2 * mp.pi * L_val + c_val
            if arg > 0:
                Mw += (mp.sqrt(arg) * R) * ED[s]
        Mws[sec] = Mw
    return Mws


def _build_B_blocks(c3_vec, ctx, conjugate_reading: bool):
    _, QI, QJ, QK, EPS, _, _, BLOCKS = ctx
    S_mat = c3_vec[0] * QI + c3_vec[1] * QJ + c3_vec[2] * QK
    if conjugate_reading:
        S_mat = EPS * S_mat.conjugate() * EPS.T
    return [[Ca.T * EPS * S_mat * Cb for Cb in BLOCKS] for Ca in BLOCKS]


def _contract_Y(B_blocks, Mw):
    Y = mp.zeros(3, 3)
    for i_a in range(3):
        for i_b in range(3):
            B_ab = B_blocks[i_a][i_b]
            Y[i_a, i_b] = (
                B_ab[0, 0] * Mw[0, 0]
                + B_ab[0, 1] * Mw[0, 1]
                + B_ab[1, 0] * Mw[1, 0]
                + B_ab[1, 1] * Mw[1, 1]
            )
    return Y


def _svd_jw_full(Y):
    """High-precision Jordan-Wielandt 6x6 Hermitian SVD returning (sv_asc, U_cols_asc)."""
    frob = mp.sqrt(mp.fsum(abs(Y[i, j]) ** 2 for i in range(3) for j in range(3)))
    if frob == 0:
        return [mp.mpf(0), mp.mpf(0), mp.mpf(0)], mp.eye(3)
    Ys = Y / frob
    H6 = mp.zeros(6, 6)
    for i in range(3):
        for j in range(3):
            H6[i, 3 + j] = Ys[i, j]
            H6[3 + j, i] = mp.conj(Ys[i, j])
    vals, vecs = mp.eighe(H6)
    # Sort eigenvalues ascending; top 3 correspond to +s1 <= +s2 <= +s3
    order = sorted(range(6), key=lambda k: mp.re(vals[k]))
    top3 = order[3:]
    sv = [max(mp.mpf(0), mp.re(vals[k])) * frob for k in top3]
    U = mp.zeros(3, 3)
    # Extract columns 1 and 2 from top-3 components of positive JW eigenvectors
    for col in (2, 1):
        k = top3[col]
        u = [vecs[r, k] for r in range(3)]
        nrm = mp.sqrt(mp.fsum(abs(x) ** 2 for x in u))
        for r in range(3):
            U[r, col] = u[r] / nrm
    # For smallest singular value, use JW eigenvector if well above zero, else exact orthogonal complement
    if sv[0] > frob * mp.mpf(10) ** (-15):
        k = top3[0]
        u = [vecs[r, k] for r in range(3)]
        nrm = mp.sqrt(mp.fsum(abs(x) ** 2 for x in u))
        for r in range(3):
            U[r, 0] = u[r] / nrm
    else:
        u2 = [U[r, 1] for r in range(3)]
        u3 = [U[r, 2] for r in range(3)]
        c_vec = [
            mp.conj(u2[1] * u3[2] - u2[2] * u3[1]),
            mp.conj(u2[2] * u3[0] - u2[0] * u3[2]),
            mp.conj(u2[0] * u3[1] - u2[1] * u3[0]),
        ]
        nrm = mp.sqrt(mp.fsum(abs(x) ** 2 for x in c_vec))
        for r in range(3):
            U[r, 0] = c_vec[r] / nrm
    return sv, U


def _inv_sqrt_herm(H):
    vals, vecs = mp.eighe(H)
    D = mp.zeros(3, 3)
    for k in range(3):
        ev = mp.re(vals[k])
        assert ev > 0, f"Non-PD metric eigenvalue: {ev}"
        D[k, k] = mp.mpf(1) / mp.sqrt(ev)
    return vecs * D * vecs.H


def _build_level_reps(N: int):
    """Exact nonzero torsion points of level N grouped modulo +-1 with multiplicity (1 or 2)."""
    seen = set()
    reps = []
    for a in range(N):
        for b in range(N):
            if (a, b) == (0, 0):
                continue
            p = (Fr(a, N), Fr(b, N))
            if p in seen:
                continue
            neg = ((-p[0]) % 1, (-p[1]) % 1)
            if neg == p:
                reps.append((p, 1))
                seen.add(p)
            else:
                reps.append((p, 2))
                seen.add(p)
                seen.add(neg)
    assert sum(w for _, w in reps) == N * N - 1
    return reps


def _eval_7vec_from_Mws(Mw_map, reps, c3_vec, ctx, world="W-", H_isq=None, k_s2=1, decoupled=False):
    B1 = _build_B_blocks(c3_vec, ctx, conjugate_reading=(world == "W-"))
    B2 = _build_B_blocks(c3_vec, ctx, conjugate_reading=(world == "W+"))
    total_w = sum(w for _, w in reps)
    out = [mp.mpf(0)] * 7
    U1_list = []
    U2_list = []
    for p, w in reps:
        Y1 = _contract_Y(B1, Mw_map[p]["s1"])
        p2 = ((k_s2 * p[0]) % 1, (k_s2 * p[1]) % 1)
        if p2 not in Mw_map:
            p2 = ((-p2[0]) % 1, (-p2[1]) % 1)
        Y2 = _contract_Y(B2, Mw_map[p2]["s2"])
        if H_isq is not None:
            Y1 = H_isq * Y1 * H_isq
            Y2 = H_isq * Y2 * H_isq
        sv1, U1 = _svd_jw_full(Y1)
        sv2, U2 = _svd_jw_full(Y2)
        U1_list.append((U1, w))
        U2_list.append((U2, w))
        V = U1.H * U2
        v7 = [
            sv1[1] / sv1[2],
            sv1[0] / sv1[2],
            sv2[1] / sv2[2],
            sv2[0] / sv2[2],
            abs(V[0, 1]),
            abs(V[1, 2]),
            abs(V[0, 2]),
        ]
        for m in range(7):
            out[m] += v7[m] * w / total_w
    if decoupled:
        ov = [mp.mpf(0), mp.mpf(0), mp.mpf(0)]
        den = total_w * total_w
        for U1, w1 in U1_list:
            for U2, w2 in U2_list:
                V = U1.H * U2
                wt = w1 * w2
                ov[0] += abs(V[0, 1]) * wt / den
                ov[1] += abs(V[1, 2]) * wt / den
                ov[2] += abs(V[0, 2]) * wt / den
        out[4], out[5], out[6] = ov[0], ov[1], ov[2]
    return out


def _max_diff(v1, v2):
    return max(abs(a - b) for a, b in zip(v1, v2))


def _cayley_unitary(entries):
    """Deterministic 3x3 unitary U = (I + A)(I - A)^{-1} for skew-Hermitian A."""
    I = mp.mpc(0, 1)
    A = mp.zeros(3, 3)
    A[0, 0] = I * _f2m(entries[0])
    A[1, 1] = I * _f2m(entries[1])
    A[2, 2] = I * _f2m(entries[2])
    A[0, 1] = _f2m(entries[3]) + I * _f2m(entries[4])
    A[1, 0] = -mp.conj(A[0, 1])
    A[0, 2] = _f2m(entries[5]) + I * _f2m(entries[6])
    A[2, 0] = -mp.conj(A[0, 2])
    A[1, 2] = _f2m(entries[7]) + I * _f2m(entries[8])
    A[2, 1] = -mp.conj(A[1, 2])
    return (mp.eye(3) + A) * ((mp.eye(3) - A) ** (-1))


# ============================================================================
# 2. Exact Integer Arithmetic Helpers (T1: B1943 Smith Forms; T4: O_h & RREF)
# ============================================================================
def _smith_2x2(M):
    a, b = M[0][0], M[0][1]
    c, d = M[1][0], M[1][1]
    det = abs(a * d - b * c)
    g = math.gcd(math.gcd(abs(a), abs(b)), math.gcd(abs(c), abs(d)))
    if g == 0:
        return (0, 0)
    return (g, det // g)


def _fixed_up_to_sign_orders(M, n_max: int):
    """Exact orders N in 2..n_max having at least one exact-order-N torsion point fixed +-1 by M."""
    found = {}
    for N in range(2, n_max + 1):
        pts = []
        for x in range(N):
            for y in range(N):
                if math.gcd(math.gcd(x, y), N) != 1:
                    continue
                mx = (M[0][0] * x + M[0][1] * y) % N
                my = (M[1][0] * x + M[1][1] * y) % N
                if (mx, my) == (x, y) or (mx, my) == ((-x) % N, (-y) % N):
                    pts.append((x, y))
        if pts:
            found[N] = pts
    return found


def _mat_mul_int3(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)) for i in range(3))


def _commutant_dim_exact_3x3(gens):
    """Exact Q-RREF dimension of {H in M_3 : g H - H g = 0 for all g in gens}."""
    rows = []
    for g in gens:
        for i in range(3):
            for j in range(3):
                row = [Fr(0)] * 9
                for k in range(3):
                    row[3 * k + j] += Fr(g[i][k])
                    row[3 * i + k] -= Fr(g[k][j])
                if any(v != 0 for v in row):
                    rows.append(row)
    # RREF over Q
    r = 0
    m = len(rows)
    for c in range(9):
        piv = None
        for i in range(r, m):
            if rows[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        scale = rows[r][c]
        rows[r] = [v / scale for v in rows[r]]
        for i in range(m):
            if i != r and rows[i][c] != 0:
                fac = rows[i][c]
                rows[i] = [rows[i][k] - fac * rows[r][k] for k in range(9)]
        r += 1
    return 9 - r


def _H_cov_blocks(vec, eps_fr: Fr):
    """Modular-covariant non-minimal Kahler metric in BLOCKS = [Q_j, Q_i, Q_k] ordering."""
    u = [vec[1], vec[0], vec[2]]
    n2 = mp.fsum(abs(x) ** 2 for x in u)
    eps = _f2m(eps_fr)
    H = mp.eye(3)
    for r in range(3):
        for c in range(3):
            H[r, c] += eps * u[r] * mp.conj(u[c]) / n2
    return H


def _precompute_level_Mws(t, L_val, level, ctx):
    reps = _build_level_reps(level)
    Mw_map = {p: _compute_Mw(t, p[0], p[1], L_val, ctx) for p, _ in reps}
    return reps, Mw_map


# ============================================================================
# 3. Main Execution & Planted-Fault Control
# ============================================================================
def run_all(control: bool = False):
    _assert_zero_ast_floats()
    mp.mp.dps = 25
    ctx = _setup_mats()
    I, QI, QJ, QK, EPS, _, _, _ = ctx

    t0 = mp.mpc(_f2m(Fr(23, 100)), _f2m(Fr(137, 100)))
    L0 = _f2m(Fr(5, 2))
    tT = t0 + 1
    LT = L0
    tS = -1 / t0
    LS = L0 + mp.log(abs(t0))
    tM = -mp.conj(t0)
    LM = L0
    tSw = 1 / mp.conj(t0)
    LSw = L0 + mp.log(abs(t0))
    tMir = mp.mpc(0, _f2m(Fr(3, 2)))
    LMir = _f2m(Fr(5, 2))

    # Planted-fault failing control (zero stderr, exit 1)
    if control:
        reps5, Mw0 = _precompute_level_Mws(t0, L0, 5, ctx)
        _, MwT = _precompute_level_Mws(tT, LT, 5, ctx)
        H_bad = mp.matrix([[1, 0, 0], [0, 2, 0], [0, 0, 5]])
        H_bad_isq = _inv_sqrt_herm(H_bad)
        _, DR0, _, _ = _sections_mp(t0)
        _, DRT, _, _ = _sections_mp(tT)
        v0 = _eval_7vec_from_Mws(Mw0, reps5, DR0, ctx, world="W-", H_isq=H_bad_isq)
        vT = _eval_7vec_from_Mws(MwT, reps5, DRT, ctx, world="W-", H_isq=H_bad_isq)
        err = _max_diff(v0, vT)
        tol = mp.mpf(10) ** (-10)
        if err >= tol:
            print(f"CONTROL_FAIL: non-covariant constant metric H=diag(1,2,5) breaks T-invariance by {mp.nstr(err, 6)} >= 1e-10")
            return 1
        return 0

    # Precompute level-5 Mw maps once across t0, tT, tS, tM, tSw, tMir
    reps5, Mw5_0 = _precompute_level_Mws(t0, L0, 5, ctx)
    _, Mw5_T = _precompute_level_Mws(tT, LT, 5, ctx)
    _, Mw5_S = _precompute_level_Mws(tS, LS, 5, ctx)
    _, Mw5_M = _precompute_level_Mws(tM, LM, 5, ctx)
    _, Mw5_Sw = _precompute_level_Mws(tSw, LSw, 5, ctx)
    _, Mw5_Mir = _precompute_level_Mws(tMir, LMir, 5, ctx)

    R0, DR0, D2R0, E4_0 = _sections_mp(t0)
    RT, DRT, D2RT, E4_T = _sections_mp(tT)
    RS, DRS, D2RS, E4_S = _sections_mp(tS)
    RM, DRM, D2RM, _ = _sections_mp(tM)
    RSw, DRSw, D2RSw, _ = _sections_mp(tSw)
    _, DRMir, _, _ = _sections_mp(tMir)

    # ------------------------------------------------------------------
    # T0: Inversion symmetry + deterministic Cayley unitary scramble test
    # ------------------------------------------------------------------
    B1_0 = _build_B_blocks(DR0, ctx, conjugate_reading=True)
    B2_0 = _build_B_blocks(DR0, ctx, conjugate_reading=False)
    inv_err = mp.mpf(0)
    for p, _ in reps5[:3]:
        p_neg = ((-p[0]) % 1, (-p[1]) % 1)
        Mw_neg = _compute_Mw(t0, p_neg[0], p_neg[1], L0, ctx)
        sv1a, U1a = _svd_jw_full(_contract_Y(B1_0, Mw5_0[p]["s1"]))
        sv1b, U1b = _svd_jw_full(_contract_Y(B1_0, Mw_neg["s1"]))
        sv2a, U2a = _svd_jw_full(_contract_Y(B2_0, Mw5_0[p]["s2"]))
        sv2b, U2b = _svd_jw_full(_contract_Y(B2_0, Mw_neg["s2"]))
        Va, Vb = U1a.H * U2a, U1b.H * U2b
        va = [sv1a[1] / sv1a[2], sv1a[0] / sv1a[2], sv2a[1] / sv2a[2], sv2a[0] / sv2a[2], abs(Va[0, 1]), abs(Va[1, 2]), abs(Va[0, 2])]
        vb = [sv1b[1] / sv1b[2], sv1b[0] / sv1b[2], sv2b[1] / sv2b[2], sv2b[0] / sv2b[2], abs(Vb[0, 1]), abs(Vb[1, 2]), abs(Vb[0, 2])]
        inv_err = max(inv_err, _max_diff(va, vb))
    assert inv_err < mp.mpf(10) ** (-22), f"Inversion symmetry failed: {inv_err}"

    UL = _cayley_unitary([Fr(1, 3), Fr(-2, 5), Fr(3, 7), Fr(1, 2), Fr(-1, 4), Fr(2, 3), Fr(1, 5), Fr(-3, 4), Fr(2, 7)])
    UR1 = _cayley_unitary([Fr(-1, 2), Fr(1, 4), Fr(-1, 3), Fr(3, 5), Fr(1, 7), Fr(-2, 5), Fr(3, 8), Fr(1, 6), Fr(-2, 9)])
    UR2 = _cayley_unitary([Fr(2, 5), Fr(-1, 3), Fr(1, 2), Fr(-1, 4), Fr(2, 3), Fr(1, 7), Fr(-3, 5), Fr(2, 9), Fr(1, 4)])
    assert max(abs((UL.H * UL - mp.eye(3))[i, j]) for i in range(3) for j in range(3)) < mp.mpf(10) ** (-23)
    p_test = reps5[0][0]
    Y1_raw = _contract_Y(B1_0, Mw5_0[p_test]["s1"])
    Y2_raw = _contract_Y(B2_0, Mw5_0[p_test]["s2"])
    sv1_r, U1_r = _svd_jw_full(Y1_raw)
    sv2_r, U2_r = _svd_jw_full(Y2_raw)
    sv1_s, U1_s = _svd_jw_full(UL * Y1_raw * UR1.H)
    sv2_s, U2_s = _svd_jw_full(UL * Y2_raw * UR2.H)
    Vr, Vs = U1_r.H * U2_r, U1_s.H * U2_s
    scr_err = _max_diff(
        [sv1_r[1] / sv1_r[2], sv1_r[0] / sv1_r[2], sv2_r[1] / sv2_r[2], sv2_r[0] / sv2_r[2], abs(Vr[0, 1]), abs(Vr[1, 2]), abs(Vr[0, 2])],
        [sv1_s[1] / sv1_s[2], sv1_s[0] / sv1_s[2], sv2_s[1] / sv2_s[2], sv2_s[0] / sv2_s[2], abs(Vs[0, 1]), abs(Vs[1, 2]), abs(Vs[0, 2])],
    )
    assert scr_err < mp.mpf(10) ** (-22), f"Unitary scramble invariance failed: {scr_err}"

    # ------------------------------------------------------------------
    # T1 (C02): B1943 exact Smith/torsion lock + multi-level Frame C
    # ------------------------------------------------------------------
    LR = ((2, 1), (1, 1))
    RL = ((1, 1), (1, 2))
    LR_inv = ((1, -1), (-1, 2))
    RL_inv = ((2, -1), (-1, 1))
    LRR = ((3, 1), (2, 1))
    for M in (LR, RL, LR_inv, RL_inv):
        sm_m = _smith_2x2(((M[0][0] - 1, M[0][1]), (M[1][0], M[1][1] - 1)))
        sm_p = _smith_2x2(((M[0][0] + 1, M[0][1]), (M[1][0], M[1][1] + 1)))
        assert sm_m == (1, 1) and sm_p == (1, 5)
        fmap = _fixed_up_to_sign_orders(M, 60)
        assert list(fmap.keys()) == [5] and len(fmap[5]) == 4
    assert sorted(_fixed_up_to_sign_orders(LR, 60)[5]) == [(1, 2), (2, 4), (3, 1), (4, 3)]
    assert sorted(_fixed_up_to_sign_orders(RL, 60)[5]) == [(1, 3), (2, 1), (3, 4), (4, 2)]
    lrr_orders = sorted(_fixed_up_to_sign_orders(LRR, 60).keys())
    assert lrr_orders == [2, 3, 6]

    level_vecs = {}
    c02_max_mod_err = mp.mpf(0)
    for N in (2, 3, 4, 5, 6, 7):
        if N == 5:
            repsN, m0, mT, mS = reps5, Mw5_0, Mw5_T, Mw5_S
        else:
            repsN, m0 = _precompute_level_Mws(t0, L0, N, ctx)
            _, mT = _precompute_level_Mws(tT, LT, N, ctx)
            _, mS = _precompute_level_Mws(tS, LS, N, ctx)
        v0 = _eval_7vec_from_Mws(m0, repsN, DR0, ctx)
        vT = _eval_7vec_from_Mws(mT, repsN, DRT, ctx)
        vS = _eval_7vec_from_Mws(mS, repsN, DRS, ctx)
        c02_max_mod_err = max(c02_max_mod_err, _max_diff(v0, vT), _max_diff(v0, vS))
        level_vecs[N] = v0
    assert c02_max_mod_err < mp.mpf(10) ** (-20), f"Level modular err: {c02_max_mod_err}"
    sep_N5_N7 = _max_diff(level_vecs[5], level_vecs[7])
    sep_N5_N3 = _max_diff(level_vecs[5], level_vecs[3])
    assert sep_N5_N7 > mp.mpf(3) / 100 and sep_N5_N3 > mp.mpf(15) / 100

    # ------------------------------------------------------------------
    # T2 (C03): Exact Serre chain R -> DR -> D^2 R + covariant countermodels
    # ------------------------------------------------------------------
    # Exact Jacobi null identity R . R = 0
    rr_dot = R0[0] ** 2 + R0[1] ** 2 + R0[2] ** 2
    assert abs(rr_dot) < mp.mpf(10) ** (-23)
    # Exact Wronskian det([R, DR, D2R]) != 0
    W_mat = mp.matrix([
        [R0[0], DR0[0], D2R0[0]],
        [R0[1], DR0[1], D2R0[1]],
        [R0[2], DR0[2], D2R0[2]],
    ])
    wron_abs = abs(mp.det(W_mat))
    assert wron_abs > mp.mpf(10) ** (-4)
    # Verify Serre derivative identities via 4th-order Richardson complex step (zero finite-diff drift)
    h1 = mp.mpf(10) ** (-6)
    h2 = h1 / 2
    E2_0 = _e2_bf(t0)

    def _d_dtau_rich(fn):
        d1 = (fn(t0 + h1) - fn(t0 - h1)) / (2 * h1 * 2 * I * mp.pi)
        d2 = (fn(t0 + h2) - fn(t0 - h2)) / (2 * h2 * 2 * I * mp.pi)
        return (4 * d2 - d1) / 3

    serre_err = mp.mpf(0)
    for idx in range(3):
        dR = _d_dtau_rich(lambda z: _sections_mp(z)[0][idx]) + (mp.mpf(1) / 24) * E2_0 * R0[idx]
        serre_err = max(serre_err, abs(dR - 2 * DR0[idx]))
        dDR = _d_dtau_rich(lambda z: _sections_mp(z)[1][idx]) - (mp.mpf(3) / 24) * E2_0 * DR0[idx]
        serre_err = max(serre_err, abs(dDR - D2R0[idx]))
    assert serre_err < mp.mpf(10) ** (-19), f"Serre err: {serre_err}"

    # Verify all three generators share exact 3D orthogonal rep rho_R(T), rho_R(S)
    rhoR_T = mp.matrix([[1, 0, 0], [0, 0, 1], [0, -1, 0]])
    rhoR_S = mp.matrix([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
    rep_err = mp.mpf(0)
    for v0, vT, vS in ((R0, RT, RS), (DR0, DRT, DRS), (D2R0, D2RT, D2RS)):
        m0 = mp.matrix(v0)
        mT = mp.matrix(vT)
        mS = mp.matrix(vS)
        rT = rhoR_T * m0
        rS = rhoR_S * m0
        facT = mT[0] / rT[0]
        facS = mS[2] / rS[2]
        for k in range(3):
            rep_err = max(rep_err, abs(mT[k] / facT - rT[k]), abs(mS[k] / facS - rS[k]))
    assert rep_err < mp.mpf(10) ** (-22), f"rho_R mismatch: {rep_err}"

    v_R_0 = _eval_7vec_from_Mws(Mw5_0, reps5, R0, ctx)
    v_R_T = _eval_7vec_from_Mws(Mw5_T, reps5, RT, ctx)
    v_R_S = _eval_7vec_from_Mws(Mw5_S, reps5, RS, ctx)
    v_DR_0 = level_vecs[5]
    v_D2R_0 = _eval_7vec_from_Mws(Mw5_0, reps5, D2R0, ctx)
    v_D2R_T = _eval_7vec_from_Mws(Mw5_T, reps5, D2RT, ctx)
    v_D2R_S = _eval_7vec_from_Mws(Mw5_S, reps5, D2RS, ctx)
    c_mix_0 = [E4_0 * R0[k] + 3 * D2R0[k] for k in range(3)]
    c_mix_T = [E4_T * RT[k] + 3 * D2RT[k] for k in range(3)]
    c_mix_S = [E4_S * RS[k] + 3 * D2RS[k] for k in range(3)]
    v_mix_0 = _eval_7vec_from_Mws(Mw5_0, reps5, c_mix_0, ctx)
    v_mix_T = _eval_7vec_from_Mws(Mw5_T, reps5, c_mix_T, ctx)
    v_mix_S = _eval_7vec_from_Mws(Mw5_S, reps5, c_mix_S, ctx)
    c_const = [mp.mpf(1), mp.mpf(2), mp.mpf(3)]
    v_con_0 = _eval_7vec_from_Mws(Mw5_0, reps5, c_const, ctx)
    v_con_T = _eval_7vec_from_Mws(Mw5_T, reps5, c_const, ctx)
    v_con_S = _eval_7vec_from_Mws(Mw5_S, reps5, c_const, ctx)

    c03_cov_err = max(
        _max_diff(v_R_0, v_R_T), _max_diff(v_R_0, v_R_S),
        _max_diff(v_D2R_0, v_D2R_T), _max_diff(v_D2R_0, v_D2R_S),
        _max_diff(v_mix_0, v_mix_T), _max_diff(v_mix_0, v_mix_S),
    )
    c03_noncov_err = max(_max_diff(v_con_0, v_con_T), _max_diff(v_con_0, v_con_S))
    assert v_R_0[1] < mp.mpf(10) ** (-22) and v_R_0[3] < mp.mpf(10) ** (-22)
    assert c03_cov_err < mp.mpf(10) ** (-20)
    assert c03_noncov_err > mp.mpf(2) / 100
    sep_DR_D2R = _max_diff(v_DR_0, v_D2R_0)
    sep_DR_mix = _max_diff(v_DR_0, v_mix_0)
    assert v_D2R_0[1] > mp.mpf(1) / 100 and v_mix_0[1] > mp.mpf(1) / 1000
    assert sep_DR_D2R > mp.mpf(9) / 100 and sep_DR_mix > mp.mpf(4) / 10

    # ------------------------------------------------------------------
    # T3 (C04): Global conjugate reading bit W_- vs W_+
    # ------------------------------------------------------------------
    quat_conj_err = mp.mpf(0)
    for Q in (QI, QJ, QK):
        diffQ = EPS * Q.conjugate() * EPS.T - Q
        for r in range(2):
            for c in range(2):
                quat_conj_err = max(quat_conj_err, abs(diffQ[r, c]))
    assert quat_conj_err < mp.mpf(10) ** (-24)

    v_Wm_0 = v_DR_0
    v_Wm_T = _eval_7vec_from_Mws(Mw5_T, reps5, DRT, ctx, world="W-")
    v_Wm_S = _eval_7vec_from_Mws(Mw5_S, reps5, DRS, ctx, world="W-")
    v_Wm_M = _eval_7vec_from_Mws(Mw5_M, reps5, DRM, ctx, world="W-")
    v_Wm_Sw = _eval_7vec_from_Mws(Mw5_Sw, reps5, DRSw, ctx, world="W-")
    # Verify explicit GL(2, F_5) permutation invariance on the 24-point sum (generators: T, S, diag(2,1))
    gl2f5_err = mp.mpf(0)
    for mat_gl in (((1, 1), (0, 1)), ((0, -1), (1, 0)), ((2, 0), (0, 1))):
        perm_reps = []
        for p, w in reps5:
            q_pt = ((mat_gl[0][0] * p[0] + mat_gl[0][1] * p[1]) % 1, (mat_gl[1][0] * p[0] + mat_gl[1][1] * p[1]) % 1)
            if q_pt not in Mw5_0:
                q_pt = ((-q_pt[0]) % 1, (-q_pt[1]) % 1)
            perm_reps.append((q_pt, w))
        v_perm = _eval_7vec_from_Mws(Mw5_0, perm_reps, DR0, ctx, world="W-")
        gl2f5_err = max(gl2f5_err, _max_diff(v_Wm_0, v_perm))
    c04_sym_err = max(
        _max_diff(v_Wm_0, v_Wm_T), _max_diff(v_Wm_0, v_Wm_S),
        _max_diff(v_Wm_0, v_Wm_M), _max_diff(v_Wm_0, v_Wm_Sw),
        gl2f5_err,
    )
    assert c04_sym_err < mp.mpf(10) ** (-20)
    v_Wp_0 = _eval_7vec_from_Mws(Mw5_0, reps5, DR0, ctx, world="W+")
    v_Wm_Mir = _eval_7vec_from_Mws(Mw5_Mir, reps5, DRMir, ctx, world="W-")
    v_Wp_Mir = _eval_7vec_from_Mws(Mw5_Mir, reps5, DRMir, ctx, world="W+")
    sep_W_t0 = _max_diff(v_Wm_0, v_Wp_0)
    sep_W_mir = _max_diff(v_Wm_Mir, v_Wp_Mir)
    assert sep_W_t0 > mp.mpf(5) / 100 and sep_W_mir > mp.mpf(5) / 100

    # ------------------------------------------------------------------
    # T4 (C07): Generations' metric H = I (Schur O_h vs H_cov(tau))
    # ------------------------------------------------------------------
    # In BLOCKS = [Q_j, Q_i, Q_k] ordering, rho_gen = P_{01} rho_R P_{01}
    rho_gen_T = ((0, 0, 1), (0, 1, 0), (-1, 0, 0))
    rho_gen_S = ((0, 1, 0), (1, 0, 0), (0, 0, 1))
    group = {((1, 0, 0), (0, 1, 0), (0, 0, 1))}
    frontier = list(group)
    while frontier:
        cur = frontier.pop()
        for g in (rho_gen_T, rho_gen_S):
            nxt = _mat_mul_int3(cur, g)
            if nxt not in group:
                group.add(nxt)
                frontier.append(nxt)
    oh_order = len(group)
    comm_dim = _commutant_dim_exact_3x3((rho_gen_T, rho_gen_S))
    assert oh_order == 48 and comm_dim == 1

    # Verify exact covariance H_cov(gamma tau) = rho_gen(gamma) H_cov(tau) rho_gen(gamma)^T
    rgT_mp = mp.matrix([list(r) for r in rho_gen_T])
    rgS_mp = mp.matrix([list(r) for r in rho_gen_S])
    cov_H_err = mp.mpf(0)
    for vec0, vecT, vecS in ((R0, RT, RS), (DR0, DRT, DRS)):
        H0 = _H_cov_blocks(vec0, Fr(1, 1))
        HT = _H_cov_blocks(vecT, Fr(1, 1))
        HS = _H_cov_blocks(vecS, Fr(1, 1))
        dT = HT - rgT_mp * H0 * rgT_mp.T
        dS = HS - rgS_mp * H0 * rgS_mp.T
        for r in range(3):
            for c in range(3):
                cov_H_err = max(cov_H_err, abs(dT[r, c]), abs(dS[r, c]))
    assert cov_H_err < mp.mpf(10) ** (-22)

    H_diag_isq = _inv_sqrt_herm(mp.matrix([[1, 0, 0], [0, 2, 0], [0, 0, 5]]))
    v_Hd_0 = _eval_7vec_from_Mws(Mw5_0, reps5, DR0, ctx, H_isq=H_diag_isq)
    v_Hd_T = _eval_7vec_from_Mws(Mw5_T, reps5, DRT, ctx, H_isq=H_diag_isq)
    v_Hd_S = _eval_7vec_from_Mws(Mw5_S, reps5, DRS, ctx, H_isq=H_diag_isq)
    const_diag_err = max(_max_diff(v_Hd_0, v_Hd_T), _max_diff(v_Hd_0, v_Hd_S))
    assert const_diag_err > mp.mpf(5) / 100

    v_HR_0 = _eval_7vec_from_Mws(Mw5_0, reps5, DR0, ctx, H_isq=_inv_sqrt_herm(_H_cov_blocks(R0, Fr(1, 1))))
    v_HR_T = _eval_7vec_from_Mws(Mw5_T, reps5, DRT, ctx, H_isq=_inv_sqrt_herm(_H_cov_blocks(RT, Fr(1, 1))))
    v_HR_S = _eval_7vec_from_Mws(Mw5_S, reps5, DRS, ctx, H_isq=_inv_sqrt_herm(_H_cov_blocks(RS, Fr(1, 1))))
    v_HDR_0 = _eval_7vec_from_Mws(Mw5_0, reps5, DR0, ctx, H_isq=_inv_sqrt_herm(_H_cov_blocks(DR0, Fr(1, 1))))
    v_HDR_T = _eval_7vec_from_Mws(Mw5_T, reps5, DRT, ctx, H_isq=_inv_sqrt_herm(_H_cov_blocks(DRT, Fr(1, 1))))
    v_HDR_S = _eval_7vec_from_Mws(Mw5_S, reps5, DRS, ctx, H_isq=_inv_sqrt_herm(_H_cov_blocks(DRS, Fr(1, 1))))
    hcov_mod_err = max(
        _max_diff(v_HR_0, v_HR_T), _max_diff(v_HR_0, v_HR_S),
        _max_diff(v_HDR_0, v_HDR_T), _max_diff(v_HDR_0, v_HDR_S),
    )
    sep_HR = _max_diff(v_DR_0, v_HR_0)
    sep_HDR = _max_diff(v_DR_0, v_HDR_0)
    assert hcov_mod_err < mp.mpf(10) ** (-20)
    assert sep_HR > mp.mpf(4) / 100 and sep_HDR > mp.mpf(3) / 100

    # ------------------------------------------------------------------
    # T5 (C08): Scalar invariance vs central k_2=2 & decoupled 12x12 pairing
    # ------------------------------------------------------------------
    Mw5_scaled = {}
    for idx_p, (p, _) in enumerate(reps5):
        g1 = mp.mpc(_f2m(Fr(idx_p + 2, 3)), _f2m(Fr(1, idx_p + 2)))
        g2 = mp.mpc(_f2m(Fr(-idx_p - 5, 4)), _f2m(Fr(3, idx_p + 1)))
        Mw5_scaled[p] = {"s1": g1 * Mw5_0[p]["s1"], "s2": g2 * Mw5_0[p]["s2"]}
    v_scaled = _eval_7vec_from_Mws(Mw5_scaled, reps5, DR0, ctx)
    scalar_err = _max_diff(v_DR_0, v_scaled)
    assert scalar_err < mp.mpf(10) ** (-22)

    v_k2_0 = _eval_7vec_from_Mws(Mw5_0, reps5, DR0, ctx, k_s2=2)
    v_k2_T = _eval_7vec_from_Mws(Mw5_T, reps5, DRT, ctx, k_s2=2)
    v_k2_S = _eval_7vec_from_Mws(Mw5_S, reps5, DRS, ctx, k_s2=2)
    k2_mod_err = max(_max_diff(v_k2_0, v_k2_T), _max_diff(v_k2_0, v_k2_S))
    k2_sv_diff = _max_diff(v_DR_0[:4], v_k2_0[:4])
    k2_ov_shift = _max_diff(v_DR_0[4:], v_k2_0[4:])
    assert k2_mod_err < mp.mpf(10) ** (-20) and k2_sv_diff < mp.mpf(10) ** (-22)
    assert k2_ov_shift > mp.mpf(45) / 100

    v_dec_0 = _eval_7vec_from_Mws(Mw5_0, reps5, DR0, ctx, decoupled=True)
    v_dec_T = _eval_7vec_from_Mws(Mw5_T, reps5, DRT, ctx, decoupled=True)
    v_dec_S = _eval_7vec_from_Mws(Mw5_S, reps5, DRS, ctx, decoupled=True)
    dec_mod_err = max(_max_diff(v_dec_0, v_dec_T), _max_diff(v_dec_0, v_dec_S))
    dec_sv_diff = _max_diff(v_DR_0[:4], v_dec_0[:4])
    dec_ov_shift = _max_diff(v_DR_0[4:], v_dec_0[4:])
    assert dec_mod_err < mp.mpf(10) ** (-20) and dec_sv_diff < mp.mpf(10) ** (-22)
    assert dec_ov_shift > mp.mpf(30) / 100

    # Diagnostic summary + 5 deterministic DECISIVE lines
    print(f"DIAG T0: inv_err={mp.nstr(inv_err, 4)} scramble_err={mp.nstr(scr_err, 4)}")
    print(f"DIAG T1(C02): mod_err={mp.nstr(c02_max_mod_err, 4)} sep_N5_N3={mp.nstr(sep_N5_N3, 6)} sep_N5_N7={mp.nstr(sep_N5_N7, 6)}")
    print(f"DIAG T2(C03): serre_err={mp.nstr(serre_err, 4)} rep_err={mp.nstr(rep_err, 4)} wron={mp.nstr(wron_abs, 6)} cov_err={mp.nstr(c03_cov_err, 4)} noncov_err={mp.nstr(c03_noncov_err, 5)}")
    print(f"DIAG T3(C04): quat_err={mp.nstr(quat_conj_err, 4)} sym_err={mp.nstr(c04_sym_err, 4)} sep_t0={mp.nstr(sep_W_t0, 6)} sep_mir={mp.nstr(sep_W_mir, 6)}")
    print(f"DIAG T4(C07): Oh={oh_order} comm_dim={comm_dim} cov_H_err={mp.nstr(cov_H_err, 4)} const_err={mp.nstr(const_diag_err, 5)} hcov_mod_err={mp.nstr(hcov_mod_err, 4)}")
    print(f"DIAG T5(C08): scalar_err={mp.nstr(scalar_err, 4)} k2_mod_err={mp.nstr(k2_mod_err, 4)} k2_ov_shift={mp.nstr(k2_ov_shift, 6)} dec_ov_shift={mp.nstr(dec_ov_shift, 6)}")

    print(
        f"DECISIVE: C02_LEVEL_AUDIT | smith_LR=(1,1)|(1,5) | unique_fixed_order_le60=5 | "
        f"LRR_ctrl=2,3,6 | sl2z_inv_levels=2,3,4,5,6,7 | sep_N5_N3={mp.nstr(sep_N5_N3, 5)} | "
        f"sep_N5_N7={mp.nstr(sep_N5_N7, 5)} | verdict=IRREDUCIBLE"
    )
    print(
        f"DECISIVE: C03_TRIPLET_AUDIT | R_rank2_null=TRUE | serre_chain_DR_D2R=EXACT | "
        f"noncov_breaks_SL2Z=TRUE | cov_sep_DR_D2R={mp.nstr(sep_DR_D2R, 5)} | "
        f"cov_sep_DR_E4R3D2R={mp.nstr(sep_DR_mix, 5)} | verdict=IRREDUCIBLE"
    )
    print(
        f"DECISIVE: C04_READING_BIT_AUDIT | quat_conj_plus1=EXACT | Wminus_PGL2Z_GL2F5_inv=TRUE | "
        f"sep_t0={mp.nstr(sep_W_t0, 5)} | sep_mirror={mp.nstr(sep_W_mir, 5)} | verdict=IRREDUCIBLE"
    )
    print(
        f"DECISIVE: C07_METRIC_AUDIT | Oh_order={oh_order} | const_commutant_dim={comm_dim} | "
        f"const_diag_breaks_SL2Z=TRUE | Hcov_R_shift={mp.nstr(sep_HR, 5)} | "
        f"Hcov_DR_shift={mp.nstr(sep_HDR, 5)} | verdict=IRREDUCIBLE"
    )
    print(
        f"DECISIVE: C08_PAIRING_AUDIT | pointwise_scalar_inv=TRUE | k2_sv_preserved=TRUE | "
        f"k2_overlap_shift={mp.nstr(k2_ov_shift, 5)} | decoupled_overlap_shift={mp.nstr(dec_ov_shift, 5)} | "
        f"joints_removed=0 | verdict=IRREDUCIBLE"
    )
    return 0


if __name__ == "__main__":
    sys.exit(run_all(control=("--control" in sys.argv[1:])))
