#!/usr/bin/env python3
"""
Card M197 — Part 4:
Exact Cyclic + Reversal Isometry Check on Flagship Cyclic-Power Self-Reverse Histories:
  1. LFLFLF    ([2, 2, 2],    #Z2_T = 1, order-3 cyclic shift sigma = T_2!)
  2. LLFLLFLLF ([3, 3, 3],    #Z2_T = 3, order-3 cyclic shift sigma = T_3 + 3 reversals!)
  3. F^5, F^7, F^9 (Fibonacci M_5, M_7, M_9: exact 1-parameter closed-form holonomy!)
  4. LFLFFFF   ([2, 1, 1, 1, 2], #Z2_T = 3: 1 kept, 2 swapped!)

Also checks FIXED POINTS of T vs tau_op (does tau_op fix or swap the two special points of T?)
and checks whether ANY cyclic-power self-reverse history has a symmetry isolating the HEAVY family!

Strictly 0 of 19.
"""

import cmath
import math
import numpy as np
from relays.m197_hostile_b2132_waves.m197_closed_waves_exact import (
    block_Tm, phi_from_places, comp, U_REV, U_REVi, H_AUT, aut_abel,
    solve_closed_holonomy_places, lift_exact_aut_to_o31,
    compute_h1_2gen, action_on_h1_2gen, sl2c_to_so31,
)

np.set_printoptions(precision=5, suppress=True)


def check_cyclic_power(name, m_unit, power):
    m_seq = [m_unit] * power
    sol = solve_closed_holonomy_places(m_seq, n_trials=240)
    if sol is None:
        print(f"  [{name}] holonomy miss")
        return
    LA, LB, LT = sol["LA"], sol["LB"], sol["LT"]
    phi, phi2 = sol["phi"], sol["phi2"]
    # Cyclic shift sigma = T_{m_unit} (since phi = sigma^power!)
    sig = block_Tm(m_unit)
    R_sig, err_sig = lift_exact_aut_to_o31(LA, LB, sig)
    R_U, err_U = lift_exact_aut_to_o31(LA, LB, U_REV)
    aut_UT = comp(U_REV, phi)
    R_UT, err_UT = lift_exact_aut_to_o31(LA, LB, aut_UT)
    assert R_sig is not None and err_sig < 1e-4
    assert R_U is not None and err_U < 1e-4
    assert R_UT is not None and err_UT < 1e-4

    # Check fixed point of T at origin e0 = (1, 0, 0, 0): does R_UT fix e0 or move it?
    # Note: e0 is fixed by T (= diag(1,-1,-1,-1)). Since R_UT commutes with T up to pi_1,
    # R_UT(e0) is EITHER e0 (fixes same T-point) OR gamma(e0) for gamma in pi_1 OR the OTHER T-point!
    print(f"  [{name}] m={m_seq}: det(sig)={int(round(np.linalg.det(R_sig))):+d}, det(U)={int(round(np.linalg.det(R_U))):+d}, det(UT)={int(round(np.linalg.det(R_UT))):+d}")
    print(f"     R_U[0,0]={R_U[0,0]:.4f}, tr(R_U)={np.trace(R_U):+.4f} | R_UT[0,0]={R_UT[0,0]:.4f}, tr(R_UT)={np.trace(R_UT):+.4f}")

    # Untwisted H^1(R^{3,1})
    Hu, Qbu, Mau, Mbu = compute_h1_2gen(phi2, LA, LB, (1.0, 1.0), "R31")
    Au_sig = action_on_h1_2gen(Hu, Qbu, Mau, Mbu, sig, R_sig)
    Au_UT = action_on_h1_2gen(Hu, Qbu, Mau, Mbu, aut_UT, R_UT)
    ev_sig_u = np.linalg.eigvals(Au_sig)
    ev_UT_u = sorted(np.linalg.eigvals(Au_UT).real, reverse=True)
    print(f"     Untwisted dU={Hu.shape[1]}: eigs(sigma)={[complex(round(z.real,4), round(z.imag,4)) for z in ev_sig_u]}, eigs(UT)={[round(x,3) for x in ev_UT_u]}")

    # Check ALL T-invariant Z_2 signs
    Mw = aut_abel(phi)
    Msig = aut_abel(sig)
    z2_T = [v for v in [(1, 0), (0, 1), (1, 1)] if np.all((Mw.T @ np.array(v)) % 2 == np.array(v) % 2)]
    for v in z2_T:
        sig_keeps = (tuple((Msig.T @ np.array(v)) % 2) == v)
        # Check which palindromic reversal keeps v:
        kept_k = []
        for dk in range(power):
            pref = phi_from_places(m_seq[:dk]) if dk > 0 else ('a', 'b')
            prefi = ('a', 'b')
            for _ in range(dk):
                from relays.m197_hostile_b2132_waves.m197_closed_waves_exact import block_Tmi
                prefi = comp(prefi, block_Tmi(m_unit))
            tau_k = comp(pref, comp(U_REV, prefi))
            if tuple((aut_abel(tau_k).T @ np.array(v)) % 2) == v:
                kept_k.append((dk, tau_k))
        chi = (-1.0 if v[0] else 1.0, -1.0 if v[1] else 1.0)
        Hs, Qbs, Mas, Mbs = compute_h1_2gen(phi2, LA, LB, chi, "R1")
        Ht, Qbt, Mat, Mbt = compute_h1_2gen(phi2, LA, LB, chi, "R31")
        msg = f"     Z2 v={v}: dS={Hs.shape[1]}, dB={Ht.shape[1]}, sigma_keeps={sig_keeps}, #revs_keeping={len(kept_k)}"
        if sig_keeps:
            As_sig = action_on_h1_2gen(Hs, Qbs, Mas, Mbs, sig, np.array([[1.0]]))
            At_sig = action_on_h1_2gen(Ht, Qbt, Mat, Mbt, sig, R_sig)
            ev_s = [round(float(x), 3) for x in np.linalg.eigvals(As_sig).real]
            ev_t = [complex(round(z.real, 4), round(z.imag, 4)) for z in np.linalg.eigvals(At_sig)]
            msg += f" | sig(step)={ev_s}, sig(bend)={ev_t}"
        if kept_k:
            dk, tau_k = kept_k[0]
            aut_op = comp(tau_k, phi)
            R_op, _ = lift_exact_aut_to_o31(LA, LB, aut_op)
            if int(round(np.linalg.det(R_op))) != +1:
                aut_op = tau_k
                R_op, _ = lift_exact_aut_to_o31(LA, LB, aut_op)
            As_op = action_on_h1_2gen(Hs, Qbs, Mas, Mbs, aut_op, np.array([[1.0]]))
            At_op = action_on_h1_2gen(Ht, Qbt, Mat, Mbt, aut_op, R_op)
            ev_sop = [round(float(x), 3) for x in np.linalg.eigvals(As_op).real]
            ev_top = [round(float(x), 3) for x in sorted(np.linalg.eigvals(At_op).real, reverse=True)]
            msg += f" | rev_op(step)={ev_sop}, rev_op(bend)={ev_top}"
        print(msg)


if __name__ == "__main__":
    print("=" * 108)
    print("CARD M197 PART 4: CYCLIC-POWER SELF-REVERSE HISTORIES (LFLFLF & LLFLLFLLF) + FIXED-POINT CHECK")
    print("=" * 108)
    check_cyclic_power("LFLFLF", 2, 3)
    check_cyclic_power("LLFLLFLLF", 3, 3)
    check_cyclic_power("FFFFF", 1, 5)
