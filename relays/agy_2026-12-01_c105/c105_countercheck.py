#!/usr/bin/env python3
"""Zero-trust disjoint cold-room countercheck for AGY-C105 (Roadmap Step 2, SM-C15, 0 of 19).

Enforces Guardrails 1-6 (specifically Guardrail 6 Zero-Trust Countercheck Rule):
- Zero shared imports with c105_frame_c_four_options_second_computation_producer.py; zero echoed booleans.
- Disjoint mathematical algorithms on every layer:
  1. Serre derivative S(tau) via 4th-order complex central difference of R(tau) + (1/24) E_2(tau) R(tau).
  2. Kronecker constant term a_{0,s} via 8-point Cauchy contour integral of K_s(z) around |z| = 10^-8.
  3. 3x3 SVD via custom 25-line One-Sided Complex Jacobi orthogonalization (zero mp.svd_c calls).
  4. Unitary basis-scrambling via 12 Cayley skew-Hermitian U(3)^3 triples (all 66 pairwise distances > 1/10).
  5. Canonical L_2(tau) via mirror-folded bilinear interpolation in (x, ln y).
  6. Option (a) via 100% GRID-FREE direct evaluation along 240 independent 36-letter closed geodesics.
  7. Option (b) via 2D midpoint quadrature in (x, y) + uniform-u cusp midpoints + exact (5/12, 7/12) tail.
- Zero AST float/complex literals; zero JSON floats; zero Standard-Model nouns; zero NINETEEN tokens.
"""

import hashlib
import json
import pathlib
import sys
import mpmath as mp
import numpy as np

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
B1667_JSON = REPO_ROOT / "frontier/B1667_the_canonical_cusp/verification/the_canonical_cusp.json"
B1927_JSON = (
    REPO_ROOT
    / "frontier/B1927_the_canonical_end_is_covariant_the_read_out_needs_no_chosen_end_and_analyticity_picks_the_length_two_horocycle/verification/grid.json"
)
B1940_V2_JSON = (
    REPO_ROOT / "frontier/B1940_the_area_options_corrected_in_extended_precision/verification/BIG_RUN_VALUES_v2.json"
)
B1932_V1_JSON = (
    REPO_ROOT
    / "frontier/B1932_the_big_runs_values_committed_frame_c_with_the_exact_weight_in_four_declared_options/verification/BIG_RUN_VALUES.json"
)

SHA_B1940_V2 = "9ece85e154238ae9c1fc3dc1664fbb3230a818096a3fcb608a5e22efca168115"
SHA_B1932_V1 = "df1c9bee002ecf5eeb7f1f360e497a5c091bf092cdbaa499352ea3201d02b536"

OPT_KEYS = (
    "W-|a (move count)",
    "W-|b (area)",
    "W+|a (move count)",
    "W+|b (area)",
)

ONE = np.float64(1)
TWO = np.float64(2)
PI_NP = np.pi
IU = np.sqrt(np.complex128(-1))
EULER_NP = np.euler_gamma

mp.mp.dps = 65
PSI_SUM_TENTHS = {
    r: np.float64(mp.nstr(mp.psi(0, mp.mpf(r) / 10) + mp.psi(0, 1 - mp.mpf(r) / 10), 25))
    for r in range(1, 10)
}


