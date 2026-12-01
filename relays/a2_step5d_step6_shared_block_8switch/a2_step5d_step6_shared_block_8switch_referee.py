#!/usr/bin/env python3
r"""Cold-Room Zero-Trust Referee for Locked Roadmap Step 5D (S01, S02, S03) & Step 6 (Complete
8-Switch Common-System Floor on H_228), strictly 0 of 19.

Independent verification of:
  relays/SCOPE_A2_STEP5D_STEP6_SHARED_BLOCK_AND_8SWITCH_FLOOR.md

Zero producer imports, zero RNG, zero AST float literals, stdlib + mpmath (30 dps) + numpy only.

Disjoint algorithm guarantees:
  1. Dedekind eta via Euler pentagonal number theorem (sum, NOT product loop).
  2. Jacobi theta_2, theta_3, theta_4, theta_char, and theta_1'/theta_1 via Jacobi triple product
     (NO mp.jtheta anywhere).
  3. Kronecker-Epstein lattice function F_u via 2D Ewald splitting with mp.e1 (NO 1D digamma sum).
  4. Curved Maass-Shimura derivative DR*(tau) = (1/2) * ((1/(2 pi i)) dR/dtau + R/(8 pi Im tau))
     and flat Serre derivative DR(tau) via Cauchy circle integration (NOT algebraic DR - (E2*/48) R
     shortcut), cross-checked against the algebraic formula to < 1e-22.
  5. 3x3 Yukawa SVDs via mp.svd_c (NO 6x6 Jordan-Wielandt eighe), plus deterministic unitary
     basis-scrambling invariance check (Y1 -> WL Y1 WR1^H, Y2 -> WL Y2 WR2^H).
  6. Mod-27 Markoff spinorial bundle operators (D_sigma, tilde_C) on tilde_B_0, tilde_B_1, tilde_B_2
     via explicit 2x2 complex SU(2) Pauli matrices for 2O (S2 = i(sx+sy)/sqrt(2),
     C2 = (I + i(sx+sy+sz))/2) and LIFO DFS (NO quaternion tuples, NO BFS).
  7. U(228) invariance via 4 disjoint deterministic QR / Householder full 228x228 unitary matrices
     (NO Cayley transform), plus explicit operator-level antiunitary U(228) x| {I, K} equivalence
     witnesses and exact orbit counting.
  8. Out-of-sample adversarial modulus tau_2 = 1/3 + (7/5) i tested for both T1 (S01) and T2 (S02).
"""
import ast
import cmath
import hashlib
import math
import pathlib
import sys
import time
from fractions import Fraction as Fr

import mpmath as mp
import numpy as np

mp.mp.dps = 30

HALF = Fr(1, 2)
CHARGES = {"s1": (1, -4), "s2": (1, 2)}
UNIT_KEYS = ("1", "i", "j", "k")


def _fr_to_mpf(q: Fr) -> mp.mpf:
    return mp.mpf(q.numerator) / mp.mpf(q.denominator)


def _assert_zero_ast_floats() -> None:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = [
        (node.lineno, node.value)
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, float)
    ]
    assert not floats, f"AST float literals found: {floats}"


# ============================================================================
# 1. Disjoint 30-dps Modular & Elliptic Primitives (NO mp.jtheta, NO prod(1-q^k))
# ============================================================================
def _euler_pentagonal_factor(t: mp.mpc) -> mp.mpc:
    """P(q_2) = sum_{n=-inf}^{inf} (-1)^n q_2^{n(3n-1)/2}, q_2 = exp(2 pi i t)."""
    I = mp.mpc(0, 1)
    q2 = mp.exp(2 * I * mp.pi * t)
    y = mp.im(t)
    # Truncation: 3 pi y n^2 > 96 => |q2|^(3 n^2 / 2) < exp(-96) ~ 2e-42
    N = int(mp.sqrt(96 / (3 * mp.pi * y))) + 4
    s = mp.mpc(1)
    for n in range(1, N + 1):
        sgn = -1 if (n % 2 == 1) else 1
        e1 = n * (3 * n - 1) // 2
        e2 = n * (3 * n + 1) // 2
        s += sgn * (q2 ** e1 + q2 ** e2)
    return s


def _eta_pentagonal(t: mp.mpc) -> mp.mpc:
    I = mp.mpc(0, 1)
    return mp.exp(I * mp.pi * t / 12) * _euler_pentagonal_factor(t)


def _theta234_jtp(t: mp.mpc):
    """theta_2(0,t), theta_3(0,t), theta_4(0,t) via Jacobi triple product + Euler pentagonal."""
    I = mp.mpc(0, 1)
    q = mp.exp(I * mp.pi * t)
    q2 = q * q
    y = mp.im(t)
    P = _euler_pentagonal_factor(t)
    N = int(96 / (2 * mp.pi * y)) + 5
    p2 = mp.mpc(1)
    p3 = mp.mpc(1)
    p4 = mp.mpc(1)
    qo = q
    qe = q2
    for _ in range(N):
        p3 *= (1 + qo) ** 2
        p4 *= (1 - qo) ** 2
        p2 *= (1 + qe) ** 2
        qo *= q2
        qe *= q2
    t2 = 2 * mp.exp(I * mp.pi * t / 4) * P * p2
    t3 = P * p3
    t4 = P * p4
    return t2, t3, t4, P * mp.exp(I * mp.pi * t / 12)


def _R_section(t: mp.mpc):
    I = mp.mpc(0, 1)
    t2, t3, t4, et = _theta234_jtp(t)
    e3 = et ** 3
    return [-(t2 ** 2) / e3, -(t4 ** 2) / e3, I * (t3 ** 2) / e3]


def _cauchy_deriv_vec(func, t: mp.mpc, M: int = 48):
    """Exact holomorphic derivative via M-point Cauchy circle integral."""
    I = mp.mpc(0, 1)
    r = min(mp.mpf(1) / 20, mp.im(t) / 6)
    acc = [mp.mpc(0), mp.mpc(0), mp.mpc(0)]
    for m in range(M):
        ang = 2 * mp.pi * m / M
        em = mp.exp(I * ang)
        em_inv = mp.exp(-I * ang)
        vals = func(t + r * em)
        for k in range(3):
            acc[k] += vals[k] * em_inv
    return [v / (M * r) for v in acc]


def _cauchy_deriv_scalar(func, t: mp.mpc, M: int = 48) -> mp.mpc:
    I = mp.mpc(0, 1)
    r = min(mp.mpf(1) / 20, mp.im(t) / 6)
    acc = mp.mpc(0)
    for m in range(M):
        ang = 2 * mp.pi * m / M
        acc += func(t + r * mp.exp(I * ang)) * mp.exp(-I * ang)
    return acc / (M * r)


def _sections_cauchy_and_check(t: mp.mpc):
    """Compute DR*(tau) directly from differential definition via Cauchy circle integration,
    plus DR(tau) from Cauchy integration of R' and eta'/eta, and cross-check both against
    the algebraic formulas.
    """
    I = mp.mpc(0, 1)
    R = _R_section(t)
    dR = _cauchy_deriv_vec(_R_section, t, M=48)
    # Direct differential definition of curved Maass-Shimura derivative DR*(tau):
    DR_star_cauchy = [
        (dR[k] / (2 * mp.pi * I) + R[k] / (8 * mp.pi * mp.im(t))) / 2
        for k in range(3)
    ]
    # Direct Cauchy-integral E_2(tau) = (12 / (pi i)) * (eta'(tau) / eta(tau))
    et = _eta_pentagonal(t)
    det = _cauchy_deriv_scalar(_eta_pentagonal, t, M=48)
    e2_cauchy = (12 / (mp.pi * I)) * det / et
    e2_star = e2_cauchy - 3 / (mp.pi * mp.im(t))
    DR_cauchy = [
        (dR[k] / (2 * mp.pi * I) + (e2_cauchy / 24) * R[k]) / 2
        for k in range(3)
    ]
    # Independent algebraic cross-check (NOT used as primary DR*):
    t2, t3, t4, et2 = _theta234_jtp(t)
    e3 = et2 ** 3
    a4, b4, c4 = t2 ** 4, t3 ** 4, t4 ** 4
    DR_alg = [
        -(t2 ** 2) * (b4 + c4) / (24 * e3),
        (t4 ** 2) * (a4 + b4) / (24 * e3),
        I * (t3 ** 2) * (a4 - c4) / (24 * e3),
    ]
    DR_star_alg = [DR_alg[k] - (e2_star / 48) * R[k] for k in range(3)]
    DR_nonmod = [DR_cauchy[k] - (e2_cauchy / 48) * R[k] for k in range(3)]
    err_DR_star = max(abs(DR_star_cauchy[k] - DR_star_alg[k]) for k in range(3))
    err_DR = max(abs(DR_cauchy[k] - DR_alg[k]) for k in range(3))
    err_jacobi = max(abs(b4 - a4 - c4), abs(t2 * t3 * t4 - 2 * e3))
    return R, DR_cauchy, DR_star_cauchy, DR_nonmod, err_DR_star, err_DR, err_jacobi


