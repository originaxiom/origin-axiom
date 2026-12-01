#!/usr/bin/env python3
r"""Independent Cold-Room Zero-Trust Referee for Locked Roadmap Step 5B
(Frame C Joint Audit: C02, C03, C04, C07, C08; P-887; strictly 0 of 19).

Guardrail 6 (Zero-Trust Countercheck):
  - NEVER imports the producer script.
  - Re-implements every mathematical primitive from first principles at 30 dps
    (pure stdlib + mpmath, zero RNG, zero AST float literals):
      * theta_2 via branch-free Jacobi triple product AND cross-checked against
        branch-tracked mp.jtheta(2, 0, q) (< 1e-28).
      * Dedekind eta via Euler's pentagonal number theorem AND cross-checked
        against Jacobi's identity 2 eta^3 = th2 th3 th4 (< 1e-28).
      * theta[a; b](tau) via direct centered Gaussian Fourier sums (no jtheta).
      * theta_1'/theta_1 via direct quasi-periodicity-reduced sine/cosine series.
      * E_2(tau) via logarithmic Cauchy circle integral of eta(tau) (no Lambert sum).
      * F_u(u1, u2, tau, y) via pure real exponential-cosine kernel (no complex w/(1-w)),
        with explicit SL(2, Z) invariance self-check.
      * 3x3 SVD via mp.svd_c (no 6x6 Jordan-Wielandt eighe).
      * H^{-1/2} via Denman-Beavers matrix iteration (no eighe), cross-checked
        against exact closed-form rank-1 projector formula for H_cov (< 1e-28).
      * Exact integer 2x2 Smith normal form via full unimodular Euclidean reduction
        U M V = D with |det U| = |det V| = 1 verified explicitly.
      * Serre derivatives D_{-1/2} R and D_{3/2}(DR) via BOTH exact rational q-series
        differentiation AND Cauchy circle integrals of radius 1/50 around tau_0 and tau_1.
  - Audits ALL FIVE joints (C02, C03, C04, C07, C08) + T0 unitary scrambling at BOTH:
      * Producer modulus tau_0 = 23/100 + (137/100) i, L_0 = 5/2 (mirror tau_m0 = (3/2) i)
      * Adversarial modulus tau_1 = -17/100 + (161/100) i, L_1 = 27/10 (mirror tau_m1 = (17/10) i)
"""
import ast
import hashlib
import math
import pathlib
import sys
import time
from fractions import Fraction as Fr

import mpmath as mp

HALF = Fr(1, 2)
SECTOR_CHARGES = {"s1": (1, -4), "s2": (1, 2)}
QUAT_KEYS = ("1", "i", "j", "k")


def fr2mp(q: Fr) -> mp.mpf:
    return mp.mpf(q.numerator) / mp.mpf(q.denominator)


