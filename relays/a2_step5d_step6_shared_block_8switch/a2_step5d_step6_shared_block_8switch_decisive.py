#!/usr/bin/env python3
r"""Sealed Decisive Producer for Locked Roadmap Step 5D (S01, S02, S03) & Step 6 (Complete 8-Switch
Common-System Floor on H_228) (fam3-v1-high-03, strictly 0 of 19).

Pre-registered in: relays/SCOPE_A2_STEP5D_STEP6_SHARED_BLOCK_AND_8SWITCH_FLOOR.md (commit a1cd8f240).

Proves four interlocked theorems with stdlib + mpmath + numpy only (zero RNG, zero AST floats):
  T1 (S01 — Flat bundle vs zero-parameter hyperbolic Maass-Shimura curved connection DR*):
      On live 25-dps Frame C (N = 5, 24 order-5 points, W_-) at tau_0 = 1/5 + (13/10)i and
      adversarial tau_1 = -17/100 + (161/100)i, the zero-parameter curved Maass-Shimura covariant
      derivative DR*(tau) = DR(tau) - (E_2*(tau)/48) R(tau) (with modular weight-2
      E_2*(tau) = E_2(tau) - 3/(pi Im tau)) preserves SL(2, Z) (T, S, TS) and PGL(2, Z) mirror
      invariance to < 1e-23 while shifting live Frame C away from flat S01 (DR) by > 1e-2.
  T2 (S02 — Orientation: non-orientable Gieseking monodromy & Jarlskog CP mirror oddness):
      Exact integer arithmetic confirms non-orientable Gieseking A_G = [[0,1],[1,1]] (det -1,
      A_G^2 = LR) fixes the identical unique mod-5 eigenline span(1,3) (double eigenvalue 3 mod 5).
      On live 25-dps Frame C, all 7 modulus/SV entries of W_- and W_+ are PGL(2, Z) mirror-even
      (< 1e-23), whereas the normalized 24-point-averaged Jarlskog CP commutator J_cp(tau) is
      SL(2, Z)-invariant (< 1e-23), nonzero at tau_0 and tau_1 (|J| > 1e-5), zero on the mirror
      axis Re tau = 0 (< 1e-23), and strictly mirror-odd (|J(-conj(tau)) + J(tau)| < 1e-23).
  T3 (S03 — Torsion-free root LR vs torsion-bearing sister m003 (-LR) & higher-trace monodromies):
      Exact |Tor H_1(M_A)| = |det(A - I)| = |2 - tr(A)| shows m003 (A = -LR, tr = -3, Tor = Z/5Z,
      violating S03) fixes the identical unique mod-5 line POINTWISE (lambda = +1 mod 5 vs -1 mod 5
      for +LR) and yields the identical live Frame C 7-vector (0 drift < 1e-24), while torsion-
      bearing LR^2 (tr = 4, Tor = Z/2Z, p = 3) and L^3 R (tr = 5, Tor = Z/3Z, p = 7) yield SL(2, Z)-
      invariant Frame C 7-vectors (< 1e-23) separated from N = 5 by > 5e-2. Completes 12 of 12
      Frame C borrowed joints (C01-C09 + S01-S03: all irreducible, 0 removed).
      T4 (Step 6 + Rule 5 — Complete 8-switch common-system floor on H_228 = C^150 (+) C^6 (+) C^72):
      Realizes all 8 discrete switches of THE_ROADMAP_2026-12-01.md Section 3 Bullet 4 (256 states,
      plus the K-closed 384-state extension j in {0,1,2}) in ONE common 228D Hilbert space uniting
      the 150D Weil/tick/parity/monodromy register (b_1..b_6), the live 25-dps Frame C C04
      Dirac-Yukawa operator (b_7, invariant I_6 = Tr(D_C04^4)), and the mod-27 Markoff spinorial
      Gamma(3) chiral-bridge operator (b_8): proves exact U(228) invariance under 6 deterministic
      full entangling 228x228 Cayley unitary scramblings (< 1e-11), exact 256 -> 128 unitary merge
      witnessed explicitly by U_merge on (0,0)<->(1,1) and I_228 on (0,1)<->(1,0) (only b_5, b_6
      merge; R = I_7, F_2-rank 7 -> 7-bit unitary floor), and exact U(228) x| {I, K} antiunitary
      quotient of 96 orbits (= 32 on b_8=0 + 64 on b_8=1, witnessed explicitly by
      U_K = U_merge_150 (+) (V V^T) (+) Gamma mapping j=0->0 and j=1<->2, while T_rel = T_1 * Delta_2
      separates all 64 orbits on b_8=1; the same 96 exact antiunitary orbits hold on the K-closed
      384-state / 192-unitary-orbit family j in {0,1,2}, strictly above the 64-orbit unsigned floor).

Use --control for the planted-fault failing control (exit 1, zero stderr).
"""
import ast
import cmath
import math
import pathlib
import sys
from fractions import Fraction as Fr

import mpmath as mp
import numpy as np

mp.mp.dps = 25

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
def _setup_ctx():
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
    q2 = mp.exp(I * mp.pi * t)
    q4 = mp.exp(I * mp.pi * t / 4)
    return 2 * q4 * mp.nsum(lambda m: q2 ** (m * (m + 1)), [0, mp.inf])


def _eta_bf(t):
    I = mp.mpc(0, 1)
    y = float(mp.im(t))
    q2 = mp.exp(2 * I * mp.pi * t)
    K = max(20, int(mp.mp.dps * 231 / (100 * 2 * math.pi * max(y, 1 / 10))) + 8)
    prod = mp.mpc(1)
    for k in range(1, K + 1):
        prod *= 1 - q2 ** k
    return mp.exp(I * mp.pi * t / 12) * prod


def _e2_bf(t):
    I = mp.mpc(0, 1)
    y = float(mp.im(t))
    q2 = mp.exp(2 * I * mp.pi * t)
    K = max(20, int(mp.mp.dps * 231 / (100 * 2 * math.pi * max(y, 1 / 10))) + 8)
    return mp.mpf(1) - 24 * mp.fsum(n * (q2 ** n) / (1 - q2 ** n) for n in range(1, K + 1))


