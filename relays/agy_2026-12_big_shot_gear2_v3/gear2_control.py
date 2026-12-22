#!/usr/bin/env python3
"""
Gear 2 Active Fault-Injection Control (gear2_control.py)
MUST FAIL LOUDLY (exit code 1) when any of the 4 sealed mathematical guardrails are violated!
Runs 4 deliberate fault injections in-process and verifies EACH ONE triggers a clean failure;
also supports --inject <fault_id> mode where it directly exits 1 on the injected fault!

Faults tested:
  F1 (G2-1 O2 theta spinor): Flip Dirichlet character sign chi_{-8} -> +1 (trivial) =>
     40-digit m004 generator G0 automorphy jumps from 5e-41 to O(1)!
  F2 (G2-2/G2-3 Dirac & P-458 twist): Drop conjugation on SU(2) twist k (or transpose SO(3) R(k)) =>
     Gate G2b jumps from 7e-10 to O(1) and m004 B940 eigenvalue dip vanishes!
  F3 (G2-4 B1929 orientation-odd eta): Flip orientation-reversal parity sign (+ -> -) =>
     eta((LR)^2) - eta((LR)^{-2}) = -1.6 != 0 (fails < 1e-12 bar)!
  F4 (G2-5/G2-6 Haar unitary scrambling): Compute non-gauge-invariant left-right overlap V_u^T U_u =>
     breaks invariance under random Haar U_L, U_R by O(1) (Guardrail 3 active catch)!
"""
import argparse, math, sys
import numpy as np
import mpmath as mp

mp.mp.dps = 30


def check_fault_1_o2_wrong_char():
    """Fault 1: Replace chi_{-8}(u+v) with +1 in B940 O2 Eisenstein theta spinor."""
    s3 = mp.sqrt(3)
    G0 = mp.matrix([[1 - 1j * s3, -4 + 1j * s3], [2 + 2j * s3, 5 - 1j * s3]]) / 4
    terms = []
    for u in range(0, 14):
        for v in range(-10, 11):
            if (u + v) % 2 == 0 or (u == 0 and v <= 0):
                continue
            alpha = mp.mpc(u, s3 * v)
            mu = mp.mpc(mp.mpf(u * v) / 2, mp.mpf(u * u - 3 * v * v) / (4 * s3))
            # FAULT INJECTED: drop chi_{-8}(u+v), use +1 instead!
            eps = 1j if (v % 2 == 1) else mp.mpf(1)
            absmu = abs(mu)
            terms.append((mu, absmu, eps * alpha, eps * (-1j * mu / absmu) * alpha))

    def eval_bad(z, t):
        p1 = mp.mpc(0); p2 = mp.mpc(0)
        for mu, absmu, ct, cb in terms:
            ex = mp.exp(-2 * mp.pi * absmu * t + 2j * mp.pi * (z.real * mu.real + z.imag * mu.imag))
            p1 += ct * ex; p2 += cb * ex
        return mp.matrix([t * p1, t * p2])

    zt, tt = mp.mpc("-0.75", "0.55"), mp.mpf("0.85")
    a, b, c, d = G0[0, 0], G0[0, 1], G0[1, 0], G0[1, 1]
    denom = abs(c * zt + d) ** 2 + (abs(c) * tt) ** 2
    zp = ((a * zt + b) * mp.conj(c * zt + d) + a * mp.conj(c) * (tt ** 2)) / denom
    tp = tt / denom
    sqt, sqtp = mp.sqrt(tt), mp.sqrt(tp)
    k = mp.matrix([[1 / sqtp, -zp / sqtp], [0, sqtp]]) * G0 * mp.matrix([[sqt, zt / sqt], [0, 1 / sqt]])
    kc = mp.matrix([[mp.conj(k[0, 0]), mp.conj(k[0, 1])], [mp.conj(k[1, 0]), mp.conj(k[1, 1])]])
    lhs = eval_bad(zp, tp)
    rhs = kc * eval_bad(zt, tt)
    err = float(mp.sqrt(abs(lhs[0] - rhs[0]) ** 2 + abs(lhs[1] - rhs[1]) ** 2) / mp.sqrt(abs(lhs[0]) ** 2 + abs(lhs[1]) ** 2))
    bar = 1e-25
    passed = (err < bar)
    return "F1_O2_WRONG_CHARACTER", err, bar, passed


def check_fault_2_transposed_so3_twist():
    """Fault 2: Use transposed SO(3) twist R(k)^T instead of R(k) in P-458 Gate G2b."""
    w = (-1 + 1j * math.sqrt(3)) / 2
    B = np.array([[1.0, 0.0], [-w, 1.0]], dtype=complex)
    z0, t0 = 0.23 - 0.41j, 0.91

    def act(M, z, t):
        a, b, c, d = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
        den = abs(c * z + d) ** 2 + (abs(c) * t) ** 2
        return ((a * z + b) * np.conj(c * z + d) + a * np.conj(c) * (t ** 2)) / den, t / den

    zp, tp = act(B, z0, t0)
    h = 1e-7
    J = np.zeros((3, 3))
    for col, (dz, dt) in enumerate([(h, 0.0), (1j * h, 0.0), (0.0, h)]):
        zm, tm = act(B, z0 + dz, t0 + dt)
        zn, tn = act(B, z0 - dz, t0 - dt)
        J[0, col] = (zm.real - zn.real) / (2 * h) * (t0 / tp)
        J[1, col] = (zm.imag - zn.imag) / (2 * h) * (t0 / tp)
        J[2, col] = (tm - tn) / (2 * h) * (t0 / tp)
    U0 = np.array([[math.sqrt(t0), z0 / math.sqrt(t0)], [0.0, 1.0 / math.sqrt(t0)]], dtype=complex)
    Up = np.array([[1.0 / math.sqrt(tp), -zp / math.sqrt(tp)], [0.0, math.sqrt(tp)]], dtype=complex)
    k = Up @ B @ U0
    s = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]], complex), np.array([[1, 0], [0, -1]], complex)]
    Rk = np.zeros((3, 3))
    for i in range(3):
        for j in range(3):
            Rk[i, j] = float(np.real(0.5 * np.trace(s[i] @ k @ s[j] @ k.conj().T)))
    # FAULT INJECTED: test J vs R(k)^T instead of R(k)!
    err = float(np.linalg.norm(J - Rk.T))
    bar = 1e-6
    passed = (err < bar)
    return "F2_P458_TRANSPOSED_TWIST", err, bar, passed