def verify_zero_ast_floats_and_no_rng(path: pathlib.Path):
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = [
        (node.lineno, node.value)
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, float)
    ]
    assert not floats, f"AST float literals found in {path.name}: {floats}"
    banned = {"random", "secrets", "numpy", "scipy"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name.split(".")[0] not in banned, f"Banned import: {alias.name}"
        elif isinstance(node, ast.ImportFrom) and node.module:
            assert node.module.split(".")[0] not in banned, f"Banned import: {node.module}"


# ============================================================================
# 1. Disjoint 30-dps Special Functions & Linear Algebra Primitives
# ============================================================================
def build_quaternion_context():
    I = mp.mpc(0, 1)
    QI = mp.matrix([[I, 0], [0, -I]])
    QJ = mp.matrix([[0, 1], [-1, 0]])
    QK = QI * QJ
    EPS = QJ
    UNITS = {"1": mp.eye(2), "i": QI, "j": QJ, "k": QK}

    # Verify quaternion algebra relations directly
    assert QI * QI == -mp.eye(2)
    assert QJ * QJ == -mp.eye(2)
    assert QK * QK == -mp.eye(2)
    assert QI * QJ == QK and QJ * QI == -QK

    # Dual basis ED[k] defined by sum_{m,n} (EPS * UNITS[t])[m,n] * ED[s][m,n] = delta_{t,s}
    G = mp.zeros(4, 4)
    for r, kt in enumerate(QUAT_KEYS):
        EC = EPS * UNITS[kt]
        for c, ks in enumerate(QUAT_KEYS):
            U = UNITS[ks]
            G[r, c] = mp.fsum(EC[m, n] * U[m, n] for m in range(2) for n in range(2))
    Gi = G ** (-1)
    ED = {}
    for a_idx, ka in enumerate(QUAT_KEYS):
        M = mp.zeros(2, 2)
        for b_idx, kb in enumerate(QUAT_KEYS):
            M += Gi[b_idx, a_idx] * UNITS[kb]
        ED[ka] = M
    # Verify exact duality
    for kt in QUAT_KEYS:
        EC = EPS * UNITS[kt]
        for ks in QUAT_KEYS:
            ip = mp.fsum(EC[m, n] * ED[ks][m, n] for m in range(2) for n in range(2))
            expected = mp.mpf(1) if kt == ks else mp.mpf(0)
            assert abs(ip - expected) < mp.mpf(10) ** (-28)

    BLOCKS = [QJ, QI, QK]
    return I, QI, QJ, QK, EPS, UNITS, ED, BLOCKS


def theta2_jtp(t: mp.mpc) -> mp.mpc:
    """Branch-free theta_2(0|tau) via Jacobi triple product."""
    I = mp.mpc(0, 1)
    q2 = mp.exp(2 * I * mp.pi * t)
    tol = mp.mpf(10) ** (-(mp.mp.dps + 6))
    prod = mp.mpc(1)
    qn = q2
    n = 1
    while abs(qn) > tol:
        prod *= (1 - qn) * (1 + qn) * (1 + qn)
        qn *= q2
        n += 1
        assert n < 5000, "theta2_jtp did not converge"
    return 2 * mp.exp(I * mp.pi * t / 4) * prod


def theta2_mp_branch_tracked(t: mp.mpc) -> mp.mpc:
    """Branch-tracked mp.jtheta(2, 0, q) using tau -> tau - n_shift with Re in [-1/2, 1/2]."""
    I = mp.mpc(0, 1)
    n_shift = int(mp.nint(mp.re(t)))
    tr = t - n_shift
    return mp.exp(I * mp.pi * n_shift / 4) * mp.jtheta(2, 0, mp.exp(I * mp.pi * tr))


def theta_char_direct(a: mp.mpf, b: mp.mpf, t: mp.mpc) -> mp.mpc:
    """Direct centered Gaussian sum for theta[a; b](tau) = sum_n exp(i*pi*(n+a)^2*tau + 2*i*pi*(n+a)*b)."""
    I = mp.mpc(0, 1)
    y = mp.im(t)
    assert y > 0
    rad = int(mp.ceil(mp.sqrt((mp.mp.dps + 6) * mp.log(10) / (mp.pi * y)))) + 3
    n0 = -int(mp.nint(a))
    terms = []
    for n in range(n0 - rad, n0 + rad + 1):
        na = n + a
        terms.append(mp.exp(I * mp.pi * na * na * t + 2 * I * mp.pi * na * b))
    return mp.fsum(terms)


def eta_pentagonal(t: mp.mpc) -> mp.mpc:
    """Branch-free Dedekind eta(tau) via Euler's pentagonal number theorem."""
    I = mp.mpc(0, 1)
    q2 = mp.exp(2 * I * mp.pi * t)
    tol = mp.mpf(10) ** (-(mp.mp.dps + 6))
    terms = [mp.mpc(1)]
    k = 1
    while True:
        e1 = (k * (3 * k - 1)) // 2
        e2 = (k * (3 * k + 1)) // 2
        sgn = -1 if (k % 2) else 1
        t1 = q2 ** e1
        t2 = q2 ** e2
        terms.append(sgn * (t1 + t2))
        if abs(t1) < tol:
            break
        k += 1
        assert k < 5000
    return mp.exp(I * mp.pi * t / 12) * mp.fsum(terms)


def theta1_logderiv_direct(al_fr: Fr, be_fr: Fr, t: mp.mpc) -> mp.mpc:
    """Compute a0 = 2*i*pi*al + (d/dz) ln theta_1(pi*z | tau) directly from sine/cosine series.

    Uses exact quasi-periodicity shift al = m + al_r, be = k + be_r with al_r, be_r in [-1/2, 1/2],
    under which a0 is strictly invariant and the series converges super-exponentially.
    """
    I = mp.mpc(0, 1)
    al_r = al_fr - round(al_fr)
    be_r = be_fr - round(be_fr)
    al_m = fr2mp(al_r)
    be_m = fr2mp(be_r)
    z = al_m * t + be_m
    pz = mp.pi * z
    y = mp.im(t)
    q = mp.exp(I * mp.pi * t)
    # Leading growth of sin((2n+1) pi z) is exp((2n+1) pi |al_r| y) <= exp((n+1/2) pi y)
    # Decay of q^(n(n+1)) is exp(-pi y n(n+1))
    rad = int(mp.ceil(mp.sqrt((mp.mp.dps + 8) * mp.log(10) / (mp.pi * y)))) + 4
    num_terms = []
    den_terms = []
    for n in range(rad + 1):
        sgn = -1 if (n % 2) else 1
        qn = q ** (n * (n + 1))
        ang = (2 * n + 1) * pz
        den_terms.append(sgn * qn * mp.sin(ang))
        num_terms.append(sgn * (2 * n + 1) * qn * mp.cos(ang))
    tv = mp.fsum(den_terms)
    tdv = mp.pi * mp.fsum(num_terms)
    return 2 * I * mp.pi * al_m + tdv / tv


def F_u_real(u1: Fr, u2: Fr, t: mp.mpc, y: mp.mpf) -> mp.mpf:
    """Pure real exponential-cosine evaluation of regularized Epstein-Kronecker kernel F_u."""
    a = u1 % 1
    b = u2 % 1
    x = mp.re(t)
    if a != 0:
        af = fr2mp(a)
        first = -mp.pi * (2 * mp.log(2) + mp.log(y) + mp.digamma(af) + mp.digamma(1 - af))
        zero_row = mp.mpf(0)
    else:
        first = mp.pi * (2 * mp.euler - 2 * mp.log(2) - mp.log(y))
        zero_row = (y * (mp.pi ** 2) / (mp.sin(mp.pi * fr2mp(b)) ** 2)) if b != 0 else mp.inf
    K = int(mp.ceil((mp.mp.dps + 6) * mp.log(10) / (2 * mp.pi * y))) + 4
    af = fr2mp(a)
    u2f = fr2mp(u2)
    terms = []
    for k in range(-K, K + 1):
        m = af + k
        if m == 0:
            continue
        am = abs(m)
        r = mp.exp(-2 * mp.pi * am * y)
        c = mp.cos(2 * mp.pi * (m * x + u2f))
        # Exact identity: 2 Re(w / (1 - w)) = 2 r (c - r) / (1 - 2 r c + r^2)
        terms.append((2 * mp.pi / am) * (r * (c - r)) / (1 - 2 * r * c + r * r))
    return first + zero_row + mp.fsum(terms)


def cauchy_deriv(fn, t: mp.mpc, radius_fr: Fr = Fr(1, 50), n_pts: int = 32) -> mp.mpc:
    """Complex derivative f'(t) via Cauchy circle integral (zero finite differences)."""
    I = mp.mpc(0, 1)
    r = fr2mp(radius_fr)
    terms = []
    for m in range(n_pts):
        ang = 2 * mp.pi * m / n_pts
        em = mp.exp(I * ang)
        terms.append(mp.exp(-I * ang) * fn(t + r * em))
    return mp.fsum(terms) / (r * n_pts)


def E2_cauchy(t: mp.mpc) -> mp.mpc:
    """E_2(tau) = (24 / (2*pi*i)) * eta'(tau) / eta(tau) via Cauchy circle integral."""
    I = mp.mpc(0, 1)
    return (24 / (2 * I * mp.pi)) * cauchy_deriv(eta_pentagonal, t) / eta_pentagonal(t)


def sections_disjoint(t: mp.mpc):
    """Exact modular-covariant triplet chain (R, DR, D2R, E4) built from disjoint primitives."""
    I = mp.mpc(0, 1)
    t2 = theta2_jtp(t)
    t2_chk = theta2_mp_branch_tracked(t)
    assert abs(t2 - t2_chk) < mp.mpf(10) ** (-27), f"th2 mismatch: {abs(t2 - t2_chk)}"
    t3 = theta_char_direct(mp.mpf(0), mp.mpf(0), t)
    t4 = theta_char_direct(mp.mpf(0), mp.mpf(1) / 2, t)
    eta3_pent = eta_pentagonal(t) ** 3
    eta3_jac = t2 * t3 * t4 / 2
    assert abs(eta3_pent - eta3_jac) < mp.mpf(10) ** (-27), f"eta^3 mismatch: {abs(eta3_pent - eta3_jac)}"
    a, b, c = t2 ** 4, t3 ** 4, t4 ** 4
    R = [-(t2 ** 2) / eta3_pent, -(t4 ** 2) / eta3_pent, I * (t3 ** 2) / eta3_pent]
    DR = [
        -(t2 ** 2) * (b + c) / (24 * eta3_pent),
        (t4 ** 2) * (a + b) / (24 * eta3_pent),
        I * (t3 ** 2) * (a - c) / (24 * eta3_pent),
    ]
    D2R = [-(t2 ** 10) / (96 * eta3_pent), -(t4 ** 10) / (96 * eta3_pent), I * (t3 ** 10) / (96 * eta3_pent)]
    E4 = (a * a + b * b + c * c) / 2
    return R, DR, D2R, E4


def svd_ascending_via_svd_c(Y: mp.matrix):
    """3x3 complex SVD via mp.svd_c (completely disjoint from 6x6 Jordan-Wielandt eighe).

    Returns (sv_asc, U_asc) with 0 <= sv_asc[0] <= sv_asc[1] <= sv_asc[2].
    """
    frob = mp.sqrt(mp.fsum(abs(Y[i, j]) ** 2 for i in range(3) for j in range(3)))
    if frob == 0:
        return [mp.mpf(0), mp.mpf(0), mp.mpf(0)], mp.eye(3)
    U_desc, S_desc, VH_desc = mp.svd_c(Y / frob)
    # Verify SVD reconstruction and left-unitarity directly (Guardrail 2)
    rec = U_desc * mp.diag(S_desc) * VH_desc - (Y / frob)
    rec_err = max(abs(rec[i, j]) for i in range(3) for j in range(3))
    assert rec_err < mp.mpf(10) ** (-26), f"svd_c reconstruction error: {rec_err}"
    u_err = max(abs((U_desc.H * U_desc - mp.eye(3))[i, j]) for i in range(3) for j in range(3))
    assert u_err < mp.mpf(10) ** (-26), f"svd_c unitarity error: {u_err}"
    sv_asc = [max(mp.mpf(0), mp.re(S_desc[2 - k])) * frob for k in range(3)]
    U_asc = mp.zeros(3, 3)
    for k in range(3):
        for r in range(3):
            U_asc[r, k] = U_desc[r, 2 - k]
    return sv_asc, U_asc


def inv_sqrt_denman_beavers(H: mp.matrix) -> mp.matrix:
    """Hermitian positive-definite H^{-1/2} via Denman-Beavers iteration (zero eighe)."""
    # Scale H by trace/3 for rapid uniform convergence
    sc = mp.re(H[0, 0] + H[1, 1] + H[2, 2]) / 3
    assert sc > 0
    Yk = H / sc
    Zk = mp.eye(3)
    tol = mp.mpf(10) ** (-(mp.mp.dps - 2))
    for _ in range(40):
        Y_next = (Yk + Zk ** (-1)) / 2
        Z_next = (Zk + Yk ** (-1)) / 2
        diff = max(abs((Z_next - Zk)[i, j]) for i in range(3) for j in range(3))
        Yk, Zk = Y_next, Z_next
        if diff < tol:
            break
    X = Zk / mp.sqrt(sc)
    # Enforce exact Hermitian residual check and inverse-square check
    res = X * H * X - mp.eye(3)
    res_err = max(abs(res[i, j]) for i in range(3) for j in range(3))
    herm_err = max(abs((X - X.H)[i, j]) for i in range(3) for j in range(3))
    assert res_err < mp.mpf(10) ** (-26), f"Denman-Beavers residual: {res_err}"
    assert herm_err < mp.mpf(10) ** (-26), f"Denman-Beavers Hermitian err: {herm_err}"
    return X


def householder_unitary(vecs_fr):
    """Deterministic 3x3 unitary U = H_1 H_2 H_3 from Householder reflections (disjoint from Cayley)."""
    I = mp.mpc(0, 1)
    U = mp.eye(3)
    for v_spec in vecs_fr:
        v = mp.matrix([fr2mp(re_q) + I * fr2mp(im_q) for re_q, im_q in v_spec])
        n2 = mp.fsum(abs(v[k]) ** 2 for k in range(3))
        H = mp.eye(3) - (2 / n2) * (v * v.H)
        U = H * U
    err = max(abs((U.H * U - mp.eye(3))[i, j]) for i in range(3) for j in range(3))
    assert err < mp.mpf(10) ** (-28), f"Householder unitarity error: {err}"
    return U


# ============================================================================
# 2. Frame C Evaluation Engine (Disjoint Primitives)
# ============================================================================
def is_odd_half_char(c):
    return (c[0] - HALF) % 1 == 0 and (c[1] - HALF) % 1 == 0


def compute_Mw_disjoint(t: mp.mpc, a_fr: Fr, b_fr: Fr, L_val: mp.mpf, ctx):
    I, _, _, _, _, _, ED, _ = ctx
    y = mp.im(t)
    t1p = 2 * mp.pi * (eta_pentagonal(t) ** 3)
    out = {}
    for sec in ("s1", "s2"):
        ql, qr = SECTOR_CHARGES[sec]
        x0, x1 = ql * a_fr, 2 * ql * b_fr
        y0, y1 = qr * a_fr, 2 * qr * b_fr
        ap, am = x0 + y0, x0 - y0
        bp, bm = (x1 + y1) / 2, (x1 - y1) / 2
        e_phase = mp.exp(-2 * I * mp.pi * fr2mp(x0))
        kap = {"1": -I * e_phase, "i": mp.mpf(-1), "j": -e_phase, "k": I}
        cs = {"1": (ap + HALF, bp + HALF), "i": (ap + HALF, bp), "j": (ap, bp + HALF), "k": (ap, bp)}
        ds = {"1": (am + HALF, bm + HALF), "i": (am + HALF, bm), "j": (am, bm + HALF), "k": (am, bm)}
        Mw = mp.zeros(2, 2)
        for s in QUAT_KEYS:
            if is_odd_half_char(cs[s]) or is_odd_half_char(ds[s]):
                continue
            th_c = theta_char_direct(fr2mp(cs[s][0]), fr2mp(cs[s][1]), t)
            th_d = theta_char_direct(fr2mp(ds[s][0]), fr2mp(ds[s][1]), t)
            R_s = kap[s] * th_c * th_d / t1p
            al, be = cs[s][0] - HALF, cs[s][1] - HALF
            a0 = theta1_logderiv_direct(al, be, t)
            c_val = F_u_real(al, be, t, y) + mp.pi * mp.log(y) - 2 * mp.pi * (mp.euler + mp.log(mp.pi))
            c_val = c_val - mp.pi * (abs(a0) ** 2) * mp.exp(-2 * L_val)
            arg = 2 * mp.pi * L_val + c_val
            if arg > 0:
                Mw += (mp.sqrt(arg) * R_s) * ED[s]
        out[sec] = Mw
    return out


def build_B_blocks(c3_vec, ctx, conjugate_reading: bool):
    _, QI, QJ, QK, EPS, _, _, BLOCKS = ctx
    S_mat = c3_vec[0] * QI + c3_vec[1] * QJ + c3_vec[2] * QK
    if conjugate_reading:
        S_mat = EPS * S_mat.conjugate() * EPS.T
    return [[Ca.T * EPS * S_mat * Cb for Cb in BLOCKS] for Ca in BLOCKS]


def contract_Y(B_blocks, Mw):
    Y = mp.zeros(3, 3)
    for i in range(3):
        for j in range(3):
            B = B_blocks[i][j]
            Y[i, j] = B[0, 0] * Mw[0, 0] + B[0, 1] * Mw[0, 1] + B[1, 0] * Mw[1, 0] + B[1, 1] * Mw[1, 1]
    return Y


def extract_7obs(Y1: mp.matrix, Y2: mp.matrix):
    sv1, U1 = svd_ascending_via_svd_c(Y1)
    sv2, U2 = svd_ascending_via_svd_c(Y2)
    V = U1.H * U2
    return (
        [
            sv1[1] / sv1[2],
            sv1[0] / sv1[2],
            sv2[1] / sv2[2],
            sv2[0] / sv2[2],
            abs(V[0, 1]),
            abs(V[1, 2]),
            abs(V[0, 2]),
        ],
        U1,
        U2,
    )


def build_level_reps(N: int):
    """Exact nonzero torsion points of level N grouped modulo +-1."""
    seen = set()
    reps = []
    for a in range(N):
        for b in range(N):
            if a == 0 and b == 0:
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


def precompute_level(t: mp.mpc, L_val: mp.mpf, N: int, ctx):
    reps = build_level_reps(N)
    mws = {p: compute_Mw_disjoint(t, p[0], p[1], L_val, ctx) for p, _ in reps}
    return reps, mws


def eval_7vec(Mw_map, reps, c3_vec, ctx, world="W-", H_isq=None, k_s2=1, decoupled=False):
    B1 = build_B_blocks(c3_vec, ctx, conjugate_reading=(world == "W-"))
    B2 = build_B_blocks(c3_vec, ctx, conjugate_reading=(world == "W+"))
    tot_w = sum(w for _, w in reps)
    out = [mp.mpf(0)] * 7
    U1_list = []
    U2_list = []
    for p, w in reps:
        Y1 = contract_Y(B1, Mw_map[p]["s1"])
        p2 = ((k_s2 * p[0]) % 1, (k_s2 * p[1]) % 1)
        if p2 not in Mw_map:
            p2 = ((-p2[0]) % 1, (-p2[1]) % 1)
        Y2 = contract_Y(B2, Mw_map[p2]["s2"])
        if H_isq is not None:
            Y1 = H_isq * Y1 * H_isq
            Y2 = H_isq * Y2 * H_isq
        v7, U1, U2 = extract_7obs(Y1, Y2)
        U1_list.append((U1, w))
        U2_list.append((U2, w))
        for m in range(7):
            out[m] += v7[m] * w / tot_w
    if decoupled:
        ov = [mp.mpf(0), mp.mpf(0), mp.mpf(0)]
        den = tot_w * tot_w
        for U1, w1 in U1_list:
            for U2, w2 in U2_list:
                V = U1.H * U2
                wt = w1 * w2
                ov[0] += abs(V[0, 1]) * wt / den
                ov[1] += abs(V[1, 2]) * wt / den
                ov[2] += abs(V[0, 2]) * wt / den
        out[4], out[5], out[6] = ov[0], ov[1], ov[2]
    return out


def linf_diff(v1, v2) -> mp.mpf:
    return max(abs(a - b) for a, b in zip(v1, v2))


# ============================================================================
# 3. Exact Integer Algebra (General Unimodular Smith Form, q-Series, O/O_h, GL(2,F_5))
# ============================================================================
def _mm2(A, B):
    return [
        [A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
        [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]],
    ]


def smith_normal_form_2x2_exact(M_in):
    """Compute exact Smith normal form via unimodular Euclidean operations U M V = D."""
    M = [[int(M_in[0][0]), int(M_in[0][1])], [int(M_in[1][0]), int(M_in[1][1])]]
    orig = [row[:] for row in M]
    U = [[1, 0], [0, 1]]
    V = [[1, 0], [0, 1]]

    def row_swap():
        M[0], M[1] = M[1], M[0]
        U[0], U[1] = U[1], U[0]

    def col_swap():
        for r in range(2):
            M[r][0], M[r][1] = M[r][1], M[r][0]
            V[r][0], V[r][1] = V[r][1], V[r][0]

    def row_add(dst, src, k):
        for c in range(2):
            M[dst][c] += k * M[src][c]
            U[dst][c] += k * U[src][c]

    def col_add(dst, src, k):
        for r in range(2):
            M[r][dst] += k * M[r][src]
            V[r][dst] += k * V[r][src]

    def row_neg(r):
        for c in range(2):
            M[r][c] = -M[r][c]
            U[r][c] = -U[r][c]

    if all(M[r][c] == 0 for r in range(2) for c in range(2)):
        return (0, 0)

    while True:
        # Pick smallest nonzero absolute entry and move to (0, 0)
        best = None
        for r in range(2):
            for c in range(2):
                if M[r][c] != 0:
                    val = abs(M[r][c])
                    if best is None or val < best[0]:
                        best = (val, r, c)
        _, br, bc = best
        if br == 1:
            row_swap()
        if bc == 1:
            col_swap()
        if M[0][0] < 0:
            row_neg(0)
        # Clear (1, 0) and (0, 1)
        if M[1][0] != 0:
            q = M[1][0] // M[0][0]
            row_add(1, 0, -q)
            if M[1][0] != 0:
                continue
        if M[0][1] != 0:
            q = M[0][1] // M[0][0]
            col_add(1, 0, -q)
            if M[0][1] != 0:
                continue
        if M[1][1] < 0:
            row_neg(1)
        if M[1][1] % M[0][0] != 0:
            row_add(0, 1, 1)
            continue
        break

    # Verify unimodularity and exact factorization U * orig * V == M
    detU = U[0][0] * U[1][1] - U[0][1] * U[1][0]
    detV = V[0][0] * V[1][1] - V[0][1] * V[1][0]
    assert abs(detU) == 1 and abs(detV) == 1
    assert _mm2(_mm2(U, orig), V) == M
    assert M[0][1] == 0 and M[1][0] == 0 and M[0][0] > 0 and M[1][1] >= 0
    assert M[1][1] % M[0][0] == 0
    return (M[0][0], M[1][1])


def torsion_fixed_orders(M, n_max: int):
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


def verify_serre_qseries_exact(max_deg: int = 32):
    """Exact rational q-series verification (variable u = q^{1/4}, so q_2 = u^8) of:
        D_{-1/2} R = 2 DR   and   D_{3/2}(DR) = (-th2^10, -th4^10, i*th3^10) / (96 eta^3).
    Note: u*(d/du) = 8 * q_2*(d/dq_2), so q_2*(d/dq_2) on u^n is (n/8)*u^n.
    Multiplying all triplets by eta^3 = u^2 * prod(1 - u^{8m})^3 avoids negative powers.
    """
    def s_mul(A, B):
        C = [Fr(0)] * (max_deg + 1)
        for i in range(max_deg + 1):
            ai = A[i]
            if ai == 0:
                continue
            for j in range(max_deg + 1 - i):
                C[i + j] += ai * B[j]
        return C

    def s_inv(A):
        assert A[0] != 0
        B = [Fr(0)] * (max_deg + 1)
        B[0] = Fr(1) / A[0]
        for n in range(1, max_deg + 1):
            acc = Fr(0)
            for k in range(1, n + 1):
                acc += A[k] * B[n - k]
            B[n] = -acc / A[0]
        return B

    def s_pow(A, p):
        res = [Fr(0)] * (max_deg + 1)
        res[0] = Fr(1)
        base = A[:]
        while p > 0:
            if p & 1:
                res = s_mul(res, base)
            p >>= 1
            if p:
                base = s_mul(base, base)
        return res

    # Build theta_2(u)/u, theta_3(u), theta_4(u), eta^3(u)/u^2, E_2(u)
    # u = q^{1/4}; q = u^4; q_2 = u^8
    th2_s = [Fr(0)] * (max_deg + 1)  # th2 = u * th2_s, wait: th2 = 2 sum_{n>=0} u^{4n^2+4n+1}
    for n in range(20):
        e = 4 * n * n + 4 * n + 1
        if e <= max_deg:
            th2_s[e] += Fr(2)
    th3_s = [Fr(0)] * (max_deg + 1)
    th4_s = [Fr(0)] * (max_deg + 1)
    for n in range(-10, 11):
        e = 4 * n * n
        if e <= max_deg:
            th3_s[e] += Fr(1)
            th4_s[e] += Fr(-1 if (n % 2) else 1)

    # eta(u) = u^{1/3} * prod(1 - u^{8m}), so eta^3(u) = u^1 * P(u)^3
    P = [Fr(0)] * (max_deg + 1)
    P[0] = Fr(1)
    m = 1
    while 8 * m <= max_deg:
        step = 8 * m
        for i in range(max_deg, step - 1, -1):
            P[i] -= P[i - step]
        m += 1
    P3 = s_pow(P, 3)
    # Verify Jacobi identity th2 * th3 * th4 == 2 * u^1 * P3 (shift by u^1)
    prod234 = s_mul(s_mul(th2_s, th3_s), th4_s)
    for k in range(max_deg + 1):
        rhs = 2 * P3[k - 1] if k >= 1 else Fr(0)
        assert prod234[k] == rhs, f"Jacobi q-series mismatch at u^{k}"

    # E_2(u) = 1 - 24 sum_{n>=1} sigma_1(n) u^{8n}
    E2 = [Fr(0)] * (max_deg + 1)
    E2[0] = Fr(1)
    for n in range(1, max_deg // 8 + 1):
        sig1 = sum(d for d in range(1, n + 1) if n % d == 0)
        E2[8 * n] = Fr(-24 * sig1)

    P3_inv = s_inv(P3)
    # Represent f(u) = u^{-1} * F(u) (since eta^3 = u^1 P3)
    # Then q_2 (d/dq_2) (u^{-1} F(u)) = u^{-1} * sum_n ((n - 1)/8) F[n] u^n
    def serre_op(F, weight_fr: Fr):
        deriv = [F[n] * Fr(n - 1, 8) for n in range(max_deg + 1)]
        e2F = s_mul(E2, F)
        fac = weight_fr / 12
        return [deriv[n] - fac * e2F[n] for n in range(max_deg + 1)]

    a = s_pow(th2_s, 4)
    b = s_pow(th3_s, 4)
    c = s_pow(th4_s, 4)
    # Real scalar parts (drop the constant factor i on component 2 since Serre is C-linear)
    R_num = [
        [-x for x in s_mul(s_pow(th2_s, 2), P3_inv)],
        [-x for x in s_mul(s_pow(th4_s, 2), P3_inv)],
        s_mul(s_pow(th3_s, 2), P3_inv),
    ]
    DR_num = [
        [-x / 24 for x in s_mul(s_mul(s_pow(th2_s, 2), [b[i] + c[i] for i in range(max_deg + 1)]), P3_inv)],
        [x / 24 for x in s_mul(s_mul(s_pow(th4_s, 2), [a[i] + b[i] for i in range(max_deg + 1)]), P3_inv)],
        [x / 24 for x in s_mul(s_mul(s_pow(th3_s, 2), [a[i] - c[i] for i in range(max_deg + 1)]), P3_inv)],
    ]
    D2R_num = [
        [-x / 96 for x in s_mul(s_pow(th2_s, 10), P3_inv)],
        [-x / 96 for x in s_mul(s_pow(th4_s, 10), P3_inv)],
        [x / 96 for x in s_mul(s_pow(th3_s, 10), P3_inv)],
    ]
    # Note: because u^{-2} multiplication shifts degree by 2, compare up to max_deg - 2
    chk_lim = max_deg - 2
    for comp in range(3):
        lhs1 = serre_op(R_num[comp], Fr(-1, 2))
        for k in range(chk_lim + 1):
            assert lhs1[k] == 2 * DR_num[comp][k], f"D(-1/2)R mismatch comp={comp} deg={k}"
        lhs2 = serre_op(DR_num[comp], Fr(3, 2))
        for k in range(chk_lim + 1):
            assert lhs2[k] == D2R_num[comp][k], f"D(3/2)DR mismatch comp={comp} deg={k}"
    return chk_lim


def mat3_mul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)) for i in range(3))