class _ModulusCache:
    """Per-modulus precomputed tables for disjoint JTP theta functions & 2D Ewald Green's function."""

    def __init__(self, t: mp.mpc):
        I = mp.mpc(0, 1)
        self.t = t
        self.x = mp.re(t)
        self.y = mp.im(t)
        self.q = mp.exp(I * mp.pi * t)
        self.q2 = self.q * self.q
        self.P = _euler_pentagonal_factor(t)
        self.eta = mp.exp(I * mp.pi * t / 12) * self.P
        self.t1p = 2 * mp.pi * (self.eta ** 3)
        N_jtp = int(96 / (2 * mp.pi * self.y)) + 5
        self.q_odd = []
        self.q_even = []
        qo = self.q
        qe = self.q2
        for _ in range(N_jtp):
            self.q_odd.append(qo)
            self.q_even.append(qe)
            qo *= self.q2
            qe *= self.q2
        # Precompute 2D Ewald dual-lattice weights E_1(pi |k t + l|^2 / y) for alpha = 1
        self.ewald_cut = mp.mpf(96)
        M_dual = int(mp.sqrt(self.ewald_cut / (mp.pi * self.y))) + 3
        R_l = int(mp.sqrt(self.ewald_cut * self.y / mp.pi)) + 3
        self.dual_terms = []
        for k in range(-M_dual, M_dual + 1):
            lc = int(mp.nint(-k * self.x))
            for l in range(lc - R_l, lc + R_l + 1):
                if k == 0 and l == 0:
                    continue
                w = k * t + l
                n2 = mp.re(w) ** 2 + mp.im(w) ** 2
                arg = mp.pi * n2 / self.y
                if arg < self.ewald_cut:
                    self.dual_terms.append((k, l, mp.e1(arg)))
        self.M_prim = M_dual
        self.R_prim = R_l
        self.ewald_const = mp.pi * (mp.log(mp.pi) + mp.euler)

    def thc_jtp(self, a_fr: Fr, b_fr: Fr) -> mp.mpc:
        """Exact theta[a; b](t) via Jacobi triple product after exact integer reduction of a."""
        I = mp.mpc(0, 1)
        a0_fr = a_fr - round(a_fr)
        a0 = _fr_to_mpf(a0_fr)
        b0 = _fr_to_mpf(b_fr)
        z = a0 * self.t + b0
        w = mp.exp(2 * I * mp.pi * z)
        wi = 1 / w
        prod = self.P
        for qo in self.q_odd:
            prod *= (1 + qo * w) * (1 + qo * wi)
        return mp.exp(I * mp.pi * a0 * a0 * self.t + 2 * I * mp.pi * a0 * b0) * prod

    def a0_jtp(self, al_fr: Fr, be_fr: Fr) -> mp.mpc:
        """2 i pi alpha + theta_1'(alpha t + beta)/theta_1(alpha t + beta) via log-diff of JTP."""
        I = mp.mpc(0, 1)
        al0 = _fr_to_mpf(al_fr - round(al_fr))
        be0 = _fr_to_mpf(be_fr - round(be_fr))
        z0 = al0 * self.t + be0
        c2 = mp.cos(2 * mp.pi * z0)
        s2 = mp.sin(2 * mp.pi * z0)
        acc = mp.mpc(0)
        for qn in self.q_even:
            acc += qn / (1 - 2 * qn * c2 + qn * qn)
        return 2 * I * mp.pi * al0 + mp.pi * (mp.cot(mp.pi * z0) + 4 * s2 * acc)

    def F_ewald(self, al_fr: Fr, be_fr: Fr) -> mp.mpf:
        """2D Ewald regularized Epstein-Kronecker sum F(al, be; t) with alpha = 1."""
        a = _fr_to_mpf(al_fr - round(al_fr))
        b = _fr_to_mpf(be_fr - round(be_fr))
        s1 = mp.mpf(0)
        for m in range(-self.M_prim, self.M_prim + 1):
            ma = m + a
            nc = int(mp.nint(-ma * self.x - b))
            for n in range(nc - self.R_prim, nc + self.R_prim + 1):
                z = ma * self.t + (n + b)
                n2 = mp.re(z) ** 2 + mp.im(z) ** 2
                arg = mp.pi * n2 / self.y
                if arg < self.ewald_cut:
                    s1 += (self.y / n2) * mp.exp(-arg)
        s2 = mp.mpf(0)
        for k, l, e1v in self.dual_terms:
            s2 += mp.cos(2 * mp.pi * (k * b - l * a)) * e1v
        return s1 + mp.pi * s2 + self.ewald_const


# ============================================================================
# 2. Disjoint Frame C Algebra & mp.svd_c Extraction
# ============================================================================
def _build_frame_c_basis():
    I = mp.mpc(0, 1)
    QI = mp.matrix([[I, 0], [0, -I]])
    QJ = mp.matrix([[0, 1], [-1, 0]])
    QK = QI * QJ
    EPS = QJ
    UNITS = {"1": mp.eye(2), "i": QI, "j": QJ, "k": QK}
    # Construct dual basis ED satisfying Tr_Frob(EPS * UNITS[t], ED[s]) = delta_{t, s}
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


def _is_zero_char(c) -> bool:
    return (c[0] - HALF) % 1 == 0 and (c[1] - HALF) % 1 == 0


def _compute_Mw_disjoint(cache: _ModulusCache, a_fr: Fr, b_fr: Fr, L_val: mp.mpf, ctx):
    I, _, _, _, _, _, ED, _ = ctx
    y = cache.y
    t1p = cache.t1p
    Mws = {}
    for sec in ("s1", "s2"):
        ql, qr = CHARGES[sec]
        x = (ql * a_fr, 2 * ql * b_fr)
        yy = (qr * a_fr, 2 * qr * b_fr)
        ap, am = x[0] + yy[0], x[0] - yy[0]
        bp, bm = (x[1] + yy[1]) / 2, (x[1] - yy[1]) / 2
        e = mp.exp(-2 * I * mp.pi * _fr_to_mpf(x[0]))
        kap = {"1": -I * e, "i": mp.mpf(-1), "j": -e, "k": I}
        cs = {"1": (ap + HALF, bp + HALF), "i": (ap + HALF, bp), "j": (ap, bp + HALF), "k": (ap, bp)}
        ds = {"1": (am + HALF, bm + HALF), "i": (am + HALF, bm), "j": (am, bm + HALF), "k": (am, bm)}
        Mw = mp.zeros(2, 2)
        for s in UNIT_KEYS:
            if _is_zero_char(cs[s]) or _is_zero_char(ds[s]):
                continue
            R = kap[s] * cache.thc_jtp(cs[s][0], cs[s][1]) * cache.thc_jtp(ds[s][0], ds[s][1]) / t1p
            al, be = cs[s][0] - HALF, cs[s][1] - HALF
            a0 = cache.a0_jtp(al, be)
            c_val = cache.F_ewald(al, be) + mp.pi * mp.log(y) - 2 * mp.pi * (mp.euler + mp.log(mp.pi))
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
    for ia in range(3):
        for ib in range(3):
            B_ab = B_blocks[ia][ib]
            Y[ia, ib] = (
                B_ab[0, 0] * Mw[0, 0]
                + B_ab[0, 1] * Mw[0, 1]
                + B_ab[1, 0] * Mw[1, 0]
                + B_ab[1, 1] * Mw[1, 1]
            )
    return Y


def _svd_mp_ascending(Y):
    """Disjoint SVD via mp.svd_c (NOT 6x6 Jordan-Wielandt eighe), sorted ascending."""
    frob = mp.sqrt(mp.fsum(abs(Y[i, j]) ** 2 for i in range(3) for j in range(3)))
    if frob == 0:
        return [mp.mpf(0), mp.mpf(0), mp.mpf(0)], mp.eye(3)
    U_desc, S_desc, _ = mp.svd_c(Y / frob)
    # mp.svd_c returns S in descending order; sort explicitly ascending
    order = sorted(range(3), key=lambda k: mp.re(S_desc[k]))
    sv = [mp.re(S_desc[k]) * frob for k in order]
    U = mp.zeros(3, 3)
    for col, k in enumerate(order):
        for r in range(3):
            U[r, col] = U_desc[r, k]
    return sv, U


def _all_level_points(N: int):
    """All N^2 - 1 nonzero torsion points (a/N, b/N) individually (no pre-pairing assumption)."""
    pts = []
    for a in range(N):
        for b in range(N):
            if (a, b) != (0, 0):
                pts.append((Fr(a, N), Fr(b, N)))
    assert len(pts) == N * N - 1
    return pts


def _paired_level_points(N: int):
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


def _precompute_Mws_paired(t: mp.mpc, L_val: mp.mpf, N: int, ctx):
    cache = _ModulusCache(t)
    reps = _paired_level_points(N)
    Mw_map = {p: _compute_Mw_disjoint(cache, p[0], p[1], L_val, ctx) for p, _ in reps}
    return reps, Mw_map


def _precompute_Mws_all(t: mp.mpc, L_val: mp.mpf, N: int, ctx):
    cache = _ModulusCache(t)
    pts = _all_level_points(N)
    Mw_map = {p: _compute_Mw_disjoint(cache, p[0], p[1], L_val, ctx) for p in pts}
    return [(p, 1) for p in pts], Mw_map


def _eval_7vec_disjoint(Mw_map, reps, c3_vec, ctx, world: str = "W-"):
    B1 = _build_B_blocks(c3_vec, ctx, conjugate_reading=(world == "W-"))
    B2 = _build_B_blocks(c3_vec, ctx, conjugate_reading=(world == "W+"))
    total_w = sum(w for _, w in reps)
    out = [mp.mpf(0)] * 7
    for p, w in reps:
        Y1 = _contract_Y(B1, Mw_map[p]["s1"])
        Y2 = _contract_Y(B2, Mw_map[p]["s2"])
        sv1, U1 = _svd_mp_ascending(Y1)
        sv2, U2 = _svd_mp_ascending(Y2)
        V = U1.H * U2
        out[0] += w * (sv1[0] / sv1[1])
        out[1] += w * (sv1[1] / sv1[2])
        out[2] += w * (sv2[0] / sv2[1])
        out[3] += w * (sv2[1] / sv2[2])
        out[4] += w * abs(V[0, 1])
        out[5] += w * abs(V[1, 2])
        out[6] += w * abs(V[0, 2])
    return [x / total_w for x in out]


def _eval_jarlskog_disjoint(Mw_map, reps, c3_vec, ctx, world: str = "W-"):
    B1 = _build_B_blocks(c3_vec, ctx, conjugate_reading=(world == "W-"))
    B2 = _build_B_blocks(c3_vec, ctx, conjugate_reading=(world == "W+"))
    total_w = sum(w for _, w in reps)
    tot = mp.mpf(0)
    max_re_c3 = mp.mpf(0)
    for p, w in reps:
        Y1 = _contract_Y(B1, Mw_map[p]["s1"])
        Y2 = _contract_Y(B2, Mw_map[p]["s2"])
        H1 = Y1 * Y1.H
        H2 = Y2 * Y2.H
        C = H1 * H2 - H2 * H1
        C3 = C * C * C
        tr = C3[0, 0] + C3[1, 1] + C3[2, 2]
        if abs(mp.re(tr)) > max_re_c3:
            max_re_c3 = abs(mp.re(tr))
        n1 = mp.re(H1[0, 0] + H1[1, 1] + H1[2, 2])
        n2 = mp.re(H2[0, 0] + H2[1, 1] + H2[2, 2])
        tot += w * (mp.im(tr) / ((n1 * n2) ** 3))
    return tot / total_w, max_re_c3


