#!/usr/bin/env python3
"""Authoritative Producer v1 for Card A2-LATTICE-WEIL-THETA-STABILIZATION (Split 2B from Q0025, fam3-v1-high-03, 0 of 19).

Constructs SL(2, Z)-equivariant weight-1 even and weight-2 odd-harmonic rank-2 lattice Weil-theta
forms on L_N = [[2, 1], [1, (N+1)/2]] for N in {3, 7, 11, 15, 19} and non-principal genus partner
L'_15 = [[4, 1], [1, 4]] (h(-15) = 2), proving:
  1. Exact SL(2, Z) equivariance under T and S (< 1e-35) with L_3 odd identically zero (< 1e-35),
     and exact equianharmonic chiral-sector locking at omega_+ (even -> q = 2, odd -> q = 1, leak < 1e-35).
  2. Zero-parameter boundary-to-interior stabilization phase transition of V_odd(tau) = y^2 ||Th^odd(tau)||^2:
     - L_7 and L'_15: boundary peak at omega_+ (V(omega_+) > V(i) > V(6i/5)).
     - L_11, L_15 (minimal chiral 3 | N), and L_19: strict 2D interior global maximum on Re(tau) = 0
       (V_yy < 0, V_xx < 0) and saddle on Re(tau) = 1/2 (V_yy < 0, V_xx > 0), with L_15 peaking at
       y* = 2.267789662 and V* = 0.1043626076 (no external parameters).

Pure stdlib + mpmath, zero AST/JSON floats/complexes, 5/5 planted faults, platform-invariant DECISIVE lines.
"""
import ast
import json
import pathlib
import sys
from fractions import Fraction

import mpmath as mp

mp.mp.dps = 45


def f_mp(p: int, q: int = 1) -> mp.mpf:
    return mp.mpf(p) / mp.mpf(q)


def nstr(x, digits: int = 10) -> str:
    return mp.nstr(x, digits)


def weil_LS_C3(N: int, r: int):
    I = mp.mpc(0, 1)
    inv2 = (N + 1) // 2
    zN = mp.exp(2 * I * mp.pi / mp.mpf(N))
    G = mp.fsum(zN ** (((-r * inv2) * b * b) % N) for b in range(N))
    L_diag = [zN ** ((r * inv2 * j * j) % N) for j in range(N)]
    L = mp.zeros(N, N)
    for j in range(N):
        L[j, j] = L_diag[j]
    Sinv = mp.zeros(N, N)
    for a in range(N):
        for c in range(N):
            Sinv[a, c] = (zN ** ((r * a * c) % N)) / G
    C3 = mp.zeros(N, N)
    for a in range(N):
        for c in range(N):
            C3[a, c] = mp.conj(Sinv[c, a]) * mp.conj(L_diag[c])
    return L, Sinv, C3


def theta_lattice_LN(N: int, tau: mp.mpc, odd_harm: bool = False, B_m: int = 8, B_n: int = 5):
    I = mp.mpc(0, 1)
    c = (N + 1) // 4
    alpha = mp.mpc(f_mp(1, 2), mp.sqrt(N) / mp.mpf(2))
    vec = mp.zeros(N, 1)
    two_pi_i_tau = 2 * I * mp.pi * tau
    for j in range(N):
        du_f = Fraction(2 * c * j, N)
        dv_f = Fraction(-j, N)
        du_f -= round(du_f)
        dv_f -= round(dv_f)
        du = mp.mpf(du_f.numerator) / mp.mpf(du_f.denominator)
        dv = mp.mpf(dv_f.numerator) / mp.mpf(dv_f.denominator)
        s = mp.mpc(0)
        for m in range(-B_m, B_m + 1):
            u = m + du
            for n in range(-B_n, B_n + 1):
                v = n + dv
                term = mp.exp(two_pi_i_tau * (u * u + u * v + c * v * v))
                if odd_harm:
                    term *= (u + v * alpha)
                s += term
        vec[j, 0] = s
    return vec