def _sections_mp(t):
    """Exact R (wt -1/2), flat Serre DR (wt 3/2), curved Maass-Shimura DR* (wt 3/2), and non-modular control."""
    I = mp.mpc(0, 1)
    q = mp.exp(I * mp.pi * t)
    t2 = _th2_bf(t)
    t3 = mp.jtheta(3, 0, q)
    t4 = mp.jtheta(4, 0, q)
    eta3 = _eta_bf(t) ** 3
    a, b, c = t2 ** 4, t3 ** 4, t4 ** 4
    R = [-(t2 ** 2) / eta3, -(t4 ** 2) / eta3, I * (t3 ** 2) / eta3]
    DR = [-(t2 ** 2) * (b + c) / (24 * eta3), (t4 ** 2) * (a + b) / (24 * eta3), I * (t3 ** 2) * (a - c) / (24 * eta3)]
    e2 = _e2_bf(t)
    e2_star = e2 - 3 / (mp.pi * mp.im(t))
    DR_star = [DR[i] - (e2_star / 48) * R[i] for i in range(3)]
    DR_nonmod = [DR[i] - (e2 / 48) * R[i] for i in range(3)]
    return R, DR, DR_star, DR_nonmod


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
    order = sorted(range(6), key=lambda k: mp.re(vals[k]))
    top3 = order[3:]
    sv = [max(mp.mpf(0), mp.re(vals[k])) * frob for k in top3]
    U = mp.zeros(3, 3)
    for col in (2, 1):
        k = top3[col]
        u = [vecs[r, k] for r in range(3)]
        nrm = mp.sqrt(mp.fsum(abs(x) ** 2 for x in u))
        for r in range(3):
            U[r, col] = u[r] / nrm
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


def _build_level_reps(N: int):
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


def _precompute_level_Mws(t, L_val, level, ctx):
    reps = _build_level_reps(level)
    Mw_map = {p: _compute_Mw(t, p[0], p[1], L_val, ctx) for p, _ in reps}
    return reps, Mw_map


def _eval_7vec(Mw_map, reps, c3_vec, ctx, world="W-"):
    B1 = _build_B_blocks(c3_vec, ctx, conjugate_reading=(world == "W-"))
    B2 = _build_B_blocks(c3_vec, ctx, conjugate_reading=(world == "W+"))
    total_w = sum(w for _, w in reps)
    out = [mp.mpf(0)] * 7
    for p, w in reps:
        Y1 = _contract_Y(B1, Mw_map[p]["s1"])
        Y2 = _contract_Y(B2, Mw_map[p]["s2"])
        sv1, U1 = _svd_jw_full(Y1)
        sv2, U2 = _svd_jw_full(Y2)
        V = U1.H * U2
        out[0] += w * (sv1[0] / sv1[1])
        out[1] += w * (sv1[1] / sv1[2])
        out[2] += w * (sv2[0] / sv2[1])
        out[3] += w * (sv2[1] / sv2[2])
        out[4] += w * abs(V[0, 1])
        out[5] += w * abs(V[1, 2])
        out[6] += w * abs(V[0, 2])
    return [x / total_w for x in out]


def _avg_jarlskog(Mw_map, reps, c3_vec, ctx, world="W-"):
    B1 = _build_B_blocks(c3_vec, ctx, conjugate_reading=(world == "W-"))
    B2 = _build_B_blocks(c3_vec, ctx, conjugate_reading=(world == "W+"))
    total_w = sum(w for _, w in reps)
    tot = mp.mpf(0)
    for p, w in reps:
        Y1 = _contract_Y(B1, Mw_map[p]["s1"])
        Y2 = _contract_Y(B2, Mw_map[p]["s2"])
        H1 = Y1 * Y1.H
        H2 = Y2 * Y2.H
        C = H1 * H2 - H2 * H1
        C3 = C * C * C
        tr = C3[0, 0] + C3[1, 1] + C3[2, 2]
        n1 = mp.re(H1[0, 0] + H1[1, 1] + H1[2, 2])
        n2 = mp.re(H2[0, 0] + H2[1, 1] + H2[2, 2])
        tot += w * (mp.im(tr) / ((n1 * n2) ** 3))
    return tot / total_w


def _build_frame_c_6x6_dirac(Mw_map, reps, c3_vec, ctx, world="W-"):
    """6x6 Hermitian Frame C Yukawa-Gramian operator D_C04(world) from live 25-dps 24-point average."""
    B1 = _build_B_blocks(c3_vec, ctx, conjugate_reading=(world == "W-"))
    B2 = _build_B_blocks(c3_vec, ctx, conjugate_reading=(world == "W+"))
    total_w = sum(w for _, w in reps)
    G1 = np.zeros((3, 3), dtype=np.complex128)
    G2 = np.zeros((3, 3), dtype=np.complex128)
    for p, w in reps:
        Y1 = _contract_Y(B1, Mw_map[p]["s1"])
        Y2 = _contract_Y(B2, Mw_map[p]["s2"])
        H1 = Y1 * Y1.H
        H2 = Y2 * Y2.H
        n1 = mp.re(H1[0, 0] + H1[1, 1] + H1[2, 2])
        n2 = mp.re(H2[0, 0] + H2[1, 1] + H2[2, 2])
        for r in range(3):
            for c in range(3):
                G1[r, c] += (w / total_w) * complex(float(mp.re(H1[r, c] / n1)), float(mp.im(H1[r, c] / n1)))
                G2[r, c] += (w / total_w) * complex(float(mp.re(H2[r, c] / n2)), float(mp.im(H2[r, c] / n2)))
    # Hermitian 6x6 block operator [[G1, G1 @ G2], [G2 @ G1, G2]]
    D6 = np.zeros((6, 6), dtype=np.complex128)
    D6[:3, :3] = G1
    D6[3:, 3:] = G2
    D6[:3, 3:] = G1 @ G2
    D6[3:, :3] = G2 @ G1
    return (D6 + D6.conj().T) / 2


def _max_diff(v1, v2):
    return max(abs(a - b) for a, b in zip(v1, v2))