def _det_mp_unitary3(seed: int):
    """Deterministic 3x3 mpmath unitary via Gram-Schmidt QR (zero RNG) for Guardrail 3."""
    I = mp.mpc(0, 1)
    A = mp.zeros(3, 3)
    for r in range(3):
        for c in range(3):
            ang = mp.mpf(seed * 13 + 5 * r + 7 * c + 1) / mp.mpf(11)
            A[r, c] = mp.cos(ang) + I * mp.sin(ang * mp.mpf(3) / mp.mpf(2) + r)
    Q = mp.zeros(3, 3)
    for c in range(3):
        v = [A[r, c] for r in range(3)]
        for k in range(c):
            dot = mp.fsum(mp.conj(Q[r, k]) * v[r] for r in range(3))
            v = [v[r] - dot * Q[r, k] for r in range(3)]
        nrm = mp.sqrt(mp.fsum(abs(x) ** 2 for x in v))
        for r in range(3):
            Q[r, c] = v[r] / nrm
    return Q


def _check_frame_c_unitary_scrambling(Mw_map, reps, c3_vec, ctx):
    """Guardrail 3: Verify Frame C 7-vector and J_cp are invariant under Y_s -> WL Y_s WR_s^H."""
    WL = _det_mp_unitary3(17)
    WR1 = _det_mp_unitary3(29)
    WR2 = _det_mp_unitary3(43)
    # Check unitarity of WL, WR1, WR2
    I3 = mp.eye(3)
    u_err = max(
        max(abs((M * M.H - I3)[r, c]) for r in range(3) for c in range(3))
        for M in (WL, WR1, WR2)
    )
    B1 = _build_B_blocks(c3_vec, ctx, conjugate_reading=True)
    B2 = _build_B_blocks(c3_vec, ctx, conjugate_reading=False)
    total_w = sum(w for _, w in reps)
    v_ref = _eval_7vec_disjoint(Mw_map, reps, c3_vec, ctx, "W-")
    j_ref, _ = _eval_jarlskog_disjoint(Mw_map, reps, c3_vec, ctx, "W-")
    out = [mp.mpf(0)] * 7
    j_scr = mp.mpf(0)
    for p, w in reps:
        Y1 = WL * _contract_Y(B1, Mw_map[p]["s1"]) * WR1.H
        Y2 = WL * _contract_Y(B2, Mw_map[p]["s2"]) * WR2.H
        sv1, U1 = _svd_mp_ascending(Y1)
        sv2, U2 = _svd_mp_ascending(Y2)
        V = U1.H * U2
        out[0] += w * (sv1[0] / sv1[1])
        out[1] += w * (sv1[1] / sv1[2])
        out[2] += w * (sv2[0] / sv2[1])
        out[3] += w * (sv2[1] / sv2[2])
        out[4] += w * abs(V[0, 1])
        out[5] += w * abs(V[1, 2])
        out[6] += w * abs(V[0, 2])
        H1 = Y1 * Y1.H
        H2 = Y2 * Y2.H
        C = H1 * H2 - H2 * H1
        C3 = C * C * C
        tr = C3[0, 0] + C3[1, 1] + C3[2, 2]
        n1 = mp.re(H1[0, 0] + H1[1, 1] + H1[2, 2])
        n2 = mp.re(H2[0, 0] + H2[1, 1] + H2[2, 2])
        j_scr += w * (mp.im(tr) / ((n1 * n2) ** 3))
    v_scr = [x / total_w for x in out]
    j_scr = j_scr / total_w
    return u_err, max(abs(a - b) for a, b in zip(v_ref, v_scr)), abs(j_ref - j_scr)


def _build_frame_c_6x6_dirac(Mw_map, reps, c3_vec, ctx, world: str = "W-"):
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
    D6 = np.zeros((6, 6), dtype=np.complex128)
    D6[:3, :3] = G1
    D6[3:, 3:] = G2
    D6[:3, 3:] = G1 @ G2
    D6[3:, :3] = G2 @ G1
    assert float(np.linalg.norm(D6 - D6.conj().T)) < 1 / (10 ** 13)
    return (D6 + D6.conj().T) / 2


def _max_diff(v1, v2) -> mp.mpf:
    return max(abs(a - b) for a, b in zip(v1, v2))


# ============================================================================
# 3. Disjoint Mod-27 Spinorial Bundle via 2x2 SU(2) Pauli Matrices + LIFO DFS
# ============================================================================
def _build_mod27_su2_dfs():
    """Explicit 2x2 complex SU(2) Pauli matrix representation of 2O with LIFO DFS (NO quaternions, NO BFS)."""
    I_u = complex(0, 1)
    I2 = np.eye(2, dtype=np.complex128)
    sx = np.array([[0, 1], [1, 0]], dtype=np.complex128)
    sy = np.array([[0, -I_u], [I_u, 0]], dtype=np.complex128)
    sz = np.array([[1, 0], [0, -1]], dtype=np.complex128)
    S2 = I_u * (sx + sy) / math.sqrt(2)
    C2 = (I2 + I_u * (sx + sy + sz)) / 2
    S2i = S2.conj().T
    C2i = C2.conj().T

    # Directly verify 2O relations on explicit 2x2 SU(2) matrices:
    tol13 = 1 / (10 ** 13)
    assert float(np.linalg.norm(S2 @ S2 + I2)) < tol13
    assert float(np.linalg.norm(C2 @ C2 @ C2 + I2)) < tol13
    assert float(np.linalg.norm(np.linalg.matrix_power(S2 @ C2, 4) + I2)) < tol13
    assert abs(np.linalg.det(S2) - 1) < tol13 and abs(np.linalg.det(C2) - 1) < tol13

    scale = 10 ** 9

    def mkey(M):
        return tuple(
            (int(round(M[r, c].real * scale)), int(round(M[r, c].imag * scale)))
            for r in range(2)
            for c in range(2)
        )

    N = 27
    def C_pt(v): return (v[1], v[2], v[0])
    def Ci_pt(v): return (v[2], v[0], v[1])
    def S_pt(v): return (v[1], v[0], (v[0] * v[1] - v[2]) % N)

    v0, u0 = (3, 3, 3), (3, 3, 6)
    nodes = [(v0, u0, I2)]
    seen = {(v0, u0, mkey(I2)): 0}
    parent = [(-1, "")]
    stack = [0]  # LIFO stack (DFS, NOT BFS)
    while stack:
        idx = stack.pop()
        v, u, M = nodes[idx]
        for gname, nv, nu, nM in (
            ("S", S_pt(v), S_pt(u), S2 @ M),
            ("C", C_pt(v), C_pt(u), C2 @ M),
        ):
            nk = (nv, nu, mkey(nM))
            if nk not in seen:
                nid = len(nodes)
                seen[nk] = nid
                nodes.append((nv, nu, nM))
                parent.append((idx, gname))
                stack.append(nid)

    assert len(nodes) == 432
    # Check SU(2) subgroup cardinality == 48 (|2O|) and every matrix unitary with det 1
    su2_keys = {mkey(M) for _, _, M in nodes}
    assert len(su2_keys) == 48
    for _, _, M in nodes:
        assert float(np.linalg.norm(M @ M.conj().T - I2)) < 1 / (10 ** 11)
        assert abs(np.linalg.det(M) - 1) < 1 / (10 ** 11)

    stab_coords = {}
    uc, Mc = u0, I2
    for c6 in range(6):
        stab_coords[(uc, mkey(Mc))] = c6
        uc, Mc = C_pt(uc), C2 @ Mc
    assert len(stab_coords) == 6

    orb_pts = sorted({v for v, _, _ in nodes})
    assert len(orb_pts) == 72
    orb_idx = {v: i for i, v in enumerate(orb_pts)}
    rep_idx = {}
    for idx, (v, _, _) in enumerate(nodes):
        if v not in rep_idx:
            rep_idx[v] = idx

    def inv_word(si):
        w = []
        cur = si
        while cur != 0:
            pi, g = parent[cur]
            w.append(g)
            cur = pi
        return w

    def apply_inv(u, M, iw):
        for g in iw:
            if g == "S":
                u, M = S_pt(u), S2i @ M
            else:
                u, M = Ci_pt(u), C2i @ M
        return u, M

    iws = [inv_word(rep_idx[v]) for v in orb_pts]
    reps = [(nodes[rep_idx[v]][1], nodes[rep_idx[v]][2]) for v in orb_pts]
    C_act, S_act = [], []
    for i, v in enumerate(orb_pts):
        ur, Mr = reps[i]
        ic = orb_idx[C_pt(v)]
        uc2, Mc2 = apply_inv(C_pt(ur), C2 @ Mr, iws[ic])
        C_act.append((ic, stab_coords[(uc2, mkey(Mc2))]))
        is_ = orb_idx[S_pt(v)]
        us2, Ms2 = apply_inv(S_pt(ur), S2 @ Mr, iws[is_])
        S_act.append((is_, stab_coords[(us2, mkey(Ms2))]))

    n = len(orb_pts)
    w3 = cmath.exp(2 * I_u * math.pi / 3)
    z6 = [complex(1, 0), -(w3 ** 2), w3, complex(-1, 0), w3 ** 2, -w3]
    out = {}
    I72 = np.eye(n, dtype=np.complex128)
    for j in (0, 1, 2):
        exp_c = (2 * j + 3) % 6
        Cm = np.zeros((n, n), dtype=np.complex128)
        Sm = np.zeros((n, n), dtype=np.complex128)
        for i in range(n):
            ic, cc = C_act[i]
            is_, cs = S_act[i]
            Cm[ic, i] = z6[(exp_c * cc) % 6]
            Sm[is_, i] = z6[(exp_c * cs) % 6]
        Ci = Cm.conj().T
        Ds = I_u * (Sm + Cm @ Sm @ Ci + (Cm @ Cm) @ Sm @ (Ci @ Ci))
        assert float(np.linalg.norm(Ds - Ds.conj().T)) < 1 / (10 ** 12)
        assert float(np.linalg.norm(Ds @ Cm - Cm @ Ds)) < 1 / (10 ** 12)
        assert float(np.linalg.norm(Cm @ Cm @ Cm + I72)) < 1 / (10 ** 12)
        out[j] = (Ds, Cm)

    # Disjoint LIFO DFS bipartite chiral grading Gamma72 on O_27 (C -> +1, S -> -1)
    sgn_v = {v0: 1}
    g_stack = [v0]  # LIFO stack (NOT BFS)
    while g_stack:
        cur_v = g_stack.pop()
        for nv, mult in ((S_pt(cur_v), -1), (C_pt(cur_v), 1)):
            if nv not in sgn_v:
                sgn_v[nv] = sgn_v[cur_v] * mult
                g_stack.append(nv)
            else:
                assert sgn_v[nv] == sgn_v[cur_v] * mult
    assert len(sgn_v) == n
    Gamma72 = np.diag([float(sgn_v[v]) for v in orb_pts]).astype(np.complex128)
    assert float(np.linalg.norm(Gamma72 @ Gamma72 - I72)) < 1 / (10 ** 13)
    for j in (0, 1, 2):
        Ds, Cm = out[j]
        assert float(np.linalg.norm(Gamma72 @ Cm @ Gamma72 - Cm)) < 1 / (10 ** 12)
        assert float(np.linalg.norm(Gamma72 @ Ds @ Gamma72 + Ds)) < 1 / (10 ** 12)
    out["Gamma"] = Gamma72
    return out