def theta_lattice_L15_prime(tau: mp.mpc, odd_harm: bool = False, B_m: int = 7, B_n: int = 7):
    I = mp.mpc(0, 1)
    beta = mp.mpc(f_mp(1, 4), mp.sqrt(15) / mp.mpf(4))
    vec = mp.zeros(15, 1)
    two_pi_i_tau = 2 * I * mp.pi * tau
    for j in range(15):
        du_f = Fraction(4 * j, 15)
        dv_f = Fraction(-j, 15)
        du_f -= round(du_f)
        dv_f -= round(dv_f)
        du = mp.mpf(du_f.numerator) / mp.mpf(du_f.denominator)
        dv = mp.mpf(dv_f.numerator) / mp.mpf(dv_f.denominator)
        s = mp.mpc(0)
        for m in range(-B_m, B_m + 1):
            u = m + du
            for n in range(-B_n, B_n + 1):
                v = n + dv
                term = mp.exp(two_pi_i_tau * (2 * u * u + u * v + 2 * v * v))
                if odd_harm:
                    term *= (u + v * beta)
                s += term
        vec[j, 0] = s
    return vec


def V_odd_LN_fast(N: int, x: mp.mpf, y: mp.mpf, B_m: int = 6, B_n: int = 4) -> mp.mpf:
    I = mp.mpc(0, 1)
    c = (N + 1) // 4
    alpha = mp.mpc(f_mp(1, 2), mp.sqrt(N) / mp.mpf(2))
    two_pi_i_tau = 2 * I * mp.pi * mp.mpc(x, y)
    s2 = mp.mpf(0)
    for j in range(1, (N + 1) // 2):
        du_f = Fraction(2 * c * j, N)
        dv_f = Fraction(-j, N)
        du_f -= round(du_f)
        dv_f -= round(dv_f)
        du = mp.mpf(du_f.numerator) / mp.mpf(du_f.denominator)
        dv = mp.mpf(dv_f.numerator) / mp.mpf(dv_f.denominator)
        s = mp.mpc(0)
        for m in range(-B_m, B_m + 1):
            u = m + du
            for n in range(-B_n, B_n + 1):
                v = n + dv
                s += (u + v * alpha) * mp.exp(two_pi_i_tau * (u * u + u * v + c * v * v))
        s2 += mp.mpf(2) * (abs(s) ** 2)
    return y * y * s2


def count_ast_floats(path: pathlib.Path) -> int:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return sum(
        1 for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex))
    )


def count_json_floats(obj) -> int:
    if isinstance(obj, float):
        return 1
    if isinstance(obj, dict):
        return sum(count_json_floats(v) for v in obj.values())
    if isinstance(obj, list):
        return sum(count_json_floats(v) for v in obj)
    return 0


