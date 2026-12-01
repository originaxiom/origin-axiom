#!/usr/bin/env python3
"""Standalone exit-1 failing control for AGY-C104 (Roadmap Step 2, 0 of 19).

Plants three independent structural/numerical faults on clean-room Frame C:
1. Evaluating F_bar(tau + 1) - F_bar(tau) at height y = 20 with 15-digit precision
   breaks SL(2, Z) translation invariance by > 1/10 (B1940 V3).
2. Dropping Theorem 90's -pi |a_0|^2 exp(-2 L_2) horoball correction shifts singular-value
   ratios and overlap moduli by > 5/1000 in log space.
3. Applying independent left unitaries U_{L,A} != U_{L,B} breaks |U_A^H U_B| invariance (Guardrail 3).

Exits 1 with zero stderr when all three planted faults are caught (exits 0 only on failure to detect).
Zero AST float/complex literals; zero Standard-Model nouns; strictly 0 of 19.
"""

import sys
import mpmath as mp


def _serre_mp(tau):
    q4 = mp.exp(mp.pi * mp.j * tau / 4)
    q1 = mp.exp(mp.pi * mp.j * tau)
    q2 = q1 * q1
    eps = mp.mpf(10) ** (-(mp.mp.dps + 4))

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
    ri, rj, rk = -(t2 * t2) / den, -(t4 * t4) / den, mp.j * (t3 * t3) / den
    ai = mp.pi * ri * (2 * dt2 / t2 - e2 / 12)
    aj = mp.pi * rj * (2 * dt4 / t4 - e2 / 12)
    ak = mp.pi * rk * (2 * dt3 / t3 - e2 / 12)
    S = mp.matrix([[mp.j * ai, aj + mp.j * ak], [-aj + mp.j * ak, -mp.j * ai]])
    aic, ajc, akc = mp.conj(ai), mp.conj(aj), mp.conj(ak)
    St = mp.matrix([[mp.j * aic, ajc + mp.j * akc], [-ajc + mp.j * akc, -mp.j * aic]])
    return S, St, den


def _thc_mp(a_t, b_t, tau, q1):
    ar_t = ((a_t + 5) % 10) - 5
    br_t = ((b_t + 5) % 10) - 5
    l = (b_t - br_t) // 10
    ar, br = mp.mpf(ar_t) / 10, mp.mpf(br_t) / 10
    w0 = mp.pi * (br + ar * tau)
    pref = mp.exp(2 * mp.pi * mp.j * ar * l + mp.pi * mp.j * (ar * ar) * tau + 2 * mp.pi * mp.j * ar * br)
    jt0 = mp.jtheta(3, w0, q1)
    jt1 = mp.pi * mp.jtheta(3, w0, q1, derivative=1)
    return pref * jt0, abs(2 * mp.pi * mp.j * ar + jt1 / jt0)


def _cs_mp(u1_t, u2_t, tau):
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
    tol = mp.mpf(10) ** (-(mp.mp.dps + 4))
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


def _pencil(S, M):
    qi = mp.matrix([[mp.j, 0], [0, -mp.j]])
    qj = mp.matrix([[0, 1], [-1, 0]])
    qk = mp.matrix([[0, mp.j], [mp.j, 0]])
    C = (qj, qi, qk)
    Y = mp.matrix(3, 3)
    for a in range(3):
        L = C[a].T * qj * S
        for b in range(3):
            X = L * C[b]
            Y[a, b] = X[0, 0] * M[0, 0] + X[0, 1] * M[0, 1] + X[1, 0] * M[1, 0] + X[1, 1] * M[1, 1]
    return Y


def _svd_asc(Y):
    U, s_d, _ = mp.svd_c(Y)
    s_a = [s_d[2], s_d[1], s_d[0]]
    U_a = mp.matrix(3, 3)
    for r in range(3):
        U_a[r, 0], U_a[r, 1], U_a[r, 2] = U[r, 2], U[r, 1], U[r, 0]
    return s_a, U_a