# ============================================================================
# 4. Disjoint H_228 Construction, QR/Householder Unitary Scramblers & Exact Antiunitary Audit
# ============================================================================
def _build_150_block(b1: int, b2: int, b3: int, b4: int, b5: int, b6: int):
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
    def blk(A, off):
        M = np.zeros((228, 228), dtype=np.complex128)
        d = A.shape[0]
        M[off : off + d, off : off + d] = A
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


def _eval_invariants_228_full(tup):
    """Basis-free U(228)-invariant traces including BOTH Tr(D^2) and Scope Card's Tr(D^4)."""
    UT, US, Dtick, Pipar, Wch, DC04, Ds, Cs = tup
    UT2 = UT @ UT
    UT3 = UT2 @ UT
    UT5 = UT3 @ UT2
    T1 = float(np.trace(UT5).imag)
    T2 = float(np.trace(Dtick.conj().T @ UT @ US.conj().T @ UT).real)
    T3 = float(np.trace(Pipar).real)
    T4 = float(np.trace(Wch).real)
    T5 = float(np.trace(UT3).real)
    D2 = DC04 @ DC04
    T6_tr2 = float(np.trace(D2).real)
    T6_tr4 = float(np.trace(D2 @ D2).real)
    d2_signed = -float(np.trace((Ds @ Ds) @ (Cs + Cs @ Cs)).imag) / math.sqrt(3)
    T7 = abs(d2_signed)
    T_rel = T1 * d2_signed
    return (T1, T2, T3, T4, T5, T6_tr2, T6_tr4, T7, d2_signed, T_rel)


def _det_qr_householder_unitary(n: int, seed: int):
    """Disjoint full n x n entangling unitary via Householder QR + explicit Householder reflector
    (NO Cayley transform, zero RNG).
    """
    I_u = complex(0, 1)
    idx = np.arange(1, n + 1, dtype=np.float64)
    ii, jj = np.meshgrid(idx, idx, indexing="ij")
    # Distinct deterministic non-symmetric complex matrix with strong cross-block entries
    p1 = seed * 17 + 5
    p2 = seed * 23 + 7
    p3 = seed * 31 + 11
    A = (
        np.cos(p1 * ii * jj / (n + 3) + p2 * ii / n)
        + I_u * np.sin(p3 * (ii * ii - 2 * jj) / (n + 5) + seed * jj / n)
    )
    # Householder QR factorization
    Q, R = np.linalg.qr(A)
    # Fix phase diagonal from R and compose with an explicit deterministic Householder reflection
    diag_r = np.diag(R)
    phases = np.where(np.abs(diag_r) > 0, diag_r / np.abs(diag_r), 1 + 0 * I_u)
    Q = Q * phases[np.newaxis, :]
    v = np.cos((seed * 13 + 2) * idx / 7) + I_u * np.sin((seed * 19 + 4) * idx / 11)
    v = v / np.linalg.norm(v)
    H_ref = np.eye(n, dtype=np.complex128) - 2 * np.outer(v, v.conj())
    U = H_ref @ Q
    I_n = np.eye(n, dtype=np.complex128)
    assert float(np.linalg.norm(U @ U.conj().T - I_n)) < 1 / (10 ** 12)
    # Verify strong 3-block mixing across 150 / 6 / 72 partitions
    assert float(np.linalg.norm(U[:150, 150:156])) > 1
    assert float(np.linalg.norm(U[:150, 156:])) > 1
    assert float(np.linalg.norm(U[150:156, 156:])) > 1
    return U


def _simultaneous_basis_72(Ds, Cm):
    """Orthonormal simultaneous eigenbasis of commuting normal (Ds, Cm) ordered by (q, eig_Ds)."""
    I_u = complex(0, 1)
    w3 = cmath.exp(2 * I_u * math.pi / 3)
    A = -Cm  # (-Cm)^3 = +I, eigenvalues 1, w3, w3^2
    I72 = np.eye(72, dtype=np.complex128)
    cols = []
    dims = []
    specs = []
    for q in (0, 1, 2):
        Pq = (I72 + (w3 ** (-q)) * A + (w3 ** (-2 * q)) * (A @ A)) / 3
        Pq = (Pq + Pq.conj().T) / 2
        ev_p, vec_p = np.linalg.eigh(Pq)
        V = vec_p[:, ev_p > 1 / 2]
        Dq = V.conj().T @ Ds @ V
        Dq = (Dq + Dq.conj().T) / 2
        ev_d, vec_d = np.linalg.eigh(Dq)
        order = np.argsort(ev_d)
        cols.append(V @ vec_d[:, order])
        dims.append(V.shape[1])
        specs.append(ev_d[order])
    U_tot = np.hstack(cols)
    assert U_tot.shape == (72, 72)
    assert float(np.linalg.norm(U_tot @ U_tot.conj().T - I72)) < 1 / (10 ** 12)
    return U_tot, tuple(dims), specs


def _witness_unitary_72(Ds_src, Cm_src, Ds_dst, Cm_dst):
    """Explicit unitary U_72 witnessing U_72 (Ds_src, Cm_src) U_72^H == (Ds_dst, Cm_dst)."""
    Us, dims_s, specs_s = _simultaneous_basis_72(Ds_src, Cm_src)
    Ud, dims_d, specs_d = _simultaneous_basis_72(Ds_dst, Cm_dst)
    if dims_s != dims_d:
        return None, None
    U72 = Ud @ Us.conj().T
    err = max(
        float(np.linalg.norm(U72 @ Ds_src @ U72.conj().T - Ds_dst)),
        float(np.linalg.norm(U72 @ Cm_src @ U72.conj().T - Cm_dst)),
    )
    return U72, err


def _f2_rank(mat) -> int:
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
# 5. Exact Integer Matrix Utilities for T2 (Gieseking) & T3 (m003, LR^2, L^3 R)
# ============================================================================
def _mm2(A, B):
    return [
        [A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
        [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]],
    ]


def _det2(A) -> int:
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def _tr2(A) -> int:
    return A[0][0] + A[1][1]


def _modp_eigenlines(M, p: int):
    """Find all eigenlines in P^1(F_p) directly from explicit matrix M."""
    norm_pts = [(1, b) for b in range(p)] + [(0, 1)]
    out = []
    for a, b in norm_pts:
        x = (M[0][0] * a + M[0][1] * b) % p
        y = (M[1][0] * a + M[1][1] * b) % p
        if (x * b - y * a) % p == 0:
            lam = (x * pow(a, p - 2, p)) % p if a != 0 else (y * pow(b, p - 2, p)) % p
            out.append(((a, b), lam))
    return out