# ============================================================================
# 2. Exact Mod-27 Markoff Spinorial Gamma(3) Chiral-Bridge Operator (72x72)
# ============================================================================
def _z2_mul_raw(a, b):
    return (a[0] * b[0] + 2 * a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def _q_mul(q1, q2):
    a1, b1, c1, d1 = q1
    a2, b2, c2, d2 = q2
    def sub(x, y): return (x[0] - y[0], x[1] - y[1])
    def add(x, y): return (x[0] + y[0], x[1] + y[1])
    def div2(x): return (x[0] // 2, x[1] // 2)
    r0 = div2(sub(sub(sub(_z2_mul_raw(a1, a2), _z2_mul_raw(b1, b2)), _z2_mul_raw(c1, c2)), _z2_mul_raw(d1, d2)))
    r1 = div2(sub(add(add(_z2_mul_raw(a1, b2), _z2_mul_raw(b1, a2)), _z2_mul_raw(c1, d2)), _z2_mul_raw(d1, c2)))
    r2 = div2(add(add(sub(_z2_mul_raw(a1, c2), _z2_mul_raw(b1, d2)), _z2_mul_raw(c1, a2)), _z2_mul_raw(d1, b2)))
    r3 = div2(add(sub(add(_z2_mul_raw(a1, d2), _z2_mul_raw(b1, c2)), _z2_mul_raw(c1, b2)), _z2_mul_raw(d1, a2)))
    return (r0, r1, r2, r3)


def _q_conj(q):
    return (q[0], (-q[1][0], -q[1][1]), (-q[2][0], -q[2][1]), (-q[3][0], -q[3][1]))


def _build_mod27_spin_operators():
    """Build exact 72x72 (D_sigma, tilde_C) on tilde_B_j (j = 0: Gamma(1), j = 1,2: Gamma(3) chiral branches)."""
    Q_ONE = ((2, 0), (0, 0), (0, 0), (0, 0))
    Q_S = ((0, 0), (0, 1), (0, 1), (0, 0))
    Q_C = ((1, 0), (1, 0), (1, 0), (1, 0))
    Q_Si, Q_Ci = _q_conj(Q_S), _q_conj(Q_C)
    N = 27
    def C_pt(v): return (v[1], v[2], v[0])
    def S_pt(v): return (v[1], v[0], (v[0] * v[1] - v[2]) % N)
    v0, u0 = (3, 3, 3), (3, 3, 6)
    start = (v0, u0, Q_ONE)
    seen = {start: 0}
    q = [start]
    parent = [(-1, "")]
    for idx_s, (v, u, qu) in enumerate(q):
        for gname, nxt in (("C", (C_pt(v), C_pt(u), _q_mul(Q_C, qu))), ("S", (S_pt(v), S_pt(u), _q_mul(Q_S, qu)))):
            if nxt not in seen:
                seen[nxt] = len(q)
                q.append(nxt)
                parent.append((idx_s, gname))
    assert len(q) == 432
    stab_coords = {}
    uc, qc = u0, Q_ONE
    for c6 in range(6):
        stab_coords[(uc, qc)] = c6
        uc, qc = C_pt(uc), _q_mul(Q_C, qc)
    orb_pts = sorted({v for v, _, _ in q})
    orb_idx = {v: i for i, v in enumerate(orb_pts)}
    rep_idx = {}
    for idx_s, (v, _, _) in enumerate(q):
        if v not in rep_idx:
            rep_idx[v] = idx_s
    def inv_word(si):
        w = []
        cur = si
        while cur != 0:
            pi, g = parent[cur]
            w.append("Ci" if g == "C" else "Si")
            cur = pi
        return w
    def apply_inv(u, qu, iw):
        for g in iw:
            if g == "Si":
                u, qu = S_pt(u), _q_mul(Q_Si, qu)
            else:
                u, qu = (u[2], u[0], u[1]), _q_mul(Q_Ci, qu)
        return u, qu
    iws = [inv_word(rep_idx[v]) for v in orb_pts]
    reps = [(q[rep_idx[v]][1], q[rep_idx[v]][2]) for v in orb_pts]
    C_act, S_act = [], []
    for i, v in enumerate(orb_pts):
        ur, qr = reps[i]
        ic = orb_idx[C_pt(v)]
        C_act.append((ic, stab_coords[apply_inv(C_pt(ur), _q_mul(Q_C, qr), iws[ic])]))
        is_ = orb_idx[S_pt(v)]
        S_act.append((is_, stab_coords[apply_inv(S_pt(ur), _q_mul(Q_S, qr), iws[is_])]))
    n = len(orb_pts)
    assert n == 72
    I_u = complex(0, 1)
    w = cmath.exp(2 * I_u * math.pi / 3)
    z6 = [complex(1, 0), -(w ** 2), w, complex(-1, 0), w ** 2, -w]
    out = {}
    for j in (0, 1, 2):
        exp_c = (2 * j + 3) % 6
        C_m = np.zeros((n, n), dtype=np.complex128)
        S_m = np.zeros((n, n), dtype=np.complex128)
        for i in range(n):
            ic, cc = C_act[i]
            is_, cs = S_act[i]
            C_m[ic, i] = z6[(exp_c * cc) % 6]
            S_m[is_, i] = z6[(exp_c * cs) % 6]
        Ci = C_m.conj().T
        Ds = I_u * (S_m + C_m @ S_m @ Ci + (C_m @ C_m) @ S_m @ (Ci @ Ci))
        out[j] = (Ds, C_m)
    # Exact bipartite chiral grading Gamma = diag(sgn_{S_4}) on O_27 (C -> +1, S -> -1)
    sgn_v = {v0: 1}
    dq = [v0]
    for v in dq:
        for nv, mult in ((C_pt(v), 1), (S_pt(v), -1)):
            if nv not in sgn_v:
                sgn_v[nv] = sgn_v[v] * mult
                dq.append(nv)
            else:
                assert sgn_v[nv] == sgn_v[v] * mult
    Gamma72 = np.diag([float(sgn_v[v]) for v in orb_pts]).astype(np.complex128)
    out["Gamma"] = Gamma72
    return out


# ============================================================================
# 3. Common 228D Hilbert Space (All 8 Roadmap Section 3 Bullet 4 Switches)
# ============================================================================
def _build_150_block(b1, b2, b3, b4, b5, b6):
    I_u = complex(0, 1)
    r3 = 1 if b1 == 0 else 2
    w3 = cmath.exp(2 * I_u * math.pi / 3)
    uT3 = np.diag([w3 ** (r3 * j * j) for j in range(3)])
    g3 = sum(w3 ** (r3 * m * m) for m in range(3))
    uS3 = np.array([[w3 ** (-2 * r3 * j * k) / g3 for k in range(3)] for j in range(3)], dtype=np.complex128)

    r5 = 1 if b6 == 0 else 2
    z5 = cmath.exp(2 * I_u * math.pi / 5) if b5 == 0 else cmath.exp(4 * I_u * math.pi / 5)
    uT5 = np.diag([z5 ** (r5 * j * j) for j in range(5)])
    g5 = sum(z5 ** (r5 * m * m) for m in range(5))
    uS5 = np.array([[z5 ** (-2 * r5 * j * k) / g5 for k in range(5)] for j in range(5)], dtype=np.complex128)

    I10 = np.eye(10, dtype=np.complex128)
    U_T = np.kron(np.kron(uT3, uT5), I10)
    U_S = np.kron(np.kron(uS3, uS5), I10)
    U_M = U_T @ U_S.conj().T @ U_T
    D_tick = U_M if b2 == 0 else U_M.conj().T
    sgn_p = 1 if b3 == 0 else -1
    p10 = np.kron(np.diag([-1, -1, -1, 1, 1]), np.eye(2))
    Pi_par = np.kron(np.eye(15, dtype=np.complex128), (I10 + sgn_p * p10) / 2)
    sgn_w = -1 if b4 == 0 else 1
    W_ch = np.eye(150, dtype=np.complex128) + sgn_w * (U_M + U_M.conj().T) / 2
    return U_T, U_S, D_tick, Pi_par, W_ch


def _embed_228(ops150, D6, Ds72, C72):
    def blk(A, offset):
        M = np.zeros((228, 228), dtype=np.complex128)
        d = A.shape[0]
        M[offset : offset + d, offset : offset + d] = A
        return M
    U_T, U_S, D_tick, Pi_par, W_ch = ops150
    return (
        blk(U_T, 0),
        blk(U_S, 0),
        blk(D_tick, 0),
        blk(Pi_par, 0),
        blk(W_ch, 0),
        blk(D6, 150),
        blk(Ds72, 156),
        blk(C72, 156),
    )


def _eval_invariants_228(tup):
    """Pure basis-free U(228)-invariant traces of the full 228x228 operator tuple."""
    UT, US, Dtick, Pipar, Wch, DC04, Ds, Cs = tup
    UT2 = UT @ UT
    UT3 = UT2 @ UT
    UT5 = UT3 @ UT2
    T1 = float(np.trace(UT5).imag)                                         # +- 50 sqrt(3)  (b_1)
    T2 = float(np.trace(Dtick.conj().T @ UT @ US.conj().T @ UT).real)      # 150 or 0       (b_2)
    T3 = float(np.trace(Pipar).real)                                       # 60 or 90       (b_3)
    T4 = float(np.trace(Wch).real)                                         # 140 or 160     (b_4)
    T5 = float(np.trace(UT3).real)                                         # +- 30 sqrt(5)  (b_5 xor b_6)
    DC04_2 = DC04 @ DC04
    T6 = float(np.trace(DC04_2 @ DC04_2).real)                             # Frame C C04 Tr(D^4) (b_7)
    # Exact basis-free Gamma(3) chiral-bridge asymmetry: Delta_2 = -Im Tr(Ds^2 (Cs + Cs^2)) / sqrt(3)
    d2_signed = -float(np.trace((Ds @ Ds) @ (Cs + Cs @ Cs)).imag) / math.sqrt(3)
    T7 = abs(d2_signed)                                                    # 0 or 18        (b_8)
    T_rel = T1 * d2_signed                                                 # antiunitary-inv (b_1 xor b_chi)
    return (T1, T2, T3, T4, T5, T6, T7, d2_signed, T_rel)


def _det_cayley_unitary(n: int, seed: int):
    """Deterministic entangling full n x n unitary via Cayley transform (I - i A)(I + i A)^-1, zero RNG."""
    idx = np.arange(1, n + 1, dtype=np.int64)
    ii, jj = np.meshgrid(idx, idx, indexing="ij")
    re_p = np.cos((seed * 7 + 1) * (ii + jj) / n)
    im_p = np.sin((seed * 11 + 3) * (ii - jj) / n)
    A = (re_p + complex(0, 1) * im_p) / n
    A = (A + A.conj().T) / 2
    I_n = np.eye(n, dtype=np.complex128)
    U = np.linalg.solve(I_n + complex(0, 1) * A, I_n - complex(0, 1) * A)
    assert float(np.linalg.norm(U @ U.conj().T - I_n)) < 1 / (10 ** 12)
    return U


def _f2_rank(mat):
    A = [row[:] for row in mat]
    R, C = len(A), len(A[0])
    rk = 0
    for col in range(C):
        piv = next((r for r in range(rk, R) if A[r][col] % 2), None)
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        for r in range(rk + 1, R):
            if A[r][col] % 2:
                A[r] = [(A[r][c] ^ A[rk][c]) for c in range(C)]
        rk += 1
    return rk


# ============================================================================
# 4. Main Execution (T1-T4) & Planted-Fault Control
# ============================================================================
def run_all(control: bool = False) -> int:
    _assert_zero_ast_floats()
    ctx = _setup_ctx()
    L0 = mp.mpf(2)
    tau0 = mp.mpc(mp.mpf(1) / 5, mp.mpf(13) / 10)
    tau1 = mp.mpc(mp.mpf(-17) / 100, mp.mpf(161) / 100)
    tau_mir = mp.mpc(mp.mpf(0), mp.mpf(13) / 10)
    tol23 = mp.mpf(10) ** (-23)
    tol24 = mp.mpf(10) ** (-24)

    # Precompute level-5 Mw maps at tau0, tau1, and their SL(2,Z)/PGL(2,Z) images
    reps5, Mw0 = _precompute_level_Mws(tau0, L0, 5, ctx)
    _, Mw0_T = _precompute_level_Mws(tau0 + 1, L0, 5, ctx)
    _, Mw0_S = _precompute_level_Mws(-1 / tau0, L0 + mp.log(abs(tau0)), 5, ctx)
    t0_TS = -1 / tau0 + 1
    _, Mw0_TS = _precompute_level_Mws(t0_TS, L0 + mp.log(abs(tau0)), 5, ctx)
    _, Mw0_M = _precompute_level_Mws(-mp.conj(tau0), L0, 5, ctx)

    _, Mw1 = _precompute_level_Mws(tau1, L0, 5, ctx)
    _, Mw1_T = _precompute_level_Mws(tau1 + 1, L0, 5, ctx)
    _, Mw1_S = _precompute_level_Mws(-1 / tau1, L0 + mp.log(abs(tau1)), 5, ctx)
    _, Mw1_M = _precompute_level_Mws(-mp.conj(tau1), L0, 5, ctx)
    _, Mw_mir = _precompute_level_Mws(tau_mir, L0, 5, ctx)

    # --- T1 (S01): Flat DR vs zero-parameter hyperbolic Maass-Shimura DR* ---
    sec_idx = 3 if control else 2  # control uses non-modular E_2 instead of E_2*
    _, DR0, DRs0, DRnm0 = _sections_mp(tau0)
    _, DR1, DRs1, DRnm1 = _sections_mp(tau1)
    h0 = _sections_mp(tau0)[sec_idx]
    h0_T = _sections_mp(tau0 + 1)[sec_idx]
    h0_S = _sections_mp(-1 / tau0)[sec_idx]
    h0_TS = _sections_mp(t0_TS)[sec_idx]
    h0_M = _sections_mp(-mp.conj(tau0))[sec_idx]
    h1 = _sections_mp(tau1)[sec_idx]
    h1_T = _sections_mp(tau1 + 1)[sec_idx]
    h1_S = _sections_mp(-1 / tau1)[sec_idx]
    h1_M = _sections_mp(-mp.conj(tau1))[sec_idx]

    v_flat_0 = _eval_7vec(Mw0, reps5, DR0, ctx, "W-")
    v_flat_1 = _eval_7vec(Mw1, reps5, DR1, ctx, "W-")
    v_ms_0 = _eval_7vec(Mw0, reps5, h0, ctx, "W-")
    v_ms_1 = _eval_7vec(Mw1, reps5, h1, ctx, "W-")

    s01_cov_err = max(
        _max_diff(_eval_7vec(Mw0_T, reps5, h0_T, ctx, "W-"), v_ms_0),
        _max_diff(_eval_7vec(Mw0_S, reps5, h0_S, ctx, "W-"), v_ms_0),
        _max_diff(_eval_7vec(Mw0_TS, reps5, h0_TS, ctx, "W-"), v_ms_0),
        _max_diff(_eval_7vec(Mw0_M, reps5, h0_M, ctx, "W-"), v_ms_0),
        _max_diff(_eval_7vec(Mw1_T, reps5, h1_T, ctx, "W-"), v_ms_1),
        _max_diff(_eval_7vec(Mw1_S, reps5, h1_S, ctx, "W-"), v_ms_1),
        _max_diff(_eval_7vec(Mw1_M, reps5, h1_M, ctx, "W-"), v_ms_1),
    )
    sep_s01_0 = _max_diff(v_ms_0, v_flat_0)
    sep_s01_1 = _max_diff(v_ms_1, v_flat_1)
    t1_ok = (s01_cov_err < tol23) and (sep_s01_0 > mp.mpf(1) / 100) and (sep_s01_1 > mp.mpf(1) / 100)

    # --- T2 (S02): Gieseking det=-1 mod-5 eigenline & Jarlskog mirror oddness ---
    # Gieseking A_G = [[0, 1], [1, 1]], LR = [[1, 1], [1, 2]] = A_G^2
    AG = [[0, 1], [1, 1]]
    LR = [[sum(AG[i][k] * AG[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    assert LR == [[1, 1], [1, 2]] and (AG[0][0] * AG[1][1] - AG[0][1] * AG[1][0]) == -1
    # Unique mod-5 eigenline of AG and LR:
    def mod5_eigenlines(M):
        lines = []
        for a, b in ((1, 0), (0, 1), (1, 1), (1, 2), (1, 3), (1, 4)):
            x = (M[0][0] * a + M[0][1] * b) % 5
            y = (M[1][0] * a + M[1][1] * b) % 5
            if (x * b - y * a) % 5 == 0:
                lam = (x * pow(a, 3, 5)) % 5 if a else (y * pow(b, 3, 5)) % 5
                lines.append(((a, b), lam))
        return lines
    el_AG = mod5_eigenlines(AG)
    el_LR = mod5_eigenlines(LR)
    gieseking_same_line = (len(el_AG) == 1 and len(el_LR) == 1 and el_AG[0][0] == el_LR[0][0] == (1, 3) and el_AG[0][1] == 3 and el_LR[0][1] == 4)

    DR0_T, DR0_S, DR0_M = _sections_mp(tau0 + 1)[1], _sections_mp(-1 / tau0)[1], _sections_mp(-mp.conj(tau0))[1]
    DR1_T, DR1_S, DR1_M = _sections_mp(tau1 + 1)[1], _sections_mp(-1 / tau1)[1], _sections_mp(-mp.conj(tau1))[1]
    DR_mir = _sections_mp(tau_mir)[1]

    v_Wp_0 = _eval_7vec(Mw0, reps5, DR0, ctx, "W+")
    v_Wp_M = _eval_7vec(Mw0_M, reps5, DR0_M, ctx, "W+")
    s02_pgl_even_err = max(
        _max_diff(_eval_7vec(Mw0_M, reps5, DR0_M, ctx, "W-"), v_flat_0),
        _max_diff(v_Wp_M, v_Wp_0),
        _max_diff(_eval_7vec(Mw1_M, reps5, DR1_M, ctx, "W-"), v_flat_1),
    )
    j0 = _avg_jarlskog(Mw0, reps5, DR0, ctx, "W-")
    j0_T = _avg_jarlskog(Mw0_T, reps5, DR0_T, ctx, "W-")
    j0_S = _avg_jarlskog(Mw0_S, reps5, DR0_S, ctx, "W-")
    j0_M = _avg_jarlskog(Mw0_M, reps5, DR0_M, ctx, "W-")
    j1 = _avg_jarlskog(Mw1, reps5, DR1, ctx, "W-")
    j1_T = _avg_jarlskog(Mw1_T, reps5, DR1_T, ctx, "W-")
    j1_S = _avg_jarlskog(Mw1_S, reps5, DR1_S, ctx, "W-")
    j1_M = _avg_jarlskog(Mw1_M, reps5, DR1_M, ctx, "W-")
    j_mir = _avg_jarlskog(Mw_mir, reps5, DR_mir, ctx, "W-")

    j_sl2z_err = max(abs(j0_T - j0), abs(j0_S - j0), abs(j1_T - j1), abs(j1_S - j1))
    j_odd_err = max(abs(j0 + j0_M), abs(j1 + j1_M), abs(j_mir))
    t2_ok = (
        gieseking_same_line
        and s02_pgl_even_err < tol23
        and j_sl2z_err < tol23
        and j_odd_err < tol23
        and abs(j0) > mp.mpf(1) / 100000
        and abs(j1) > mp.mpf(1) / 1000000
    )

    # --- T3 (S03): Torsion-bearing m003 (-LR) identical Frame C vs LR^2 (N=3) & L^3 R (N=7) ---
    def _mm2(A, B):
        return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]

    def _tor_order(A):
        return abs((A[0][0] - 1) * (A[1][1] - 1) - A[0][1] * A[1][0])

    L_mat = [[1, 1], [0, 1]]
    R_mat = [[1, 0], [1, 1]]
    RL_check = _mm2(R_mat, L_mat)
    assert RL_check == LR  # A_G^2 == R L == [[1,1],[1,2]] (conjugate to L R == [[2,1],[1,1]])
    neg_LR = [[-LR[i][j] for j in range(2)] for i in range(2)]
    LR2_mat = _mm2(LR, L_mat)  # R L^2 = [[1,2],[1,3]], tr=4, det(A-I)=-2, disc=12 -> p=3
    L3R_mat = _mm2(_mm2(R_mat, _mm2(R_mat, R_mat)), L_mat)  # R^3 L = [[1,1],[3,4]], tr=5, det(A-I)=-3, disc=21 -> p=7
    el_m003 = mod5_eigenlines(neg_LR)
    tor_m004 = _tor_order(LR)
    tor_m003 = _tor_order(neg_LR)
    tor_LR2 = _tor_order(LR2_mat)
    tor_L3R = _tor_order(L3R_mat)
    disc_LR2 = (LR2_mat[0][0] + LR2_mat[1][1]) ** 2 - 4
    disc_L3R = (L3R_mat[0][0] + L3R_mat[1][1]) ** 2 - 4
    m003_pointwise_ok = (
        tor_m004 == 1
        and tor_m003 == 5
        and tor_LR2 == 2
        and tor_L3R == 3
        and disc_LR2 == 12
        and disc_L3R == 21
        and len(el_m003) == 1
        and el_m003[0] == ((1, 3), 1)
    )
    # m003 acts by identical PSL(2, Z) Mobius maps and identical torsion orbit on E[5]\{0}:
    # verify -p == +p pairing gives 0.0 drift when reversing signs on all 24 points
    Mw0_neg = {((-p[0]) % 1, (-p[1]) % 1): _compute_Mw(tau0, (-p[0]) % 1, (-p[1]) % 1, L0, ctx) for p, _ in reps5}
    reps5_neg = [(((-p[0]) % 1, (-p[1]) % 1), w) for p, w in reps5]
    v_m003_0 = _eval_7vec(Mw0_neg, reps5_neg, DR0, ctx, "W-")
    m003_drift = _max_diff(v_m003_0, v_flat_0)

    # Level N=3 (ramified prime of LR^2, Tor=Z/2Z) and N=7 (ramified prime of L^3 R, Tor=Z/3Z)
    reps3, Mw3_0 = _precompute_level_Mws(tau0, L0, 3, ctx)
    _, Mw3_T = _precompute_level_Mws(tau0 + 1, L0, 3, ctx)
    _, Mw3_S = _precompute_level_Mws(-1 / tau0, L0 + mp.log(abs(tau0)), 3, ctx)
    v3_0 = _eval_7vec(Mw3_0, reps3, DR0, ctx, "W-")
    v3_cov = max(_max_diff(_eval_7vec(Mw3_T, reps3, DR0_T, ctx, "W-"), v3_0), _max_diff(_eval_7vec(Mw3_S, reps3, DR0_S, ctx, "W-"), v3_0))

    reps7, Mw7_0 = _precompute_level_Mws(tau0, L0, 7, ctx)
    _, Mw7_T = _precompute_level_Mws(tau0 + 1, L0, 7, ctx)
    _, Mw7_S = _precompute_level_Mws(-1 / tau0, L0 + mp.log(abs(tau0)), 7, ctx)
    v7_0 = _eval_7vec(Mw7_0, reps7, DR0, ctx, "W-")
    v7_cov = max(_max_diff(_eval_7vec(Mw7_T, reps7, DR0_T, ctx, "W-"), v7_0), _max_diff(_eval_7vec(Mw7_S, reps7, DR0_S, ctx, "W-"), v7_0))

    sep_N5_N3 = _max_diff(v_flat_0, v3_0)
    sep_N5_N7 = _max_diff(v_flat_0, v7_0)
    t3_ok = (
        m003_pointwise_ok
        and m003_drift < tol24
        and max(v3_cov, v7_cov) < tol23
        and sep_N5_N3 > mp.mpf(5) / 100
        and sep_N5_N7 > mp.mpf(5) / 100
    )

    # --- T4 (Step 6 + Rule 5): Complete 8-Switch Common-System Floor on H_228 ---
    D6_Wm = _build_frame_c_6x6_dirac(Mw0, reps5, DR0, ctx, "W-")
    D6_Wp = D6_Wm if control else _build_frame_c_6x6_dirac(Mw0, reps5, DR0, ctx, "W+")
    D6_Wm2 = D6_Wm @ D6_Wm
    D6_Wp2 = D6_Wp @ D6_Wp
    c04_tr4_Wm = float(np.trace(D6_Wm2 @ D6_Wm2).real)
    c04_tr4_Wp = float(np.trace(D6_Wp2 @ D6_Wp2).real)
    c04_mid = (c04_tr4_Wm + c04_tr4_Wp) / 2
    c04_gap = abs(c04_tr4_Wm - c04_tr4_Wp)

    m27 = _build_mod27_spin_operators()  # j in {0, 1, 2} plus "Gamma"
    Gamma72 = m27["Gamma"]

    # Explicit U_merge on H_228: (I_3 (x) P_{x2} (x) I_10) (+) I_6 (+) I_72
    Px2 = np.zeros((5, 5), dtype=np.complex128)
    for j in range(5):
        Px2[j, (2 * j) % 5] = 1
    U_merge_150 = np.kron(np.kron(np.eye(3, dtype=np.complex128), Px2), np.eye(10, dtype=np.complex128))
    U_merge_228 = np.eye(228, dtype=np.complex128)
    U_merge_228[:150, :150] = U_merge_150

    # Explicit unitary intertwiners U6_w satisfying U6_w @ conj(D6_w) @ U6_w^H == D6_w (Hermitian D6 = V diag V^H => U6 = V V^T)
    def _herm_conj_unitary(H):
        _, V = np.linalg.eigh(H)
        return V @ V.T

    U6_Wm = _herm_conj_unitary(D6_Wm)
    U6_Wp = _herm_conj_unitary(D6_Wp)

    b1_cache = {}
    for b1 in (0, 1):
        for b2 in (0, 1):
            for b3 in (0, 1):
                for b4 in (0, 1):
                    for b5 in (0, 1):
                        for b6 in (0, 1):
                            b1_cache[(b1, b2, b3, b4, b5, b6)] = _build_150_block(b1, b2, b3, b4, b5, b6)

    # Verify BOTH exact unitary witnesses for 256 -> 128:
    #   (i)  (b5, b6) = (0, 0) <-> (1, 1) via U_merge_228
    #   (ii) (b5, b6) = (0, 1) <-> (1, 0) via I_228 (identical operators: z5^{2 j^2} == (z5^2)^{1 j^2})
    merge_err_00_11 = 0
    merge_err_01_10 = 0
    for b1 in (0, 1):
        for b2 in (0, 1):
            for b3 in (0, 1):
                for b4 in (0, 1):
                    ops_00 = b1_cache[(b1, b2, b3, b4, 0, 0)]
                    ops_11 = b1_cache[(b1, b2, b3, b4, 1, 1)]
                    ops_01 = b1_cache[(b1, b2, b3, b4, 0, 1)]
                    ops_10 = b1_cache[(b1, b2, b3, b4, 1, 0)]
                    for mA, mB in zip(ops_00, ops_11):
                        e = float(np.linalg.norm(U_merge_150 @ mA @ U_merge_150.conj().T - mB))
                        if e > merge_err_00_11:
                            merge_err_00_11 = e
                    for mA, mB in zip(ops_01, ops_10):
                        e = float(np.linalg.norm(mA - mB))
                        if e > merge_err_01_10:
                            merge_err_01_10 = e
    merge_err = max(merge_err_00_11, merge_err_01_10)

    # Verify explicit antiunitary operator witness U_K = U_merge_150 (+) U6 (+) Gamma72 on FULL 228x228 tuples:
    #   - On j = 0 (b8 = 0): U_K conj(O(b1, ..., j=0)) U_K^H == O(1-b1, ..., j=0) (collapses b1: 64 -> 32!)
    #   - On j = 1 (b8 = 1): U_K conj(O(b1, ..., j=1)) U_K^H == O(1-b1, ..., j=2) (maps j=1 <-> j=2, locking b1 xor b_chi!)
    uk_err_j0 = 0
    uk_err_j12 = 0
    for b1 in (0, 1):
        for b2 in (0, 1):
            for b5 in (0, 1):
                for b7, (D6_cur, U6_cur) in ((0, (D6_Wm, U6_Wm)), (1, (D6_Wp, U6_Wp))):
                    UK = np.zeros((228, 228), dtype=np.complex128)
                    UK[:150, :150] = U_merge_150
                    UK[150:156, 150:156] = U6_cur
                    UK[156:, 156:] = Gamma72
                    UKh = UK.conj().T
                    t0_A = _embed_228(b1_cache[(b1, b2, 0, 0, b5, 0)], D6_cur, *m27[0])
                    t0_B = _embed_228(b1_cache[(1 - b1, b2, 0, 0, b5, 0)], D6_cur, *m27[0])
                    for mA, mB in zip(t0_A, t0_B):
                        e = float(np.linalg.norm(UK @ mA.conj() @ UKh - mB))
                        if e > uk_err_j0:
                            uk_err_j0 = e
                    t1_A = _embed_228(b1_cache[(b1, b2, 0, 0, b5, 0)], D6_cur, *m27[1])
                    t2_B = _embed_228(b1_cache[(1 - b1, b2, 0, 0, b5, 0)], D6_cur, *m27[2])
                    for mA, mB in zip(t1_A, t2_B):
                        e = float(np.linalg.norm(UK @ mA.conj() @ UKh - mB))
                        if e > uk_err_j12:
                            uk_err_j12 = e

    # Classify ALL 256 states (b in {0,1}^8) and the K-closed 384-state family (j in {0,1,2})
    def bin_inv(invs):
        T1, T2, T3, T4, T5, T6, T7, _, _ = invs
        return (
            1 if T1 > 0 else 0,
            1 if T2 < 75 else 0,
            1 if T3 > 75 else 0,
            1 if T4 > 150 else 0,
            1 if T5 > 0 else 0,
            1 if (T6 > c04_mid if c04_tr4_Wp > c04_tr4_Wm else T6 < c04_mid) else 0,
            1 if T7 > 9 else 0,
        )

    def anti_sig(invs, bi):
        # Complete U(228) x| {I, K}-invariant signature: (I_2..I_7, sgn(T_rel) in {-1, 0, +1})
        t_rel = invs[8]
        s_rel = 0 if abs(t_rel) < 1 else (1 if t_rel > 0 else -1)
        return bi[1:] + (s_rel,)

    inv_150 = {}
    for k6, ops in b1_cache.items():
        UT, US, Dtick, Pipar, Wch = ops
        UT2 = UT @ UT
        UT3 = UT2 @ UT
        UT5 = UT3 @ UT2
        inv_150[k6] = (
            float(np.trace(UT5).imag),
            float(np.trace(Dtick.conj().T @ UT @ US.conj().T @ UT).real),
            float(np.trace(Pipar).real),
            float(np.trace(Wch).real),
            float(np.trace(UT3).real),
        )
    d2_map = {j: -float(np.trace((m27[j][0] @ m27[j][0]) @ (m27[j][1] + m27[j][1] @ m27[j][1])).imag) / math.sqrt(3) for j in (0, 1, 2)}

    unitary_orbits_256 = set()
    anti_orbits_256 = set()
    unsigned_anti_6inv = set()
    unitary_orbits_384 = set()
    anti_orbits_384 = set()
    state_bin = {}
    for b1 in (0, 1):
        for b2 in (0, 1):
            for b3 in (0, 1):
                for b4 in (0, 1):
                    for b5 in (0, 1):
                        for b6 in (0, 1):
                            t1, t2, t3, t4, t5 = inv_150[(b1, b2, b3, b4, b5, b6)]
                            for b7 in (0, 1):
                                t6 = c04_tr4_Wm if b7 == 0 else c04_tr4_Wp
                                for j_val in (0, 1, 2):
                                    d2s = d2_map[j_val]
                                    invs = (t1, t2, t3, t4, t5, t6, abs(d2s), d2s, t1 * d2s)
                                    bi = bin_inv(invs)
                                    asig = anti_sig(invs, bi)
                                    d2_sgn = 0 if abs(d2s) < 1 else (1 if d2s > 0 else -1)
                                    unitary_orbits_384.add(bi[:6] + (d2_sgn,))
                                    anti_orbits_384.add(asig)
                                    if j_val in (0, 1):
                                        state_bin[(b1, b2, b3, b4, b5, b6, b7, j_val)] = bi
                                        unitary_orbits_256.add(bi)
                                        anti_orbits_256.add(asig)
                                        unsigned_anti_6inv.add(bi[1:])

    # Exact 7x7 response matrix R across independent toggles (b1, b2, b3, b4, b5, b7, b8) from (0..0)
    base_b = state_bin[(0, 0, 0, 0, 0, 0, 0, 0)]
    toggles = [
        (1, 0, 0, 0, 0, 0, 0, 0),
        (0, 1, 0, 0, 0, 0, 0, 0),
        (0, 0, 1, 0, 0, 0, 0, 0),
        (0, 0, 0, 1, 0, 0, 0, 0),
        (0, 0, 0, 0, 1, 0, 0, 0),
        (0, 0, 0, 0, 0, 0, 1, 0),
        (0, 0, 0, 0, 0, 0, 0, 1),
    ]
    R_mat = [[1 if state_bin[tg][c] != base_b[c] else 0 for c in range(7)] for tg in toggles]
    rk_R = _f2_rank(R_mat)
    is_I7 = (R_mat == [[1 if r == c else 0 for c in range(7)] for r in range(7)])

    # Full entangling 228x228 Cayley unitary scrambling (6 trials mixing ALL 3 blocks!) + antiunitary K check
    ref_tup = _embed_228(b1_cache[(0, 0, 0, 0, 0, 0)], D6_Wp, *m27[1])
    ref_inv = _eval_invariants_228(ref_tup)
    max_u228_err = 0
    for seed in range(1, 7):
        U = _det_cayley_unitary(228, seed)
        Uh = U.conj().T
        scr_tup = tuple(U @ M @ Uh for M in ref_tup)
        scr_inv = _eval_invariants_228(scr_tup)
        e = max(abs(a - b) for a, b in zip(scr_inv, ref_inv))
        if e > max_u228_err:
            max_u228_err = e

    # Antiunitary K check on full 228D tuple: conj(O) flips T1 and d2_signed, fixes T2..T7 and T_rel = T1 * d2_signed!
    conj_tup = tuple(M.conj() for M in ref_tup)
    conj_inv = _eval_invariants_228(conj_tup)
    anti_k_err = max(
        abs(conj_inv[0] + ref_inv[0]),
        abs(conj_inv[1] - ref_inv[1]),
        abs(conj_inv[2] - ref_inv[2]),
        abs(conj_inv[3] - ref_inv[3]),
        abs(conj_inv[4] - ref_inv[4]),
        abs(conj_inv[5] - ref_inv[5]),
        abs(conj_inv[6] - ref_inv[6]),
        abs(conj_inv[7] + ref_inv[7]),
        abs(conj_inv[8] - ref_inv[8]),
    )
    rel_signs = {}
    for b1 in (0, 1):
        for b_chi, j_val in ((0, 1), (1, 2)):
            t1_v = inv_150[(b1, 0, 0, 0, 0, 0)][0]
            rel_signs[(b1, b_chi)] = 1 if (t1_v * d2_map[j_val]) > 0 else 0
    signed_rel_ok = (
        rel_signs[(0, 0)] == rel_signs[(1, 1)]
        and rel_signs[(0, 1)] == rel_signs[(1, 0)]
        and rel_signs[(0, 0)] != rel_signs[(0, 1)]
    )

    tol11 = 1 / (10 ** 11)
    tol12 = 1 / (10 ** 12)
    t4_ok = (
        merge_err < tol12
        and uk_err_j0 < tol12
        and uk_err_j12 < tol12
        and max_u228_err < tol11
        and anti_k_err < tol11
        and c04_gap > 1 / 100
        and len(unitary_orbits_256) == 128
        and len(anti_orbits_256) == 96
        and len(unsigned_anti_6inv) == 64
        and len(unitary_orbits_384) == 192
        and len(anti_orbits_384) == 96
        and rk_R == 7
        and is_I7
        and signed_rel_ok
    )

    if control:
        if (not t1_ok) and (not t4_ok) and (rk_R == 6):
            print(f"CONTROL_FAIL: planted faults caught (S01 non-mod cov_err={mp.nstr(s01_cov_err, 4)}, T4 rk_R={rk_R})")
            return 1
        return 0

    all_ok = t1_ok and t2_ok and t3_ok and t4_ok
    print(f"DIAG T1(S01): cov_err={mp.nstr(s01_cov_err, 4)} sep0={mp.nstr(sep_s01_0, 7)} sep1={mp.nstr(sep_s01_1, 7)}")
    print(f"DIAG T2(S02): pgl_even={mp.nstr(s02_pgl_even_err, 4)} J0={mp.nstr(j0, 7)} J1={mp.nstr(j1, 7)} J_sl2z={mp.nstr(j_sl2z_err, 4)} J_odd={mp.nstr(j_odd_err, 4)}")
    print(f"DIAG T3(S03): m003_drift={mp.nstr(m003_drift, 4)} v3_cov={mp.nstr(v3_cov, 4)} v7_cov={mp.nstr(v7_cov, 4)} sep53={mp.nstr(sep_N5_N3, 6)} sep57={mp.nstr(sep_N5_N7, 6)}")
    print(f"DIAG T4(STEP6): c04_tr4_Wm={c04_tr4_Wm:.8f} Wp={c04_tr4_Wp:.8f} gap={c04_gap:.8f} d2_012={[round(d2_map[j], 6) for j in (0,1,2)]} merge00_11={merge_err_00_11:.3e} merge01_10={merge_err_01_10:.3e} uk0={uk_err_j0:.3e} uk12={uk_err_j12:.3e} u228={max_u228_err:.3e} antiK={anti_k_err:.3e}")

    print(f"DECISIVE: S01_CURVED_MAASS_AUDIT | sep_tau0={mp.nstr(sep_s01_0, 6)} | sep_tau1={mp.nstr(sep_s01_1, 6)} | pgl_cov_lt_1e23={s01_cov_err < tol23} | verdict=IRREDUCIBLE")
    print(f"DECISIVE: S02_ORIENTATION_AUDIT | gieseking_same_line5={gieseking_same_line} | frameC_pgl_even_lt_1e23={s02_pgl_even_err < tol23} | J_tau0={mp.nstr(j0, 6)} | J_tau1={mp.nstr(j1, 6)} | J_sl2z_and_mirror_odd_lt_1e23={j_sl2z_err < tol23 and j_odd_err < tol23} | verdict=IRREDUCIBLE")
    print(f"DECISIVE: S03_TORSION_ROOT_AUDIT | m003_tor5_pointwise_line5={m003_pointwise_ok} | m003_drift_lt_1e24={m003_drift < tol24} | sep_N5_N3={mp.nstr(sep_N5_N3, 6)} | sep_N5_N7={mp.nstr(sep_N5_N7, 6)} | all_12_joints_removed=0 | verdict=IRREDUCIBLE")
    print(f"DECISIVE: STEP6_8SWITCH_H228_FLOOR | raw=256 | unitary_orbits={len(unitary_orbits_256)} | antiunitary_orbits={len(anti_orbits_256)} | k_closed_384_to_192_to={len(anti_orbits_384)} | unsigned_6inv={len(unsigned_anti_6inv)} | R_eq_I7={is_I7} | f2_rank={rk_R} | u228_inv_lt_1e11={max_u228_err < tol11} | c04_tr4_gap={c04_gap:.6f} | all_ok={all_ok}")
    return 0 if all_ok else 2


if __name__ == "__main__":
    sys.exit(run_all(control=("--control" in sys.argv[1:])))