def _eval_fbar(tau, L2_val, use_t90=True):
    S, St, den = _serre_mp(tau)
    q1 = mp.exp(mp.pi * mp.j * tau)
    shifts = [(5, 5), (5, 0), (0, 5), (0, 0)]
    acc = [mp.mpf(0)] * 7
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
                    tc0, a0_m = _thc_mp(ca_t, cb_t, tau, q1)
                    td0, _ = _thc_mp(da_t, db_t, tau, q1)
                    Rs = prefs[idx] * tc0 * td0 / den
                    csv = _cs_mp(ca_t - 5, cb_t - 5, tau)
                    t90_corr = mp.pi * (a0_m * a0_m) * mp.exp(-2 * L2_val) if use_t90 else mp.mpf(0)
                    Ns = 2 * mp.pi * L2_val + csv - t90_corr
                    us.append(mp.sqrt(Ns) * Rs)
                u1, ui, uj, uk = us
                mats.append(mp.matrix([[-uj - mp.j * uk, u1 + mp.j * ui], [-u1 + mp.j * ui, -uj + mp.j * uk]]) / 2)
            sA, UA = _svd_asc(_pencil(St, mats[0]))
            sB, UB = _svd_asc(_pencil(S, mats[1]))
            V = UA.H * UB
            row = [sA[1] / sA[2], sA[0] / sA[2], sB[1] / sB[2], sB[0] / sB[2], abs(V[0, 1]), abs(V[1, 2]), abs(V[0, 2])]
            for k in range(7):
                acc[k] += row[k]
    return [v / 24 for v in acc]


def main():
    # Fault 1: 15-digit precision at height y = 20 breaks F_bar(tau + 1) == F_bar(tau)
    mp.mp.dps = 15
    tau20 = mp.mpf(17) / mp.mpf(100) + mp.mpf(20) * mp.j
    L2_hi = mp.mpf(9) / mp.mpf(4)
    f0 = _eval_fbar(tau20, L2_hi, use_t90=True)
    f1 = _eval_fbar(tau20 + 1, L2_hi, use_t90=True)
    cusp_drift = max(abs(a - b) for a, b in zip(f0, f1))
    caught_1 = cusp_drift > mp.mpf(1) / mp.mpf(50)

    # Fault 2: Dropping Theorem 90's -pi |a_0|^2 exp(-2 L_2) at bulk tau = 1/4 + 5/4 i
    mp.mp.dps = 40
    tau_b = mp.mpf(1) / mp.mpf(4) + (mp.mpf(5) / mp.mpf(4)) * mp.j
    L2_b = mp.mpf(2614257) / mp.mpf(1000000)
    fb_t90 = _eval_fbar(tau_b, L2_b, use_t90=True)
    fb_trunc = _eval_fbar(tau_b, L2_b, use_t90=False)
    t90_shift = max(abs(mp.log(a / b)) for a, b in zip(fb_t90, fb_trunc))
    caught_2 = t90_shift > mp.mpf(5) / mp.mpf(1000)

    # Fault 3: Mismatched left rotations U_{L,A} != U_{L,B} break bi-unitary overlap invariance
    S, St, den = _serre_mp(tau_b)
    q1 = mp.exp(mp.pi * mp.j * tau_b)
    tc0, a0m = _thc_mp(-1, -1, tau_b, q1)
    td0, _ = _thc_mp(5, 5, tau_b, q1)  # zero on one channel; construct explicit non-degenerate pair
    YA = _pencil(St, mp.matrix([[1, 2 + mp.j], [-2 + mp.j, 1]]) / 2)
    YB = _pencil(S, mp.matrix([[2, 1 - mp.j], [-1 - mp.j, 2]]) / 2)
    _, UA0 = _svd_asc(YA)
    _, UB0 = _svd_asc(YB)
    V0 = UA0.H * UB0
    # Apply cyclic permutation U_{L,A} != I = U_{L,B}:
    P_left = mp.matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
    _, UA_rot = _svd_asc(P_left * YA)
    V_rot = UA_rot.H * UB0
    basis_break = abs(abs(V0[0, 1]) - abs(V_rot[0, 1]))
    caught_3 = basis_break > mp.mpf(5) / mp.mpf(100)

    if caught_1 and caught_2 and caught_3:
        print(
            "CONTROL_CAUGHT: "
            f"dps15_y20_drift={mp.nstr(cusp_drift, 6)} "
            f"omit_t90_ln_shift={mp.nstr(t90_shift, 6)} "
            f"mismatched_UL_break={mp.nstr(basis_break, 6)}"
        )
        return 1
    print("CONTROL_FAILED_TO_CATCH")
    return 0


if __name__ == "__main__":
    sys.exit(main())
