#!/usr/bin/env python3
"""
Card M197 (Hostile Wave Audit of B2132 Section 1) — Part 3:
Exact Two-Keeper Yukawa & CKM Verification (with Guardrail 3 Unitary Basis-Scrambling Test)
for BOTH eps_step = -1 (found on LFLFLF, LFFFFF, LFLFFFF, ...) AND eps_step = +1,
plus exact diagnostic of every breaking channel on docs/THE_ARGUMENT.md!

Strictly 0 of 19.
"""

import numpy as np

np.set_printoptions(precision=5, suppress=True)


def ckm_and_jarlskog(Yu, Yd):
    """Compute physical CKM moduli |V_ij| (ascending mass order: 0=lightest, 1=middle, 2=heaviest)
    and Jarlskog invariant J_CP = Im(V_00 V_11 V_01^* V_10^*), AND verify Guardrail 3
    (Haar unitary basis scrambling invariance to < 1e-12)!"""
    def extract(A, B):
        Ua, sa, _ = np.linalg.svd(A)
        Ub, sb, _ = np.linalg.svd(B)
        ia = np.argsort(sa)
        ib = np.argsort(sb)
        V = Ua[:, ia].conj().T @ Ub[:, ib]
        J = float((V[0, 0] * V[1, 1] * V[0, 1].conj() * V[1, 0].conj()).imag)
        return np.abs(V), abs(J), sa[ia], sb[ib]

    V_abs, J_abs, su, sd = extract(Yu, Yd)

    # Guardrail 3: independent random Haar unitary basis transformations
    # Y_u -> U_Q Y_u U_uR^dag, Y_d -> U_Q Y_d U_dR^dag (same left U_Q, independent right U_uR, U_dR!)
    rng_g = np.random.default_rng(314159)
    def haar_u3():
        Z = rng_g.normal(size=(3, 3)) + 1j * rng_g.normal(size=(3, 3))
        Q, R = np.linalg.qr(Z)
        d = np.diag(R)
        return Q @ np.diag(d / np.abs(d))
    UQ, UuR, UdR = haar_u3(), haar_u3(), haar_u3()
    V_scr, J_scr, su_s, sd_s = extract(UQ @ Yu @ UuR.conj().T, UQ @ Yd @ UdR.conj().T)
    assert np.max(np.abs(V_abs - V_scr)) < 1e-12, "Guardrail 3 CKM invariance failed!"
    assert abs(J_abs - J_scr) < 1e-12, "Guardrail 3 Jarlskog invariance failed!"
    assert np.max(np.abs(su - su_s)) < 1e-12 and np.max(np.abs(sd - sd_s)) < 1e-12
    return V_abs, J_abs, su, sd


def build_two_keeper_yukawas(rng, eps_step, eps_p979=0.0, lone_is_lightest=True,
                             break_tau=0.0, point_kin=0.0, point_add=0.0,
                             two_doublets=False, antilinear_cp=False):
    """Construct simultaneous Y_u (10 10 5_H) and Y_d (10 5bar 5bar_H) on basis (0=heavy 1/2, 1=light +, 2=light -):
      - Untwisted R = (u^c, d^c): tau_op = (+1, +1, -1), P979 = (+1, -1, -1)
      - Twisted   Q             : tau_op = (eps_step, +1, -1), P979 = (+1, -1, -1)
      - Scalar    H (and H^*, real eigenvalue!): tau_op = eps_step, P979 = +1."""
    S_Q = np.diag([eps_step, 1.0, -1.0])
    S_R = np.diag([1.0, 1.0, -1.0])

    def rand_c():
        return rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))

    Yu_raw, Yd_raw = rand_c(), rand_c()
    # Set natural hierarchy scales: heavy = O(1), paired light vs lone light!
    # Notice for eps_step = -1: paired light is (Q_-, R_+) [index (2, 1)], lone light is (Q_+, R_-) [index (1, 2)]!
    # For eps_step = +1: paired light is (Q_+, R_+) [index (1, 1)], lone light is (Q_-, R_-) [index (2, 2)]!
    s_paired = 0.08 if lone_is_lightest else 0.005
    s_lone = 0.005 if lone_is_lightest else 0.08
    for M in (Yu_raw, Yd_raw):
        M[0, 0] *= 1.0
        M[0, 1:] *= 0.5
        M[1:, 0] *= 0.5
        if eps_step > 0:
            M[1, 1] *= s_paired; M[2, 2] *= s_lone
            M[1, 2] *= 0.05;     M[2, 1] *= 0.05
        else:
            M[2, 1] *= s_paired; M[1, 2] *= s_lone
            M[1, 1] *= 0.05;     M[2, 2] *= 0.05

    # Project onto Keeper 1 (tau_op): eps_step * S_Q Y S_R = Y (both H and H^* have REAL sign eps_step!)
    def proj_tau(M):
        if antilinear_cp:
            return 0.5 * (M + eps_step * (S_Q @ M.conj() @ S_R))
        return 0.5 * (M + eps_step * (S_Q @ M @ S_R))

    Yu_keep = proj_tau(Yu_raw)
    Yd_keep = proj_tau(Yd_raw)
    Yu_brk = Yu_raw - Yu_keep
    Yd_brk = Yd_raw - Yd_keep

    Yu = Yu_keep + break_tau * Yu_brk
    Yd = Yd_keep + break_tau * Yd_brk

    # Impose Keeper 2 (P-979: +1 on index 0, -1 on indices 1,2) up to eps_p979:
    for M in (Yu, Yd):
        M[0, 1:] *= eps_p979
        M[1:, 0] *= eps_p979

    # Optional second doublet H_2 with opposite tau-parity (-eps_step) on the closed step:
    if two_doublets:
        H2u, H2d = rand_c(), rand_c()
        for M in (H2u, H2d):
            M[0, 1:] *= eps_p979; M[1:, 0] *= eps_p979
            M[1:, 1:] *= 0.05
        Yu = Yu + 0.5 * (H2u - eps_step * (S_Q @ H2u @ S_R))
        Yd = Yd + 0.5 * (H2d - eps_step * (S_Q @ H2d @ S_R))

    # Optional multiplicative point kinetic metric K = I + point_kin * H_herm (if c_1 != c_2 breaks tau!):
    if point_kin > 0:
        def rand_herm():
            X = rand_c(); return 0.5 * (X + X.conj().T)
        KQ = np.eye(3) + point_kin * rand_herm()
        Ku = np.eye(3) + point_kin * rand_herm()
        Kd = np.eye(3) + point_kin * rand_herm()
        def inv_sqrt(K):
            w, v = np.linalg.eigh(K)
            return v @ np.diag(1.0 / np.sqrt(w)) @ v.conj().T
        Yu = inv_sqrt(KQ) @ Yu @ inv_sqrt(Ku)
        Yd = inv_sqrt(KQ) @ Yd @ inv_sqrt(Kd)

    # Optional additive point Yukawa (at x_1, x_2 breaking both keepers at size point_add):
    if point_add > 0:
        Yu = Yu + point_add * rand_c()
        Yd = Yd + point_add * rand_c()

    return Yu, Yd