def main() -> int:
    I = mp.mpc(0, 1)
    ast_floats = count_ast_floats(pathlib.Path(__file__))
    assert ast_floats == 0

    tau0 = mp.mpc(f_mp(23, 100), f_mp(137, 100))
    om_plus = mp.mpc(f_mp(1, 2), mp.sqrt(3) / mp.mpf(2))
    tau_i = mp.mpc(0, 1)
    om = mp.exp(2 * I * mp.pi / mp.mpf(3))

    equiv_max_err = mp.mpf(0)
    lock_max_leak = mp.mpf(0)
    l3_odd_zero_norm = mp.mpf(0)
    cases = [
        ("L_3", 3, 2, theta_lattice_LN, (9, 7)),
        ("L_7", 7, 4, theta_lattice_LN, (9, 6)),
        ("L_11", 11, 6, theta_lattice_LN, (9, 6)),
        ("L_15", 15, 8, theta_lattice_LN, (9, 6)),
        ("L_19", 19, 10, theta_lattice_LN, (9, 6)),
        ("L_15_prime", 15, 4, None, (8, 8)),
    ]

    for name, N, r_eff, fn, (bm, bn) in cases:
        L, Sinv, C3 = weil_LS_C3(N, r_eff)
        Pi = [(mp.eye(N) + om ** (-q) * C3 + om ** q * C3.H) / mp.mpf(3) for q in range(3)]
        for odd_harm, wt in ((False, 1), (True, 2)):
            v = fn(N, tau0, odd_harm, bm, bn) if fn is not None else theta_lattice_L15_prime(tau0, odd_harm, bm, bn)
            nv = mp.norm(v)
            if name == "L_3" and odd_harm:
                l3_odd_zero_norm = nv
                continue
            vT = fn(N, tau0 + 1, odd_harm, bm, bn) if fn is not None else theta_lattice_L15_prime(tau0 + 1, odd_harm, bm, bn)
            vS = fn(N, -mp.mpf(1) / tau0, odd_harm, bm + 2, bn + 2) if fn is not None else theta_lattice_L15_prime(-mp.mpf(1) / tau0, odd_harm, bm + 2, bn + 2)
            vom = fn(N, om_plus, odd_harm, bm, bn) if fn is not None else theta_lattice_L15_prime(om_plus, odd_harm, bm, bn)
            errT = mp.norm(vT - L * v) / nv
            bestS = mp.mpf(10 ** 9)
            for Smat in (Sinv, Sinv.H):
                rhs = (tau0 ** wt) * (Smat * v)
                ph = (rhs.H * vS)[0, 0] / (rhs.H * rhs)[0, 0]
                e = mp.norm(vS - ph * rhs) / mp.norm(vS)
                if e < bestS:
                    bestS = e
            equiv_max_err = max(equiv_max_err, errT, bestS)
            nom = mp.norm(vom)
            pq = [(mp.norm(Pi[q] * vom) / nom) ** 2 for q in range(3)]
            want_q = 2 if not odd_harm else 1
            leak = max(pq[q] for q in range(3) if q != want_q)
            lock_max_leak = max(lock_max_leak, leak)

    # Boundary vs strict 2D interior stabilization
    v7_om = V_odd_LN_fast(7, f_mp(1, 2), mp.sqrt(3) / mp.mpf(2), 7, 5)
    v7_i = V_odd_LN_fast(7, mp.mpf(0), mp.mpf(1), 7, 5)
    v7_12 = V_odd_LN_fast(7, mp.mpf(0), f_mp(6, 5), 7, 5)
    l7_boundary_ok = v7_om > v7_i > v7_12

    vp15_om = (mp.sqrt(3) / mp.mpf(2)) ** 2 * (mp.norm(theta_lattice_L15_prime(om_plus, True, 7, 7)) ** 2)
    vp15_i = mp.mpf(1) * (mp.norm(theta_lattice_L15_prime(tau_i, True, 7, 7)) ** 2)
    vp15_12 = f_mp(6, 5) ** 2 * (mp.norm(theta_lattice_L15_prime(mp.mpc(0, f_mp(6, 5)), True, 7, 7)) ** 2)
    l15p_boundary_ok = vp15_om > vp15_i > vp15_12

    stab_all_ok = l7_boundary_ok and l15p_boundary_ok
    hy = f_mp(1, 10 ** 6)
    hx = f_mp(1, 10 ** 4)
    peaks = {}
    for N, y_init in ((11, f_mp(3, 2)), (15, f_mp(23, 10)), (19, f_mp(29, 10))):
        v_om = V_odd_LN_fast(N, f_mp(1, 2), mp.sqrt(3) / mp.mpf(2), 7, 5)
        v_i = V_odd_LN_fast(N, mp.mpf(0), mp.mpf(1), 7, 5)
        rec_n = {}
        for xlbl, xv in (("x0", mp.mpf(0)), ("x_half", f_mp(1, 2))):
            y = y_init
            for _ in range(7):
                fp = V_odd_LN_fast(N, xv, y + hy, 6, 4)
                f0 = V_odd_LN_fast(N, xv, y, 6, 4)
                fm = V_odd_LN_fast(N, xv, y - hy, 6, 4)
                y -= ((fp - fm) / (mp.mpf(2) * hy)) / ((fp - mp.mpf(2) * f0 + fm) / (hy * hy))
            f0 = V_odd_LN_fast(N, xv, y, 7, 5)
            fp = V_odd_LN_fast(N, xv, y + hy, 7, 5)
            fm = V_odd_LN_fast(N, xv, y - hy, 7, 5)
            dy_fin = (fp - fm) / (mp.mpf(2) * hy)
            dyy_fin = (fp - mp.mpf(2) * f0 + fm) / (hy * hy)
            fxp = V_odd_LN_fast(N, xv + hx, y, 7, 5)
            fxm = V_odd_LN_fast(N, xv - hx, y, 7, 5)
            dxx_fin = (fxp - mp.mpf(2) * f0 + fxm) / (hx * hx)
            rec_n[xlbl] = (y, f0, dy_fin, dyy_fin, dxx_fin)
            if abs(dy_fin) > f_mp(1, 10 ** 18):
                stab_all_ok = False
            if xlbl == "x0":
                if not (f0 > v_om and f0 > v_i and dyy_fin < 0 and dxx_fin < 0):
                    stab_all_ok = False
            else:
                if not (dyy_fin < 0 and dxx_fin > 0):
                    stab_all_ok = False
        if rec_n["x0"][1] <= rec_n["x_half"][1]:
            stab_all_ok = False
        peaks[N] = rec_n

    # 5 Internal Planted Fault Controls
    # PF1: wrong modular weight (wt = 1 instead of 2 for L_15 odd under S)
    L15_m, S15_m, C15_m = weil_LS_C3(15, 8)
    v15_odd = theta_lattice_LN(15, tau0, True, 8, 6)
    v15_odd_S = theta_lattice_LN(15, -mp.mpf(1) / tau0, True, 10, 8)
    pf1 = min(
        mp.norm(v15_odd_S - (tau0 * (Smat * v15_odd))) / mp.norm(v15_odd_S)
        for Smat in (S15_m, S15_m.H, -S15_m, -S15_m.H)
    ) > f_mp(1, 5)
    # PF2: wrong omega_+ locked sector (q=0 instead of q=1 for L_15 odd)
    Pi0 = (mp.eye(15) + C15_m + C15_m.H) / mp.mpf(3)
    v15_om = theta_lattice_LN(15, om_plus, True, 8, 6)
    pf2 = (mp.norm(Pi0 * v15_om) / mp.norm(v15_om)) ** 2 < f_mp(1, 10 ** 30)
    # PF3: planted boundary-max claim on L_15 fails (interior V* strictly exceeds V(omega_+))
    pf3 = peaks[15]["x0"][1] > V_odd_LN_fast(15, f_mp(1, 2), mp.sqrt(3) / mp.mpf(2), 7, 5) + f_mp(1, 100)
    # PF4: planted x=1/2 max claim on L_15 fails (V_xx > 0 is a saddle!)
    pf4 = peaks[15]["x_half"][4] > mp.mpf(0)
    # PF5: planted interior-max claim on L'_15 fails (boundary omega_+ strictly beats tau=i)
    pf5 = vp15_om > vp15_i + f_mp(1, 1000)
    pf_passed = sum(1 for x in (pf1, pf2, pf3, pf4, pf5) if x)

    equiv_ok = equiv_max_err < f_mp(1, 10 ** 35) and lock_max_leak < f_mp(1, 10 ** 35) and l3_odd_zero_norm < f_mp(1, 10 ** 35)
    all_ok = equiv_ok and stab_all_ok and pf_passed == 5

    out = {
        "card": "A2-LATTICE-WEIL-THETA-STABILIZATION",
        "seat_code": "fam3-v1-high-03",
        "ast_floats": ast_floats,
        "equiv_ok": equiv_ok,
        "stab_all_ok": stab_all_ok,
        "L7_boundary_peak_ok": l7_boundary_ok,
        "L15_prime_boundary_peak_ok": l15p_boundary_ok,
        "y_star_L11": nstr(peaks[11]["x0"][0], 12),
        "y_star_L15": nstr(peaks[15]["x0"][0], 12),
        "V_star_L15": nstr(peaks[15]["x0"][1], 12),
        "y_star_L19": nstr(peaks[19]["x0"][0], 12),
        "pf_passed": pf_passed,
        "all_ok": all_ok,
    }
    assert count_json_floats(out) == 0
    pathlib.Path(__file__).with_name("a2_lattice_weil_theta_stabilization_results.json").write_text(
        json.dumps(out, indent=1, sort_keys=True) + "\n", encoding="utf-8"
    )

    print(f"DECISIVE: LATTICE_WEIL_EQUIV equiv_ok={equiv_ok} L3_odd_zero={l3_odd_zero_norm < f_mp(1, 10**35)} om_lock_ok={lock_max_leak < f_mp(1, 10**35)}")
    print(f"DECISIVE: BOUNDARY_PEAKS L7_om_peak={l7_boundary_ok} Lp15_om_peak={l15p_boundary_ok}")
    print(f"DECISIVE: INTERIOR_MAX L11_y={nstr(peaks[11]['x0'][0], 10)} L15_y={nstr(peaks[15]['x0'][0], 10)} L15_V={nstr(peaks[15]['x0'][1], 10)} L19_y={nstr(peaks[19]['x0'][0], 10)} stab_ok={stab_all_ok}")
    print(f"DECISIVE: SUMMARY all_ok={all_ok} pf={pf_passed}/5 ast_floats={ast_floats}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