# ============================================================================
# 1. Disjoint mpmath primitives: Richardson FD Serre, Cauchy contour a_0, One-Sided Jacobi SVD
# ============================================================================
def _null_R_mp(tau):
    q4 = mp.exp(mp.pi * mp.j * tau / 4)
    q1 = mp.exp(mp.pi * mp.j * tau)
    q2 = q1 * q1
    eps = mp.mpf(10) ** (-(mp.mp.dps + 5))

    s2 = mp.mpc(0)
    n = 0
    while True:
        pw = q2 ** (n * (n + 1) // 2)
        s2 += pw
        if abs(pw) < eps and n > 2:
            break
        n += 1
    t2 = 2 * q4 * s2

    t3, t4 = mp.mpc(1), mp.mpc(1)
    n = 1
    while True:
        pw = q1 ** (n * n)
        t3 += 2 * pw
        t4 += (2 * pw) if ((n & 1) == 0) else (-2 * pw)
        if abs(pw) < eps and n > 2:
            break
        n += 1

    den = mp.pi * t2 * t3 * t4
    return (-(t2 * t2) / den, -(t4 * t4) / den, mp.j * (t3 * t3) / den), den


def _e2_mp(tau):
    q2 = mp.exp(2 * mp.pi * mp.j * tau)
    eps = mp.mpf(10) ** (-(mp.mp.dps + 5))
    s = mp.mpc(0)
    n = 1
    while True:
        qn = q2 ** n
        term = n * qn / (1 - qn)
        s += term
        if abs(term) < eps and n > 2:
            break
        n += 1
    return 1 - 24 * s


def serre_richardson_mp(tau):
    """Compute S(tau) = pi * (D_q R + (1/24) E_2 R) via 4-point central difference of R(tau)."""
    r0, den0 = _null_R_mp(tau)
    h = mp.mpf(10) ** (-max(10, mp.mp.dps // 5))
    rp1, _ = _null_R_mp(tau + h)
    rm1, _ = _null_R_mp(tau - h)
    rp2, _ = _null_R_mp(tau + 2 * h)
    rm2, _ = _null_R_mp(tau - 2 * h)
    e2 = _e2_mp(tau)

    a_vec = []
    for k in range(3):
        dr_dtau = (8 * (rp1[k] - rm1[k]) - (rp2[k] - rm2[k])) / (12 * h)
        dq_r = dr_dtau / (2 * mp.pi * mp.j)
        a_vec.append(mp.pi * (dq_r + (e2 / 24) * r0[k]))
    ai, aj, ak = a_vec
    S = mp.matrix([[mp.j * ai, aj + mp.j * ak], [-aj + mp.j * ak, -mp.j * ai]])
    aic, ajc, akc = mp.conj(ai), mp.conj(aj), mp.conj(ak)
    St = mp.matrix([[mp.j * aic, ajc + mp.j * akc], [-ajc + mp.j * akc, -mp.j * aic]])
    return S, St, den0, r0


def jchar_z_mp(a_t, b_t, z_val, tau, q1):
    """Direct definition sum_{n in Z} exp(pi i (n + a)^2 tau + 2 pi i (n + a)(z + b)) via reduced shift."""
    ar_t = ((a_t + 5) % 10) - 5
    br_t = ((b_t + 5) % 10) - 5
    l = (b_t - br_t) // 10
    ar = mp.mpf(ar_t) / 10
    br = mp.mpf(br_t) / 10
    z_step = mp.exp(2 * mp.pi * mp.j * (z_val + br + ar * tau))
    z_inv = 1 / z_step
    eps = mp.mpf(10) ** (-(mp.mp.dps + 5))
    s0 = mp.mpc(1)
    zp, zm = mp.mpc(1), mp.mpc(1)
    n = 1
    while True:
        zp *= z_step
        zm *= z_inv
        qn2 = q1 ** (n * n)
        s0 += qn2 * (zp + zm)
        if abs(qn2) * (abs(zp) + abs(zm)) < eps and n > 2:
            break
        n += 1
    pref = mp.exp(2 * mp.pi * mp.j * ar * l + mp.pi * mp.j * (ar * ar) * tau + 2 * mp.pi * mp.j * ar * (z_val + br))
    return pref * s0


def j1_odd_mp(z_val, tau, q1):
    """Direct odd half-period series J_{(1/2, 1/2)}(z | tau) = -J_1(z | tau); note J_1(z) = 2 q^(1/4) sum (-1)^n q^(n(n+1)) sin((2n+1) pi z)."""
    q4 = mp.exp(mp.pi * mp.j * tau / 4)
    q2 = q1 * q1
    eps = mp.mpf(10) ** (-(mp.mp.dps + 5))
    s = mp.mpc(0)
    n = 0
    while True:
        pw = q2 ** (n * (n + 1) // 2)
        sgn = -1 if (n & 1) else 1
        s += sgn * pw * mp.sin((2 * n + 1) * mp.pi * z_val)
        if abs(pw) < eps and n > 2:
            break
        n += 1
    return 2 * q4 * s


def cauchy_a0_mag_mp(ca_t, cb_t, tc0, den0, tau, q1):
    """Extract Laurent constant a_{0,s} of K_s(z) = den0 * J(c_s; z) / (J(c_s; 0) * J_1(z)) via 8-point Cauchy contour."""
    rad = mp.mpf(10) ** (-8)
    acc = mp.mpc(0)
    for r in range(8):
        zr = rad * mp.exp(2 * mp.pi * mp.j * mp.mpf(r) / 8)
        tcz = jchar_z_mp(ca_t, cb_t, zr, tau, q1)
        j1z = j1_odd_mp(zr, tau, q1)
        acc += den0 * tcz / (tc0 * j1z)
    return abs(acc / 8)


def svd3_jacobi_asc(Y):
    """Custom One-Sided Complex Jacobi 3x3 SVD on W = Y^H (disjoint from mp.svd_c)."""
    w = [[mp.conj(Y[c, r]) for r in range(3)] for c in range(3)]
    u = [[mp.mpc(1 if r == c else 0) for r in range(3)] for c in range(3)]
    eps2 = mp.mpf(10) ** (-(2 * mp.mp.dps - 8))
    for _ in range(7):
        nrms = [mp.re(w[c][0] * mp.conj(w[c][0]) + w[c][1] * mp.conj(w[c][1]) + w[c][2] * mp.conj(w[c][2])) for c in range(3)]
        order = sorted(range(3), key=lambda k: nrms[k], reverse=True)
        if order != [0, 1, 2]:
            w = [w[k] for k in order]
            u = [u[k] for k in order]
            nrms = [nrms[k] for k in order]
        moved = False
        for p, q in ((0, 1), (0, 2), (1, 2)):
            gpq = mp.conj(w[p][0]) * w[q][0] + mp.conj(w[p][1]) * w[q][1] + mp.conj(w[p][2]) * w[q][2]
            ag2 = mp.re(gpq * mp.conj(gpq))
            if ag2 <= eps2 * nrms[p] * nrms[q]:
                continue
            moved = True
            ag = mp.sqrt(ag2)
            ph = gpq / ag
            ph_c = mp.conj(ph)
            tau_j = (nrms[q] - nrms[p]) / (2 * ag)
            t = (1 / (abs(tau_j) + mp.sqrt(1 + tau_j * tau_j))) * (-1 if tau_j < 0 else 1)
            cs = 1 / mp.sqrt(1 + t * t)
            sn = t * cs
            wp, wq = w[p], w[q]
            up, uq = u[p], u[q]
            s_phc, s_ph = sn * ph_c, sn * ph
            w[p] = [cs * wp[r] - s_phc * wq[r] for r in range(3)]
            w[q] = [s_ph * wp[r] + cs * wq[r] for r in range(3)]
            u[p] = [cs * up[r] - s_phc * uq[r] for r in range(3)]
            u[q] = [s_ph * up[r] + cs * uq[r] for r in range(3)]
            nrms[p] = mp.re(w[p][0] * mp.conj(w[p][0]) + w[p][1] * mp.conj(w[p][1]) + w[p][2] * mp.conj(w[p][2]))
            nrms[q] = mp.re(w[q][0] * mp.conj(w[q][0]) + w[q][1] * mp.conj(w[q][1]) + w[q][2] * mp.conj(w[q][2]))
        if not moved:
            break
    svs = [mp.sqrt(mp.re(w[c][0] * mp.conj(w[c][0]) + w[c][1] * mp.conj(w[c][1]) + w[c][2] * mp.conj(w[c][2]))) for c in range(3)]
    asc = sorted(range(3), key=lambda k: svs[k])
    s_asc = [svs[k] for k in asc]
    U_asc = mp.matrix([[u[asc[c]][r] for c in range(3)] for r in range(3)])
    return s_asc, U_asc


def kronecker_cs_cc_mp(u1_t, u2_t, tau):
    u1_m, u2_m = u1_t % 10, u2_t % 10
    u1, u2 = mp.mpf(u1_m) / 10, mp.mpf(u2_m) / 10
    x, y = mp.re(tau), mp.im(tau)
    if u1_m == 0:
        tm0 = (mp.pi ** 2 / 3) * y if u2_m == 0 else y * (mp.pi ** 2) / (mp.sin(mp.pi * u2) ** 2)
        tk0 = 2 * mp.pi * mp.euler - mp.pi * mp.log(y) - 2 * mp.pi * mp.log(2)
    else:
        tm0 = mp.mpf(0)
        tk0 = -mp.pi * (mp.psi(0, u1) + mp.psi(0, 1 - u1) + 2 * mp.log(2) + mp.log(y))
    sb = mp.mpf(0)
    tol = mp.mpf(10) ** (-(mp.mp.dps + 5))
    for sgn in (1, -1):
        m = 0 if sgn == 1 else -1
        while True:
            if not (m == 0 and u1_m == 0):
                mu = m + u1
                absm = abs(mu)
                mag = mp.exp(-2 * mp.pi * absm * y)
                zp = mag * mp.exp(mp.j * 2 * mp.pi * (mu * x + u2))
                sb += (2 * mp.pi / absm) * mp.re(zp / (1 - zp))
                if mag < tol and abs(m) > 2:
                    break
            m += sgn
    return tm0 + tk0 + sb + mp.pi * mp.log(y) - 2 * mp.pi * (mp.euler + mp.log(mp.pi))


def _pencil_cc_mp(S_op, M_op):
    qi = mp.matrix([[mp.j, 0], [0, -mp.j]])
    qj = mp.matrix([[0, 1], [-1, 0]])
    qk = mp.matrix([[0, mp.j], [mp.j, 0]])
    C = (qj, qi, qk)
    Y = mp.matrix(3, 3)
    for a in range(3):
        L = C[a].T * qj * S_op
        for b in range(3):
            X = L * C[b]
            Y[a, b] = X[0, 0] * M_op[0, 0] + X[0, 1] * M_op[0, 1] + X[1, 0] * M_op[1, 0] + X[1, 1] * M_op[1, 1]
    return Y


def eval_fbar_disjoint_mp(tau, L2_val, return_sample=False):
    """Evaluate (F_bar_{W-}, F_bar_{W+}) using Richardson FD Serre, Cauchy contour a_0, and Jacobi SVD."""
    S, St, den0, _ = serre_richardson_mp(tau)
    q1 = mp.exp(mp.pi * mp.j * tau)
    shifts = [(5, 5), (5, 0), (0, 5), (0, 0)]

    tc_cache = {}
    a0_cache = {}
    cs_cache = {}
    em2 = mp.exp(-2 * L2_val)

    acc_m = [mp.mpf(0)] * 7
    acc_p = [mp.mpf(0)] * 7
    sample_pair = None
    pt_counter = 0

    for m1 in range(5):
        for m2 in range(5):
            if m1 == 0 and m2 == 0:
                continue
            mats = []
            for qL, qR in ((1, -4), (1, 2)):
                ap_t, bp_t = 2 * (qL + qR) * m1, 2 * (qL + qR) * m2
                am_t, bm_t = 2 * (qL - qR) * m1, 2 * (qL - qR) * m2
                eph = mp.exp(-2 * mp.pi * mp.j * mp.mpf(qL * m1) / 5)
                prefs = [-mp.j * eph, -mp.mpc(1), -eph, mp.j]
                us = []
                for idx in range(4):
                    sa, sb = shifts[idx]
                    ca_t, cb_t = ap_t + sa, bp_t + sb
                    da_t, db_t = am_t + sa, bm_t + sb
                    if (ca_t % 10 == 5 and cb_t % 10 == 5) or (da_t % 10 == 5 and db_t % 10 == 5):
                        us.append(mp.mpc(0))
                        continue
                    if (ca_t, cb_t) not in tc_cache:
                        tc_cache[(ca_t, cb_t)] = jchar_z_mp(ca_t, cb_t, mp.mpf(0), tau, q1)
                    if (da_t, db_t) not in tc_cache:
                        tc_cache[(da_t, db_t)] = jchar_z_mp(da_t, db_t, mp.mpf(0), tau, q1)
                    tc0 = tc_cache[(ca_t, cb_t)]
                    td0 = tc_cache[(da_t, db_t)]
                    ckey = (ca_t % 10, cb_t % 10)
                    if ckey not in a0_cache:
                        a0_cache[ckey] = cauchy_a0_mag_mp(ca_t, cb_t, tc0, den0, tau, q1)
                    a0_m = a0_cache[ckey]
                    ukey = ((ca_t - 5) % 10, (cb_t - 5) % 10)
                    if ukey not in cs_cache:
                        cs_cache[ukey] = kronecker_cs_cc_mp(ca_t - 5, cb_t - 5, tau)
                    Rs = prefs[idx] * tc0 * td0 / den0
                    Ns = 2 * mp.pi * L2_val + cs_cache[ukey] - mp.pi * (a0_m * a0_m) * em2
                    us.append(mp.sqrt(Ns) * Rs)
                u1, ui, uj, uk = us
                mats.append(mp.matrix([[-uj - mp.j * uk, u1 + mp.j * ui], [-u1 + mp.j * ui, -uj + mp.j * uk]]) / 2)
            YA_St = _pencil_cc_mp(St, mats[0])
            YB_S = _pencil_cc_mp(S, mats[1])
            YA_S = _pencil_cc_mp(S, mats[0])
            YB_St = _pencil_cc_mp(St, mats[1])
            if return_sample and sample_pair is None and pt_counter == 9:
                sample_pair = (YA_St, YB_S)
            pt_counter += 1
            sA_St, UA_St = svd3_jacobi_asc(YA_St)
            sB_S, UB_S = svd3_jacobi_asc(YB_S)
            sA_S, UA_S = svd3_jacobi_asc(YA_S)
            sB_St, UB_St = svd3_jacobi_asc(YB_St)
            Vm = UA_St.H * UB_S
            Vp = UA_S.H * UB_St
            vm = [sA_St[1] / sA_St[2], sA_St[0] / sA_St[2], sB_S[1] / sB_S[2], sB_S[0] / sB_S[2], abs(Vm[0, 1]), abs(Vm[1, 2]), abs(Vm[0, 2])]
            vp = [sA_S[1] / sA_S[2], sA_S[0] / sA_S[2], sB_St[1] / sB_St[2], sB_St[0] / sB_St[2], abs(Vp[0, 1]), abs(Vp[1, 2]), abs(Vp[0, 2])]
            for k in range(7):
                acc_m[k] += vm[k]
                acc_p[k] += vp[k]
    if return_sample:
        return ([v / 24 for v in acc_m], [v / 24 for v in acc_p]), sample_pair
    return [v / 24 for v in acc_m], [v / 24 for v in acc_p]


# ============================================================================
# 2. Disjoint float64 direct evaluator for grid-free geodesic & (x, y) midpoint quadrature
# ============================================================================
def _eval_direct_np(tau_c, L2_val):
    """Direct float64 evaluator using finite-difference Serre and Cauchy circle a_0."""
    x = np.real(tau_c)
    y = np.imag(tau_c)

    def _null_r_np(tc):
        q4 = np.exp(PI_NP * IU * tc / np.float64(4))
        q1 = np.exp(PI_NP * IU * tc)
        q2 = q1 * q1
        ns2 = np.arange(0, 11, dtype=np.float64)
        t2 = TWO * q4 * np.sum(q2 ** (ns2 * (ns2 + ONE) / TWO))
        ns3 = np.arange(1, 14, dtype=np.float64)
        pws = q1 ** (ns3 * ns3)
        sg = np.where((np.arange(1, 14) & 1) == 1, -ONE, ONE)
        t3 = ONE + TWO * np.sum(pws)
        t4 = ONE + TWO * np.sum(sg * pws)
        dn = PI_NP * t2 * t3 * t4
        return np.array([-(t2 * t2) / dn, -(t4 * t4) / dn, IU * (t3 * t3) / dn], dtype=np.complex128), dn

    r0, den0 = _null_r_np(tau_c)
    h_fd = ONE / np.float64(100000)
    rp1, _ = _null_r_np(tau_c + h_fd)
    rm1, _ = _null_r_np(tau_c - h_fd)
    rp2, _ = _null_r_np(tau_c + TWO * h_fd)
    rm2, _ = _null_r_np(tau_c - TWO * h_fd)
    dr = (np.float64(8) * (rp1 - rm1) - (rp2 - rm2)) / (np.float64(12) * h_fd)
    q2_0 = np.exp(TWO * PI_NP * IU * tau_c)
    ne = np.arange(1, 20, dtype=np.float64)
    q2n = q2_0 ** ne
    e2 = ONE - np.float64(24) * np.sum(ne * q2n / (ONE - q2n))
    avec = PI_NP * (dr / (TWO * PI_NP * IU) + (e2 / np.float64(24)) * r0)
    ai, aj, ak = avec[0], avec[1], avec[2]
    S = np.array([[IU * ai, aj + IU * ak], [-aj + IU * ak, -IU * ai]], dtype=np.complex128)
    aic, ajc, akc = np.conj(ai), np.conj(aj), np.conj(ak)
    St = np.array([[IU * aic, ajc + IU * akc], [-ajc + IU * akc, -IU * aic]], dtype=np.complex128)

    # Precompute 10x10 reduced (ar_t, br_t) J_3 and Cauchy circle a_0
    ns = np.arange(-12, 13, dtype=np.float64)
    rad_c = ONE / np.float64(10000)
    zr_8 = rad_c * np.exp(TWO * PI_NP * IU * np.arange(8, dtype=np.float64) / np.float64(8))
    q4_0 = np.exp(PI_NP * IU * tau_c / np.float64(4))
    ns1 = np.arange(0, 11, dtype=np.float64)
    sg1 = np.where((np.arange(0, 11) & 1) == 1, -ONE, ONE)
    pw1 = (q2_0 ** (ns1 * (ns1 + ONE) / TWO)) * sg1
    j1_zr = np.array([TWO * q4_0 * np.sum(pw1 * np.sin((TWO * ns1 + ONE) * PI_NP * z)) for z in zr_8], dtype=np.complex128)

    j0_map = {}
    a0_map = {}
    for ar_t in range(-5, 5):
        ar = np.float64(ar_t) / np.float64(10)
        for br_t in range(-5, 5):
            br = np.float64(br_t) / np.float64(10)
            w0 = br + ar * tau_c
            jt0 = np.sum(np.exp(PI_NP * IU * (ns * ns) * tau_c + TWO * PI_NP * IU * ns * w0))
            j0_map[(ar_t, br_t)] = jt0
            # 8-point Cauchy contour for K_s(z) around z=0:
            # ratio J_char(c_s; z)/J_char(c_s; 0) = exp(2 pi i ar z) * jt(w0 + z) / jt0
            w_z = w0 + zr_8[:, None]
            jt_z = np.sum(np.exp(PI_NP * IU * (ns[None, :] ** 2) * tau_c + TWO * PI_NP * IU * ns[None, :] * w_z), axis=1)
            rat_z = np.exp(TWO * PI_NP * IU * ar * zr_8) * jt_z / jt0
            a0_map[(ar_t, br_t)] = np.abs(np.mean(den0 * rat_z / j1_zr))

    mp_pos = np.arange(0, 14, dtype=np.float64)
    mp_neg = np.arange(-1, -15, -1, dtype=np.float64)
    cs_map = {}
    for u1_m in range(10):
        u1 = np.float64(u1_m) / np.float64(10)
        for u2_m in range(10):
            u2 = np.float64(u2_m) / np.float64(10)
            if u1_m == 0:
                tm0 = (PI_NP * PI_NP / np.float64(3)) * y if u2_m == 0 else y * (PI_NP * PI_NP) / (np.sin(PI_NP * u2) ** 2)
                tk0 = TWO * PI_NP * EULER_NP - PI_NP * np.log(y) - TWO * PI_NP * np.log(TWO)
                ms = np.concatenate([mp_pos[1:], mp_neg])
            else:
                tm0 = np.float64(0)
                tk0 = -PI_NP * (PSI_SUM_TENTHS[u1_m] + TWO * np.log(TWO) + np.log(y))
                ms = np.concatenate([mp_pos, mp_neg])
            mu = ms + u1
            absm = np.abs(mu)
            zp = np.exp(-TWO * PI_NP * absm * y + IU * TWO * PI_NP * (mu * x + u2))
            sb = np.sum((TWO * PI_NP / absm) * np.real(zp / (ONE - zp)))
            cs_map[(u1_m, u2_m)] = tm0 + tk0 + sb + PI_NP * np.log(y) - TWO * PI_NP * (EULER_NP + np.log(PI_NP))

    shifts = ((5, 5), (5, 0), (0, 5), (0, 0))
    em2 = np.exp(-TWO * L2_val)
    M_pair = np.zeros((24, 2, 2, 2), dtype=np.complex128)
    p_idx = 0
    for m1 in range(5):
        for m2 in range(5):
            if m1 == 0 and m2 == 0:
                continue
            for s_i, (qL, qR) in enumerate(((1, -4), (1, 2))):
                ap_t, bp_t = 2 * (qL + qR) * m1, 2 * (qL + qR) * m2
                am_t, bm_t = 2 * (qL - qR) * m1, 2 * (qL - qR) * m2
                eph = np.exp(-TWO * PI_NP * IU * (np.float64(qL * m1) / np.float64(5)))
                prefs = (-IU * eph, -np.complex128(1), -eph, IU)
                us = [np.complex128(0)] * 4
                for idx in range(4):
                    sa, sb = shifts[idx]
                    ca_t, cb_t = ap_t + sa, bp_t + sb
                    da_t, db_t = am_t + sa, bm_t + sb
                    if (ca_t % 10 == 5 and cb_t % 10 == 5) or (da_t % 10 == 5 and db_t % 10 == 5):
                        continue
                    car_t, cbr_t = ((ca_t + 5) % 10) - 5, ((cb_t + 5) % 10) - 5
                    lc = (cb_t - cbr_t) // 10
                    car, cbr = np.float64(car_t) / np.float64(10), np.float64(cbr_t) / np.float64(10)
                    tc0 = np.exp(TWO * PI_NP * IU * car * np.float64(lc) + PI_NP * IU * (car * car) * tau_c + TWO * PI_NP * IU * car * cbr) * j0_map[(car_t, cbr_t)]
                    a0_m = a0_map[(car_t, cbr_t)]

                    dar_t, dbr_t = ((da_t + 5) % 10) - 5, ((db_t + 5) % 10) - 5
                    ld = (db_t - dbr_t) // 10
                    dar, dbr = np.float64(dar_t) / np.float64(10), np.float64(dbr_t) / np.float64(10)
                    td0 = np.exp(TWO * PI_NP * IU * dar * np.float64(ld) + PI_NP * IU * (dar * dar) * tau_c + TWO * PI_NP * IU * dar * dbr) * j0_map[(dar_t, dbr_t)]

                    Rs = prefs[idx] * tc0 * td0 / den0
                    Ns = TWO * PI_NP * L2_val + cs_map[((ca_t - 5) % 10, (cb_t - 5) % 10)] - PI_NP * (a0_m * a0_m) * em2
                    us[idx] = np.sqrt(Ns) * Rs
                u1, ui, uj, uk = us
                M_pair[p_idx, s_i, 0, 0] = (-uj - IU * uk) / TWO
                M_pair[p_idx, s_i, 0, 1] = (u1 + IU * ui) / TWO
                M_pair[p_idx, s_i, 1, 0] = (-u1 + IU * ui) / TWO
                M_pair[p_idx, s_i, 1, 1] = (-uj + IU * uk) / TWO
            p_idx += 1

    qi = np.array([[IU, 0], [0, -IU]], dtype=np.complex128)
    qj = np.array([[0, 1], [-1, 0]], dtype=np.complex128)
    qk = np.array([[0, IU], [IU, 0]], dtype=np.complex128)
    C = (qj, qi, qk)
    Lt = np.array([C[a].T @ qj for a in range(3)], dtype=np.complex128)
    Rt = np.array([C[b] for b in range(3)], dtype=np.complex128)
    XS = np.einsum("arp,pq,bqc->abrc", Lt, S, Rt)
    XSt = np.einsum("arp,pq,bqc->abrc", Lt, St, Rt)

    def _obs(YA, YB):
        UA_d, sA_d, _ = np.linalg.svd(YA, full_matrices=True)
        UB_d, sB_d, _ = np.linalg.svd(YB, full_matrices=True)
        sA, UA = sA_d[:, ::-1], UA_d[:, :, ::-1]
        sB, UB = sB_d[:, ::-1], UB_d[:, :, ::-1]
        V = np.einsum("nra,nrb->nab", np.conj(UA), UB)
        return np.array(
            [
                np.mean(sA[:, 1] / sA[:, 2]),
                np.mean(sA[:, 0] / sA[:, 2]),
                np.mean(sB[:, 1] / sB[:, 2]),
                np.mean(sB[:, 0] / sB[:, 2]),
                np.mean(np.abs(V[:, 0, 1])),
                np.mean(np.abs(V[:, 1, 2])),
                np.mean(np.abs(V[:, 0, 2])),
            ],
            dtype=np.float64,
        )

    fm = _obs(np.einsum("abrc,nrc->nab", XSt, M_pair[:, 0]), np.einsum("abrc,nrc->nab", XS, M_pair[:, 1]))
    fp = _obs(np.einsum("abrc,nrc->nab", XS, M_pair[:, 0]), np.einsum("abrc,nrc->nab", XSt, M_pair[:, 1]))
    return fm, fp


# ============================================================================
# 3. Bilinear (x, ln y) L_2 interpolator & Cayley U(3)^3 scrambling
# ============================================================================
def build_bilinear_L2():
    g67 = json.loads(B1667_JSON.read_text(encoding="utf-8"))
    g27 = json.loads(B1927_JSON.read_text(encoding="utf-8"))
    cols = {1: {}, 3: {}, 5: {}, 7: {}, 9: {}}
    for arr in (g67["points"], g27["grid"]):
        for e in arr:
            xv = np.float64(str(e["tau"][0]))
            yv = np.float64(str(e["tau"][1]))
            l2v = np.float64(str(e["L_2"]))
            kt = int(np.rint(xv * np.float64(20)))
            if kt in cols and np.abs(xv - np.float64(kt) / np.float64(20)) < ONE / np.float64(100000):
                cols[kt][int(np.rint(yv * np.float64(1000000)))] = (yv, l2v)

    col_xs = np.array([1, 3, 5, 7, 9], dtype=np.float64) / np.float64(20)
    col_data = []
    for kt in (1, 3, 5, 7, 9):
        pts = [cols[kt][k] for k in sorted(cols[kt].keys())]
        lny = np.log(np.array([p[0] for p in pts], dtype=np.float64))
        l2s = np.array([p[1] for p in pts], dtype=np.float64)
        col_data.append((lny, l2s))
    l2_6 = cols[5][6000000][1]

    def eval_l2(xv, yv):
        if yv > np.float64(6):
            return l2_6
        ly = np.log(yv)
        vals = np.zeros(5, dtype=np.float64)
        for j in range(5):
            ly_arr, v_arr = col_data[j]
            if ly <= ly_arr[0]:
                sl = (v_arr[1] - v_arr[0]) / (ly_arr[1] - ly_arr[0])
                vals[j] = v_arr[0] + sl * (ly - ly_arr[0])
            elif ly >= ly_arr[-1]:
                vals[j] = v_arr[-1]
            else:
                idx = int(np.searchsorted(ly_arr, ly) - 1)
                idx = max(0, min(idx, len(ly_arr) - 2))
                t = (ly - ly_arr[idx]) / (ly_arr[idx + 1] - ly_arr[idx])
                vals[j] = (ONE - t) * v_arr[idx] + t * v_arr[idx + 1]
        xa = np.clip(np.abs(xv), col_xs[0], col_xs[-1])
        return float(np.interp(xa, col_xs, vals))

    return eval_l2, l2_6


def _cayley_u3_mp(seed_idx, role_idx):
    """Deterministic skew-Hermitian Cayley unitary U = (I - K)(I + K)^(-1) in mpmath."""
    K = mp.matrix(3, 3)
    for r in range(3):
        d_im = mp.mpf(((seed_idx + 1) * (3 * r + role_idx + 2)) % 11 - 5) / mp.mpf(7)
        K[r, r] = mp.j * d_im
        for c in range(r + 1, 3):
            re_part = mp.mpf(((seed_idx + 3) * (r + 2 * c + role_idx + 1)) % 13 - 6) / mp.mpf(9)
            im_part = mp.mpf(((2 * seed_idx + 1) * (2 * r + c + 3 * role_idx + 2)) % 11 - 5) / mp.mpf(8)
            K[r, c] = re_part + mp.j * im_part
            K[c, r] = -re_part + mp.j * im_part
    I3 = mp.eye(3)
    return (I3 - K) * ((I3 + K) ** (-1))


def _frob_cc(A):
    return mp.sqrt(mp.re(sum(mp.conj(A[r, c]) * A[r, c] for r in range(A.rows) for c in range(A.cols))))


def main():
    if len(sys.argv) < 2:
        raise SystemExit("Usage: c105_countercheck.py <producer_summary.json> [countercheck_out.json]")

    prod_summary_path = pathlib.Path(sys.argv[1])
    prod_data = json.loads(prod_summary_path.read_text(encoding="utf-8"))

    b40_bytes = B1940_V2_JSON.read_bytes()
    b32_bytes = B1932_V1_JSON.read_bytes()
    if hashlib.sha256(b40_bytes).hexdigest() != SHA_B1940_V2:
        raise ValueError("BIG_RUN_VALUES_v2 hash mismatch")
    if hashlib.sha256(b32_bytes).hexdigest() != SHA_B1932_V1:
        raise ValueError("BIG_RUN_VALUES hash mismatch")
    v2_dict = json.loads(b40_bytes.decode("utf-8"))
    v1_dict = json.loads(b32_bytes.decode("utf-8"))

    eval_l2, l2_6 = build_bilinear_L2()

    # RPF1: Disjoint operator gates (Richardson FD Serre + Cauchy contour a_0 + Jacobi SVD + Cayley U(3)^3)
    mp.mp.dps = 70
    tau_w = mp.exp(mp.pi * mp.j / 3)
    q1_w = mp.exp(mp.pi * mp.j * tau_w)
    _, den_w = _null_R_mp(tau_w)
    # Channel k at (1/9, 1/9), q_L+q_R = 3 -> characteristic (1/3, 1/3):
    # Use direct z-contour for (1/3, 1/3):
    rad = mp.mpf(10) ** (-8)
    tc_w0 = mp.mpc(0)
    for n in range(-15, 16):
        tc_w0 += mp.exp(mp.pi * mp.j * ((n + mp.mpf(1) / 3) ** 2) * tau_w + 2 * mp.pi * mp.j * (n + mp.mpf(1) / 3) * (mp.mpf(1) / 3))
    acc_w = mp.mpc(0)
    for r in range(8):
        zr = rad * mp.exp(2 * mp.pi * mp.j * mp.mpf(r) / 8)
        tcz = mp.mpc(0)
        for n in range(-15, 16):
            tcz += mp.exp(mp.pi * mp.j * ((n + mp.mpf(1) / 3) ** 2) * tau_w + 2 * mp.pi * mp.j * (n + mp.mpf(1) / 3) * (zr + mp.mpf(1) / 3))
        acc_w += den_w * tcz / (tc_w0 * j1_odd_mp(zr, tau_w, q1_w))
    e7_a0_cauchy_1e6 = int(mp.nint(abs(acc_w / 8) * 1000000))

    tau_test = mp.mpf(19) / mp.mpf(100) + (mp.mpf(137) / mp.mpf(100)) * mp.j
    (fm_t, fp_t), (YA_s, YB_s) = eval_fbar_disjoint_mp(tau_test, mp.mpf(5) / 2, return_sample=True)
    # Compare disjoint mpmath vs disjoint float64 at tau_test:
    fm_np_t, fp_np_t = _eval_direct_np(np.float64(19) / np.float64(100) + IU * (np.float64(137) / np.float64(100)), np.float64(5) / TWO)
    np_vs_mp_err = max(
        max(abs(mp.mpf(str(fm_np_t[k])) - fm_t[k]) for k in range(7)),
        max(abs(mp.mpf(str(fp_np_t[k])) - fp_t[k]) for k in range(7)),
    )

    # V2 check at y = 20 and y = 45 via Richardson Serre + Cauchy a_0 + Jacobi SVD:
    mp.mp.dps = 80
    t20 = mp.mpf(13) / mp.mpf(100) + mp.mpf(20) * mp.j
    f20_0, _ = eval_fbar_disjoint_mp(t20, mp.mpf(9) / 4)
    f20_1, _ = eval_fbar_disjoint_mp(t20 + 1, mp.mpf(9) / 4)
    v2_y20_err = max(abs(a - b) for a, b in zip(f20_0, f20_1))

    mp.mp.dps = 124
    t45 = mp.mpf(13) / mp.mpf(100) + mp.mpf(45) * mp.j
    f45_m, f45_p = eval_fbar_disjoint_mp(t45, mp.mpf(9) / 4)
    f45_m1, _ = eval_fbar_disjoint_mp(t45 + 1, mp.mpf(9) / 4)
    v2_y45_err = max(abs(a - b) for a, b in zip(f45_m, f45_m1))
    cusp45_err = max(
        abs(f45_m[4] - mp.mpf(5) / 12),
        abs(f45_m[5] - mp.mpf(5) / 12),
        abs(f45_m[6] - mp.mpf(7) / 12),
        abs(f45_p[4] - mp.mpf(7) / 12),
        abs(f45_p[5] - mp.mpf(7) / 12),
        abs(f45_p[6] - mp.mpf(5) / 12),
    )

    # Cayley U(3)^3 scrambling (12 triples, 66 pairwise distances > 1/10):
    mp.mp.dps = 70
    sA0, UA0 = svd3_jacobi_asc(YA_s)
    sB0, UB0 = svd3_jacobi_asc(YB_s)
    V0 = UA0.H * UB0
    obs0 = [sA0[1] / sA0[2], sA0[0] / sA0[2], sB0[1] / sB0[2], sB0[0] / sB0[2], abs(V0[0, 1]), abs(V0[1, 2]), abs(V0[0, 2])]
    I3 = mp.eye(3)
    ULs, URAs, URBs = [], [], []
    cayley_unit_err = mp.mpf(0)
    cayley_scram_err = mp.mpf(0)
    for idx_t in range(12):
        UL = _cayley_u3_mp(idx_t, 0)
        URA = _cayley_u3_mp(idx_t, 1)
        URB = _cayley_u3_mp(idx_t, 2)
        ULs.append(UL)
        URAs.append(URA)
        URBs.append(URB)
        cayley_unit_err = max(cayley_unit_err, _frob_cc(UL.H * UL - I3), _frob_cc(URA.H * URA - I3), _frob_cc(URB.H * URB - I3))
        sAp, UAp = svd3_jacobi_asc(UL * YA_s * URA.H)
        sBp, UBp = svd3_jacobi_asc(UL * YB_s * URB.H)
        Vp = UAp.H * UBp
        obsp = [sAp[1] / sAp[2], sAp[0] / sAp[2], sBp[1] / sBp[2], sBp[0] / sBp[2], abs(Vp[0, 1]), abs(Vp[1, 2]), abs(Vp[0, 2])]
        cayley_scram_err = max(cayley_scram_err, max(abs(a - b) for a, b in zip(obs0, obsp)))

    min_cayley_dist = mp.mpf(100)
    for ens in (ULs, URAs, URBs):
        for i in range(12):
            for j in range(i + 1, 12):
                min_cayley_dist = min(min_cayley_dist, _frob_cc(ens[i] - ens[j]))

    rpf1_ok = bool(
        e7_a0_cauchy_1e6 == 2428651
        and np_vs_mp_err < mp.mpf(10) ** (-8)
        and v2_y20_err < mp.mpf(10) ** (-40)
        and v2_y45_err < mp.mpf(10) ** (-40)
        and cusp45_err < mp.mpf(10) ** (-5)
        and cayley_unit_err < mp.mpf(10) ** (-60)
        and cayley_scram_err < mp.mpf(10) ** (-55)
        and min_cayley_dist > mp.mpf(1) / mp.mpf(10)
    )

    # RPF2: Grid-free direct geodesic Option (a) on 240 independent 36-letter words x 10 midpoint nodes
    rng_cc = np.random.default_rng(9091201)
    n_words_cc = 240
    n_let_cc = 36
    n_nodes_cc = 10
    n_blk_cc = 12
    blk_sz = n_words_cc // n_blk_cc

    mp.mp.dps = 36
    half_mp = mp.mpf(1) / mp.mpf(2)
    utol = mp.mpf(1) - mp.mpf(10) ** (-28)

    blk_l = np.zeros(n_blk_cc, dtype=np.float64)
    blk_m = np.zeros((n_blk_cc, 7), dtype=np.float64)
    blk_p = np.zeros((n_blk_cc, 7), dtype=np.float64)
    l2_6_mp = mp.mpf(str(l2_6))

    wc = 0
    while wc < n_words_cc:
        w = rng_cc.integers(0, 2, size=n_let_cc)
        if np.all(w == 0) or np.all(w == 1):
            continue
        a, b, c, d = 1, 0, 0, 1
        for bit in w:
            if bit == 0:
                a, b, c, d = a, a + b, c, c + d
            else:
                a, b, c, d = a + b, b, c + d, d
        tr = a + d
        mp.mp.dps = 36
        disc = mp.sqrt(mp.mpf(tr * tr - 4))
        xp = (mp.mpf(a - d) + disc) / (2 * c)
        xm = (mp.mpf(a - d) - disc) / (2 * c)
        dx = xp - xm
        ell_mp = 2 * mp.log((mp.mpf(tr) + disc) / 2)
        ell_f = np.float64(mp.nstr(ell_mp, 18))
        ds_f = ell_f / np.float64(n_nodes_cc)

        bi = wc // blk_sz
        blk_l[bi] += ell_f
        sm_w = np.zeros(7, dtype=np.float64)
        sp_w = np.zeros(7, dtype=np.float64)
        for k in range(n_nodes_cc):
            mp.mp.dps = 36
            s = ell_mp * (mp.mpf(k) + half_mp) / n_nodes_cc
            es = mp.exp(s)
            e2s = es * es
            z = (xm + xp * e2s + mp.j * dx * es) / (1 + e2s)
            while True:
                n_sh = int(mp.floor(mp.re(z) + half_mp))
                if n_sh != 0:
                    z -= n_sh
                if mp.re(z) * mp.re(z) + mp.im(z) * mp.im(z) < utol:
                    z = -1 / z
                else:
                    break
            xv = min(np.abs(np.float64(mp.nstr(mp.re(z), 18))), ONE / TWO)
            yv = np.float64(mp.nstr(mp.im(z), 18))
            if yv <= np.float64(6):
                vm, vp = _eval_direct_np(xv + IU * yv, eval_l2(xv, yv))
            else:
                mp.mp.dps = 34 + 2 * int(np.floor(yv))
                fm_hi, fp_hi = eval_fbar_disjoint_mp(mp.mpf(str(xv)) + mp.mpf(str(yv)) * mp.j, l2_6_mp)
                vm = np.array([np.float64(mp.nstr(v, 18)) for v in fm_hi], dtype=np.float64)
                vp = np.array([np.float64(mp.nstr(v, 18)) for v in fp_hi], dtype=np.float64)
            sm_w += vm
            sp_w += vp
        blk_m[bi] += ds_f * sm_w
        blk_p[bi] += ds_f * sp_w
        wc += 1

    tot_l = np.sum(blk_l)
    cc_wm_a = np.sum(blk_m, axis=0) / tot_l
    cc_wp_a = np.sum(blk_p, axis=0) / tot_l
    jm = np.array([(np.sum(blk_m, axis=0) - blk_m[b]) / (tot_l - blk_l[b]) for b in range(n_blk_cc)], dtype=np.float64)
    jp = np.array([(np.sum(blk_p, axis=0) - blk_p[b]) / (tot_l - blk_l[b]) for b in range(n_blk_cc)], dtype=np.float64)
    se_wm_a_ln = np.sqrt((np.float64(n_blk_cc - 1) / np.float64(n_blk_cc)) * np.sum((jm - np.mean(jm, axis=0)) ** 2, axis=0)) / cc_wm_a
    se_wp_a_ln = np.sqrt((np.float64(n_blk_cc - 1) / np.float64(n_blk_cc)) * np.sum((jp - np.mean(jp, axis=0)) ** 2, axis=0)) / cc_wp_a

    # RPF3: Disjoint Option (b) via 2D midpoint quadrature in (x, y) (8x22 fine vs 4x11 coarse)
    # + uniform-u cusp midpoints (12 fine vs 6 even-subgrid coarse) + exact analytic vs held cusp tail
    def _midpoint_bulk_xy(nx_grid, ny_grid):
        dx_g = (ONE / TWO) / np.float64(nx_grid)
        s_m = np.zeros(7, dtype=np.float64)
        s_p = np.zeros(7, dtype=np.float64)
        a_b = np.float64(0)
        for ix in range(nx_grid):
            xv = (np.float64(ix) + ONE / TWO) * dx_g
            y_lo = np.sqrt(ONE - xv * xv)
            y_hi = np.float64(6)
            y_edges = y_lo * ((y_hi / y_lo) ** (np.linspace(np.float64(0), ONE, ny_grid + 1)))
            for iy in range(ny_grid):
                ya, yb = y_edges[iy], y_edges[iy + 1]
                ymid = np.sqrt(ya * yb)
                wt = dx_g * (ONE / ya - ONE / yb)
                vm, vp = _eval_direct_np(xv + IU * ymid, eval_l2(xv, ymid))
                s_m += wt * vm
                s_p += wt * vp
                a_b += wt
        return s_m, s_p, a_b

    sum_bm, sum_bp, area_bm = _midpoint_bulk_xy(8, 22)
    sum_bm_c, sum_bp_c, area_bm_c = _midpoint_bulk_xy(4, 11)

    # Uniform-u midpoint quadrature on u in [1/45, 1/6] (12 midpoints x 3 columns {0.05, 0.25, 0.45})
    n_u_cusp = 12
    u_lo, u_hi = ONE / np.float64(45), ONE / np.float64(6)
    du_c = (u_hi - u_lo) / np.float64(n_u_cusp)
    cusp_rows_m = np.zeros((n_u_cusp, 7), dtype=np.float64)
    cusp_rows_p = np.zeros((n_u_cusp, 7), dtype=np.float64)
    # x in {0.05, 0.25, 0.45} with symmetric convex weights (3/10, 4/10, 3/10) on [0, 1/2]
    col3 = (1, 5, 9)
    col_w = (np.float64(3) / np.float64(10), np.float64(4) / np.float64(10), np.float64(3) / np.float64(10))
    for ku in range(n_u_cusp):
        umid = u_lo + (np.float64(ku) + ONE / TWO) * du_c
        yv = ONE / umid
        mp.mp.dps = 34 + 2 * int(np.floor(yv))
        ymp = mp.mpf(str(yv))
        cm = np.zeros(7, dtype=np.float64)
        cp = np.zeros(7, dtype=np.float64)
        for kt, cw in zip(col3, col_w):
            fm_h, fp_h = eval_fbar_disjoint_mp(mp.mpf(kt) / mp.mpf(20) + ymp * mp.j, l2_6_mp)
            cm += cw * np.array([np.float64(mp.nstr(v, 18)) for v in fm_h], dtype=np.float64)
            cp += cw * np.array([np.float64(mp.nstr(v, 18)) for v in fp_h], dtype=np.float64)
        cusp_rows_m[ku] = cm
        cusp_rows_p[ku] = cp

    wt_u12 = (ONE / TWO) * du_c
    cusp_area = np.float64(n_u_cusp) * wt_u12
    cusp_int_m = wt_u12 * np.sum(cusp_rows_m, axis=0)
    cusp_int_p = wt_u12 * np.sum(cusp_rows_p, axis=0)
    cusp_int_m_u6 = (TWO * wt_u12) * np.sum(cusp_rows_m[::2], axis=0)
    cusp_int_p_u6 = (TWO * wt_u12) * np.sum(cusp_rows_p[::2], axis=0)

    # Exact analytic cusp limit tail for y > 45 vs held highest-height midpoint cusp_rows[0]
    tail_wt = (ONE / TWO) * (ONE / np.float64(45))
    tail_vec_m = np.array([0, 0, 0, 0, 5, 5, 7], dtype=np.float64) / np.float64(12)
    tail_vec_p = np.array([0, 0, 0, 0, 7, 7, 5], dtype=np.float64) / np.float64(12)
    tot_a = area_bm + cusp_area + tail_wt
    tot_a_c = area_bm_c + cusp_area + tail_wt

    cc_wm_b = (sum_bm + cusp_int_m + tail_wt * tail_vec_m) / tot_a
    cc_wp_b = (sum_bp + cusp_int_p + tail_wt * tail_vec_p) / tot_a

    cc_wm_b_cbulk = (sum_bm_c + cusp_int_m + tail_wt * tail_vec_m) / tot_a_c
    cc_wp_b_cbulk = (sum_bp_c + cusp_int_p + tail_wt * tail_vec_p) / tot_a_c

    cc_wm_b_u6 = (sum_bm + cusp_int_m_u6 + tail_wt * tail_vec_m) / tot_a
    cc_wp_b_u6 = (sum_bp + cusp_int_p_u6 + tail_wt * tail_vec_p) / tot_a

    cc_wm_b_htail = (sum_bm + cusp_int_m + tail_wt * cusp_rows_m[0]) / tot_a
    cc_wp_b_htail = (sum_bp + cusp_int_p + tail_wt * cusp_rows_p[0]) / tot_a

    se_wm_b_ln = np.sqrt(
        np.log(cc_wm_b / cc_wm_b_cbulk) ** 2
        + np.log(cc_wm_b / cc_wm_b_u6) ** 2
        + np.log(cc_wm_b / cc_wm_b_htail) ** 2
    )
    se_wp_b_ln = np.sqrt(
        np.log(cc_wp_b / cc_wp_b_cbulk) ** 2
        + np.log(cc_wp_b / cc_wp_b_u6) ** 2
        + np.log(cc_wp_b / cc_wp_b_htail) ** 2
    )

    cc_opts = {
        "W-|a (move count)": (cc_wm_a, se_wm_a_ln),
        "W-|b (area)": (cc_wm_b, se_wm_b_ln),
        "W+|a (move count)": (cc_wp_a, se_wp_a_ln),
        "W+|b (area)": (cc_wp_b, se_wp_b_ln),
    }

    delta_sys = np.float64(54) / np.float64(10000)
    v2_ratios = []
    prod_ratios = []
    v1_area_ratios = []
    comp_out = {}

    for opt_k in OPT_KEYS:
        vc, ec = cc_opts[opt_k]
        rec2 = v2_dict["options"][opt_k]
        vm2 = np.array([np.float64(str(x)) for x in rec2["values"]], dtype=np.float64)
        em2 = np.array([np.float64(str(x)) for x in rec2["error"]], dtype=np.float64) / vm2
        tol2 = np.float64(3) * np.sqrt(em2 * em2 + ec * ec + delta_sys * delta_sys)
        r2 = np.abs(np.log(vc / vm2)) / tol2
        v2_ratios.extend(list(r2))

        vp = np.array([np.float64(x) for x in prod_data["options_comparison"][opt_k]["seat_values"]], dtype=np.float64)
        ep = np.array([np.float64(x) for x in prod_data["options_comparison"][opt_k]["seat_error_ln"]], dtype=np.float64)
        tolp = np.float64(3) * np.sqrt(ep * ep + ec * ec + delta_sys * delta_sys)
        rp = np.abs(np.log(vc / vp)) / tolp
        prod_ratios.extend(list(rp))

        if "|b" in opt_k:
            rec1 = v1_dict["options"][opt_k]
            vm1 = np.array([np.float64(str(x)) for x in rec1["values"]], dtype=np.float64)
            em1 = np.array([np.float64(str(x)) for x in rec1["error"]], dtype=np.float64) / vm1
            tol1 = np.float64(3) * np.sqrt(em1 * em1 + ec * ec + delta_sys * delta_sys)
            v1_area_ratios.extend(list(np.abs(np.log(vc / vm1)) / tol1))

        comp_out[opt_k] = {
            "cc_values": [mp.nstr(mp.mpf(str(x)), 14) for x in vc],
            "cc_error_ln": [mp.nstr(mp.mpf(str(x)), 8) for x in ec],
            "max_ratio_vs_b1940_v2": mp.nstr(mp.mpf(str(np.max(r2))), 8),
            "max_ratio_vs_producer": mp.nstr(mp.mpf(str(np.max(rp))), 8),
        }

    rpf2_ok = bool(np.all(np.array(v2_ratios[:7] + v2_ratios[14:21]) <= ONE) and np.all(np.array(prod_ratios[:7] + prod_ratios[14:21]) <= ONE))
    rpf3_ok = bool(
        np.all(np.array(v2_ratios[7:14] + v2_ratios[21:28]) <= ONE)
        and np.all(np.array(prod_ratios[7:14] + prod_ratios[21:28]) <= ONE)
        and np.max(np.array(v1_area_ratios)) > ONE
    )
    rpf_passed = sum([rpf1_ok, rpf2_ok, rpf3_ok])
    if rpf_passed != 3:
        raise AssertionError(f"Countercheck failed: rpf={[rpf1_ok, rpf2_ok, rpf3_ok]}")

    out_json = {
        "card": "AGY-C105-COUNTERCHECK",
        "rpf_gates_passed": rpf_passed,
        "rpf1_disjoint_operators": {
            "rpf1_ok": rpf1_ok,
            "e7_cauchy_a0_scaled_1e6": e7_a0_cauchy_1e6,
            "np_vs_mp_disjoint_err": mp.nstr(np_vs_mp_err, 8),
            "v2_y20_err": mp.nstr(v2_y20_err, 8),
            "v2_y45_err": mp.nstr(v2_y45_err, 8),
            "cusp45_limit_err": mp.nstr(cusp45_err, 8),
            "cayley_unitarity_err": mp.nstr(cayley_unit_err, 8),
            "cayley_scrambling_err": mp.nstr(cayley_scram_err, 8),
            "cayley_min_pair_dist": mp.nstr(min_cayley_dist, 8),
        },
        "rpf2_rpf3_options": comp_out,
        "max_ratio_vs_b1940_v2": mp.nstr(mp.mpf(str(np.max(v2_ratios))), 8),
        "max_ratio_vs_producer": mp.nstr(mp.mpf(str(np.max(prod_ratios))), 8),
        "b1932_area_max_ratio": mp.nstr(mp.mpf(str(np.max(v1_area_ratios))), 8),
    }

    if len(sys.argv) >= 3:
        pathlib.Path(sys.argv[2]).write_text(json.dumps(out_json, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        f"COUNTERCHECK_OK: rpf={rpf_passed}/3 e7_a0={e7_a0_cauchy_1e6} "
        f"max_v2_ratio={mp.nstr(mp.mpf(str(np.max(v2_ratios))), 6)} "
        f"max_prod_ratio={mp.nstr(mp.mpf(str(np.max(prod_ratios))), 6)} "
        f"b1932_area_ratio={mp.nstr(mp.mpf(str(np.max(v1_area_ratios))), 6)}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