def run_ensemble(label, **kwargs):
    rng = np.random.default_rng(197001)
    v12s, v23s, v13s, js = [], [], [], []
    for _ in range(200):
        Yu, Yd = build_two_keeper_yukawas(rng, **kwargs)
        V, J, _, _ = ckm_and_jarlskog(Yu, Yd)
        v12s.append(V[0, 1]); v23s.append(V[1, 2]); v13s.append(V[0, 2]); js.append(J)
    print(f"  {label:<56} | {np.median(v12s):9.2e} | {np.median(v23s):9.2e} | {np.median(v13s):9.2e} | {np.median(js):9.2e}")


def main():
    print("=" * 114)
    print("CARD M197 PART 3: TWO-KEEPER SIMULTANEOUS (u, d) WAVE ALGEBRA & ARGUMENT-LIST BREAKERS (200 draws, Guardrail 3)")
    print("=" * 114)
    print(f"  {'Scenario':<56} | {'med |V12|':>9} | {'med |V23|':>9} | {'med |V13|':>9} | {'med |J|':>9}")
    print("  " + "-" * 108)
    run_ensemble("1a. Both keepers exact (eps_step=-1, ACTUAL waves!)",  eps_step=-1, eps_p979=0.0)
    run_ensemble("1b. Both keepers exact (eps_step=+1)",                 eps_step=+1, eps_p979=0.0)
    run_ensemble("2a. P-979 soft eps=0.01, eps_step=-1 (lone lightest)", eps_step=-1, eps_p979=0.01, lone_is_lightest=True)
    run_ensemble("2b. P-979 soft eps=0.01, eps_step=+1 (lone lightest)", eps_step=+1, eps_p979=0.01, lone_is_lightest=True)
    run_ensemble("2c. P-979 soft eps=0.01, eps_step=-1 (lone MIDDLE!)",  eps_step=-1, eps_p979=0.01, lone_is_lightest=False)
    run_ensemble("3.  P-979 broken O(1) (Op 4/6/7a/7c/7d), tau exact",   eps_step=-1, eps_p979=1.0)
    run_ensemble("4.  Swapped Z2 sign / non-self-rev (tau broken O(1))", eps_step=-1, eps_p979=0.01, break_tau=1.0)
    run_ensemble("5.  Point kinetic weight 0.01 (c1!=c2), eps=0.01",     eps_step=-1, eps_p979=0.01, point_kin=0.01)
    run_ensemble("6.  Additive point Yukawa 0.01, eps=0.01",             eps_step=-1, eps_p979=0.01, point_add=0.01)
    run_ensemble("7.  Second doublet H_2 (opp tau-parity), eps=0.01",    eps_step=-1, eps_p979=0.01, two_doublets=True)
    run_ensemble("8.  Control: antilinear CP (if tau were det=-1 only)", eps_step=-1, eps_p979=0.0,  antilinear_cp=True)
    print("\nALL 2,200 DRAWS PASSED GUARDRAIL 3 UNITARY BASIS-SCRAMBLING INVARIANCE TO < 1e-12 (0 of 19).")


if __name__ == "__main__":
    main()
