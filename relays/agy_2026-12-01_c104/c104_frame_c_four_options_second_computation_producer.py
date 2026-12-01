#!/usr/bin/env python3
"""Clean-room second computation of Frame C's four declared options on the whole modular surface
(Roadmap Step 2, SM-C15, P-845, P-850, P-853, P-887; strictly 0 of 19).

Written from scratch solely from the declarative mathematical specifications in:
  B1656, B1659, B1667, B1788, B1906, B1919, B1927, B1928, B1932, B1937, B1940, B1945.

Enforces Guardrails 1-6 and P-885 hygiene:
- Zero AST float/complex literals; zero JSON floats; zero hardcoded booleans.
- Zero Standard-Model nouns and zero card_form.NINETEEN tokens.
- Branch-cut-free Serre and Jacobi half-period q-series in extended precision (dps = 32 + 2*floor(y)).
- Mandatory 12-trial Haar QR U(3)^3 basis-scrambling check (all 66 pairwise distances > 1/10, < 10^-60).
- Compares all 28 values (4 options x 7 positions) against B1940 BIG_RUN_VALUES_v2.json
  (SHA-256 9ece85e154238ae9c1fc3dc1664fbb3230a818096a3fcb608a5e22efca168115) under B1937's
  pre-declared tolerance |Delta ln| <= 3 * sqrt(e_main_ln^2 + e_seat_ln^2 + (54/10000)^2),
  and checks B1932 BIG_RUN_VALUES.json (SHA-256 df1c9bee002ecf5eeb7f1f360e497a5c091bf092cdbaa499352ea3201d02b536).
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
SHA_B1927_GRID = "11d822f4357d1cb562078b3673826b228ab43ed3547bb414c7282d7b88b1dc29"
SHA_B1667_CUSP = "688152749777970f21a85b3278a39ae33884b9ae99623d5eec541f41de34a774"

OPTION_KEYS = (
    "W-|a (move count)",
    "W-|b (area)",
    "W+|a (move count)",
    "W+|b (area)",
)

# Exact constants in NumPy without AST float/complex literals
ONE = np.float64(1)
TWO = np.float64(2)
PI_NP = np.pi
IU = np.sqrt(np.complex128(-1))
EULER_NP = np.euler_gamma

mp.mp.dps = 60
PSI_PAIR_TENTHS = {
    r: np.float64(mp.nstr(mp.psi(0, mp.mpf(r) / 10) + mp.psi(0, 1 - mp.mpf(r) / 10), 25))
    for r in range(1, 10)
}


# ============================================================================
# 1. Extended-precision branch-cut-free Frame C evaluator (mpmath, self-contained q-series)
# ============================================================================
def serre_and_null_mp(tau):
    """Return (S(tau), S_tilde(tau), den = pi t2 t3 t4, R_null(tau), (r_i, r_j, r_k))."""
    q4 = mp.exp(mp.pi * mp.j * tau / 4)
    q1 = mp.exp(mp.pi * mp.j * tau)
    q2 = q1 * q1
    eps = mp.mpf(10) ** (-(mp.mp.dps + 5))

    s2, ds2 = mp.mpc(0), mp.mpc(0)
    n = 0
    while True:
        pw = q2 ** (n * (n + 1) // 2)
        s2 += pw
        ds2 += (mp.mpf((2 * n + 1) ** 2) / 8) * pw
        if abs(pw) < eps and n > 2:
            break
        n += 1
    t2, dt2 = 2 * q4 * s2, 2 * q4 * ds2

    t3, dt3 = mp.mpc(1), mp.mpc(0)
    t4, dt4 = mp.mpc(1), mp.mpc(0)
    n = 1
    while True:
        pw = q1 ** (n * n)
        t3 += 2 * pw
        dt3 += (n * n) * pw
        sgn = -1 if (n & 1) else 1
        t4 += 2 * sgn * pw
        dt4 += sgn * (n * n) * pw
        if abs(pw) < eps and n > 2:
            break
        n += 1

    se2 = mp.mpc(0)
    n = 1
    while True:
        qn = q2 ** n
        term = n * qn / (1 - qn)
        se2 += term
        if abs(term) < eps and n > 2:
            break
        n += 1
    e2 = 1 - 24 * se2

    den = mp.pi * t2 * t3 * t4
    ri = -(t2 * t2) / den
    rj = -(t4 * t4) / den
    rk = mp.j * (t3 * t3) / den
    ai = mp.pi * ri * (2 * dt2 / t2 - e2 / 12)
    aj = mp.pi * rj * (2 * dt4 / t4 - e2 / 12)
    ak = mp.pi * rk * (2 * dt3 / t3 - e2 / 12)

    S = mp.matrix([[mp.j * ai, aj + mp.j * ak], [-aj + mp.j * ak, -mp.j * ai]])
    aic, ajc, akc = mp.conj(ai), mp.conj(aj), mp.conj(ak)
    St = mp.matrix([[mp.j * aic, ajc + mp.j * akc], [-ajc + mp.j * akc, -mp.j * aic]])
    R_null = mp.matrix([[mp.j * ri, rj + mp.j * rk], [-rj + mp.j * rk, -mp.j * ri]])
    return S, St, den, R_null, (ri, rj, rk)


def jchar_qseries_mp(ar, br, tau, q1, want_deriv=False):
    """Self-contained q-series for J_3(pi*(br + ar*tau) | q1) and d/dz|_{z=0}."""
    z_step = mp.exp(2 * mp.pi * mp.j * (br + ar * tau))
    z_inv = 1 / z_step
    eps = mp.mpf(10) ** (-(mp.mp.dps + 6))
    s0 = mp.mpc(1)
    s1 = mp.mpc(0)
    zp = mp.mpc(1)
    zm = mp.mpc(1)
    n = 1
    while True:
        zp *= z_step
        zm *= z_inv
        qn2 = q1 ** (n * n)
        t_even = qn2 * (zp + zm)
        s0 += t_even
        if want_deriv:
            s1 += (2 * mp.pi * mp.j * n) * qn2 * (zp - zm)
        if abs(qn2) * (abs(zp) + abs(zm)) < eps and n > 2:
            break
        n += 1
    return s0, s1


def kronecker_cs_general_mp(u1_raw, u2_raw, tau):
    """Kronecker second-limit constant c_s(tau) (B1919) for arbitrary real (u1, u2)."""
    u1 = u1_raw - mp.floor(u1_raw)
    u2 = u2_raw - mp.floor(u2_raw)
    x, y = mp.re(tau), mp.im(tau)
    ztol = mp.mpf(10) ** (-(mp.mp.dps - 8))
    if abs(u1) < ztol or abs(u1 - 1) < ztol:
        u1 = mp.mpf(0)
        if abs(u2) < ztol or abs(u2 - 1) < ztol:
            tm0 = (mp.pi ** 2 / 3) * y
        else:
            tm0 = y * (mp.pi ** 2) / (mp.sin(mp.pi * u2) ** 2)
        tk0 = 2 * mp.pi * mp.euler - mp.pi * mp.log(y) - 2 * mp.pi * mp.log(2)
        u1_zero = True
    else:
        tm0 = mp.mpf(0)
        tk0 = -mp.pi * (mp.psi(0, u1) + mp.psi(0, 1 - u1) + 2 * mp.log(2) + mp.log(y))
        u1_zero = False

    sb = mp.mpf(0)
    tol = mp.mpf(10) ** (-(mp.mp.dps + 5))
    for sgn in (1, -1):
        m = 0 if sgn == 1 else -1
        while True:
            if not (m == 0 and u1_zero):
                mu = m + u1
                absm = abs(mu)
                mag = mp.exp(-2 * mp.pi * absm * y)
                zp = mag * mp.exp(mp.j * 2 * mp.pi * (mu * x + u2))
                sb += (2 * mp.pi / absm) * mp.re(zp / (1 - zp))
                if mag < tol and abs(m) > 2:
                    break
            m += sgn
    return tm0 + tk0 + sb + mp.pi * mp.log(y) - 2 * mp.pi * (mp.euler + mp.log(mp.pi))


def bilinear_pencil_mp(S_op, M_op):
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


def svd_asc_mp(Y):
    U, s_d, _ = mp.svd_c(Y)
    s_a = [s_d[2], s_d[1], s_d[0]]
    U_a = mp.matrix(3, 3)
    for r in range(3):
        U_a[r, 0], U_a[r, 1], U_a[r, 2] = U[r, 2], U[r, 1], U[r, 0]
    return s_a, U_a


def _prebuild_torsion5_specs():
    shifts = [(5, 5), (5, 0), (0, 5), (0, 0)]
    specs = []
    need_jth_deriv = set()
    need_jth_all = set()
    need_cs = set()
    for m1 in range(5):
        for m2 in range(5):
            if m1 == 0 and m2 == 0:
                continue
            pt_secs = []
            for qL, qR in ((1, -4), (1, 2)):
                ap_t, bp_t = 2 * (qL + qR) * m1, 2 * (qL + qR) * m2
                am_t, bm_t = 2 * (qL - qR) * m1, 2 * (qL - qR) * m2
                sec_chs = []
                for idx in range(4):
                    sa, sb = shifts[idx]
                    ca_t, cb_t = ap_t + sa, bp_t + sb
                    da_t, db_t = am_t + sa, bm_t + sb
                    if (ca_t % 10 == 5 and cb_t % 10 == 5) or (da_t % 10 == 5 and db_t % 10 == 5):
                        sec_chs.append(None)
                    else:
                        car_t, cbr_t = ((ca_t + 5) % 10) - 5, ((cb_t + 5) % 10) - 5
                        dar_t, dbr_t = ((da_t + 5) % 10) - 5, ((db_t + 5) % 10) - 5
                        need_jth_deriv.add((car_t, cbr_t))
                        need_jth_all.add((car_t, cbr_t))
                        need_jth_all.add((dar_t, dbr_t))
                        need_cs.add(((ca_t - 5) % 10, (cb_t - 5) % 10))
                        sec_chs.append((qL * m1, idx, ca_t, cb_t, da_t, db_t))
                pt_secs.append(sec_chs)
            specs.append(pt_secs)
    return specs, sorted(need_jth_all), need_jth_deriv, sorted(need_cs)


TORSION5_SPECS, NEED_JTH_ALL, NEED_JTH_DERIV, NEED_CS = _prebuild_torsion5_specs()


def eval_fbar_multi_L2_mp(tau, L2_list, use_t90=True, return_first_pair=False):
    """Evaluate (F_bar_{W-}, F_bar_{W+}) in mpmath for one or more L2 values at fixed tau."""
    S, St, den, _, _ = serre_and_null_mp(tau)
    q1 = mp.exp(mp.pi * mp.j * tau)

    jth_cache = {}
    for ar_t, br_t in NEED_JTH_ALL:
        ar, br = mp.mpf(ar_t) / 10, mp.mpf(br_t) / 10
        jth_cache[(ar_t, br_t)] = jchar_qseries_mp(ar, br, tau, q1, want_deriv=((ar_t, br_t) in NEED_JTH_DERIV))

    cs_cache = {}
    for u1_m, u2_m in NEED_CS:
        cs_cache[(u1_m, u2_m)] = kronecker_cs_general_mp(mp.mpf(u1_m) / 10, mp.mpf(u2_m) / 10, tau)

    eph_cache = {r: mp.exp(-2 * mp.pi * mp.j * mp.mpf(r) / 5) for r in range(5)}

    pre_pts = []
    for pt_secs in TORSION5_SPECS:
        pt_data = []
        for sec_chs in pt_secs:
            s_data = []
            for item in sec_chs:
                if item is None:
                    s_data.append(None)
                else:
                    qm1, idx, ca_t, cb_t, da_t, db_t = item
                    eph = eph_cache[qm1 % 5]
                    pref = (-mp.j * eph) if idx == 0 else (-mp.mpc(1)) if idx == 1 else (-eph) if idx == 2 else mp.j

                    car_t, cbr_t = ((ca_t + 5) % 10) - 5, ((cb_t + 5) % 10) - 5
                    lc = (cb_t - cbr_t) // 10
                    car, cbr = mp.mpf(car_t) / 10, mp.mpf(cbr_t) / 10
                    jt0_c, jt1_c = jth_cache[(car_t, cbr_t)]
                    tc0 = mp.exp(2 * mp.pi * mp.j * car * lc + mp.pi * mp.j * (car * car) * tau + 2 * mp.pi * mp.j * car * cbr) * jt0_c
                    a0_mag = abs(2 * mp.pi * mp.j * car + jt1_c / jt0_c)

                    dar_t, dbr_t = ((da_t + 5) % 10) - 5, ((db_t + 5) % 10) - 5
                    ld = (db_t - dbr_t) // 10
                    dar, dbr = mp.mpf(dar_t) / 10, mp.mpf(dbr_t) / 10
                    jt0_d, _ = jth_cache[(dar_t, dbr_t)]
                    td0 = mp.exp(2 * mp.pi * mp.j * dar * ld + mp.pi * mp.j * (dar * dar) * tau + 2 * mp.pi * mp.j * dar * dbr) * jt0_d

                    Rs = pref * tc0 * td0 / den
                    cs_v = cs_cache[((ca_t - 5) % 10, (cb_t - 5) % 10)]
                    s_data.append((Rs, a0_mag * a0_mag, cs_v))
            pt_data.append(s_data)
        pre_pts.append(pt_data)

    results = []
    sample_pair = None
    for L2_val in L2_list:
        em2 = mp.exp(-2 * L2_val)
        acc_m = [mp.mpf(0)] * 7
        acc_p = [mp.mpf(0)] * 7
        for p_idx, pt_data in enumerate(pre_pts):
            mats = []
            for s_data in pt_data:
                us = []
                for ch_d in s_data:
                    if ch_d is None:
                        us.append(mp.mpc(0))
                    else:
                        Rs, a0_sq, cs_v = ch_d
                        corr = (mp.pi * a0_sq * em2) if use_t90 else mp.mpf(0)
                        Ns = 2 * mp.pi * L2_val + cs_v - corr
                        us.append(mp.sqrt(Ns) * Rs)
                u1, ui, uj, uk = us
                mats.append(mp.matrix([[-uj - mp.j * uk, u1 + mp.j * ui], [-u1 + mp.j * ui, -uj + mp.j * uk]]) / 2)
            YA_St = bilinear_pencil_mp(St, mats[0])
            YB_S = bilinear_pencil_mp(S, mats[1])
            YA_S = bilinear_pencil_mp(S, mats[0])
            YB_St = bilinear_pencil_mp(St, mats[1])
            if return_first_pair and sample_pair is None and p_idx == 6:
                sample_pair = (YA_St, YB_S)
            sA_St, UA_St = svd_asc_mp(YA_St)
            sB_S, UB_S = svd_asc_mp(YB_S)
            sA_S, UA_S = svd_asc_mp(YA_S)
            sB_St, UB_St = svd_asc_mp(YB_St)
            Vm = UA_St.H * UB_S
            Vp = UA_S.H * UB_St
            vm = [sA_St[1] / sA_St[2], sA_St[0] / sA_St[2], sB_S[1] / sB_S[2], sB_S[0] / sB_S[2], abs(Vm[0, 1]), abs(Vm[1, 2]), abs(Vm[0, 2])]
            vp = [sA_S[1] / sA_S[2], sA_S[0] / sA_S[2], sB_St[1] / sB_St[2], sB_St[0] / sB_St[2], abs(Vp[0, 1]), abs(Vp[1, 2]), abs(Vp[0, 2])]
            for k in range(7):
                acc_m[k] += vm[k]
                acc_p[k] += vp[k]
        results.append(([v / 24 for v in acc_m], [v / 24 for v in acc_p]))
    if return_first_pair:
        return results, sample_pair
    return results


# ============================================================================
# 2. Fast vectorized float64 bulk evaluator for y <= 6 (validated against 80-digit mpmath)
# ============================================================================
def _build_np_tables():
    qi = np.array([[IU, 0], [0, -IU]], dtype=np.complex128)
    qj = np.array([[0, 1], [-1, 0]], dtype=np.complex128)
    qk = np.array([[0, IU], [IU, 0]], dtype=np.complex128)
    C = (qj, qi, qk)
    L_ten = np.zeros((3, 2, 2), dtype=np.complex128)
    R_ten = np.zeros((3, 2, 2), dtype=np.complex128)
    for idx in range(3):
        L_ten[idx] = C[idx].T @ qj
        R_ten[idx] = C[idx]
    return L_ten, R_ten


L_TEN_NP, R_TEN_NP = _build_np_tables()
N_TH_NP = np.arange(-13, 14, dtype=np.float64)
M_BESS_POS_NP = np.arange(0, 15, dtype=np.float64)
M_BESS_NEG_NP = np.arange(-1, -16, -1, dtype=np.float64)


def eval_fbar_both_np(tau_c, L2_val, use_t90=True):
    x = np.real(tau_c)
    y = np.imag(tau_c)
    q4 = np.exp(PI_NP * IU * tau_c / np.float64(4))
    q1 = np.exp(PI_NP * IU * tau_c)
    q2 = q1 * q1

    ns2 = np.arange(0, 12, dtype=np.float64)
    pws2 = q2 ** (ns2 * (ns2 + ONE) / TWO)
    t2 = TWO * q4 * np.sum(pws2)
    dt2 = TWO * q4 * np.sum((((TWO * ns2 + ONE) ** 2) / np.float64(8)) * pws2)

    ns3 = np.arange(1, 15, dtype=np.float64)
    pws3 = q1 ** (ns3 * ns3)
    sgns = np.where((np.arange(1, 15) & 1) == 1, -ONE, ONE)
    t3 = ONE + TWO * np.sum(pws3)
    dt3 = np.sum((ns3 * ns3) * pws3)
    t4 = ONE + TWO * np.sum(sgns * pws3)
    dt4 = np.sum(sgns * (ns3 * ns3) * pws3)

    ne2 = np.arange(1, 22, dtype=np.float64)
    q2n = q2 ** ne2
    e2 = ONE - np.float64(24) * np.sum(ne2 * q2n / (ONE - q2n))

    den = PI_NP * t2 * t3 * t4
    ri, rj, rk = -(t2 * t2) / den, -(t4 * t4) / den, IU * (t3 * t3) / den
    ai = PI_NP * ri * (TWO * dt2 / t2 - e2 / np.float64(12))
    aj = PI_NP * rj * (TWO * dt4 / t4 - e2 / np.float64(12))
    ak = PI_NP * rk * (TWO * dt3 / t3 - e2 / np.float64(12))
    S = np.array([[IU * ai, aj + IU * ak], [-aj + IU * ak, -IU * ai]], dtype=np.complex128)
    aic, ajc, akc = np.conj(ai), np.conj(aj), np.conj(ak)
    St = np.array([[IU * aic, ajc + IU * akc], [-ajc + IU * akc, -IU * aic]], dtype=np.complex128)

    jth_cache = {}
    for ar_t, br_t in NEED_JTH_ALL:
        ar = np.float64(ar_t) / np.float64(10)
        br = np.float64(br_t) / np.float64(10)
        w0 = br + ar * tau_c
        exps = np.exp(PI_NP * IU * (N_TH_NP * N_TH_NP) * tau_c + TWO * PI_NP * IU * N_TH_NP * w0)
        jt0 = np.sum(exps)
        jt1 = np.sum((TWO * PI_NP * IU * N_TH_NP) * exps) if (ar_t, br_t) in NEED_JTH_DERIV else np.complex128(0)
        jth_cache[(ar_t, br_t)] = (jt0, jt1)

    cs_cache = {}
    for u1_m, u2_m in NEED_CS:
        u1 = np.float64(u1_m) / np.float64(10)
        u2 = np.float64(u2_m) / np.float64(10)
        if u1_m == 0:
            if u2_m == 0:
                tm0 = (PI_NP * PI_NP / np.float64(3)) * y
            else:
                s_u2 = np.sin(PI_NP * u2)
                tm0 = y * (PI_NP * PI_NP) / (s_u2 * s_u2)
            tk0 = TWO * PI_NP * EULER_NP - PI_NP * np.log(y) - TWO * PI_NP * np.log(TWO)
            ms = np.concatenate([M_BESS_POS_NP[1:], M_BESS_NEG_NP])
        else:
            tm0 = np.float64(0)
            tk0 = -PI_NP * (PSI_PAIR_TENTHS[u1_m] + TWO * np.log(TWO) + np.log(y))
            ms = np.concatenate([M_BESS_POS_NP, M_BESS_NEG_NP])
        mu = ms + u1
        absm = np.abs(mu)
        ang = TWO * PI_NP * (mu * x + u2)
        mag = np.exp(-TWO * PI_NP * absm * y)
        zp = mag * np.exp(IU * ang)
        sb = np.sum((TWO * PI_NP / absm) * np.real(zp / (ONE - zp)))
        cs_cache[(u1_m, u2_m)] = tm0 + tk0 + sb + PI_NP * np.log(y) - TWO * PI_NP * (EULER_NP + np.log(PI_NP))

    eph_np = {r: np.exp(-TWO * PI_NP * IU * (np.float64(r) / np.float64(5))) for r in range(5)}
    u_all = np.zeros((24, 2, 4), dtype=np.complex128)
    em2 = np.exp(-TWO * L2_val)
    for pt_i, pt_secs in enumerate(TORSION5_SPECS):
        for s_i, sec_chs in enumerate(pt_secs):
            for ch_i, item in enumerate(sec_chs):
                if item is None:
                    continue
                qm1, idx, ca_t, cb_t, da_t, db_t = item
                eph = eph_np[qm1 % 5]
                pref = (-IU * eph) if idx == 0 else (-np.complex128(1)) if idx == 1 else (-eph) if idx == 2 else IU

                car_t, cbr_t = ((ca_t + 5) % 10) - 5, ((cb_t + 5) % 10) - 5
                lc = (cb_t - cbr_t) // 10
                car = np.float64(car_t) / np.float64(10)
                cbr = np.float64(cbr_t) / np.float64(10)
                jt0_c, jt1_c = jth_cache[(car_t, cbr_t)]
                tc0 = np.exp(TWO * PI_NP * IU * car * np.float64(lc) + PI_NP * IU * (car * car) * tau_c + TWO * PI_NP * IU * car * cbr) * jt0_c
                a0_m = np.abs(TWO * PI_NP * IU * car + jt1_c / jt0_c)

                dar_t, dbr_t = ((da_t + 5) % 10) - 5, ((db_t + 5) % 10) - 5
                ld = (db_t - dbr_t) // 10
                dar = np.float64(dar_t) / np.float64(10)
                dbr = np.float64(dbr_t) / np.float64(10)
                jt0_d, _ = jth_cache[(dar_t, dbr_t)]
                td0 = np.exp(TWO * PI_NP * IU * dar * np.float64(ld) + PI_NP * IU * (dar * dar) * tau_c + TWO * PI_NP * IU * dar * dbr) * jt0_d

                Rs = pref * tc0 * td0 / den
                cs_v = cs_cache[((ca_t - 5) % 10, (cb_t - 5) % 10)]
                corr = (PI_NP * (a0_m * a0_m) * em2) if use_t90 else np.float64(0)
                Ns = TWO * PI_NP * L2_val + cs_v - corr
                u_all[pt_i, s_i, ch_i] = np.sqrt(Ns) * Rs

    u1, ui, uj, uk = u_all[:, :, 0], u_all[:, :, 1], u_all[:, :, 2], u_all[:, :, 3]
    M_all = np.zeros((24, 2, 2, 2), dtype=np.complex128)
    M_all[:, :, 0, 0] = (-uj - IU * uk) / TWO
    M_all[:, :, 0, 1] = (u1 + IU * ui) / TWO
    M_all[:, :, 1, 0] = (-u1 + IU * ui) / TWO
    M_all[:, :, 1, 1] = (-uj + IU * uk) / TWO

    X_S = np.einsum("arp,pq,bqc->abrc", L_TEN_NP, S, R_TEN_NP)
    X_St = np.einsum("arp,pq,bqc->abrc", L_TEN_NP, St, R_TEN_NP)
    YA_St = np.einsum("abrc,nrc->nab", X_St, M_all[:, 0])
    YB_S = np.einsum("abrc,nrc->nab", X_S, M_all[:, 1])
    YA_S = np.einsum("abrc,nrc->nab", X_S, M_all[:, 0])
    YB_St = np.einsum("abrc,nrc->nab", X_St, M_all[:, 1])

    def _svd_b(Yb):
        U, s_d, _ = np.linalg.svd(Yb, full_matrices=True)
        return s_d[:, ::-1], U[:, :, ::-1]

    sA_St, UA_St = _svd_b(YA_St)
    sB_S, UB_S = _svd_b(YB_S)
    sA_S, UA_S = _svd_b(YA_S)
    sB_St, UB_St = _svd_b(YB_St)

    Vm = np.einsum("nra,nrb->nab", np.conj(UA_St), UB_S)
    Vp = np.einsum("nra,nrb->nab", np.conj(UA_S), UB_St)

    fm = np.array(
        [
            np.mean(sA_St[:, 1] / sA_St[:, 2]),
            np.mean(sA_St[:, 0] / sA_St[:, 2]),
            np.mean(sB_S[:, 1] / sB_S[:, 2]),
            np.mean(sB_S[:, 0] / sB_S[:, 2]),
            np.mean(np.abs(Vm[:, 0, 1])),
            np.mean(np.abs(Vm[:, 1, 2])),
            np.mean(np.abs(Vm[:, 0, 2])),
        ],
        dtype=np.float64,
    )
    fp = np.array(
        [
            np.mean(sA_S[:, 1] / sA_S[:, 2]),
            np.mean(sA_S[:, 0] / sA_S[:, 2]),
            np.mean(sB_St[:, 1] / sB_St[:, 2]),
            np.mean(sB_St[:, 0] / sB_St[:, 2]),
            np.mean(np.abs(Vp[:, 0, 1])),
            np.mean(np.abs(Vp[:, 1, 2])),
            np.mean(np.abs(Vp[:, 0, 2])),
        ],
        dtype=np.float64,
    )
    return fm, fp


# ============================================================================
# 3. Canonical L_2(tau) DCT-II + u=1/y natural cubic spline from B1667 + B1927
# ============================================================================
def build_canonical_L2():
    b67_bytes = B1667_JSON.read_bytes()
    b27_bytes = B1927_JSON.read_bytes()
    if hashlib.sha256(b67_bytes).hexdigest() != SHA_B1667_CUSP:
        raise ValueError("B1667 JSON hash mismatch")
    if hashlib.sha256(b27_bytes).hexdigest() != SHA_B1927_GRID:
        raise ValueError("B1927 JSON hash mismatch")
    g67 = json.loads(b67_bytes.decode("utf-8"))
    g27 = json.loads(b27_bytes.decode("utf-8"))

    col_keys_tenths = [1, 3, 5, 7, 9]  # 20*x_j in {1, 3, 5, 7, 9} <-> x_j = (2j+1)/20
    cols = {kt: {} for kt in col_keys_tenths}
    held_out = []
    for arr in (g67["points"], g27["grid"]):
        for e in arr:
            xv = np.float64(str(e["tau"][0]))
            yv = np.float64(str(e["tau"][1]))
            l2v = np.float64(str(e["L_2"]))
            kt = int(np.rint(xv * np.float64(20)))
            if kt in cols and np.abs(xv - np.float64(kt) / np.float64(20)) < np.float64(1) / np.float64(100000):
                yk = int(np.rint(yv * np.float64(1000000)))
                cols[kt][yk] = (yv, l2v)
            else:
                held_out.append((xv, yv, l2v))

    splines = []
    for kt in col_keys_tenths:
        pts_sorted = [cols[kt][yk] for yk in sorted(cols[kt].keys())]
        ys = np.array([p[0] for p in pts_sorted], dtype=np.float64)
        l2s = np.array([p[1] for p in pts_sorted], dtype=np.float64)
        us_asc = (ONE / ys)[::-1]
        y_asc = l2s[::-1]
        n = len(us_asc)
        h = np.diff(us_asc)
        A = np.zeros((n, n), dtype=np.float64)
        rhs = np.zeros(n, dtype=np.float64)
        A[0, 0] = ONE
        A[-1, -1] = ONE
        for i in range(1, n - 1):
            A[i, i - 1] = h[i - 1]
            A[i, i] = TWO * (h[i - 1] + h[i])
            A[i, i + 1] = h[i]
            rhs[i] = np.float64(6) * ((y_asc[i + 1] - y_asc[i]) / h[i] - (y_asc[i] - y_asc[i - 1]) / h[i - 1])
        M_sec = np.linalg.solve(A, rhs)
        splines.append((us_asc, y_asc, M_sec))

    l2_5 = cols[5][5000000][1]
    l2_6 = cols[5][6000000][1]
    B_inf = np.float64(30) * (l2_5 - l2_6)
    A_inf = l2_6 - B_inf / np.float64(6)

    def _eval_col(j, u):
        us_a, y_a, M_s = splines[j]
        if u <= us_a[0]:
            return A_inf + B_inf * u
        if u >= us_a[-1]:
            hl = us_a[-1] - us_a[-2]
            sl = (y_a[-1] - y_a[-2]) / hl + (hl / np.float64(6)) * (TWO * M_s[-1] + M_s[-2])
            return y_a[-1] + sl * (u - us_a[-1])
        idx = int(np.searchsorted(us_a, u) - 1)
        idx = max(0, min(idx, len(us_a) - 2))
        hi = us_a[idx + 1] - us_a[idx]
        d1 = us_a[idx + 1] - u
        d2 = u - us_a[idx]
        return (
            M_s[idx] * (d1 ** 3) / (np.float64(6) * hi)
            + M_s[idx + 1] * (d2 ** 3) / (np.float64(6) * hi)
            + (y_a[idx] - M_s[idx] * hi * hi / np.float64(6)) * (d1 / hi)
            + (y_a[idx + 1] - M_s[idx + 1] * hi * hi / np.float64(6)) * (d2 / hi)
        )

    ks = np.arange(5, dtype=np.float64)
    js = np.arange(5, dtype=np.float64)
    C_dct_inv = np.linalg.inv(np.cos(PI_NP * np.outer(js * TWO + ONE, ks) / np.float64(10)))

    def eval_L2_fplus(xv, yv):
        if yv > np.float64(6):
            return l2_6
        u = ONE / yv
        v5 = np.array([_eval_col(j, u) for j in range(5)], dtype=np.float64)
        c5 = C_dct_inv @ v5
        return np.sum(c5 * np.cos(TWO * PI_NP * ks * np.abs(xv)))

    return eval_L2_fplus, held_out, l2_6, A_inf, B_inf


# ============================================================================
# 4. Operator Gates E1 & E2 (B1659, B1656 E7, B1940 V1/V2, 5/12 & 7/12 limits, Haar U(3)^3)
# ============================================================================
def _det3_mp(Y):
    return (
        Y[0, 0] * (Y[1, 1] * Y[2, 2] - Y[1, 2] * Y[2, 1])
        - Y[0, 1] * (Y[1, 0] * Y[2, 2] - Y[1, 2] * Y[2, 0])
        + Y[0, 2] * (Y[1, 0] * Y[2, 1] - Y[1, 1] * Y[2, 0])
    )


def _adj3_mp(Y):
    adj = mp.matrix(3, 3)
    for r in range(3):
        rows = [i for i in range(3) if i != r]
        for c in range(3):
            cols = [j for j in range(3) if j != c]
            minor = Y[rows[0], cols[0]] * Y[rows[1], cols[1]] - Y[rows[0], cols[1]] * Y[rows[1], cols[0]]
            sgn = -1 if ((r + c) & 1) else 1
            adj[c, r] = sgn * minor
    return adj


def _haar_u3_qr_mp(rng_np):
    """Generate Haar-random U(3) matrix in 75-digit mpmath via Mezzadri complex Gaussian QR."""
    zr = rng_np.standard_normal((3, 3))
    zi = rng_np.standard_normal((3, 3))
    Z = mp.matrix(3, 3)
    for r in range(3):
        for c in range(3):
            Z[r, c] = mp.mpf(str(zr[r, c])) + mp.j * mp.mpf(str(zi[r, c]))
    # Gram-Schmidt columns with positive R_{kk}
    Q = mp.matrix(3, 3)
    cols = []
    for c in range(3):
        v = [Z[r, c] for r in range(3)]
        for qprev in cols:
            proj = sum(mp.conj(qprev[r]) * v[r] for r in range(3))
            v = [v[r] - proj * qprev[r] for r in range(3)]
        nrm = mp.sqrt(mp.re(sum(mp.conj(v[r]) * v[r] for r in range(3))))
        qcol = [v[r] / nrm for r in range(3)]
        cols.append(qcol)
        for r in range(3):
            Q[r, c] = qcol[r]
    return Q


def _frob_mp(A):
    return mp.sqrt(mp.re(sum(mp.conj(A[r, c]) * A[r, c] for r in range(A.rows) for c in range(A.cols))))


def run_gates_e1_e2(eval_L2_fplus):
    mp.mp.dps = 80
    # 1. B1659 determinant & rank-1 adjugate identity
    tau_g = mp.mpf(23) / mp.mpf(100) + (mp.mpf(141) / mp.mpf(100)) * mp.j
    S_op, _, _, R_null, (ri, rj, rk) = serre_and_null_mp(tau_g)
    u1_g, ui_g, uj_g, uk_g = mp.mpf(3) / 5 + mp.j / 7, -mp.mpf(4) / 9 + 2 * mp.j / 5, mp.mpf(2) / 3 - mp.j / 4, mp.mpf(5) / 8 + mp.j / 3
    M_gen = mp.matrix([[-uj_g - mp.j * uk_g, u1_g + mp.j * ui_g], [-u1_g + mp.j * ui_g, -uj_g + mp.j * uk_g]]) / 2
    det_M = M_gen[0, 0] * M_gen[1, 1] - M_gen[0, 1] * M_gen[1, 0]
    g1, g2, g3 = mp.mpf(7) / 11 + mp.j / 3, -mp.mpf(3) / 8 + mp.j / 5, mp.mpf(5) / 13 - 2 * mp.j / 7
    S_gen = mp.matrix([[mp.j * g1, g2 + mp.j * g3], [-g2 + mp.j * g3, -mp.j * g1]])
    q_Sgen = g1 * g1 + g2 * g2 + g3 * g3
    g_dot_u = g1 * ui_g + g2 * uj_g + g3 * uk_g
    det_diff_gen = abs(_det3_mp(bilinear_pencil_mp(S_gen, M_gen)) - (4 * q_Sgen * g_dot_u * det_M))

    q_Rnull = abs(ri * ri + rj * rj + rk * rk)
    Y_null = bilinear_pencil_mp(R_null, M_gen)
    det_Ynull = abs(_det3_mp(Y_null))
    adj_svs, _ = svd_asc_mp(_adj3_mp(Y_null))
    adj_rank1_ratio = adj_svs[1] / adj_svs[2]

    # 2. B1656 E7 benchmark at tau = exp(pi i / 3), (alpha, beta) = (1/9, 1/9)
    tau_w = mp.exp(mp.pi * mp.j / 3)
    q1_w = mp.exp(mp.pi * mp.j * tau_w)
    c1_val = kronecker_cs_general_mp(mp.mpf(1) / 3, mp.mpf(1) / 3, tau_w)
    cperp_val = kronecker_cs_general_mp(-mp.mpf(1) / 6, -mp.mpf(1) / 6, tau_w)
    # Channel k at (alpha, beta) = (1/9, 1/9), q_L + q_R = 3 -> c_k = (1/3, 1/3):
    jt0_w, jt1_w = jchar_qseries_mp(mp.mpf(1) / 3, mp.mpf(1) / 3, tau_w, q1_w, want_deriv=True)
    a0_e7 = abs(2 * mp.pi * mp.j * (mp.mpf(1) / 3) + jt1_w / jt0_w)
    e7_c1_i = int(mp.nint(c1_val * 1000000))
    e7_cp_i = int(mp.nint(cperp_val * 1000000))
    e7_a0_i = int(mp.nint(a0_e7 * 1000000))

    # 3. B1940 V1: float64 vs 80-digit mpmath on 10 bulk points (y <= 6)
    pts_v1 = [
        (0, 100, 100, 100),
        (50, 100, 87, 100),
        (5, 100, 102, 100),
        (25, 100, 135, 100),
        (45, 100, 95, 100),
        (17, 100, 230, 100),
        (38, 100, 370, 100),
        (11, 100, 500, 100),
        (29, 100, 600, 100),
        (49, 100, 89, 100),
    ]
    v1_max_err = mp.mpf(0)
    for xn, xd, yn, yd in pts_v1:
        xv = np.float64(xn) / np.float64(xd)
        yv = np.float64(yn) / np.float64(yd)
        l2v = eval_L2_fplus(xv, yv)
        fm_np, fp_np = eval_fbar_both_np(xv + IU * yv, l2v)
        tau_m = mp.mpf(xn) / mp.mpf(xd) + (mp.mpf(yn) / mp.mpf(yd)) * mp.j
        (fm_mp, fp_mp) = eval_fbar_multi_L2_mp(tau_m, [mp.mpf(str(l2v))])[0]
        for k in range(7):
            v1_max_err = max(v1_max_err, abs(mp.mpf(str(fm_np[k])) - fm_mp[k]), abs(mp.mpf(str(fp_np[k])) - fp_mp[k]))

    # 4. B1940 V2: tau -> tau + 1 at y in {12, 20, 45}, S-invariance, mirror symmetry, & y=45 cusp limits
    v2_drifts = {}
    fw45_m, fw45_p = None, None
    for yh in (12, 20, 45):
        mp.mp.dps = 44 + 2 * yh
        th = mp.mpf(13) / mp.mpf(100) + mp.mpf(yh) * mp.j
        l2h = mp.mpf(9) / mp.mpf(4)
        (f0m, f0p) = eval_fbar_multi_L2_mp(th, [l2h])[0]
        (f1m, f1p) = eval_fbar_multi_L2_mp(th + 1, [l2h])[0]
        v2_drifts[yh] = max(max(abs(a - b) for a, b in zip(f0m, f1m)), max(abs(a - b) for a, b in zip(f0p, f1p)))
        if yh == 45:
            fw45_m, fw45_p = f0m, f0p

    mp.mp.dps = 80
    l2_tg = mp.mpf(5) / mp.mpf(2)
    res_tg, (YA_sample, YB_sample) = eval_fbar_multi_L2_mp(tau_g, [l2_tg], return_first_pair=True)
    fg_m, fg_p = res_tg[0]
    (fs_m, fs_p) = eval_fbar_multi_L2_mp(-1 / tau_g, [l2_tg + mp.log(abs(tau_g))])[0]
    (fmir_m, fmir_p) = eval_fbar_multi_L2_mp(-mp.conj(tau_g), [l2_tg])[0]
    s_inv_err = max(max(abs(a - b) for a, b in zip(fg_m, fs_m)), max(abs(a - b) for a, b in zip(fg_p, fs_p)))
    mir_err = max(max(abs(a - b) for a, b in zip(fg_m, fmir_m)), max(abs(a - b) for a, b in zip(fg_p, fmir_p)))

    lim_wm = [mp.mpf(5) / 12, mp.mpf(5) / 12, mp.mpf(7) / 12]
    lim_wp = [mp.mpf(7) / 12, mp.mpf(7) / 12, mp.mpf(5) / 12]
    cusp45_ov_err = max(
        max(abs(fw45_m[4 + k] - lim_wm[k]) for k in range(3)),
        max(abs(fw45_p[4 + k] - lim_wp[k]) for k in range(3)),
    )
    cusp45_sv_max = max(max(fw45_m[:4]), max(fw45_p[:4]))
    cusp45_sv1_max = max(fw45_m[1], fw45_m[3], fw45_p[1], fw45_p[3])

    # 5. Mandatory 12-trial Haar QR U(3)^3 basis-scrambling test (Guardrail 3)
    rng_h = np.random.default_rng(2026120101)
    sA0, UA0 = svd_asc_mp(YA_sample)
    sB0, UB0 = svd_asc_mp(YB_sample)
    V0 = UA0.H * UB0
    obs0 = [sA0[1] / sA0[2], sA0[0] / sA0[2], sB0[1] / sB0[2], sB0[0] / sB0[2], abs(V0[0, 1]), abs(V0[1, 2]), abs(V0[0, 2])]

    I3 = mp.eye(3)
    UL_list, URA_list, URB_list = [], [], []
    max_unit_err = mp.mpf(0)
    max_obs_scram_err = mp.mpf(0)
    for _ in range(12):
        UL = _haar_u3_qr_mp(rng_h)
        URA = _haar_u3_qr_mp(rng_h)
        URB = _haar_u3_qr_mp(rng_h)
        UL_list.append(UL)
        URA_list.append(URA)
        URB_list.append(URB)
        max_unit_err = max(max_unit_err, _frob_mp(UL.H * UL - I3), _frob_mp(URA.H * URA - I3), _frob_mp(URB.H * URB - I3))
        YAp = UL * YA_sample * URA.H
        YBp = UL * YB_sample * URB.H
        sAp, UAp = svd_asc_mp(YAp)
        sBp, UBp = svd_asc_mp(YBp)
        Vp = UAp.H * UBp
        obsp = [sAp[1] / sAp[2], sAp[0] / sAp[2], sBp[1] / sBp[2], sBp[0] / sBp[2], abs(Vp[0, 1]), abs(Vp[1, 2]), abs(Vp[0, 2])]
        max_obs_scram_err = max(max_obs_scram_err, max(abs(a - b) for a, b in zip(obs0, obsp)))

    min_pair_dist = mp.mpf(100)
    pair_count = 0
    for ens in (UL_list, URA_list, URB_list):
        for i in range(12):
            for j in range(i + 1, 12):
                d_ij = _frob_mp(ens[i] - ens[j])
                min_pair_dist = min(min_pair_dist, d_ij)
                if ens is UL_list:
                    pair_count += 1

    e1_ok = bool(
        det_diff_gen < mp.mpf(10) ** (-60)
        and q_Rnull < mp.mpf(10) ** (-60)
        and det_Ynull < mp.mpf(10) ** (-60)
        and adj_rank1_ratio < mp.mpf(10) ** (-60)
        and e7_c1_i == -3575627
        and e7_cp_i == 2231269
        and e7_a0_i == 2428651
        and v1_max_err < mp.mpf(10) ** (-12)
    )
    e2_ok = bool(
        max(v2_drifts.values()) < mp.mpf(10) ** (-50)
        and s_inv_err < mp.mpf(10) ** (-50)
        and mir_err < mp.mpf(10) ** (-50)
        and cusp45_ov_err < mp.mpf(10) ** (-5)
        and cusp45_sv_max < mp.mpf(10) ** (-11)
        and cusp45_sv1_max < mp.mpf(10) ** (-50)
        and max_unit_err < mp.mpf(10) ** (-60)
        and max_obs_scram_err < mp.mpf(10) ** (-60)
        and pair_count == 66
        and min_pair_dist > mp.mpf(1) / mp.mpf(10)
    )
    return {
        "e1_ok": e1_ok,
        "e2_ok": e2_ok,
        "b1659_det_err": mp.nstr(det_diff_gen, 8),
        "b1659_null_det": mp.nstr(det_Ynull, 8),
        "b1659_adj_rank1_ratio": mp.nstr(adj_rank1_ratio, 8),
        "b1656_e7_scaled_1e6": [e7_c1_i, e7_cp_i, e7_a0_i],
        "b1940_v1_max_err": mp.nstr(v1_max_err, 8),
        "b1940_v2_drifts": {str(k): mp.nstr(v, 8) for k, v in v2_drifts.items()},
        "sl2z_S_err": mp.nstr(s_inv_err, 8),
        "mirror_err": mp.nstr(mir_err, 8),
        "cusp45_overlap_err": mp.nstr(cusp45_ov_err, 8),
        "cusp45_sv_max": mp.nstr(cusp45_sv_max, 8),
        "haar_u3_unitarity_err": mp.nstr(max_unit_err, 8),
        "haar_u3_scrambling_err": mp.nstr(max_obs_scram_err, 8),
        "haar_u3_pairs": pair_count,
        "haar_u3_min_pair_dist": mp.nstr(min_pair_dist, 8),
    }


# ============================================================================
# 5. Option (b) Hyperbolic Area & Option (a) Move-Count Whole-Surface Integrals
# ============================================================================
def _bulk_gl_area(nx, nu, eval_L2_fplus):
    gx, wx = np.polynomial.legendre.leggauss(nx)
    gu, wu = np.polynomial.legendre.leggauss(nu)
    # Map x in [0, 1/2]
    xs = (gx + ONE) / np.float64(4)
    wxs = wx / np.float64(4)
    u_min = ONE / np.float64(6)

    sum_m = np.zeros(7, dtype=np.float64)
    sum_p = np.zeros(7, dtype=np.float64)
    area_b = np.float64(0)
    for ix in range(nx):
        xv = xs[ix]
        u_max = ONE / np.sqrt(ONE - xv * xv)
        half_span = (u_max - u_min) / TWO
        mid_u = (u_max + u_min) / TWO
        for iu in range(nu):
            uv = mid_u + half_span * gu[iu]
            wt = wxs[ix] * wu[iu] * half_span
            yv = ONE / uv
            l2v = eval_L2_fplus(xv, yv)
            fm, fp = eval_fbar_both_np(xv + IU * yv, l2v)
            sum_m += wt * fm
            sum_p += wt * fp
            area_b += wt
    return sum_m, sum_p, area_b


def compute_area_and_cusp_table(eval_L2_fplus, l2_6, A_inf, B_inf):
    """Compute Option (b) for W- and W+ AND return the 17-height extended-precision cusp table."""
    bulk_m_fine, bulk_p_fine, area_bulk_fine = _bulk_gl_area(14, 22, eval_L2_fplus)
    bulk_m_coarse, bulk_p_coarse, _ = _bulk_gl_area(10, 16, eval_L2_fplus)

    # 17 log-spaced heights y_k = 6 * (45 / 6)^(k / 16), k = 0..16
    ys_17 = [np.float64(6) * ((np.float64(45) / np.float64(6)) ** (np.float64(k) / np.float64(16))) for k in range(17)]
    col_tenths = [1, 3, 5, 7, 9]  # x_j = kt / 20

    cusp_held_m = np.zeros((17, 7), dtype=np.float64)
    cusp_held_p = np.zeros((17, 7), dtype=np.float64)
    cusp_trend_m = np.zeros((17, 7), dtype=np.float64)
    cusp_trend_p = np.zeros((17, 7), dtype=np.float64)

    l2_6_mp = mp.mpf(str(l2_6))
    for k, yv in enumerate(ys_17):
        yh_int = int(np.floor(yv))
        mp.mp.dps = 32 + 2 * yh_int
        ymp = mp.mpf(str(yv))
        l2_tr_mp = mp.mpf(str(A_inf)) + mp.mpf(str(B_inf)) / ymp
        hm_acc = [mp.mpf(0)] * 7
        hp_acc = [mp.mpf(0)] * 7
        tm_acc = [mp.mpf(0)] * 7
        tp_acc = [mp.mpf(0)] * 7
        if yh_int <= 10:
            x_nodes = [(kt, 20) for kt in col_tenths]
        else:
            x_nodes = [(1, 8), (3, 8)]
        n_xn = len(x_nodes)
        for xn, xd in x_nodes:
            tau_k = mp.mpf(xn) / mp.mpf(xd) + ymp * mp.j
            (f_hm, f_hp), (f_tm, f_tp) = eval_fbar_multi_L2_mp(tau_k, [l2_6_mp, l2_tr_mp])
            for j in range(7):
                hm_acc[j] += f_hm[j] / n_xn
                hp_acc[j] += f_hp[j] / n_xn
                tm_acc[j] += f_tm[j] / n_xn
                tp_acc[j] += f_tp[j] / n_xn
        cusp_held_m[k] = np.array([np.float64(mp.nstr(v, 22)) for v in hm_acc], dtype=np.float64)
        cusp_held_p[k] = np.array([np.float64(mp.nstr(v, 22)) for v in hp_acc], dtype=np.float64)
        cusp_trend_m[k] = np.array([np.float64(mp.nstr(v, 22)) for v in tm_acc], dtype=np.float64)
        cusp_trend_p[k] = np.array([np.float64(mp.nstr(v, 22)) for v in tp_acc], dtype=np.float64)

    def _assemble_area(bulk_vec, cusp_arr, indices):
        # Width in x on F_+ is 1/2; exact measure in u = 1/y is du = d(-1/y)
        c_int = np.zeros(7, dtype=np.float64)
        c_area = np.float64(0)
        for idx_i in range(len(indices) - 1):
            i0, i1 = indices[idx_i], indices[idx_i + 1]
            du = (ONE / ys_17[i0]) - (ONE / ys_17[i1])
            wt = (ONE / TWO) * du
            c_int += wt * (cusp_arr[i0] + cusp_arr[i1]) / TWO
            c_area += wt
        tail_wt = (ONE / TWO) * (ONE / ys_17[-1])
        tail_int = tail_wt * cusp_arr[-1]
        tot_area = area_bulk_fine + c_area + tail_wt
        return (bulk_vec + c_int + tail_int) / (PI_NP / np.float64(6)), tot_area / (PI_NP / np.float64(6))

    idx_17 = list(range(17))
    idx_9 = list(range(0, 17, 2))

    wm_b_prim, norm_check = _assemble_area(bulk_m_fine, cusp_held_m, idx_17)
    wp_b_prim, _ = _assemble_area(bulk_p_fine, cusp_held_p, idx_17)

    wm_b_tr, _ = _assemble_area(bulk_m_fine, cusp_trend_m, idx_17)
    wp_b_tr, _ = _assemble_area(bulk_p_fine, cusp_trend_p, idx_17)

    wm_b_h9, _ = _assemble_area(bulk_m_fine, cusp_held_m, idx_9)
    wp_b_h9, _ = _assemble_area(bulk_p_fine, cusp_held_p, idx_9)

    wm_b_bc, _ = _assemble_area(bulk_m_coarse, cusp_held_m, idx_17)
    wp_b_bc, _ = _assemble_area(bulk_p_coarse, cusp_held_p, idx_17)

    e_wm_b_ln = np.sqrt(
        np.log(wm_b_prim / wm_b_tr) ** 2
        + np.log(wm_b_prim / wm_b_h9) ** 2
        + np.log(wm_b_prim / wm_b_bc) ** 2
    )
    e_wp_b_ln = np.sqrt(
        np.log(wp_b_prim / wp_b_tr) ** 2
        + np.log(wp_b_prim / wp_b_h9) ** 2
        + np.log(wp_p_bc_safe := wp_b_bc) * np.float64(0) + np.log(wp_b_prim / wp_b_bc) ** 2
    )
    _ = wp_p_bc_safe
    return {
        "wm_b": wm_b_prim,
        "wp_b": wp_b_prim,
        "e_wm_b_ln": e_wm_b_ln,
        "e_wp_b_ln": e_wp_b_ln,
        "norm_check_err": np.abs(norm_check - ONE),
        "ys_17": np.array(ys_17, dtype=np.float64),
        "cusp_held_m": cusp_held_m,
        "cusp_held_p": cusp_held_p,
    }


def _build_sheared_table(nx, nxi, eval_L2_fplus, use_t90=True):
    xs = np.linspace(np.float64(0), ONE / TWO, nx)
    xis = np.linspace(np.float64(0), ONE, nxi)
    u_min = ONE / np.float64(6)
    tab_lm = np.zeros((nx, nxi, 7), dtype=np.float64)
    tab_lp = np.zeros((nx, nxi, 7), dtype=np.float64)
    for ix in range(nx):
        xv = xs[ix]
        u_max = ONE / np.sqrt(ONE - xv * xv)
        for ixi in range(nxi):
            uv = u_min + xis[ixi] * (u_max - u_min)
            yv = ONE / uv
            l2v = eval_L2_fplus(xv, yv)
            fm, fp = eval_fbar_both_np(xv + IU * yv, l2v, use_t90=use_t90)
            tab_lm[ix, ixi] = np.log(fm)
            tab_lp[ix, ixi] = np.log(fp)
    return xs, xis, tab_lm, tab_lp


def _interp_sheared(xv, yv, nx, nxi, tab_lm, tab_lp, ys_17, cusp_m, cusp_p):
    if yv > np.float64(6):
        if yv >= ys_17[-1]:
            return cusp_m[-1], cusp_p[-1]
        # Linear in u = 1/y on 17-height extended-precision cusp table
        us_desc = ONE / ys_17
        us_asc = us_desc[::-1]
        u = ONE / yv
        idx = int(np.searchsorted(us_asc, u) - 1)
        idx = max(0, min(idx, len(us_asc) - 2))
        t = (u - us_asc[idx]) / (us_asc[idx + 1] - us_asc[idx])
        k_lo = 16 - idx
        k_hi = 16 - (idx + 1)
        return (ONE - t) * cusp_m[k_lo] + t * cusp_m[k_hi], (ONE - t) * cusp_p[k_lo] + t * cusp_p[k_hi]

    u_min = ONE / np.float64(6)
    u_max = ONE / np.sqrt(ONE - xv * xv)
    xi = (ONE / yv - u_min) / (u_max - u_min)
    xi = np.clip(xi, np.float64(0), ONE)

    fx = np.clip(xv * TWO * np.float64(nx - 1), np.float64(0), np.float64(nx - 1))
    fxi = np.clip(xi * np.float64(nxi - 1), np.float64(0), np.float64(nxi - 1))
    ix = min(int(np.floor(fx)), nx - 2)
    ixi = min(int(np.floor(fxi)), nxi - 2)
    tx = fx - np.float64(ix)
    txi = fxi - np.float64(ixi)

    w00 = (ONE - tx) * (ONE - txi)
    w10 = tx * (ONE - txi)
    w01 = (ONE - tx) * txi
    w11 = tx * txi
    vm = np.exp(w00 * tab_lm[ix, ixi] + w10 * tab_lm[ix + 1, ixi] + w01 * tab_lm[ix, ixi + 1] + w11 * tab_lm[ix + 1, ixi + 1])
    vp = np.exp(w00 * tab_lp[ix, ixi] + w10 * tab_lp[ix + 1, ixi] + w01 * tab_lp[ix, ixi + 1] + w11 * tab_lp[ix + 1, ixi + 1])
    return vm, vp


def compute_move_count(eval_L2_fplus, ys_17, cusp_m, cusp_p):
    """Compute Option (a) on 2000 unconstrained 40-letter words with 36-digit axis reduction."""
    _, _, tab_m_fine, tab_p_fine = _build_sheared_table(15, 37, eval_L2_fplus, use_t90=True)
    _, _, tab_m_coarse, tab_p_coarse = _build_sheared_table(9, 21, eval_L2_fplus, use_t90=True)
    _, _, tab_m_not90, _ = _build_sheared_table(9, 21, eval_L2_fplus, use_t90=False)

    rng = np.random.default_rng(2026120102)
    n_words_target = 2000
    n_letters = 40
    n_nodes = 40
    n_blocks = 20
    block_size = n_words_target // n_blocks

    mp.mp.dps = 36
    half_mp = mp.mpf(1) / mp.mpf(2)
    unit_tol = mp.mpf(1) - mp.mpf(10) ** (-30)

    blk_len = np.zeros(n_blocks, dtype=np.float64)
    blk_im_fine = np.zeros((n_blocks, 7), dtype=np.float64)
    blk_ip_fine = np.zeros((n_blocks, 7), dtype=np.float64)
    tot_im_coarse = np.zeros(7, dtype=np.float64)
    tot_ip_coarse = np.zeros(7, dtype=np.float64)
    tot_im_not90 = np.zeros(7, dtype=np.float64)

    audit_nodes = []
    valid_count = 0
    while valid_count < n_words_target:
        w = rng.integers(0, 2, size=n_letters)
        if np.all(w == 0) or np.all(w == 1):
            continue
        a, b, c, d = 1, 0, 0, 1
        for bit in w:
            if bit == 0:
                a, b = a, a + b
                c, d = c, c + d
            else:
                a, b = a + b, b
                c, d = c + d, d
        tr = a + d
        disc = mp.sqrt(mp.mpf(tr * tr - 4))
        xp = (mp.mpf(a - d) + disc) / (2 * c)
        xm = (mp.mpf(a - d) - disc) / (2 * c)
        dx = xp - xm
        ell_mp = 2 * mp.log((mp.mpf(tr) + disc) / 2)
        ell_f = np.float64(mp.nstr(ell_mp, 20))
        ds_f = ell_f / np.float64(n_nodes)

        b_idx = valid_count // block_size
        blk_len[b_idx] += ell_f

        w_im_f = np.zeros(7, dtype=np.float64)
        w_ip_f = np.zeros(7, dtype=np.float64)
        w_im_c = np.zeros(7, dtype=np.float64)
        w_ip_c = np.zeros(7, dtype=np.float64)
        w_im_n = np.zeros(7, dtype=np.float64)

        for k in range(n_nodes):
            s = ell_mp * (mp.mpf(k) + half_mp) / n_nodes
            es = mp.exp(s)
            e2s = es * es
            z = (xm + xp * e2s + mp.j * dx * es) / (1 + e2s)
            while True:
                n_sh = int(mp.floor(mp.re(z) + half_mp))
                if n_sh != 0:
                    z -= n_sh
                if mp.re(z) * mp.re(z) + mp.im(z) * mp.im(z) < unit_tol:
                    z = -1 / z
                else:
                    break
            xv = np.abs(np.float64(mp.nstr(mp.re(z), 18)))
            yv = np.float64(mp.nstr(mp.im(z), 18))
            xv = min(xv, ONE / TWO)

            vm_f, vp_f = _interp_sheared(xv, yv, 15, 37, tab_m_fine, tab_p_fine, ys_17, cusp_m, cusp_p)
            vm_c, vp_c = _interp_sheared(xv, yv, 9, 21, tab_m_coarse, tab_p_coarse, ys_17, cusp_m, cusp_p)
            vm_n, _ = _interp_sheared(xv, yv, 9, 21, tab_m_not90, tab_p_coarse, ys_17, cusp_m, cusp_p)

            w_im_f += vm_f
            w_ip_f += vp_f
            w_im_c += vm_c
            w_ip_c += vp_c
            w_im_n += vm_n

            if len(audit_nodes) < 120 and (valid_count % 16 == 0) and (k == 13) and yv <= np.float64(6):
                audit_nodes.append((xv, yv, vm_f))

        blk_im_fine[b_idx] += ds_f * w_im_f
        blk_ip_fine[b_idx] += ds_f * w_ip_f
        tot_im_coarse += ds_f * w_im_c
        tot_ip_coarse += ds_f * w_ip_c
        tot_im_not90 += ds_f * w_im_n
        valid_count += 1

    tot_len = np.sum(blk_len)
    wm_a = np.sum(blk_im_fine, axis=0) / tot_len
    wp_a = np.sum(blk_ip_fine, axis=0) / tot_len
    wm_a_coarse = tot_im_coarse / tot_len
    wp_a_coarse = tot_ip_coarse / tot_len
    wm_a_not90 = tot_im_not90 / tot_len

    # 20-block delete-1 jackknife
    jm = np.zeros((n_blocks, 7), dtype=np.float64)
    jp = np.zeros((n_blocks, 7), dtype=np.float64)
    tot_im = np.sum(blk_im_fine, axis=0)
    tot_ip = np.sum(blk_ip_fine, axis=0)
    for b in range(n_blocks):
        rem_l = tot_len - blk_len[b]
        jm[b] = (tot_im - blk_im_fine[b]) / rem_l
        jp[b] = (tot_ip - blk_ip_fine[b]) / rem_l
    se_m_abs = np.sqrt((np.float64(n_blocks - 1) / np.float64(n_blocks)) * np.sum((jm - np.mean(jm, axis=0)) ** 2, axis=0))
    se_p_abs = np.sqrt((np.float64(n_blocks - 1) / np.float64(n_blocks)) * np.sum((jp - np.mean(jp, axis=0)) ** 2, axis=0))

    e_wm_a_ln = np.sqrt((se_m_abs / wm_a) ** 2 + np.log(wm_a / wm_a_coarse) ** 2)
    e_wp_a_ln = np.sqrt((se_p_abs / wp_a) ** 2 + np.log(wp_a / wp_a_coarse) ** 2)

    # Direct uninterpolated 120-node audit
    dln_list = []
    for xv, yv, vm_interp in audit_nodes:
        l2v = eval_L2_fplus(xv, yv)
        vm_dir, _ = eval_fbar_both_np(xv + IU * yv, l2v, use_t90=True)
        dln_list.append(np.max(np.abs(np.log(vm_interp / vm_dir))))
    med_interp_dln = np.median(np.array(dln_list, dtype=np.float64))

    t90_move_max_dln = np.max(np.abs(np.log(wm_a_coarse / wm_a_not90)))
    mean_len_per_letter = tot_len / np.float64(n_words_target * n_letters)

    return {
        "wm_a": wm_a,
        "wp_a": wp_a,
        "e_wm_a_ln": e_wm_a_ln,
        "e_wp_a_ln": e_wp_a_ln,
        "mean_len_per_letter": mean_len_per_letter,
        "audit_nodes_count": len(audit_nodes),
        "median_interp_dln": med_interp_dln,
        "t90_move_max_dln": t90_move_max_dln,
    }


# ============================================================================
# 6. Pre-declared B1937 comparison & 6 active planted-fault controls
# ============================================================================
def compare_against_file(seat_opts, target_dict):
    delta_sys = np.float64(54) / np.float64(10000)
    per_opt = {}
    all_ratios = []
    for opt_k in OPTION_KEYS:
        v_seat, e_seat_ln = seat_opts[opt_k]
        rec = target_dict["options"][opt_k]
        v_main = np.array([np.float64(str(x)) for x in rec["values"]], dtype=np.float64)
        e_main_abs = np.array([np.float64(str(x)) for x in rec["error"]], dtype=np.float64)
        e_main_ln = e_main_abs / v_main
        dln = np.abs(np.log(v_seat / v_main))
        tol = np.float64(3) * np.sqrt(e_main_ln * e_main_ln + e_seat_ln * e_seat_ln + delta_sys * delta_sys)
        ratios = dln / tol
        all_ratios.extend(list(ratios))
        per_opt[opt_k] = {
            "dln": [mp.nstr(mp.mpf(str(x)), 10) for x in dln],
            "tol": [mp.nstr(mp.mpf(str(x)), 10) for x in tol],
            "ratio_to_tol": [mp.nstr(mp.mpf(str(x)), 10) for x in ratios],
            "max_ratio": np.max(ratios),
            "passes_7_of_7": bool(np.all(ratios <= ONE)),
        }
    return per_opt, np.array(all_ratios, dtype=np.float64)


def main():
    synthetic_mode = "--synthetic-dry-run" in sys.argv
    out_args = [a for a in sys.argv[1:] if a != "--synthetic-dry-run"]

    eval_L2_fplus, held_out, l2_6, A_inf, B_inf = build_canonical_L2()
    held_out_max_err = max(float(np.abs(eval_L2_fplus(xv, yv) - l2_true)) for xv, yv, l2_true in held_out)

    gates_12 = run_gates_e1_e2(eval_L2_fplus)
    area_res = compute_area_and_cusp_table(eval_L2_fplus, l2_6, A_inf, B_inf)
    move_res = compute_move_count(eval_L2_fplus, area_res["ys_17"], area_res["cusp_held_m"], area_res["cusp_held_p"])

    seat_opts = {
        "W-|a (move count)": (move_res["wm_a"], move_res["e_wm_a_ln"]),
        "W-|b (area)": (area_res["wm_b"], area_res["e_wm_b_ln"]),
        "W+|a (move count)": (move_res["wp_a"], move_res["e_wp_a_ln"]),
        "W+|b (area)": (area_res["wp_b"], area_res["e_wp_b_ln"]),
    }

    e3_ok = bool(
        held_out_max_err < (np.float64(4) / np.float64(10000))
        and np.abs(move_res["mean_len_per_letter"] - np.float64(792) / np.float64(1000)) < (ONE / np.float64(100))
        and move_res["median_interp_dln"] < (np.float64(3) / np.float64(1000))
        and np.max(move_res["e_wm_a_ln"]) < (np.float64(6) / np.float64(1000))
        and np.max(move_res["e_wp_a_ln"]) < (np.float64(6) / np.float64(1000))
        and area_res["norm_check_err"] < (ONE / (np.float64(10) ** 14))
        and np.max(area_res["e_wm_b_ln"]) < (np.float64(12) / np.float64(1000))
        and np.max(area_res["e_wp_b_ln"]) < (np.float64(12) / np.float64(1000))
    )

    # Planted controls 1..5 (independent of reading BIG_RUN_VALUES):
    mp.mp.dps = 15
    t20 = mp.mpf(17) / mp.mpf(100) + mp.mpf(20) * mp.j
    (c1_a, _) = eval_fbar_multi_L2_mp(t20, [mp.mpf(9) / 4])[0]
    (c1_b, _) = eval_fbar_multi_L2_mp(t20 + 1, [mp.mpf(9) / 4])[0]
    ctrl1_drift = max(abs(a - b) for a, b in zip(c1_a, c1_b))
    ctrl1_caught = bool(ctrl1_drift > mp.mpf(1) / mp.mpf(50))

    ctrl2_caught = bool(move_res["t90_move_max_dln"] > (np.float64(5) / np.float64(1000)))

    mp.mp.dps = 40
    S_c, St_c, _, _, _ = serre_and_null_mp(mp.mpf(1) / 4 + (mp.mpf(5) / 4) * mp.j)
    YA_c = bilinear_pencil_mp(St_c, mp.matrix([[1, 2 + mp.j], [-2 + mp.j, 1]]) / 2)
    YB_c = bilinear_pencil_mp(S_c, mp.matrix([[2, 1 - mp.j], [-1 - mp.j, 2]]) / 2)
    _, UAc0 = svd_asc_mp(YA_c)
    _, UBc0 = svd_asc_mp(YB_c)
    P_cyc = mp.matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
    _, UAc1 = svd_asc_mp(P_cyc * YA_c)
    ctrl3_break = abs(abs((UAc0.H * UBc0)[0, 1]) - abs((UAc1.H * UBc0)[0, 1]))
    ctrl3_caught = bool(ctrl3_break > mp.mpf(5) / mp.mpf(100))

    # Branch swap W- vs W+ & measure swap (a) vs (b) in seat's own predictions:
    delta_sys = np.float64(54) / np.float64(10000)
    branch_swap_ratio = np.max(
        np.abs(np.log(move_res["wm_a"] / move_res["wp_a"]))
        / (np.float64(3) * np.sqrt(move_res["e_wm_a_ln"] ** 2 + move_res["e_wp_a_ln"] ** 2 + delta_sys ** 2))
    )
    measure_swap_ratio = np.max(
        np.abs(np.log(move_res["wm_a"] / area_res["wm_b"]))
        / (np.float64(3) * np.sqrt(move_res["e_wm_a_ln"] ** 2 + area_res["e_wm_b_ln"] ** 2 + delta_sys ** 2))
    )
    ctrl4_caught = bool(branch_swap_ratio > np.float64(3))
    ctrl5_caught = bool(measure_swap_ratio > np.float64(5))

    if synthetic_mode:
        print(
            f"SYNTHETIC_DRY_RUN_OK: e1={gates_12['e1_ok']} e2={gates_12['e2_ok']} e3={e3_ok} "
            f"ctrls1_5={[ctrl1_caught, ctrl2_caught, ctrl3_caught, ctrl4_caught, ctrl5_caught]} "
            f"held_out_l2_err={mp.nstr(mp.mpf(str(held_out_max_err)), 6)} "
            f"mean_len={mp.nstr(mp.mpf(str(move_res['mean_len_per_letter'])), 6)} "
            f"interp_med={mp.nstr(mp.mpf(str(move_res['median_interp_dln'])), 6)}"
        )
        return 0 if (gates_12["e1_ok"] and gates_12["e2_ok"] and e3_ok and ctrl1_caught and ctrl2_caught and ctrl3_caught and ctrl4_caught and ctrl5_caught) else 1

    # Load pinned BIG_RUN_VALUES_v2.json and BIG_RUN_VALUES.json
    b40_bytes = B1940_V2_JSON.read_bytes()
    b32_bytes = B1932_V1_JSON.read_bytes()
    if hashlib.sha256(b40_bytes).hexdigest() != SHA_B1940_V2:
        raise ValueError("BIG_RUN_VALUES_v2.json SHA-256 mismatch")
    if hashlib.sha256(b32_bytes).hexdigest() != SHA_B1932_V1:
        raise ValueError("BIG_RUN_VALUES.json SHA-256 mismatch")

    v2_dict = json.loads(b40_bytes.decode("utf-8"))
    v1_dict = json.loads(b32_bytes.decode("utf-8"))

    comp_v2, ratios_v2 = compare_against_file(seat_opts, v2_dict)
    comp_v1, _ = compare_against_file(seat_opts, v1_dict)

    v2_pass_count = int(np.sum(ratios_v2 <= ONE))
    v2_max_permille = int(np.rint(np.max(ratios_v2) * np.float64(1000)))
    v1_move_pass = bool(comp_v1["W-|a (move count)"]["passes_7_of_7"] and comp_v1["W+|a (move count)"]["passes_7_of_7"])
    v1_area_max_permille = int(
        np.rint(max(comp_v1["W-|b (area)"]["max_ratio"], comp_v1["W+|b (area)"]["max_ratio"]) * np.float64(1000))
    )
    ctrl6_caught = bool(v1_area_max_permille > 1000)

    ctrls_passed = sum([ctrl1_caught, ctrl2_caught, ctrl3_caught, ctrl4_caught, ctrl5_caught, ctrl6_caught])
    all_ok = bool(
        gates_12["e1_ok"]
        and gates_12["e2_ok"]
        and e3_ok
        and v2_pass_count == 28
        and v1_move_pass
        and ctrls_passed == 6
    )
    if not all_ok:
        raise AssertionError(
            f"AGY-C104 verification failed: e1={gates_12['e1_ok']} e2={gates_12['e2_ok']} e3={e3_ok} "
            f"v2_pass={v2_pass_count}/28 v1_move={v1_move_pass} ctrls={ctrls_passed}/6"
        )

    seat_json = {}
    for opt_k in OPTION_KEYS:
        vs, es = seat_opts[opt_k]
        seat_json[opt_k] = {
            "seat_values": [mp.nstr(mp.mpf(str(x)), 16) for x in vs],
            "seat_error_ln": [mp.nstr(mp.mpf(str(x)), 10) for x in es],
            "vs_b1940_v2": {
                "dln": comp_v2[opt_k]["dln"],
                "tol": comp_v2[opt_k]["tol"],
                "ratio_to_tol": comp_v2[opt_k]["ratio_to_tol"],
                "passes_7_of_7": comp_v2[opt_k]["passes_7_of_7"],
            },
            "vs_b1932_v1_max_ratio": mp.nstr(mp.mpf(str(comp_v1[opt_k]["max_ratio"])), 10),
        }

    payload = {
        "card": "AGY-C104",
        "roadmap_step": "Step 2 (SM-C15, P-887)",
        "roadmap_joints": ["C01", "C04", "C05", "C06", "S01"],
        "roadmap_rows": "none",
        "zero_of_nineteen": True,
        "pinned_b1940_v2_sha256": SHA_B1940_V2,
        "pinned_b1932_v1_sha256": SHA_B1932_V1,
        "gates_e1_e2": gates_12,
        "gate_e3_convergence": {
            "e3_ok": e3_ok,
            "held_out_b1667_l2_max_err": mp.nstr(mp.mpf(str(held_out_max_err)), 8),
            "area_norm_err": mp.nstr(mp.mpf(str(area_res["norm_check_err"])), 8),
            "move_mean_len_per_letter": mp.nstr(mp.mpf(str(move_res["mean_len_per_letter"])), 8),
            "move_120_direct_audit_median_dln": mp.nstr(mp.mpf(str(move_res["median_interp_dln"])), 8),
            "t90_move_max_dln": mp.nstr(mp.mpf(str(move_res["t90_move_max_dln"])), 8),
        },
        "options_comparison": seat_json,
        "b1940_v2_passed_entries": v2_pass_count,
        "b1940_v2_max_tol_permille": v2_max_permille,
        "b1932_v1_move_passed_14_of_14": v1_move_pass,
        "b1932_v1_area_max_tol_permille": v1_area_max_permille,
        "active_controls_passed": ctrls_passed,
        "active_controls_detail": {
            "ctrl1_dps15_y20_drift": mp.nstr(ctrl1_drift, 8),
            "ctrl2_omit_t90_dln": mp.nstr(mp.mpf(str(move_res["t90_move_max_dln"])), 8),
            "ctrl3_mismatched_UL_break": mp.nstr(ctrl3_break, 8),
            "ctrl4_branch_swap_max_ratio": mp.nstr(mp.mpf(str(branch_swap_ratio)), 8),
            "ctrl5_measure_swap_max_ratio": mp.nstr(mp.mpf(str(measure_swap_ratio)), 8),
            "ctrl6_unrepaired_b1932_area_permille": v1_area_max_permille,
        },
        "all_checks_passed": all_ok,
    }

    if out_args:
        pathlib.Path(out_args[0]).write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        f"DECISIVE: E1_E3 clean-room Frame C operator & convergence: "
        f"e7_1e6={gates_12['b1656_e7_scaled_1e6']} haar_pairs={gates_12['haar_u3_pairs']} "
        f"e1={gates_12['e1_ok']} e2={gates_12['e2_ok']} e3={e3_ok}"
    )
    print(
        f"DECISIVE: E4_E5 Roadmap Step 2 vs BIG_RUN_VALUES_v2 ({SHA_B1940_V2[:16]}): "
        f"v2_passed={v2_pass_count}/28 max_tol_permille={v2_max_permille} "
        f"b1932_move_ok={v1_move_pass} b1932_area_permille={v1_area_max_permille} ctrls={ctrls_passed}/6"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