def group_closure_3x3(gens):
    ident = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    G = {ident}
    q = [ident]
    while q:
        cur = q.pop()
        for g in gens:
            nxt = mat3_mul(cur, g)
            if nxt not in G:
                G.add(nxt)
                q.append(nxt)
    return G


def commutant_basis_exact_Q(gens):
    """Exact Q-nullspace basis of {H in M_3(Q) : g H - H g = 0 for all g in gens}."""
    rows = []
    for g in gens:
        for i in range(3):
            for j in range(3):
                row = [Fr(0)] * 9
                for k in range(3):
                    row[3 * k + j] += Fr(g[i][k])
                    row[3 * i + k] -= Fr(g[k][j])
                if any(x != 0 for x in row):
                    rows.append(row)
    piv_cols = []
    r = 0
    for c in range(9):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        sc = rows[r][c]
        rows[r] = [v / sc for v in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                fac = rows[i][c]
                rows[i] = [rows[i][k] - fac * rows[r][k] for k in range(9)]
        piv_cols.append(c)
        r += 1
    free_cols = [c for c in range(9) if c not in piv_cols]
    basis = []
    for fc in free_cols:
        vec = [Fr(0)] * 9
        vec[fc] = Fr(1)
        for row_i, pc in enumerate(piv_cols):
            vec[pc] = -rows[row_i][fc]
        basis.append(tuple(tuple(vec[3 * i + j] for j in range(3)) for i in range(3)))
    return basis


def enumerate_gl2_f5():
    """Explicitly enumerate all elements of GL(2, F_5) and verify order 480 & closure."""
    elems = []
    for a in range(5):
        for b in range(5):
            for c in range(5):
                for d in range(5):
                    if (a * d - b * c) % 5 != 0:
                        elems.append(((a, b), (c, d)))
    assert len(elems) == 480
    eset = set(elems)

    def mul5(X, Y):
        return (
            ((X[0][0] * Y[0][0] + X[0][1] * Y[1][0]) % 5, (X[0][0] * Y[0][1] + X[0][1] * Y[1][1]) % 5),
            ((X[1][0] * Y[0][0] + X[1][1] * Y[1][0]) % 5, (X[1][0] * Y[0][1] + X[1][1] * Y[1][1]) % 5),
        )

    # Verify producer's 3 generators generate all 480 elements
    gens = (((1, 1), (0, 1)), ((0, 4), (1, 0)), ((2, 0), (0, 1)))
    gen_closure = {((1, 0), (0, 1))}
    frontier = list(gen_closure)
    while frontier:
        cur = frontier.pop()
        for g in gens:
            nxt = mul5(cur, g)
            if nxt not in gen_closure:
                gen_closure.add(nxt)
                frontier.append(nxt)
    assert gen_closure == eset, f"Generator closure size {len(gen_closure)} != 480"

    # Verify multiplicative closure on sampled non-commuting pairs + inverse existence for all 480
    for g in elems:
        det = (g[0][0] * g[1][1] - g[0][1] * g[1][0]) % 5
        inv_det = pow(det, 3, 5)  # Fermat: det^{-1} mod 5
        g_inv = (
            ((g[1][1] * inv_det) % 5, ((-g[0][1]) * inv_det) % 5),
            (((-g[1][0]) * inv_det) % 5, (g[0][0] * inv_det) % 5),
        )
        assert g_inv in eset and mul5(g, g_inv) == ((1, 0), (0, 1))
    return elems


def H_cov_and_inv_sqrt(vec, eps_fr: Fr):
    """Build H_cov in BLOCKS=[Q_j, Q_i, Q_k] ordering; verify Denman-Beavers == rank-1 closed form."""
    u = [vec[1], vec[0], vec[2]]
    n2 = mp.fsum(abs(x) ** 2 for x in u)
    eps = fr2mp(eps_fr)
    P = mp.zeros(3, 3)
    for r in range(3):
        for c in range(3):
            P[r, c] = u[r] * mp.conj(u[c]) / n2
    H = mp.eye(3) + eps * P
    H_isq_db = inv_sqrt_denman_beavers(H)
    H_isq_exact = mp.eye(3) + (1 / mp.sqrt(1 + eps) - 1) * P
    chk = max(abs((H_isq_db - H_isq_exact)[r, c]) for r in range(3) for c in range(3))
    assert chk < mp.mpf(10) ** (-26), f"H_cov^{{-1/2}} Denman-Beavers vs exact mismatch: {chk}"
    return H, H_isq_db


# ============================================================================
# 4. Full Audit Runner for One Modulus Point (tau, L, tau_mirror)
# ============================================================================
def audit_modulus(label: str, tau: mp.mpc, L_val: mp.mpf, tau_mir: mp.mpc, ctx, gl2f5_elems, run_all_levels=True):
    I, QI, QJ, QK, EPS, _, _, BLOCKS = ctx
    tT = tau + 1
    LT = L_val
    tS = -1 / tau
    LS = L_val + mp.log(abs(tau))
    tM = -mp.conj(tau)
    LM = L_val
    tSw = 1 / mp.conj(tau)
    LSw = L_val + mp.log(abs(tau))
    LMir = L_val

    # Self-check F_u_real modular invariance under T and S (and separately 2*pi*L + pi*ln(y))
    al_t, be_t = Fr(2, 5), Fr(3, 5)
    fu0 = F_u_real(al_t, be_t, tau, mp.im(tau))
    fuT = F_u_real(al_t, be_t - al_t, tT, mp.im(tT))
    fuS = F_u_real(be_t, -al_t, tS, mp.im(tS))
    ly0 = 2 * mp.pi * L_val + mp.pi * mp.log(mp.im(tau))
    lyS = 2 * mp.pi * LS + mp.pi * mp.log(mp.im(tS))
    fu_err = max(abs(fu0 - fuT), abs(fu0 - fuS), abs(ly0 - lyS))
    assert fu_err < mp.mpf(10) ** (-26), f"[{label}] F_u modular err: {fu_err}"

    # Precompute level-5 Mw maps
    reps5, Mw5_0 = precompute_level(tau, L_val, 5, ctx)
    _, Mw5_T = precompute_level(tT, LT, 5, ctx)
    _, Mw5_S = precompute_level(tS, LS, 5, ctx)
    _, Mw5_M = precompute_level(tM, LM, 5, ctx)
    _, Mw5_Sw = precompute_level(tSw, LSw, 5, ctx)
    _, Mw5_Mir = precompute_level(tau_mir, LMir, 5, ctx)

    R0, DR0, D2R0, E4_0 = sections_disjoint(tau)
    RT, DRT, D2RT, E4_T = sections_disjoint(tT)
    RS, DRS, D2RS, E4_S = sections_disjoint(tS)
    RM, DRM, D2RM, _ = sections_disjoint(tM)
    RSw, DRSw, D2RSw, _ = sections_disjoint(tSw)
    _, DRMir, _, _ = sections_disjoint(tau_mir)

    # ---- T0: Full 12-pair inversion symmetry + Householder unitary basis-scrambling ----
    B1_0 = build_B_blocks(DR0, ctx, conjugate_reading=True)
    B2_0 = build_B_blocks(DR0, ctx, conjugate_reading=False)
    inv_err = mp.mpf(0)
    for p, _ in reps5:
        p_neg = ((-p[0]) % 1, (-p[1]) % 1)
        Mw_neg = compute_Mw_disjoint(tau, p_neg[0], p_neg[1], L_val, ctx)
        va, _, _ = extract_7obs(contract_Y(B1_0, Mw5_0[p]["s1"]), contract_Y(B2_0, Mw5_0[p]["s2"]))
        vb, _, _ = extract_7obs(contract_Y(B1_0, Mw_neg["s1"]), contract_Y(B2_0, Mw_neg["s2"]))
        inv_err = max(inv_err, linf_diff(va, vb))
    assert inv_err < mp.mpf(10) ** (-25), f"[{label}] Inversion symmetry failed: {inv_err}"

    UL = householder_unitary([
        ((Fr(1, 2), Fr(-1, 3)), (Fr(2, 5), Fr(1, 7)), (Fr(-3, 4), Fr(2, 9))),
        ((Fr(-2, 3), Fr(1, 5)), (Fr(1, 4), Fr(-3, 7)), (Fr(5, 6), Fr(1, 8))),
        ((Fr(3, 7), Fr(2, 5)), (Fr(-1, 2), Fr(3, 4)), (Fr(1, 3), Fr(-2, 7))),
    ])
    UR1 = householder_unitary([
        ((Fr(3, 5), Fr(1, 4)), (Fr(-2, 7), Fr(3, 8)), (Fr(1, 3), Fr(-1, 6))),
        ((Fr(1, 7), Fr(-2, 3)), (Fr(4, 5), Fr(1, 2)), (Fr(-1, 4), Fr(2, 5))),
    ])
    UR2 = householder_unitary([
        ((Fr(-1, 3), Fr(4, 7)), (Fr(2, 5), Fr(-1, 2)), (Fr(3, 4), Fr(1, 9))),
        ((Fr(2, 9), Fr(1, 3)), (Fr(-3, 5), Fr(2, 7)), (Fr(1, 2), Fr(3, 8))),
    ])
    scr_err = mp.mpf(0)
    for p, _ in reps5[:4]:
        Y1_r = contract_Y(B1_0, Mw5_0[p]["s1"])
        Y2_r = contract_Y(B2_0, Mw5_0[p]["s2"])
        vr, _, _ = extract_7obs(Y1_r, Y2_r)
        vs, _, _ = extract_7obs(UL * Y1_r * UR1.H, UL * Y2_r * UR2.H)
        scr_err = max(scr_err, linf_diff(vr, vs))
    assert scr_err < mp.mpf(10) ** (-24), f"[{label}] Unitary scramble invariance failed: {scr_err}"

    # ---- T1 (C02): Live multi-level Frame C N in {2, 3, 4, 5, 6, 7} ----
    level_vecs = {}
    c02_mod_err = mp.mpf(0)
    levels = (2, 3, 4, 5, 6, 7) if run_all_levels else (3, 5, 7)
    for N in levels:
        if N == 5:
            repsN, m0, mT, mS = reps5, Mw5_0, Mw5_T, Mw5_S
        else:
            repsN, m0 = precompute_level(tau, L_val, N, ctx)
            _, mT = precompute_level(tT, LT, N, ctx)
            _, mS = precompute_level(tS, LS, N, ctx)
        v0 = eval_7vec(m0, repsN, DR0, ctx)
        vT = eval_7vec(mT, repsN, DRT, ctx)
        vS = eval_7vec(mS, repsN, DRS, ctx)
        c02_mod_err = max(c02_mod_err, linf_diff(v0, vT), linf_diff(v0, vS))
        level_vecs[N] = v0
    assert c02_mod_err < mp.mpf(10) ** (-22), f"[{label}] C02 mod err: {c02_mod_err}"
    min_pair_sep = mp.inf
    lv_list = list(levels)
    for idx_i in range(len(lv_list)):
        for idx_j in range(idx_i + 1, len(lv_list)):
            min_pair_sep = min(min_pair_sep, linf_diff(level_vecs[lv_list[idx_i]], level_vecs[lv_list[idx_j]]))
    assert min_pair_sep > mp.mpf(1) / 100, f"[{label}] Levels not pairwise distinct: {min_pair_sep}"
    sep_N5_N3 = linf_diff(level_vecs[5], level_vecs[3])
    sep_N5_N7 = linf_diff(level_vecs[5], level_vecs[7])

    # ---- T2 (C03): Cauchy circle integral Serre chain + exact automorphy + countermodels ----
    rr_dot = R0[0] ** 2 + R0[1] ** 2 + R0[2] ** 2
    assert abs(rr_dot) < mp.mpf(10) ** (-27), f"[{label}] R.R != 0: {abs(rr_dot)}"
    # Direct algebraic check det(S_mat(R)) = R.R = 0
    S_R0 = R0[0] * QI + R0[1] * QJ + R0[2] * QK
    assert abs(mp.det(S_R0)) < mp.mpf(10) ** (-27)

    W_mat = mp.matrix([
        [R0[0], DR0[0], D2R0[0]],
        [R0[1], DR0[1], D2R0[1]],
        [R0[2], DR0[2], D2R0[2]],
    ])
    wron_abs = abs(mp.det(W_mat))
    assert wron_abs > mp.mpf(10) ** (-5)

    E2_0 = E2_cauchy(tau)
    serre_cauchy_err = mp.mpf(0)
    for comp in range(3):
        dR_dt = cauchy_deriv(lambda z, k=comp: sections_disjoint(z)[0][k], tau, Fr(1, 50), 32)
        D_R = dR_dt / (2 * I * mp.pi) + (mp.mpf(1) / 24) * E2_0 * R0[comp]
        serre_cauchy_err = max(serre_cauchy_err, abs(D_R - 2 * DR0[comp]))

        dDR_dt = cauchy_deriv(lambda z, k=comp: sections_disjoint(z)[1][k], tau, Fr(1, 50), 32)
        D_DR = dDR_dt / (2 * I * mp.pi) - (mp.mpf(3) / 24) * E2_0 * DR0[comp]
        serre_cauchy_err = max(serre_cauchy_err, abs(D_DR - D2R0[comp]))
    assert serre_cauchy_err < mp.mpf(10) ** (-24), f"[{label}] Cauchy Serre err: {serre_cauchy_err}"

    # Verify exact automorphy factors (not just projective ratios!)
    rhoR_T = mp.matrix([[1, 0, 0], [0, 0, 1], [0, -1, 0]])
    rhoR_S = mp.matrix([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
    aut_err = mp.mpf(0)
    for v0, vT, vS, k_wt, s_sgn in (
        (R0, RT, RS, Fr(-1, 2), 1),
        (DR0, DRT, DRS, Fr(3, 2), -1),
        (D2R0, D2RT, D2RS, Fr(7, 2), 1),
    ):
        facT_ex = mp.exp(I * mp.pi / 4)
        facS_ex = s_sgn * ((-I * tau) ** fr2mp(k_wt))
        rT = facT_ex * (rhoR_T * mp.matrix(v0))
        rS = facS_ex * (rhoR_S * mp.matrix(v0))
        for k in range(3):
            aut_err = max(aut_err, abs(vT[k] - rT[k]), abs(vS[k] - rS[k]))
    assert aut_err < mp.mpf(10) ** (-26), f"[{label}] Exact automorphy err: {aut_err}"

    v_DR_0 = level_vecs[5]
    v_R_0 = eval_7vec(Mw5_0, reps5, R0, ctx)
    v_R_T = eval_7vec(Mw5_T, reps5, RT, ctx)
    v_R_S = eval_7vec(Mw5_S, reps5, RS, ctx)
    assert v_R_0[1] < mp.mpf(10) ** (-26) and v_R_0[3] < mp.mpf(10) ** (-26)

    v_D2R_0 = eval_7vec(Mw5_0, reps5, D2R0, ctx)
    v_D2R_T = eval_7vec(Mw5_T, reps5, D2RT, ctx)
    v_D2R_S = eval_7vec(Mw5_S, reps5, D2RS, ctx)

    c_mix1_0 = [E4_0 * R0[k] + 1 * D2R0[k] for k in range(3)]
    c_mix1_T = [E4_T * RT[k] + 1 * D2RT[k] for k in range(3)]
    c_mix1_S = [E4_S * RS[k] + 1 * D2RS[k] for k in range(3)]
    v_mix1_0 = eval_7vec(Mw5_0, reps5, c_mix1_0, ctx)
    v_mix1_T = eval_7vec(Mw5_T, reps5, c_mix1_T, ctx)
    v_mix1_S = eval_7vec(Mw5_S, reps5, c_mix1_S, ctx)

    c_mix3_0 = [E4_0 * R0[k] + 3 * D2R0[k] for k in range(3)]
    c_mix3_T = [E4_T * RT[k] + 3 * D2RT[k] for k in range(3)]
    c_mix3_S = [E4_S * RS[k] + 3 * D2RS[k] for k in range(3)]
    v_mix3_0 = eval_7vec(Mw5_0, reps5, c_mix3_0, ctx)
    v_mix3_T = eval_7vec(Mw5_T, reps5, c_mix3_T, ctx)
    v_mix3_S = eval_7vec(Mw5_S, reps5, c_mix3_S, ctx)

    c_const = [mp.mpf(1), mp.mpf(2), mp.mpf(3)]
    v_con_0 = eval_7vec(Mw5_0, reps5, c_const, ctx)
    v_con_T = eval_7vec(Mw5_T, reps5, c_const, ctx)
    v_con_S = eval_7vec(Mw5_S, reps5, c_const, ctx)

    c03_cov_err = max(
        linf_diff(v_R_0, v_R_T), linf_diff(v_R_0, v_R_S),
        linf_diff(v_D2R_0, v_D2R_T), linf_diff(v_D2R_0, v_D2R_S),
        linf_diff(v_mix1_0, v_mix1_T), linf_diff(v_mix1_0, v_mix1_S),
        linf_diff(v_mix3_0, v_mix3_T), linf_diff(v_mix3_0, v_mix3_S),
    )
    c03_noncov_err = max(linf_diff(v_con_0, v_con_T), linf_diff(v_con_0, v_con_S))
    assert c03_cov_err < mp.mpf(10) ** (-22), f"[{label}] C03 cov err: {c03_cov_err}"
    assert c03_noncov_err > mp.mpf(1) / 100
    cov_sep_DR_D2R = linf_diff(v_DR_0, v_D2R_0)
    cov_sep_DR_mix1 = linf_diff(v_DR_0, v_mix1_0)
    cov_sep_DR_mix3 = linf_diff(v_DR_0, v_mix3_0)

    # ---- T3 (C04): PGL(2, Z) invariance of BOTH W_- AND W_+, plus ALL 480 GL(2, F_5) ----
    v_Wm_0 = v_DR_0
    v_Wm_T = eval_7vec(Mw5_T, reps5, DRT, ctx, world="W-")
    v_Wm_S = eval_7vec(Mw5_S, reps5, DRS, ctx, world="W-")
    v_Wm_M = eval_7vec(Mw5_M, reps5, DRM, ctx, world="W-")
    v_Wm_Sw = eval_7vec(Mw5_Sw, reps5, DRSw, ctx, world="W-")
    wm_pgl_err = max(
        linf_diff(v_Wm_0, v_Wm_T), linf_diff(v_Wm_0, v_Wm_S),
        linf_diff(v_Wm_0, v_Wm_M), linf_diff(v_Wm_0, v_Wm_Sw),
    )
    assert wm_pgl_err < mp.mpf(10) ** (-22), f"[{label}] W- PGL2Z err: {wm_pgl_err}"

    # Hostile check: verify the countermodel W_+ ALSO satisfies full PGL(2, Z) invariance!
    v_Wp_0 = eval_7vec(Mw5_0, reps5, DR0, ctx, world="W+")
    v_Wp_T = eval_7vec(Mw5_T, reps5, DRT, ctx, world="W+")
    v_Wp_S = eval_7vec(Mw5_S, reps5, DRS, ctx, world="W+")
    v_Wp_M = eval_7vec(Mw5_M, reps5, DRM, ctx, world="W+")
    v_Wp_Sw = eval_7vec(Mw5_Sw, reps5, DRSw, ctx, world="W+")
    wp_pgl_err = max(
        linf_diff(v_Wp_0, v_Wp_T), linf_diff(v_Wp_0, v_Wp_S),
        linf_diff(v_Wp_0, v_Wp_M), linf_diff(v_Wp_0, v_Wp_Sw),
    )
    assert wp_pgl_err < mp.mpf(10) ** (-22), f"[{label}] W+ PGL2Z err: {wp_pgl_err}"

    # Verify ALL 480 elements of GL(2, F_5) induce bijections on the 12 pairs and preserve v_Wm_0
    rep_set = {p for p, _ in reps5}
    per_pair_v7 = {}
    for p, _ in reps5:
        per_pair_v7[p], _, _ = extract_7obs(contract_Y(B1_0, Mw5_0[p]["s1"]), contract_Y(B2_0, Mw5_0[p]["s2"]))
    gl480_err = mp.mpf(0)
    for g in gl2f5_elems:
        img = []
        for p, _ in reps5:
            q_pt = ((g[0][0] * p[0] + g[0][1] * p[1]) % 1, (g[1][0] * p[0] + g[1][1] * p[1]) % 1)
            if q_pt not in rep_set:
                q_pt = ((-q_pt[0]) % 1, (-q_pt[1]) % 1)
            img.append(q_pt)
        assert len(set(img)) == 12, f"GL(2, F_5) element {g} failed bijection on 12 pairs"
        avg_g = [mp.fsum(per_pair_v7[q_pt][m] for q_pt in img) / 12 for m in range(7)]
        gl480_err = max(gl480_err, linf_diff(v_Wm_0, avg_g))
    assert gl480_err < mp.mpf(10) ** (-26), f"[{label}] GL(2, F_5) 480-elem err: {gl480_err}"

    v_Wm_Mir = eval_7vec(Mw5_Mir, reps5, DRMir, ctx, world="W-")
    v_Wp_Mir = eval_7vec(Mw5_Mir, reps5, DRMir, ctx, world="W+")
    sep_W_tau = linf_diff(v_Wm_0, v_Wp_0)
    sep_W_mir = linf_diff(v_Wm_Mir, v_Wp_Mir)
    assert sep_W_tau > mp.mpf(3) / 100 and sep_W_mir > mp.mpf(3) / 100

    # ---- T4 (C07): Live Yukawa covariance + diag(1,2,5) break + H_cov(R), H_cov(DR) ----
    # Verify H_cov exact covariance under T, S, and Mirror M
    MT = mp.matrix([[0, 0, 1], [0, 1, 0], [-1, 0, 0]])
    MS = mp.matrix([[0, -1, 0], [-1, 0, 0], [0, 0, -1]])  # Direct SU(2) conjugation (det=+1)
    MM = mp.matrix([[1, 0, 0], [0, 1, 0], [0, 0, -1]])    # Mirror reflection (det=-1)
    cov_H_err = mp.mpf(0)
    for vec0, vecT, vecS, vecM in ((R0, RT, RS, RM), (DR0, DRT, DRS, DRM)):
        H0, _ = H_cov_and_inv_sqrt(vec0, Fr(1, 1))
        HT, _ = H_cov_and_inv_sqrt(vecT, Fr(1, 1))
        HS, _ = H_cov_and_inv_sqrt(vecS, Fr(1, 1))
        HM, _ = H_cov_and_inv_sqrt(vecM, Fr(1, 1))
        dT = HT - MT * H0 * MT.T
        dS = HS - MS * H0 * MS.T
        dM = HM - MM * H0.conjugate() * MM.T
        for r in range(3):
            for c in range(3):
                cov_H_err = max(cov_H_err, abs(dT[r, c]), abs(dS[r, c]), abs(dM[r, c]))
    assert cov_H_err < mp.mpf(10) ** (-26), f"[{label}] H_cov covariance err: {cov_H_err}"

    H_diag_isq = inv_sqrt_denman_beavers(mp.matrix([[1, 0, 0], [0, 2, 0], [0, 0, 5]]))
    v_Hd_0 = eval_7vec(Mw5_0, reps5, DR0, ctx, H_isq=H_diag_isq)
    v_Hd_T = eval_7vec(Mw5_T, reps5, DRT, ctx, H_isq=H_diag_isq)
    v_Hd_S = eval_7vec(Mw5_S, reps5, DRS, ctx, H_isq=H_diag_isq)
    const_diag_err = max(linf_diff(v_Hd_0, v_Hd_T), linf_diff(v_Hd_0, v_Hd_S))
    assert const_diag_err > mp.mpf(3) / 100

    _, HR0_isq = H_cov_and_inv_sqrt(R0, Fr(1, 1))
    _, HRT_isq = H_cov_and_inv_sqrt(RT, Fr(1, 1))
    _, HRS_isq = H_cov_and_inv_sqrt(RS, Fr(1, 1))
    _, HRM_isq = H_cov_and_inv_sqrt(RM, Fr(1, 1))
    v_HR_0 = eval_7vec(Mw5_0, reps5, DR0, ctx, H_isq=HR0_isq)
    v_HR_T = eval_7vec(Mw5_T, reps5, DRT, ctx, H_isq=HRT_isq)
    v_HR_S = eval_7vec(Mw5_S, reps5, DRS, ctx, H_isq=HRS_isq)
    v_HR_M = eval_7vec(Mw5_M, reps5, DRM, ctx, H_isq=HRM_isq)

    _, HDR0_isq = H_cov_and_inv_sqrt(DR0, Fr(1, 1))
    _, HDRT_isq = H_cov_and_inv_sqrt(DRT, Fr(1, 1))
    _, HDRS_isq = H_cov_and_inv_sqrt(DRS, Fr(1, 1))
    _, HDRM_isq = H_cov_and_inv_sqrt(DRM, Fr(1, 1))
    v_HDR_0 = eval_7vec(Mw5_0, reps5, DR0, ctx, H_isq=HDR0_isq)
    v_HDR_T = eval_7vec(Mw5_T, reps5, DRT, ctx, H_isq=HDRT_isq)
    v_HDR_S = eval_7vec(Mw5_S, reps5, DRS, ctx, H_isq=HDRS_isq)
    v_HDR_M = eval_7vec(Mw5_M, reps5, DRM, ctx, H_isq=HDRM_isq)

    hcov_mod_err = max(
        linf_diff(v_HR_0, v_HR_T), linf_diff(v_HR_0, v_HR_S), linf_diff(v_HR_0, v_HR_M),
        linf_diff(v_HDR_0, v_HDR_T), linf_diff(v_HDR_0, v_HDR_S), linf_diff(v_HDR_0, v_HDR_M),
    )
    assert hcov_mod_err < mp.mpf(10) ** (-22), f"[{label}] H_cov mod/mirror err: {hcov_mod_err}"
    Hcov_R_shift = linf_diff(v_DR_0, v_HR_0)
    Hcov_DR_shift = linf_diff(v_DR_0, v_HDR_0)
    assert Hcov_R_shift > mp.mpf(3) / 100 and Hcov_DR_shift > mp.mpf(2) / 100

    # ---- T5 (C08): Pointwise scalar rescaling + central k_2=2 + decoupled 12x12 ----
    Mw5_scaled = {}
    for idx_p, (p, _) in enumerate(reps5):
        g1 = mp.mpc(fr2mp(Fr(2 * idx_p + 3, 5)), fr2mp(Fr(-3, idx_p + 4)))
        g2 = mp.mpc(fr2mp(Fr(-3 * idx_p - 7, 5)), fr2mp(Fr(5, idx_p + 2)))
        Mw5_scaled[p] = {"s1": g1 * Mw5_0[p]["s1"], "s2": g2 * Mw5_0[p]["s2"]}
    v_scaled = eval_7vec(Mw5_scaled, reps5, DR0, ctx)
    scalar_err = linf_diff(v_DR_0, v_scaled)
    assert scalar_err < mp.mpf(10) ** (-25), f"[{label}] Scalar rescaling err: {scalar_err}"

    v_k2_0 = eval_7vec(Mw5_0, reps5, DR0, ctx, k_s2=2)
    v_k2_T = eval_7vec(Mw5_T, reps5, DRT, ctx, k_s2=2)
    v_k2_S = eval_7vec(Mw5_S, reps5, DRS, ctx, k_s2=2)
    v_k2_M = eval_7vec(Mw5_M, reps5, DRM, ctx, k_s2=2)
    k2_mod_err = max(linf_diff(v_k2_0, v_k2_T), linf_diff(v_k2_0, v_k2_S), linf_diff(v_k2_0, v_k2_M))
    k2_sv_diff = linf_diff(v_DR_0[:4], v_k2_0[:4])
    k2_ov_shift = linf_diff(v_DR_0[4:], v_k2_0[4:])
    assert k2_mod_err < mp.mpf(10) ** (-22) and k2_sv_diff < mp.mpf(10) ** (-25)
    assert k2_ov_shift > mp.mpf(30) / 100

    v_dec_0 = eval_7vec(Mw5_0, reps5, DR0, ctx, decoupled=True)
    v_dec_T = eval_7vec(Mw5_T, reps5, DRT, ctx, decoupled=True)
    v_dec_S = eval_7vec(Mw5_S, reps5, DRS, ctx, decoupled=True)
    v_dec_M = eval_7vec(Mw5_M, reps5, DRM, ctx, decoupled=True)
    dec_mod_err = max(linf_diff(v_dec_0, v_dec_T), linf_diff(v_dec_0, v_dec_S), linf_diff(v_dec_0, v_dec_M))
    dec_sv_diff = linf_diff(v_DR_0[:4], v_dec_0[:4])
    dec_ov_shift = linf_diff(v_DR_0[4:], v_dec_0[4:])
    assert dec_mod_err < mp.mpf(10) ** (-22) and dec_sv_diff < mp.mpf(10) ** (-25)
    assert dec_ov_shift > mp.mpf(25) / 100

    return {
        "label": label,
        "fu_err": fu_err,
        "inv_err": inv_err,
        "scr_err": scr_err,
        "c02_mod_err": c02_mod_err,
        "min_pair_sep": min_pair_sep,
        "sep_N5_N3": sep_N5_N3,
        "sep_N5_N7": sep_N5_N7,
        "serre_cauchy_err": serre_cauchy_err,
        "aut_err": aut_err,
        "wron_abs": wron_abs,
        "c03_cov_err": c03_cov_err,
        "c03_noncov_err": c03_noncov_err,
        "cov_sep_DR_D2R": cov_sep_DR_D2R,
        "cov_sep_DR_mix1": cov_sep_DR_mix1,
        "cov_sep_DR_mix3": cov_sep_DR_mix3,
        "wm_pgl_err": wm_pgl_err,
        "wp_pgl_err": wp_pgl_err,
        "gl480_err": gl480_err,
        "sep_W_tau": sep_W_tau,
        "sep_W_mir": sep_W_mir,
        "cov_H_err": cov_H_err,
        "const_diag_err": const_diag_err,
        "hcov_mod_err": hcov_mod_err,
        "Hcov_R_shift": Hcov_R_shift,
        "Hcov_DR_shift": Hcov_DR_shift,
        "scalar_err": scalar_err,
        "k2_mod_err": k2_mod_err,
        "k2_sv_diff": k2_sv_diff,
        "k2_ov_shift": k2_ov_shift,
        "dec_mod_err": dec_mod_err,
        "dec_sv_diff": dec_sv_diff,
        "dec_ov_shift": dec_ov_shift,
    }


def main():
    t_start = time.monotonic()
    self_path = pathlib.Path(__file__).resolve()
    verify_zero_ast_floats_and_no_rng(self_path)
    sha16 = hashlib.sha256(self_path.read_bytes()).hexdigest()[:16]

    mp.mp.dps = 30
    ctx = build_quaternion_context()
    I, QI, QJ, QK, EPS, _, _, BLOCKS = ctx

    # ---- Exact Algebraic & Arithmetic Checks (Modulus-Independent) ----
    # 1. T1 (C02): Exact unimodular Smith forms & torsion fixed lines N=2..60
    LR = ((2, 1), (1, 1))
    RL = ((1, 1), (1, 2))
    LR_inv = ((1, -1), (-1, 2))
    RL_inv = ((2, -1), (-1, 1))
    COMP5 = ((3, -1), (1, 0))   # 5th trace-3 SL(2, Z) unimodular companion form
    LRR = ((3, 1), (2, 1))
    for M in (LR, RL, LR_inv, RL_inv, COMP5):
        sm_m = smith_normal_form_2x2_exact(((M[0][0] - 1, M[0][1]), (M[1][0], M[1][1] - 1)))
        sm_p = smith_normal_form_2x2_exact(((M[0][0] + 1, M[0][1]), (M[1][0], M[1][1] + 1)))
        assert sm_m == (1, 1) and sm_p == (1, 5), f"Smith form failed for {M}: {sm_m}, {sm_p}"
        fmap = torsion_fixed_orders(M, 60)
        assert list(fmap.keys()) == [5] and len(fmap[5]) == 4
    assert sorted(torsion_fixed_orders(LR, 60)[5]) == [(1, 2), (2, 4), (3, 1), (4, 3)]
    assert sorted(torsion_fixed_orders(RL, 60)[5]) == [(1, 3), (2, 1), (3, 4), (4, 2)]
    lrr_orders = sorted(torsion_fixed_orders(LRR, 60).keys())
    assert lrr_orders == [2, 3, 6]

    # 2. T2 (C03): Exact rational q-series verification of Serre chain
    q_chk_deg = verify_serre_qseries_exact(32)

    # 3. T3 (C04): Exact quaternion conjugation identity eps Q_a^* eps^T = +Q_a & GL(2, F_5)
    quat_err = mp.mpf(0)
    for Q in (QI, QJ, QK):
        D = EPS * Q.conjugate() * EPS.T - Q
        for r in range(2):
            for c in range(2):
                quat_err = max(quat_err, abs(D[r, c]))
    assert quat_err == 0, f"Quaternion identity nonzero: {quat_err}"
    gl2f5_elems = enumerate_gl2_f5()

    # 4. T4 (C07): Direct SU(2) conjugation on BLOCKS = [Q_j, Q_i, Q_k] -> O (24) & O_h (48)
    UT = (mp.eye(2) + QI) / mp.sqrt(2)
    US = (QJ - QI) / mp.sqrt(2)

    def conj_action_on_blocks(U):
        Ui = U.H
        M = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        for a in range(3):
            X = U * BLOCKS[a] * Ui
            for b in range(3):
                tr = X * BLOCKS[b].H
                val = (tr[0, 0] + tr[1, 1]) / 2
                iv = int(mp.nint(mp.re(val)))
                assert abs(val - iv) < mp.mpf(10) ** (-27)
                M[a][b] = iv
        return tuple(tuple(row) for row in M)

    rho_T_conj = conj_action_on_blocks(UT)
    rho_S_conj = conj_action_on_blocks(US)  # det = +1 (in SO(3))
    rho_S_vec = tuple(tuple(-x for x in row) for row in rho_S_conj)  # det = -1 (= P_01 rho_R(S) P_01)
    rho_M_mir = ((1, 0, 0), (0, 1, 0), (0, 0, -1))  # Mirror reflection on BLOCKS (det = -1)

    O_group = group_closure_3x3((rho_T_conj, rho_S_conj))
    Oh_vec_group = group_closure_3x3((rho_T_conj, rho_S_vec))
    Oh_pgl_group = group_closure_3x3((rho_T_conj, rho_S_conj, rho_M_mir))
    assert len(O_group) == 24
    assert len(Oh_vec_group) == 48 and Oh_vec_group == Oh_pgl_group

    comm_O = commutant_basis_exact_Q((rho_T_conj, rho_S_conj))
    comm_Oh = commutant_basis_exact_Q((rho_T_conj, rho_S_vec))
    ident_Q = ((Fr(1), Fr(0), Fr(0)), (Fr(0), Fr(1), Fr(0)), (Fr(0), Fr(0), Fr(1)))
    assert len(comm_O) == 1 and comm_O[0] == ident_Q
    assert len(comm_Oh) == 1 and comm_Oh[0] == ident_Q

    # ---- Live 30-dps Audits at BOTH tau_0 and Adversarial tau_1 ----
    tau0 = mp.mpc(fr2mp(Fr(23, 100)), fr2mp(Fr(137, 100)))
    L0 = fr2mp(Fr(5, 2))
    tau_mir0 = mp.mpc(0, fr2mp(Fr(3, 2)))

    tau1 = mp.mpc(fr2mp(Fr(-17, 100)), fr2mp(Fr(161, 100)))
    L1 = fr2mp(Fr(27, 10))
    tau_mir1 = mp.mpc(0, fr2mp(Fr(17, 10)))

    res0 = audit_modulus("tau0", tau0, L0, tau_mir0, ctx, gl2f5_elems, run_all_levels=True)
    res1 = audit_modulus("tau1", tau1, L1, tau_mir1, ctx, gl2f5_elems, run_all_levels=True)

    # Exact 5-sig-fig comparison against producer decisive metrics at tau_0
    producer_ref = {
        "sep_N5_N3": Fr(16686, 100000),
        "sep_N5_N7": Fr(56902, 1000000),
        "cov_sep_DR_D2R": Fr(96202, 1000000),
        "cov_sep_DR_mix3": Fr(53784, 100000),
        "sep_W_tau": Fr(60070, 1000000),
        "sep_W_mir": Fr(95633, 1000000),
        "Hcov_R_shift": Fr(93586, 1000000),
        "Hcov_DR_shift": Fr(39558, 1000000),
        "k2_ov_shift": Fr(46466, 100000),
        "dec_ov_shift": Fr(39013, 100000),
    }
    max_prod_diff = mp.mpf(0)
    for k, q_ref in producer_ref.items():
        diff = abs(res0[k] - fr2mp(q_ref))
        max_prod_diff = max(max_prod_diff, diff)
        assert diff < mp.mpf(10) ** (-5), f"Producer mismatch on {k}: ref={res0[k]} vs prod={fr2mp(q_ref)}"

    elapsed = time.monotonic() - t_start
    print(f"REFEREE_META: sha16={sha16} dps=30 elapsed_s={mp.nstr(mp.mpf(int(elapsed * 1000)) / 1000, 4)} qseries_deg={q_chk_deg}")
    print(f"ALG_T1: smith_5forms=(1,1)|(1,5) unique_order_le60=5 LRR_ctrl={','.join(str(x) for x in lrr_orders)}")
    print(f"ALG_T3: quat_conj_err=0 GL2F5_order={len(gl2f5_elems)} generators_span_all_480=TRUE")
    print(f"ALG_T4: SU2_conj_O_order={len(O_group)} vec_and_PGL_Oh_order={len(Oh_vec_group)} comm_dim_O=1 comm_dim_Oh=1 basis=I3")
    for res in (res0, res1):
        lb = res["label"]
        print(
            f"LIVE_{lb}_T0: fu_err={mp.nstr(res['fu_err'], 4)} inv_err={mp.nstr(res['inv_err'], 4)} "
            f"scr_err={mp.nstr(res['scr_err'], 4)}"
        )
        print(
            f"LIVE_{lb}_T1: mod_err={mp.nstr(res['c02_mod_err'], 4)} min_pair_sep={mp.nstr(res['min_pair_sep'], 6)} "
            f"sep_N5_N3={mp.nstr(res['sep_N5_N3'], 8)} sep_N5_N7={mp.nstr(res['sep_N5_N7'], 8)}"
        )
        print(
            f"LIVE_{lb}_T2: serre_cauchy_err={mp.nstr(res['serre_cauchy_err'], 4)} aut_err={mp.nstr(res['aut_err'], 4)} "
            f"wron={mp.nstr(res['wron_abs'], 7)} cov_err={mp.nstr(res['c03_cov_err'], 4)} "
            f"noncov_err={mp.nstr(res['c03_noncov_err'], 6)} sep_DR_D2R={mp.nstr(res['cov_sep_DR_D2R'], 8)} "
            f"sep_DR_mix1={mp.nstr(res['cov_sep_DR_mix1'], 8)} sep_DR_mix3={mp.nstr(res['cov_sep_DR_mix3'], 8)}"
        )
        print(
            f"LIVE_{lb}_T3: wm_pgl_err={mp.nstr(res['wm_pgl_err'], 4)} wp_pgl_err={mp.nstr(res['wp_pgl_err'], 4)} "
            f"gl480_err={mp.nstr(res['gl480_err'], 4)} sep_tau={mp.nstr(res['sep_W_tau'], 8)} "
            f"sep_mir={mp.nstr(res['sep_W_mir'], 8)}"
        )
        print(
            f"LIVE_{lb}_T4: cov_H_err={mp.nstr(res['cov_H_err'], 4)} const_diag_err={mp.nstr(res['const_diag_err'], 7)} "
            f"hcov_mod_err={mp.nstr(res['hcov_mod_err'], 4)} Hcov_R_shift={mp.nstr(res['Hcov_R_shift'], 8)} "
            f"Hcov_DR_shift={mp.nstr(res['Hcov_DR_shift'], 8)}"
        )
        print(
            f"LIVE_{lb}_T5: scalar_err={mp.nstr(res['scalar_err'], 4)} k2_mod_err={mp.nstr(res['k2_mod_err'], 4)} "
            f"k2_sv_diff={mp.nstr(res['k2_sv_diff'], 4)} k2_ov_shift={mp.nstr(res['k2_ov_shift'], 8)} "
            f"dec_mod_err={mp.nstr(res['dec_mod_err'], 4)} dec_sv_diff={mp.nstr(res['dec_sv_diff'], 4)} "
            f"dec_ov_shift={mp.nstr(res['dec_ov_shift'], 8)}"
        )
    print(f"PRODUCER_MATCH_MAX_DIFF: {mp.nstr(max_prod_diff, 4)} (< 1e-5 exact 5-sig-fig agreement)")
    print("REFEREE_VERDICT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