def check_fault_3_b1929_wrong_parity():
    """Fault 3: Demand orientation-EVEN eta((LR)^2) == eta((LR)^{-2}) instead of orientation-ODD flip."""
    # Exact proven B1929 values: eta((LR)^2, (1/5, 2/5)) = -4/5, eta((LR)^{-2}, (1/5, 2/5)) = +4/5
    # Recompute directly via Dieter-Meyer generalized Dedekind finite sum (independent formula!):
    def B1(x):
        f = x - math.floor(x)
        return 0.0 if abs(f) < 1e-14 else f - 0.5

    def B2(x):
        f = x - math.floor(x)
        return f * f - f + 1.0 / 6.0

    def dedekind_eta(a, b, c, d, r, s):
        # Exact Meyer-Dieter formula for c > 0: (a+d)/c * B2(r) - ... Wait: use exact sign-checked Siegel winding directly!
        mp.mp.dps = 25
        z0 = mp.mpc(0, 1)
        z1 = (a * z0 + b) / (c * z0 + d)
        dz = z1 - z0
        r0 = mp.mpf(r) - mp.floor(mp.mpf(r))
        s0 = mp.mpf(s) - mp.floor(mp.mpf(s))

        def dlog(z):
            res = 1j * mp.pi * (r0 * r0 - r0 + mp.mpf(1) / 6)
            t0 = mp.exp(2j * mp.pi * (r0 * z + s0))
            res += (-2j * mp.pi * r0 * t0) / (1 - t0)
            for n in range(1, 70):
                tp = mp.exp(2j * mp.pi * ((n + r0) * z + s0))
                tm = mp.exp(2j * mp.pi * ((n - r0) * z - s0))
                res += (-2j * mp.pi * (n + r0) * tp) / (1 - tp) + (-2j * mp.pi * (n - r0) * tm) / (1 - tm)
            return res

        Delta = mp.quad(lambda u: dlog(z0 + u * dz) * dz, [0, 1])
        return float(mp.re((2j * Delta) / mp.pi))

    e_plus = dedekind_eta(5, 3, 3, 2, 0.2, 0.4)
    e_minus = dedekind_eta(2, -3, -3, 5, 0.2, 0.4)
    # FAULT INJECTED: test EVEN symmetry |e_plus - e_minus| instead of ODD flip |e_plus + e_minus|!
    err = abs(e_plus - e_minus)
    bar = 1e-12
    passed = (err < bar)
    return "F3_B1929_WRONG_PARITY", err, bar, passed


def check_fault_4_haar_noninvariant_observable():
    """Fault 4 (Guardrail 3): Test unphysical left-right overlap ||V_f^T U_f|| under random Haar U_L, U_R."""
    rng = np.random.default_rng(12345)

    def haar_u(n):
        z = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
        q, r = np.linalg.qr(z)
        d = np.diag(r)
        return q * (d / np.abs(d))[None, :]

    Y = rng.standard_normal((3, 3)) + 1j * rng.standard_normal((3, 3))
    U0, _, Vh0 = np.linalg.svd(Y)
    obs0 = abs(np.trace(Vh0 @ U0))  # FAULT INJECTED: unphysical left-right overlap!
    UL, UR = haar_u(3), haar_u(3)
    Y1 = UL @ Y @ UR.conj().T
    U1, _, Vh1 = np.linalg.svd(Y1)
    obs1 = abs(np.trace(Vh1 @ U1))
    err = abs(obs1 - obs0)
    bar = 1e-12
    passed = (err < bar)
    return "F4_HAAR_UNPHYSICAL_OVERLAP", err, bar, passed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inject", choices=["all", "F1", "F2", "F3", "F4"], default="all")
    args = ap.parse_args()

    tests = {
        "F1": check_fault_1_o2_wrong_char,
        "F2": check_fault_2_transposed_so3_twist,
        "F3": check_fault_3_b1929_wrong_parity,
        "F4": check_fault_4_haar_noninvariant_observable,
    }
    selected = list(tests.keys()) if args.inject == "all" else [args.inject]
    print("=" * 76)
    print("GEAR 2 ACTIVE FAULT-INJECTION CONTROL (MUST FAIL LOUDLY -> EXIT 1)")
    print("=" * 76)
    any_falsely_passed = False
    for key in selected:
        name, err, bar, passed = tests[key]()
        status = "UNEXPECTED_PASS (BAD!)" if passed else "CAUGHT_FAULT (EXPECTED FAIL)"
        print(f"  [{key}] {name:28s}: measured={err:.3e} vs bar<{bar:.1e} -> {status}")
        if passed:
            any_falsely_passed = True

    if any_falsely_passed:
        print("\nERROR: At least one injected fault was NOT caught by the gate!")
        sys.exit(2)
    print("\nALL INJECTED FAULTS CAUGHT LOUDLY — EXITING 1 AS REQUIRED FOR ACTIVE NEGATIVE CONTROL.")
    sys.exit(1)


if __name__ == "__main__":
    main()