# ============================================================================
# 6. Full Independent Referee Execution
# ============================================================================
def run_referee() -> int:
    t_start = time.perf_counter()
    _assert_zero_ast_floats()
    script_sha = hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()[:16]

    ctx = _build_frame_c_basis()
    L0 = mp.mpf(2)
    tau0 = mp.mpc(mp.mpf(1) / 5, mp.mpf(13) / 10)
    tau1 = mp.mpc(mp.mpf(-17) / 100, mp.mpf(161) / 100)
    tau2 = mp.mpc(mp.mpf(1) / 3, mp.mpf(7) / 5)  # Out-of-sample adversarial modulus
    tau_mir0 = mp.mpc(mp.mpf(0), mp.mpf(13) / 10)
    tau_mir2 = mp.mpc(mp.mpf(0), mp.mpf(7) / 5)

    tol22 = mp.mpf(10) ** (-22)
    tol23 = mp.mpf(10) ** (-23)
    tol24 = mp.mpf(10) ** (-24)

    # Precompute level-5 Mws at tau0, tau1, tau2 and their SL(2,Z)/PGL(2,Z) transforms
    reps5, Mw0 = _precompute_Mws_paired(tau0, L0, 5, ctx)
    _, Mw0_T = _precompute_Mws_paired(tau0 + 1, L0, 5, ctx)
    _, Mw0_S = _precompute_Mws_paired(-1 / tau0, L0 + mp.log(abs(tau0)), 5, ctx)
    t0_TS = -1 / tau0 + 1
    _, Mw0_TS = _precompute_Mws_paired(t0_TS, L0 + mp.log(abs(tau0)), 5, ctx)
    _, Mw0_M = _precompute_Mws_paired(-mp.conj(tau0), L0, 5, ctx)

    _, Mw1 = _precompute_Mws_paired(tau1, L0, 5, ctx)
    _, Mw1_T = _precompute_Mws_paired(tau1 + 1, L0, 5, ctx)
    _, Mw1_S = _precompute_Mws_paired(-1 / tau1, L0 + mp.log(abs(tau1)), 5, ctx)
    t1_TS = -1 / tau1 + 1
    _, Mw1_TS = _precompute_Mws_paired(t1_TS, L0 + mp.log(abs(tau1)), 5, ctx)
    _, Mw1_M = _precompute_Mws_paired(-mp.conj(tau1), L0, 5, ctx)

    _, Mw2 = _precompute_Mws_paired(tau2, L0, 5, ctx)
    _, Mw2_T = _precompute_Mws_paired(tau2 + 1, L0, 5, ctx)
    _, Mw2_S = _precompute_Mws_paired(-1 / tau2, L0 + mp.log(abs(tau2)), 5, ctx)
    t2_TS = -1 / tau2 + 1
    _, Mw2_TS = _precompute_Mws_paired(t2_TS, L0 + mp.log(abs(tau2)), 5, ctx)
    _, Mw2_M = _precompute_Mws_paired(-mp.conj(tau2), L0, 5, ctx)

    _, Mw_mir0 = _precompute_Mws_paired(tau_mir0, L0, 5, ctx)
    _, Mw_mir2 = _precompute_Mws_paired(tau_mir2, L0, 5, ctx)

    # ------------------------------------------------------------------------
    # T1 (S01): Flat DR vs Curved Maass-Shimura DR* (Cauchy vs Algebraic)
    # ------------------------------------------------------------------------
    sec_points = {
        "tau0": tau0, "tau0_T": tau0 + 1, "tau0_S": -1 / tau0, "tau0_TS": t0_TS, "tau0_M": -mp.conj(tau0),
        "tau1": tau1, "tau1_T": tau1 + 1, "tau1_S": -1 / tau1, "tau1_TS": t1_TS, "tau1_M": -mp.conj(tau1),
        "tau2": tau2, "tau2_T": tau2 + 1, "tau2_S": -1 / tau2, "tau2_TS": t2_TS, "tau2_M": -mp.conj(tau2),
        "mir0": tau_mir0, "mir2": tau_mir2,
    }
    secs = {k: _sections_cauchy_and_check(v) for k, v in sec_points.items()}
    max_cauchy_vs_alg_DRs = max(v[4] for v in secs.values())
    max_cauchy_vs_alg_DR = max(v[5] for v in secs.values())
    max_jacobi_id_err = max(v[6] for v in secs.values())

    # Guardrail 3: Unitary basis-scrambling check on Frame C (7-vec and J_cp) at tau0
    scr_u_err, scr_7vec_err, scr_jcp_err = _check_frame_c_unitary_scrambling(Mw0, reps5, secs["tau0"][1], ctx)

    v_flat_0 = _eval_7vec_disjoint(Mw0, reps5, secs["tau0"][1], ctx, "W-")
    v_flat_1 = _eval_7vec_disjoint(Mw1, reps5, secs["tau1"][1], ctx, "W-")
    v_flat_2 = _eval_7vec_disjoint(Mw2, reps5, secs["tau2"][1], ctx, "W-")

    v_ms_0 = _eval_7vec_disjoint(Mw0, reps5, secs["tau0"][2], ctx, "W-")
    v_ms_1 = _eval_7vec_disjoint(Mw1, reps5, secs["tau1"][2], ctx, "W-")
    v_ms_2 = _eval_7vec_disjoint(Mw2, reps5, secs["tau2"][2], ctx, "W-")

    pgl_cov_01 = max(
        _max_diff(_eval_7vec_disjoint(Mw0_T, reps5, secs["tau0_T"][2], ctx, "W-"), v_ms_0),
        _max_diff(_eval_7vec_disjoint(Mw0_S, reps5, secs["tau0_S"][2], ctx, "W-"), v_ms_0),
        _max_diff(_eval_7vec_disjoint(Mw0_TS, reps5, secs["tau0_TS"][2], ctx, "W-"), v_ms_0),
        _max_diff(_eval_7vec_disjoint(Mw0_M, reps5, secs["tau0_M"][2], ctx, "W-"), v_ms_0),
        _max_diff(_eval_7vec_disjoint(Mw1_T, reps5, secs["tau1_T"][2], ctx, "W-"), v_ms_1),
        _max_diff(_eval_7vec_disjoint(Mw1_S, reps5, secs["tau1_S"][2], ctx, "W-"), v_ms_1),
        _max_diff(_eval_7vec_disjoint(Mw1_TS, reps5, secs["tau1_TS"][2], ctx, "W-"), v_ms_1),
        _max_diff(_eval_7vec_disjoint(Mw1_M, reps5, secs["tau1_M"][2], ctx, "W-"), v_ms_1),
    )
    pgl_cov_2 = max(
        _max_diff(_eval_7vec_disjoint(Mw2_T, reps5, secs["tau2_T"][2], ctx, "W-"), v_ms_2),
        _max_diff(_eval_7vec_disjoint(Mw2_S, reps5, secs["tau2_S"][2], ctx, "W-"), v_ms_2),
        _max_diff(_eval_7vec_disjoint(Mw2_TS, reps5, secs["tau2_TS"][2], ctx, "W-"), v_ms_2),
        _max_diff(_eval_7vec_disjoint(Mw2_M, reps5, secs["tau2_M"][2], ctx, "W-"), v_ms_2),
    )
    sep_tau0 = _max_diff(v_ms_0, v_flat_0)
    sep_tau1 = _max_diff(v_ms_1, v_flat_1)
    sep_tau2 = _max_diff(v_ms_2, v_flat_2)

    # Non-modular E_2 control check at tau0
    v_nm_0 = _eval_7vec_disjoint(Mw0, reps5, secs["tau0"][3], ctx, "W-")
    v_nm_0S = _eval_7vec_disjoint(Mw0_S, reps5, secs["tau0_S"][3], ctx, "W-")
    nonmod_S_err = _max_diff(v_nm_0S, v_nm_0)

    # ------------------------------------------------------------------------
    # T2 (S02): Gieseking Mod-5 Eigenline & Jarlskog Mirror Oddness
    # ------------------------------------------------------------------------
    AG = [[0, 1], [1, 1]]
    L_mat = [[1, 0], [1, 1]]
    R_mat = [[1, 1], [0, 1]]
    LR = _mm2(L_mat, R_mat)
    AG2 = _mm2(AG, AG)
    ag_det = _det2(AG)
    # Verify (AG - 3I)^2 == 0 mod 5 explicitly
    AG_m3 = [[(AG[r][c] - (3 if r == c else 0)) % 5 for c in range(2)] for r in range(2)]
    AG_m3_sq = [[x % 5 for x in row] for row in _mm2(AG_m3, AG_m3)]
    el_AG = _modp_eigenlines(AG, 5)
    el_LR = _modp_eigenlines(LR, 5)
    gieseking_same_line5 = (
        ag_det == -1
        and AG2 == LR
        and AG_m3_sq == [[0, 0], [0, 0]]
        and len(el_AG) == 1
        and len(el_LR) == 1
        and el_AG[0] == ((1, 3), 3)
        and el_LR[0] == ((1, 3), 4)
    )

    v_Wp_0 = _eval_7vec_disjoint(Mw0, reps5, secs["tau0"][1], ctx, "W+")
    v_Wp_1 = _eval_7vec_disjoint(Mw1, reps5, secs["tau1"][1], ctx, "W+")
    v_Wp_2 = _eval_7vec_disjoint(Mw2, reps5, secs["tau2"][1], ctx, "W+")
    frameC_pgl_even_01 = max(
        _max_diff(_eval_7vec_disjoint(Mw0_M, reps5, secs["tau0_M"][1], ctx, "W-"), v_flat_0),
        _max_diff(_eval_7vec_disjoint(Mw0_M, reps5, secs["tau0_M"][1], ctx, "W+"), v_Wp_0),
        _max_diff(_eval_7vec_disjoint(Mw1_M, reps5, secs["tau1_M"][1], ctx, "W-"), v_flat_1),
        _max_diff(_eval_7vec_disjoint(Mw1_M, reps5, secs["tau1_M"][1], ctx, "W+"), v_Wp_1),
    )
    frameC_pgl_even_2 = max(
        _max_diff(_eval_7vec_disjoint(Mw2_M, reps5, secs["tau2_M"][1], ctx, "W-"), v_flat_2),
        _max_diff(_eval_7vec_disjoint(Mw2_M, reps5, secs["tau2_M"][1], ctx, "W+"), v_Wp_2),
    )

    j0, r0 = _eval_jarlskog_disjoint(Mw0, reps5, secs["tau0"][1], ctx, "W-")
    j0_T, _ = _eval_jarlskog_disjoint(Mw0_T, reps5, secs["tau0_T"][1], ctx, "W-")
    j0_S, _ = _eval_jarlskog_disjoint(Mw0_S, reps5, secs["tau0_S"][1], ctx, "W-")
    j0_TS, _ = _eval_jarlskog_disjoint(Mw0_TS, reps5, secs["tau0_TS"][1], ctx, "W-")
    j0_M, _ = _eval_jarlskog_disjoint(Mw0_M, reps5, secs["tau0_M"][1], ctx, "W-")

    j1, r1 = _eval_jarlskog_disjoint(Mw1, reps5, secs["tau1"][1], ctx, "W-")
    j1_T, _ = _eval_jarlskog_disjoint(Mw1_T, reps5, secs["tau1_T"][1], ctx, "W-")
    j1_S, _ = _eval_jarlskog_disjoint(Mw1_S, reps5, secs["tau1_S"][1], ctx, "W-")
    j1_TS, _ = _eval_jarlskog_disjoint(Mw1_TS, reps5, secs["tau1_TS"][1], ctx, "W-")
    j1_M, _ = _eval_jarlskog_disjoint(Mw1_M, reps5, secs["tau1_M"][1], ctx, "W-")

    j2, r2 = _eval_jarlskog_disjoint(Mw2, reps5, secs["tau2"][1], ctx, "W-")
    j2_T, _ = _eval_jarlskog_disjoint(Mw2_T, reps5, secs["tau2_T"][1], ctx, "W-")
    j2_S, _ = _eval_jarlskog_disjoint(Mw2_S, reps5, secs["tau2_S"][1], ctx, "W-")
    j2_TS, _ = _eval_jarlskog_disjoint(Mw2_TS, reps5, secs["tau2_TS"][1], ctx, "W-")
    j2_M, _ = _eval_jarlskog_disjoint(Mw2_M, reps5, secs["tau2_M"][1], ctx, "W-")

    j_mir0, _ = _eval_jarlskog_disjoint(Mw_mir0, reps5, secs["mir0"][1], ctx, "W-")
    j_mir2, _ = _eval_jarlskog_disjoint(Mw_mir2, reps5, secs["mir2"][1], ctx, "W-")

    # Also evaluate W+ Jarlskog at tau0 and tau2
    j0_Wp, _ = _eval_jarlskog_disjoint(Mw0, reps5, secs["tau0"][1], ctx, "W+")
    j0_Wp_M, _ = _eval_jarlskog_disjoint(Mw0_M, reps5, secs["tau0_M"][1], ctx, "W+")

    J_sl2z_01 = max(
        abs(j0_T - j0), abs(j0_S - j0), abs(j0_TS - j0),
        abs(j1_T - j1), abs(j1_S - j1), abs(j1_TS - j1),
    )
    J_mirror_odd_01 = max(abs(j0 + j0_M), abs(j1 + j1_M))
    J_sl2z_2 = max(abs(j2_T - j2), abs(j2_S - j2), abs(j2_TS - j2))
    J_mirror_odd_2 = abs(j2 + j2_M)
    J_Wp_odd_0 = abs(j0_Wp + j0_Wp_M)
    max_re_c3 = max(r0, r1, r2)

    # ------------------------------------------------------------------------
    # T3 (S03): Torsion-Free LR vs Torsion-Bearing m003 (-LR), LR^2 (N=3), L^3 R (N=7)
    # ------------------------------------------------------------------------
    neg_LR = [[-LR[r][c] for c in range(2)] for r in range(2)]
    LR2 = _mm2(L_mat, _mm2(R_mat, R_mat))
    L3R = _mm2(_mm2(_mm2(L_mat, L_mat), L_mat), R_mat)

    def tor_order(M):
        MmI = [[M[r][c] - (1 if r == c else 0) for c in range(2)] for r in range(2)]
        return abs(_det2(MmI))

    tor_m004 = tor_order(LR)
    tor_m003 = tor_order(neg_LR)
    tor_LR2 = tor_order(LR2)
    tor_L3R = tor_order(L3R)
    disc_LR2 = _tr2(LR2) ** 2 - 4 * _det2(LR2)
    disc_L3R = _tr2(L3R) ** 2 - 4 * _det2(L3R)
    negLR_mI = [[(neg_LR[r][c] - (1 if r == c else 0)) % 5 for c in range(2)] for r in range(2)]
    negLR_mI_sq = [[x % 5 for x in row] for row in _mm2(negLR_mI, negLR_mI)]
    el_m003 = _modp_eigenlines(neg_LR, 5)
    el_LR2_mod3 = _modp_eigenlines(LR2, 3)
    el_L3R_mod7 = _modp_eigenlines(L3R, 7)

    m003_tor5_pointwise_line5 = (
        _det2(LR) == 1 and _det2(neg_LR) == 1 and _det2(LR2) == 1 and _det2(L3R) == 1
        and tor_m004 == 1
        and tor_m003 == 5
        and tor_LR2 == 2 and (disc_LR2 % 3 == 0)
        and tor_L3R == 3 and (disc_L3R % 7 == 0)
        and negLR_mI_sq == [[0, 0], [0, 0]]
        and len(el_m003) == 1 and el_m003[0] == ((1, 3), 1)
        and len(el_LR2_mod3) == 1 and len(el_L3R_mod7) == 1
    )

    # Evaluate ALL 24 order-5 points individually (NO pre-pairing assumption) to verify p vs -p directly!
    reps5_all, Mw0_all = _precompute_Mws_all(tau0, L0, 5, ctx)
    v_all24_0 = _eval_7vec_disjoint(Mw0_all, reps5_all, secs["tau0"][1], ctx, "W-")
    pair_vs_all24_diff = _max_diff(v_all24_0, v_flat_0)
    # Explicitly negate every point p -> -p and compare
    Mw0_all_neg = {((-p[0]) % 1, (-p[1]) % 1): Mw0_all[p] for p, _ in reps5_all}
    reps5_all_neg = [(((-p[0]) % 1, (-p[1]) % 1), 1) for p, _ in reps5_all]
    v_m003_0 = _eval_7vec_disjoint(Mw0_all_neg, reps5_all_neg, secs["tau0"][1], ctx, "W-")
    m003_drift = _max_diff(v_m003_0, v_all24_0)

    # N = 3 (8 points) and N = 7 (48 points via 24 pairs)
    reps3, Mw3_0 = _precompute_Mws_all(tau0, L0, 3, ctx)
    _, Mw3_T = _precompute_Mws_all(tau0 + 1, L0, 3, ctx)
    _, Mw3_S = _precompute_Mws_all(-1 / tau0, L0 + mp.log(abs(tau0)), 3, ctx)
    _, Mw3_TS = _precompute_Mws_all(t0_TS, L0 + mp.log(abs(tau0)), 3, ctx)
    v3_0 = _eval_7vec_disjoint(Mw3_0, reps3, secs["tau0"][1], ctx, "W-")
    v3_cov = max(
        _max_diff(_eval_7vec_disjoint(Mw3_T, reps3, secs["tau0_T"][1], ctx, "W-"), v3_0),
        _max_diff(_eval_7vec_disjoint(Mw3_S, reps3, secs["tau0_S"][1], ctx, "W-"), v3_0),
        _max_diff(_eval_7vec_disjoint(Mw3_TS, reps3, secs["tau0_TS"][1], ctx, "W-"), v3_0),
    )

    reps7, Mw7_0 = _precompute_Mws_paired(tau0, L0, 7, ctx)
    _, Mw7_T = _precompute_Mws_paired(tau0 + 1, L0, 7, ctx)
    _, Mw7_S = _precompute_Mws_paired(-1 / tau0, L0 + mp.log(abs(tau0)), 7, ctx)
    _, Mw7_TS = _precompute_Mws_paired(t0_TS, L0 + mp.log(abs(tau0)), 7, ctx)
    v7_0 = _eval_7vec_disjoint(Mw7_0, reps7, secs["tau0"][1], ctx, "W-")
    v7_cov = max(
        _max_diff(_eval_7vec_disjoint(Mw7_T, reps7, secs["tau0_T"][1], ctx, "W-"), v7_0),
        _max_diff(_eval_7vec_disjoint(Mw7_S, reps7, secs["tau0_S"][1], ctx, "W-"), v7_0),
        _max_diff(_eval_7vec_disjoint(Mw7_TS, reps7, secs["tau0_TS"][1], ctx, "W-"), v7_0),
    )

    sep_N5_N3 = _max_diff(v_flat_0, v3_0)
    sep_N5_N7 = _max_diff(v_flat_0, v7_0)

    # ------------------------------------------------------------------------
    # T4 (Step 6): Complete 8-Switch Common-System Floor on H_228
    # ------------------------------------------------------------------------
    D6_Wm = _build_frame_c_6x6_dirac(Mw0, reps5, secs["tau0"][1], ctx, "W-")
    D6_Wp = _build_frame_c_6x6_dirac(Mw0, reps5, secs["tau0"][1], ctx, "W+")
    c04_tr2_Wm = float(np.trace(D6_Wm @ D6_Wm).real)
    c04_tr2_Wp = float(np.trace(D6_Wp @ D6_Wp).real)
    c04_gap_tr2 = abs(c04_tr2_Wm - c04_tr2_Wp)
    c04_mid_tr2 = (c04_tr2_Wm + c04_tr2_Wp) / 2

    D6_Wm2 = D6_Wm @ D6_Wm
    D6_Wp2 = D6_Wp @ D6_Wp
    c04_tr4_Wm = float(np.trace(D6_Wm2 @ D6_Wm2).real)
    c04_tr4_Wp = float(np.trace(D6_Wp2 @ D6_Wp2).real)
    c04_gap_tr4 = abs(c04_tr4_Wm - c04_tr4_Wp)
    c04_mid_tr4 = (c04_tr4_Wm + c04_tr4_Wp) / 2

    m27 = _build_mod27_su2_dfs()  # j in {0, 1, 2} plus LIFO DFS bipartite "Gamma"
    Gamma72 = m27["Gamma"]

    # Build all 64 Block-1 tuples
    b1_cache = {}
    for b1 in (0, 1):
        for b2 in (0, 1):
            for b3 in (0, 1):
                for b4 in (0, 1):
                    for b5 in (0, 1):
                        for b6 in (0, 1):
                            b1_cache[(b1, b2, b3, b4, b5, b6)] = _build_150_block(b1, b2, b3, b4, b5, b6)

    # Explicit U_merge on H_228 verified across ALL 128 pairs (b5, b6) <-> (1-b5, 1-b6)!
    Px2 = np.zeros((5, 5), dtype=np.complex128)
    for j in range(5):
        Px2[j, (2 * j) % 5] = 1
    U_merge_150 = np.kron(np.kron(np.eye(3, dtype=np.complex128), Px2), np.eye(10, dtype=np.complex128))
    U_merge_228 = np.eye(228, dtype=np.complex128)
    U_merge_228[:150, :150] = U_merge_150

    max_merge_err_00_11 = 0
    max_merge_err_01_10_id = 0
    max_merge_err_01_10_Umerge = 0
    for b1 in (0, 1):
        for b2 in (0, 1):
            for b3 in (0, 1):
                for b4 in (0, 1):
                    # (0, 0) <-> (1, 1) witnessed by U_merge
                    ops00 = b1_cache[(b1, b2, b3, b4, 0, 0)]
                    ops11 = b1_cache[(b1, b2, b3, b4, 1, 1)]
                    for mA, mB in zip(ops00, ops11):
                        e = float(np.linalg.norm(U_merge_150 @ mA @ U_merge_150.conj().T - mB))
                        if e > max_merge_err_00_11:
                            max_merge_err_00_11 = e
                    # (0, 1) <-> (1, 0) are literally identical (witnessed by I_228, NOT U_merge!)
                    ops01 = b1_cache[(b1, b2, b3, b4, 0, 1)]
                    ops10 = b1_cache[(b1, b2, b3, b4, 1, 0)]
                    for mA, mB in zip(ops01, ops10):
                        e_id = float(np.linalg.norm(mA - mB))
                        if e_id > max_merge_err_01_10_id:
                            max_merge_err_01_10_id = e_id
                        e_um = float(np.linalg.norm(U_merge_150 @ mA @ U_merge_150.conj().T - mB))
                        if e_um > max_merge_err_01_10_Umerge:
                            max_merge_err_01_10_Umerge = e_um
    # Also check full 228D embedding of U_merge on (0, 0) <-> (1, 1) across all (b7, b8)
    for b7 in (0, 1):
        for b8 in (0, 1):
            tA = _embed_228(b1_cache[(0, 1, 1, 0, 0, 0)], D6_Wm if b7 == 0 else D6_Wp, *m27[b8])
            tB = _embed_228(b1_cache[(0, 1, 1, 0, 1, 1)], D6_Wm if b7 == 0 else D6_Wp, *m27[b8])
            for mA, mB in zip(tA, tB):
                e = float(np.linalg.norm(U_merge_228 @ mA @ U_merge_228.conj().T - mB))
                if e > max_merge_err_00_11:
                    max_merge_err_00_11 = e

    # Disjoint QR / Householder full 228x228 unitary scrambling (4 trials x 2 states!)
    u228_max_err = 0
    test_states = [
        ((0, 0, 0, 0, 0, 0), D6_Wp, m27[1]),
        ((1, 1, 1, 1, 0, 1), D6_Wm, m27[2]),
    ]
    for seed in range(1, 5):
        U_qr = _det_qr_householder_unitary(228, seed)
        Uh = U_qr.conj().T
        for k6, D6_s, m27_s in test_states:
            ref_tup = _embed_228(b1_cache[k6], D6_s, *m27_s)
            ref_inv = _eval_invariants_228_full(ref_tup)
            scr_tup = tuple(U_qr @ M @ Uh for M in ref_tup)
            scr_inv = _eval_invariants_228_full(scr_tup)
            e = max(abs(a - b) for a, b in zip(scr_inv, ref_inv))
            if e > u228_max_err:
                u228_max_err = e

    # Classify all 256 states b in {0,1}^8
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
    d2_map = {
        j: -float(np.trace((m27[j][0] @ m27[j][0]) @ (m27[j][1] + m27[j][1] @ m27[j][1])).imag) / math.sqrt(3)
        for j in (0, 1, 2)
    }
    # Cross-check d2_map against direct eigenspace projector formula Tr_{q=1}(Ds^2) - Tr_{q=2}(Ds^2)
    d2_proj_err = 0
    for j in (0, 1, 2):
        _, _, specs = _simultaneous_basis_72(*m27[j])
        d2_proj = float(np.sum(specs[1] ** 2) - np.sum(specs[2] ** 2))
        d2_proj_err = max(d2_proj_err, abs(d2_proj - d2_map[j]))

    def bin_inv_7(t1, t2, t3, t4, t5, t6, t7):
        return (
            1 if t1 > 0 else 0,
            1 if t2 < 75 else 0,
            1 if t3 > 75 else 0,
            1 if t4 > 150 else 0,
            1 if t5 > 0 else 0,
            1 if (t6 > c04_mid_tr4 if c04_tr4_Wp > c04_tr4_Wm else t6 < c04_mid_tr4) else 0,
            1 if t7 > 9 else 0,
        )

    unitary_orbits_256 = set()
    anti_unsigned_6inv = set()
    anti_exact_orbits_256 = set()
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
                                for b8 in (0, 1):
                                    d2s = d2_map[b8]
                                    bi = bin_inv_7(t1, t2, t3, t4, t5, t6, abs(d2s))
                                    state_bin[(b1, b2, b3, b4, b5, b6, b7, b8)] = bi
                                    unitary_orbits_256.add(bi)
                                    # Unsigned 6-invariant tuple (I_2..I_7) only:
                                    anti_unsigned_6inv.add(bi[1:])
                                    # True U(228) x| {I, K} complete antiunitary invariant tuple including sgn(T_rel):
                                    t_rel = t1 * d2s
                                    sgn_rel = 1 if t_rel > 1 else (-1 if t_rel < -1 else 0)
                                    anti_exact_orbits_256.add((bi[1:], sgn_rel))

    # Also check K-closed 384-state family (b8 in {tilde_B_0, tilde_B_1, tilde_B_2}):
    unitary_orbits_384 = set()
    anti_exact_orbits_384 = set()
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
                                    bi = bin_inv_7(t1, t2, t3, t4, t5, t6, abs(d2s))
                                    sgn_d2 = 1 if d2s > 1 else (-1 if d2s < -1 else 0)
                                    unitary_orbits_384.add((bi, sgn_d2))
                                    t_rel = t1 * d2s
                                    sgn_rel = 1 if t_rel > 1 else (-1 if t_rel < -1 else 0)
                                    anti_exact_orbits_384.add((bi[1:], sgn_rel))

    # Exact 7x7 response matrix R across (b1, b2, b3, b4, b5, b7, b8)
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
    R_eq_I7 = (R_mat == [[1 if r == c else 0 for c in range(7)] for r in range(7)])

    # Explicit operator-level antiunitary witnesses U_K = U_merge_150 (+) (V6 V6^T) (+) Gamma72 on H_228!
    # Verified exhaustively across ALL 128 combinations of (b1, b2, b3, b4, b5, b6, b7) for BOTH j=0->0 and j=1->2!
    _, V6_Wm = np.linalg.eigh(D6_Wm)
    U6_Wm = V6_Wm @ V6_Wm.T
    _, V6_Wp = np.linalg.eigh(D6_Wp)
    U6_Wp = V6_Wp @ V6_Wp.T
    I6 = np.eye(6, dtype=np.complex128)
    assert float(np.linalg.norm(U6_Wm @ U6_Wm.conj().T - I6)) < 1 / (10 ** 12)
    assert float(np.linalg.norm(U6_Wp @ U6_Wp.conj().T - I6)) < 1 / (10 ** 12)

    anti_blk1_err = 0
    for b1 in (0, 1):
        for b2 in (0, 1):
            for b3 in (0, 1):
                for b4 in (0, 1):
                    for b5 in (0, 1):
                        for b6 in (0, 1):
                            ops_src = b1_cache[(b1, b2, b3, b4, b5, b6)]
                            ops_dst = b1_cache[(1 - b1, b2, b3, b4, b5, b6)]
                            for mS, mD in zip(ops_src, ops_dst):
                                e = float(np.linalg.norm(U_merge_150 @ mS.conj() @ U_merge_150.conj().T - mD))
                                if e > anti_blk1_err:
                                    anti_blk1_err = e

    anti_blk2_err = max(
        float(np.linalg.norm(U6_Wm @ D6_Wm.conj() @ U6_Wm.conj().T - D6_Wm)),
        float(np.linalg.norm(U6_Wp @ D6_Wp.conj() @ U6_Wp.conj().T - D6_Wp)),
    )

    # Full 228x228 U_K check using LIFO-DFS Gamma72 across all (b1, b2, b5, b6, b7) + (b3, b4) corners
    uk_228_j0_err = 0
    uk_228_j12_err = 0
    I228 = np.eye(228, dtype=np.complex128)
    for b7, (D6_cur, U6_cur) in ((0, (D6_Wm, U6_Wm)), (1, (D6_Wp, U6_Wp))):
        UK = np.zeros((228, 228), dtype=np.complex128)
        UK[:150, :150] = U_merge_150
        UK[150:156, 150:156] = U6_cur
        UK[156:, 156:] = Gamma72
        assert float(np.linalg.norm(UK @ UK.conj().T - I228)) < 1 / (10 ** 12)
        UKh = UK.conj().T
        for b1 in (0, 1):
            for b2 in (0, 1):
                for b5 in (0, 1):
                    for b6 in (0, 1):
                        t0_A = _embed_228(b1_cache[(b1, b2, b5, b6, b5, b6)], D6_cur, *m27[0])
                        t0_B = _embed_228(b1_cache[(1 - b1, b2, b5, b6, b5, b6)], D6_cur, *m27[0])
                        for mA, mB in zip(t0_A, t0_B):
                            e = float(np.linalg.norm(UK @ mA.conj() @ UKh - mB))
                            if e > uk_228_j0_err:
                                uk_228_j0_err = e
                        t1_A = _embed_228(b1_cache[(b1, b2, b5, b6, b5, b6)], D6_cur, *m27[1])
                        t2_B = _embed_228(b1_cache[(1 - b1, b2, b5, b6, b5, b6)], D6_cur, *m27[2])
                        for mA, mB in zip(t1_A, t2_B):
                            e = float(np.linalg.norm(UK @ mA.conj() @ UKh - mB))
                            if e > uk_228_j12_err:
                                uk_228_j12_err = e

    # Direct Gamma72 check on Block 3 + independent simultaneous-eigenbasis check + conj(1) NOT ~ (1) proof
    gamma72_conj0_err = max(
        float(np.linalg.norm(Gamma72 @ m27[0][0].conj() @ Gamma72 - m27[0][0])),
        float(np.linalg.norm(Gamma72 @ m27[0][1].conj() @ Gamma72 - m27[0][1])),
    )
    gamma72_conj12_err = max(
        float(np.linalg.norm(Gamma72 @ m27[1][0].conj() @ Gamma72 - m27[2][0])),
        float(np.linalg.norm(Gamma72 @ m27[1][1].conj() @ Gamma72 - m27[2][1])),
    )
    _, err_conj0_to_0 = _witness_unitary_72(m27[0][0].conj(), m27[0][1].conj(), m27[0][0], m27[0][1])
    _, err_conj1_to_2 = _witness_unitary_72(m27[1][0].conj(), m27[1][1].conj(), m27[2][0], m27[2][1])
    U_conj1_to_1, _ = _witness_unitary_72(m27[1][0].conj(), m27[1][1].conj(), m27[1][0], m27[1][1])
    conj1_not_equiv_1 = (U_conj1_to_1 is None)  # eigenspace dimension mismatch [23,23,26] vs [23,26,23]

    # Full 228D antiunitary K check on active Gamma(3) state and signed relative parity b_1 xor b_chi
    ref_tup = _embed_228(b1_cache[(0, 0, 0, 0, 0, 0)], D6_Wp, *m27[1])
    ref_inv = _eval_invariants_228_full(ref_tup)
    conj_inv = _eval_invariants_228_full(tuple(M.conj() for M in ref_tup))
    anti_k_err = max(
        abs(conj_inv[0] + ref_inv[0]),  # T1 flips
        abs(conj_inv[1] - ref_inv[1]),  # T2 fixed
        abs(conj_inv[2] - ref_inv[2]),  # T3 fixed
        abs(conj_inv[3] - ref_inv[3]),  # T4 fixed
        abs(conj_inv[4] - ref_inv[4]),  # T5 fixed
        abs(conj_inv[5] - ref_inv[5]),  # T6 (Tr D^2) fixed
        abs(conj_inv[6] - ref_inv[6]),  # T6 (Tr D^4) fixed
        abs(conj_inv[7] - ref_inv[7]),  # T7 (|d2|) fixed
        abs(conj_inv[8] + ref_inv[8]),  # d2_signed flips
        abs(conj_inv[9] - ref_inv[9]),  # T_rel = T1 * d2_signed fixed
    )
    rel_signs = {}
    t_rel_vals = {}
    for b1 in (0, 1):
        for b_chi, j_val in ((0, 1), (1, 2)):
            t1_v = inv_150[(b1, 0, 0, 0, 0, 0)][0]
            t_rel_vals[(b1, b_chi)] = t1_v * d2_map[j_val]
            rel_signs[(b1, b_chi)] = 1 if t_rel_vals[(b1, b_chi)] > 0 else 0
    signed_gamma3_rel_anti_inv = (
        rel_signs[(0, 0)] == rel_signs[(1, 1)]
        and rel_signs[(0, 1)] == rel_signs[(1, 0)]
        and rel_signs[(0, 0)] != rel_signs[(0, 1)]
    )
    t_rel_sep_b8_1 = abs(t_rel_vals[(0, 0)] - t_rel_vals[(1, 0)])

    elapsed = time.perf_counter() - t_start

    # ------------------------------------------------------------------------
    # Structured Diagnostic Report
    # ------------------------------------------------------------------------
    print(f"REFEREE_META: sha256_16={script_sha} | dps={mp.mp.dps} | elapsed_s={elapsed:.2f}")
    print(
        f"SELF_CHECKS: jacobi_id_err={mp.nstr(max_jacobi_id_err, 4)} | "
        f"cauchy_vs_alg_DR={mp.nstr(max_cauchy_vs_alg_DR, 4)} | "
        f"cauchy_vs_alg_DRstar={mp.nstr(max_cauchy_vs_alg_DRs, 4)} | "
        f"guardrail3_u_err={mp.nstr(scr_u_err, 4)} | "
        f"guardrail3_7vec_err={mp.nstr(scr_7vec_err, 4)} | "
        f"guardrail3_jcp_err={mp.nstr(scr_jcp_err, 4)}"
    )
    print(
        f"T1_S01: sep_tau0={mp.nstr(sep_tau0, 10)} | sep_tau1={mp.nstr(sep_tau1, 10)} | "
        f"pgl_cov_01={mp.nstr(pgl_cov_01, 4)} | nonmod_S_err={mp.nstr(nonmod_S_err, 6)} | "
        f"OOS_tau2_sep={mp.nstr(sep_tau2, 10)} | OOS_tau2_pgl_cov={mp.nstr(pgl_cov_2, 4)}"
    )
    print(
        f"T2_S02: gieseking_same_line5={gieseking_same_line5} | "
        f"frameC_pgl_even_01={mp.nstr(frameC_pgl_even_01, 4)} | "
        f"J_tau0={mp.nstr(j0, 10)} | J_tau1={mp.nstr(j1, 10)} | "
        f"J_sl2z_01={mp.nstr(J_sl2z_01, 4)} | J_mirror_odd_01={mp.nstr(J_mirror_odd_01, 4)} | "
        f"abs_J_mir0={mp.nstr(abs(j_mir0), 4)} | max_re_C3={mp.nstr(max_re_c3, 4)} | "
        f"J_Wp_0={mp.nstr(j0_Wp, 8)} | J_Wp_odd_0={mp.nstr(J_Wp_odd_0, 4)}"
    )
    print(
        f"T2_OOS_tau2: frameC_pgl_even_2={mp.nstr(frameC_pgl_even_2, 4)} | "
        f"J_tau2={mp.nstr(j2, 10)} | J_sl2z_2={mp.nstr(J_sl2z_2, 4)} | "
        f"J_mirror_odd_2={mp.nstr(J_mirror_odd_2, 4)} | abs_J_mir2={mp.nstr(abs(j_mir2), 4)}"
    )
    print(
        f"T3_S03: m003_tor5_pointwise_line5={m003_tor5_pointwise_line5} | "
        f"tor_orders=(m004:{tor_m004},m003:{tor_m003},LR2:{tor_LR2},L3R:{tor_L3R}) | "
        f"pair_vs_all24_diff={mp.nstr(pair_vs_all24_diff, 4)} | "
        f"m003_drift={mp.nstr(m003_drift, 4)} | v3_cov={mp.nstr(v3_cov, 4)} | "
        f"v7_cov={mp.nstr(v7_cov, 4)} | sep_N5_N3={mp.nstr(sep_N5_N3, 10)} | "
        f"sep_N5_N7={mp.nstr(sep_N5_N7, 10)}"
    )
    print(
        f"T4_STEP6: raw=256 | unitary_orbits={len(unitary_orbits_256)} | "
        f"anti_unsigned_6inv={len(anti_unsigned_6inv)} | "
        f"anti_exact_operator_orbits_256={len(anti_exact_orbits_256)} | "
        f"anti_exact_operator_orbits_384_Kclosed={len(anti_exact_orbits_384)} (unitary_384={len(unitary_orbits_384)}) | "
        f"R_eq_I7={R_eq_I7} | f2_rank={rk_R} | "
        f"merge_00_11_Umerge={max_merge_err_00_11:.3e} | "
        f"merge_01_10_I228={max_merge_err_01_10_id:.3e} | "
        f"merge_01_10_Umerge_FAIL={max_merge_err_01_10_Umerge:.3e} | "
        f"u228_qr_inv={u228_max_err:.3e} | anti_k_err={anti_k_err:.3e}"
    )
    print(
        f"T4_DETAIL: c04_tr2=(Wm:{c04_tr2_Wm:.8f},Wp:{c04_tr2_Wp:.8f},gap:{c04_gap_tr2:.8f}) | "
        f"c04_tr4=(Wm:{c04_tr4_Wm:.8f},Wp:{c04_tr4_Wp:.8f},gap:{c04_gap_tr4:.8f}) | "
        f"d2_012={[round(d2_map[j], 6) for j in (0, 1, 2)]} | d2_proj_err={d2_proj_err:.3e} | "
        f"signed_gamma3_rel_anti_inv={signed_gamma3_rel_anti_inv} | "
        f"t_rel_b8_1=(b1=0:{t_rel_vals[(0, 0)]:.4f},b1=1:{t_rel_vals[(1, 0)]:.4f},sep:{t_rel_sep_b8_1:.4f})"
    )
    print(
        f"T4_WITNESSES: anti_blk1_all64={anti_blk1_err:.3e} | anti_blk2_err={anti_blk2_err:.3e} | "
        f"uk_228_j0_err={uk_228_j0_err:.3e} | uk_228_j12_err={uk_228_j12_err:.3e} | "
        f"gamma72_conj0={gamma72_conj0_err:.3e} | gamma72_conj12={gamma72_conj12_err:.3e} | "
        f"eig_conj0={err_conj0_to_0:.3e} | eig_conj12={err_conj1_to_2:.3e} | "
        f"conj1_not_equiv_1={conj1_not_equiv_1}"
    )
    v2_all_pass = (
        max_cauchy_vs_alg_DRs < tol22
        and pgl_cov_01 < tol23 and pgl_cov_2 < tol23
        and sep_tau0 > mp.mpf(1) / 100 and sep_tau1 > mp.mpf(1) / 100 and sep_tau2 > mp.mpf(1) / 100
        and nonmod_S_err > mp.mpf(1) / 100
        and gieseking_same_line5
        and frameC_pgl_even_01 < tol23 and frameC_pgl_even_2 < tol23
        and J_sl2z_01 < tol23 and J_mirror_odd_01 < tol23 and abs(j_mir0) < tol23
        and J_sl2z_2 < tol23 and J_mirror_odd_2 < tol23 and abs(j_mir2) < tol23
        and abs(j0) > mp.mpf(1) / 100000 and abs(j1) > mp.mpf(1) / 1000000 and abs(j2) > mp.mpf(1) / 100000
        and m003_tor5_pointwise_line5
        and m003_drift < tol24 and v3_cov < tol23 and v7_cov < tol23
        and sep_N5_N3 > mp.mpf(5) / 100 and sep_N5_N7 > mp.mpf(5) / 100
        and len(unitary_orbits_256) == 128
        and len(anti_exact_orbits_256) == 96
        and len(unitary_orbits_384) == 192
        and len(anti_exact_orbits_384) == 96
        and len(anti_unsigned_6inv) == 64
        and R_eq_I7 and rk_R == 7
        and max_merge_err_00_11 < 1 / (10 ** 12) and max_merge_err_01_10_id < 1 / (10 ** 12)
        and uk_228_j0_err < 1 / (10 ** 12) and uk_228_j12_err < 1 / (10 ** 12)
        and u228_max_err < 1 / (10 ** 11) and anti_k_err < 1 / (10 ** 11)
        and c04_gap_tr4 > 1 / 100
        and signed_gamma3_rel_anti_inv and conj1_not_equiv_1
    )
    print(
        f"V2_AUDIT_SUMMARY: T2_J1_gt_1e6={abs(j1) > mp.mpf(1)/1000000} (|J1|={mp.nstr(abs(j1), 6)}) | "
        f"T4_tr4_gap_gt_1e2={c04_gap_tr4 > 1/100} (tr4_gap={c04_gap_tr4:.6f}) | "
        f"T4_anti_exact_eq_96={len(anti_exact_orbits_256) == 96} | "
        f"T4_k_closed_eq_96={len(anti_exact_orbits_384) == 96} | "
        f"T4_unsigned_eq_64={len(anti_unsigned_6inv) == 64} | "
        f"v2_all_pass={v2_all_pass}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(run_referee())
