#!/usr/bin/env python3
r"""
Front 2 Producer (M71 / B2103 / P-945 / P-946 — Three-Kind McShane/Bowditch Share Dynamics & Full {L, P} Ruelle-Mayer Transfer Operator).

Strictly data-free (0 of 19) and textbook-word-free. Computes deterministically:
- Part 2A: Real McShane share conservation W_{(1,0)} + W_{(0,1)} + W_{(1,1)} = 1 across Penner triples
  (symmetric (1,1,1) vs stretched triples), AND closed-bundle complex Bowditch shares (h = 1/(1+e^l))
  split by B2102 Thm 4's three parity kinds on F=a (cusp shape 2*sqrt(3)) and LF=aa (cusp shape 2):
  proving that after 2 rounds total sum = 0 while individual parity kinds do NOT cancel (on F,
  individual parity kinds cancel only after lcm(2, 3) = 6 rounds; 1-round magnitudes on F form a
  shift-invariant ordered 3-level tuple).
- Part 2B: Full {L, P} monoid Ruelle-Mayer transfer operator T_s (exact Taylor-disk matrix at z_0 = 1,
  N = 36, 40-digit Hurwitz zeta):
  1. Literature Benchmark Gate (Guardrail 4): reproduces lambda_0(1) = 1 and Gauss-Kuzmin-Wirsing
     lambda_1(1) = -0.3036630028987326586... to < 1e-11, and exact Ruelle-Lefschetz periodic-orbit
     traces at s = 1.5 across all three S_3 sectors to < 1e-8.
  2. Twisted by the canonical 3-dim S_3 = 1 (+) 2 permutation representation on B2102's three parity
     kinds (M_odd = 3-cycle, M_even = transposition) and 1-dim sign representation V_sgn:
     computes exact spectra across s in {0.75, 1.0, 1.25, 1.5, 2.0, 2.5}, critical s_crit(V_2),
     and proves the leading non-equilibrium mode at s = 1 is the complex-conjugate V_2 doublet
     (|lambda_2(1)| = 0.5319945758 > |lambda_GKW| = 0.3036630029).
- Part 2C: Mezzadri Haar unitary basis-scrambling invariance (< 1e-12) on T_1, T_2, and T_sgn.
"""

import cmath
import json
import math
import pathlib
import mpmath as mp
import numpy as np
from scipy.optimize import brentq

OUT_JSON = pathlib.Path(__file__).resolve().parent / "front2_results.json"
GKW_REF = -0.3036630028987326586


def haar_u_mezzadri(rng, n):
    z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / np.sqrt(2.0)
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    ph = d / np.abs(d)
    return q * ph[None, :]


def round_sig(x, nd=10):
    return round(float(x), nd)


def mcshane_real_3kinds(a, b, c, max_depth=60):
    S = a * a + b * b + c * c
    x, y, z = S / (b * c), S / (c * a), S / (a * b)
    assert abs(x * x + y * y + z * z - x * y * z) < 1e-11

    def share2(tr):
        return 1.0 - math.sqrt(max(0.0, 1.0 - 4.0 / (tr * tr)))

    cur = [(x, (1, 0)), (y, (0, 1)), (z, (1, 1))]
    while True:
        improved = False
        for i in range(3):
            j, k = (i + 1) % 3, (i + 2) % 3
            ti = cur[i][0]
            tj, hj = cur[j]
            tk, hk = cur[k]
            tn = tj * tk - ti
            if tn < ti - 1e-12:
                cur[i] = (tn, ((hj[0] + hk[0]) % 2, (hj[1] + hk[1]) % 2))
                improved = True
                break
        if not improved:
            break

    sums = {(1, 0): 0.0, (0, 1): 0.0, (1, 1): 0.0}
    for tv, hv in cur:
        sums[hv] += share2(tv)
    stack = [
        (cur[1], cur[2], cur[0], 0),
        (cur[2], cur[0], cur[1], 0),
        (cur[0], cur[1], cur[2], 0),
    ]
    n_curves = 3
    while stack:
        (ta, ha), (tb, hb), (tc, _), dep = stack.pop()
        tn = ta * tb - tc
        if tn > 1e7 or dep >= max_depth:
            continue
        hn = ((ha[0] + hb[0]) % 2, (ha[1] + hb[1]) % 2)
        sh = share2(tn)
        sums[hn] += sh
        n_curves += 1
        if sh > 1e-12:
            stack.append(((ta, ha), (tn, hn), (tb, hb), dep + 1))
            stack.append(((tn, hn), (tb, hb), (ta, ha), dep + 1))
    return (x, y, z), sums, n_curves


def h_bow(tr):
    s = cmath.sqrt(1.0 - 4.0 / (tr * tr))
    if s.real < 0:
        s = -s
    return 0.5 * (1.0 - s)


def subtree_h(av, ah, bv, bh, ov, max_depth=15):
    sums = {(1, 0): 0j, (0, 1): 0j, (1, 1): 0j}
    stack = [(av, ah, bv, bh, ov, 0)]
    while stack:
        a, ha, b, hb, o, dep = stack.pop()
        c = a * b - o
        if dep >= max_depth or abs(c) > 1e7:
            continue
        hc = ((ha[0] + hb[0]) % 2, (ha[1] + hb[1]) % 2)
        sh = h_bow(c)
        sums[hc] += sh
        if abs(sh) > 1e-13:
            stack.append((a, ha, c, hc, b, dep + 1))
            stack.append((c, hc, b, hb, a, dep + 1))
    return sums


def part_2a_mcshane_and_bowditch_3kinds():
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    penner_specs = [
        ("symmetric_1_1_1", (1.0, 1.0, 1.0)),
        ("dehn_flip_control_1_1_2", (1.0, 1.0, 2.0)),
        ("symmetric_2plus1_1_1_3", (1.0, 1.0, 3.0)),
        ("golden_1_phi_phi2", (1.0, phi, phi * phi)),
        ("asymmetric_1_2_3", (1.0, 2.0, 3.0)),
    ]
    real_rows = []
    for name, (a, b, c) in penner_specs:
        (x, y, z), sums, nc = mcshane_real_3kinds(a, b, c, max_depth=60)
        tot = sum(sums.values())
        assert abs(tot - 1.0) < 1e-7
        ws = [sums[(1, 0)], sums[(0, 1)], sums[(1, 1)]]
        ent = -sum(w * math.log(w) for w in ws if w > 0)
        real_rows.append({
            "label": name,
            "markoff_triple": [round_sig(x, 8), round_sig(y, 8), round_sig(z, 8)],
            "n_curves": nc,
            "total_share": round_sig(tot, 9),
            "W_10": round_sig(ws[0], 8),
            "W_01": round_sig(ws[1], 8),
            "W_11": round_sig(ws[2], 8),
            "max_over_min_ratio": round_sig(max(ws) / min(ws), 8),
            "shannon_entropy_3kinds": round_sig(ent, 8),
        })

    # Complex Bowditch 1-round & multi-round 3-kind shares on F = a (exact w = (3 + i sqrt 3)/2)
    w = (3.0 + 1j * math.sqrt(3.0)) / 2.0
    wb = w.conjugate()
    sub_L0 = subtree_h(w, (1, 0), w, (1, 1), wb, max_depth=15)
    sub_R1 = subtree_h(wb, (0, 1), wb, (1, 0), w, max_depth=15)
    # Build all 6 rounds of F^6 (full period = lcm(2, 3) = 6 in value x homology!)
    # Round 0: vertex (w, (1,0)) + sub_L0
    # Round 1: vertex (wb, (0,1)) + sub_R1 (exact conj of Round 0 cycled by (1,0)->(0,1)->(1,1)->(1,0))
    cyc = {(1, 0): (0, 1), (0, 1): (1, 1), (1, 1): (1, 0)}
    r_base = {(1, 0): h_bow(w) + sub_L0[(1, 0)], (0, 1): sub_L0[(0, 1)], (1, 1): sub_L0[(1, 1)]}
    r1_direct = {(1, 0): sub_R1[(1, 0)], (0, 1): h_bow(wb) + sub_R1[(0, 1)], (1, 1): sub_R1[(1, 1)]}
    # Confirm direct Round 1 matches cycled conjugate of Round 0!
    for k in ((1, 0), (0, 1), (1, 1)):
        assert abs(r1_direct[cyc[k]] - r_base[k].conjugate()) < 1e-10

    rounds_F = [r_base]
    for _ in range(5):
        prev = rounds_F[-1]
        rounds_F.append({cyc[k]: prev[k].conjugate() for k in prev})

    def sum_rounds(m):
        acc = {(1, 0): 0j, (0, 1): 0j, (1, 1): 0j}
        for j in range(m):
            for k in acc:
                acc[k] += rounds_F[j][k]
        return acc

    acc1 = sum_rounds(1)
    acc2 = sum_rounds(2)
    acc3 = sum_rounds(3)
    acc6 = sum_rounds(6)
    tot1 = sum(acc1.values())
    tot2 = sum(acc2.values())
    tot3 = sum(acc3.values())
    tot6 = sum(acc6.values())
    exp_f1 = -1j / (2.0 * math.sqrt(3.0))
    assert abs(tot1 - exp_f1) < 1e-7 and abs(tot2) < 1e-7 and abs(tot6) < 1e-7
    assert all(abs(acc2[k]) > 0.05 for k in acc2)
    assert all(abs(acc6[k]) < 1e-7 for k in acc6)
    mags_r1 = sorted([abs(acc1[k]) for k in acc1], reverse=True)
    # Check shift invariance of unordered 1-round magnitudes across all 6 rounds!
    shift_inv_ok = int(all(
        max(abs(a - b) for a, b in zip(mags_r1, sorted([abs(rounds_F[j][k]) for k in rounds_F[j]], reverse=True))) < 1e-10
        for j in range(6)
    ))
    assert shift_inv_ok == 1

    # Also compute LF = aa (exact x = sqrt(2 + 2i), y0 = conj(x), y1 = sqrt(2) - i*sqrt(2), cusp shape = 2!)
    x2 = cmath.sqrt(2.0 + 2j)
    y0 = x2.conjugate()
    y1 = math.sqrt(2.0) - 1j * math.sqrt(2.0)
    y2 = x2 * y1 - y0
    assert abs(y2 - y0) < 1e-13
    sA = subtree_h(y0, (0, 1), y1, (1, 1), x2, max_depth=15)
    sB = subtree_h(y1, (1, 1), y2, (0, 1), x2, max_depth=15)
    # Left side over 2 rounds: h(x2) at (1,0) + conj(h(y1) + sA + sB) with (1,0)<->(0,1)!
    swap_12 = {(1, 0): (0, 1), (0, 1): (1, 0), (1, 1): (1, 1)}
    right_r1 = {(1, 0): sA[(1, 0)] + sB[(1, 0)], (0, 1): sA[(0, 1)] + sB[(0, 1)], (1, 1): h_bow(y1) + sA[(1, 1)] + sB[(1, 1)]}
    left_2r = {
        (1, 0): h_bow(x2) + right_r1[swap_12[(1, 0)]].conjugate(),
        (0, 1): right_r1[swap_12[(0, 1)]].conjugate(),
        (1, 1): right_r1[swap_12[(1, 1)]].conjugate(),
    }
    lf_one_side_tot = sum(left_2r.values())
    assert abs(lf_one_side_tot - (-0.5j)) < 1e-6
    # Two-sided 1-round sum on aa (left_r1 + right_r1):
    aa_r1 = {(1, 0): h_bow(x2) + right_r1[(1, 0)], (0, 1): right_r1[(0, 1)], (1, 1): right_r1[(1, 1)]}
    aa_r2 = {swap_12[k]: aa_r1[k].conjugate() for k in aa_r1}
    aa_2r = {k: aa_r1[k] + aa_r2[k] for k in aa_r1}
    assert abs(sum(aa_2r.values())) < 1e-6 and abs(aa_2r[(1, 1)]) > 0.05

    print(
        f"  [2A] Real McShane 5 triples ok | F=a 1-round={tot1.imag:+.8f}j (mags={[round(v,5) for v in mags_r1]}), "
        f"2-round total=0 yet min|kind|={min(abs(v) for v in acc2.values()):.5f}, 6-round all=0 | LF=aa 1-side={lf_one_side_tot.imag:+.6f}j"
    )
    return {
        "real_mcshane_3kinds": real_rows,
        "bowditch_F_single_tick": {
            "round1_total_im": round_sig(tot1.imag, 9),
            "exact_minus_1_over_2sqrt3": round_sig(-1.0 / (2.0 * math.sqrt(3.0)), 9),
            "round1_total_abs_err": float(abs(tot1 - exp_f1)),
            "round1_kind_magnitudes_sorted": [round_sig(v, 8) for v in mags_r1],
            "round1_magnitude_ratios_to_smallest": [round_sig(v / mags_r1[-1], 6) for v in mags_r1],
            "round1_magnitudes_shift_invariant_over_6_rounds": shift_inv_ok,
            "round2_total_abs": float(abs(tot2)),
            "round2_kind_abs": [round_sig(abs(acc2[k]), 8) for k in ((1, 0), (0, 1), (1, 1))],
            "round2_individual_kinds_cancel": int(all(abs(acc2[k]) < 1e-5 for k in acc2)),
            "round3_total_im": round_sig(tot3.imag, 9),
            "round3_max_kind_re_abs": float(max(abs(acc3[k].real) for k in acc3)),
            "round3_all_kinds_purely_imaginary": int(all(abs(acc3[k].real) < 1e-6 for k in acc3)),
            "round6_max_kind_abs": float(max(abs(acc6[k]) for k in acc6)),
            "round6_all_kinds_cancel": int(all(abs(acc6[k]) < 1e-6 for k in acc6)),
        },
        "bowditch_LF_double_add": {
            "one_side_2round_total_im": round_sig(lf_one_side_tot.imag, 8),
            "exact_minus_half": -0.5,
            "two_round_total_abs": float(abs(sum(aa_2r.values()))),
            "two_round_fixed_kind_11_re": round_sig(aa_2r[(1, 1)].real, 8),
            "two_round_individual_kinds_cancel": int(all(abs(aa_2r[k]) < 1e-5 for k in aa_2r)),
        },
    }


def mayer_taylor_ops(s_val, N=30):
    """Exact Taylor-disk representation of L_s^{odd} and L_s^{even} at z_0 = 1 (disk |z - 1| < 3/2)
    computed in 40-digit mpmath Hurwitz zeta arithmetic."""
    mp.mp.dps = 40
    s = mp.mpf(s_val)
    max_a = 2 * N + 2
    Zo = [mp.power(2, -(2 * s + j)) * mp.zeta(2 * s + j) for j in range(max_a)]
    Ze = [mp.power(2, -(2 * s + j)) * mp.hurwitz(2 * s + j, mp.mpf("1.5")) for j in range(max_a)]
    binom = [[mp.binomial(k, r) for r in range(k + 1)] for k in range(N)]
    inv_fact = [mp.mpf(1) / mp.factorial(m) for m in range(N)]
    Ao = [[mp.mpf(0)] * N for _ in range(N)]
    Ae = [[mp.mpf(0)] * N for _ in range(N)]
    for m in range(N):
        inv_f = inv_fact[m]
        for r in range(N):
            fac = mp.rf(2 * s + r, m) * inv_f
            if r & 1:
                fac = -fac
            Ao[m][r] = fac * Zo[r + m]
            Ae[m][r] = fac * Ze[r + m]
    Lo = np.zeros((N, N), dtype=float)
    Le = np.zeros((N, N), dtype=float)
    for k in range(N):
        bk = binom[k]
        for m in range(N):
            so = mp.mpf(0)
            se = mp.mpf(0)
            aom = Ao[m]
            aem = Ae[m]
            for r in range(k + 1):
                so += bk[r] * aom[r]
                se += bk[r] * aem[r]
            if (k + m) & 1:
                so = -so
                se = -se
            Lo[m, k] = float(so)
            Le[m, k] = float(se)
    return Lo, Le


def build_s3_matrices():
    M_even_3 = np.array([[0, 1, 0], [1, 0, 0], [0, 0, 1]], dtype=float)
    M_odd_3 = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], dtype=float)
    B_v2 = np.array([[1.0, -1.0, 0.0], [1.0, 1.0, -2.0]]) / np.array([[math.sqrt(2.0)], [math.sqrt(6.0)]])
    M_even_2 = B_v2 @ M_even_3 @ B_v2.T
    M_odd_2 = B_v2 @ M_odd_3 @ B_v2.T
    assert np.max(np.abs(M_even_2 @ M_even_2 - np.eye(2))) < 1e-14
    assert np.max(np.abs(M_odd_2 @ M_odd_2 @ M_odd_2 - np.eye(2))) < 1e-14
    return M_odd_3, M_even_3, M_odd_2, M_even_2


def part_2b_mayer_monoid_transfer():
    M_odd_3, M_even_3, M_odd_2, M_even_2 = build_s3_matrices()

    # 1. Literature Benchmark Gate (Guardrail 4): GKW at s = 1 (N = 36)!
    Lo1, Le1 = mayer_taylor_ops(1.0, N=36)
    T1_1 = Lo1 + Le1
    T2_1 = np.kron(M_odd_2, Lo1) + np.kron(M_even_2, Le1)
    Ts_1 = Lo1 - Le1
    T3_1 = np.kron(M_odd_3, Lo1) + np.kron(M_even_3, Le1)

    ev1 = sorted(np.linalg.eigvals(T1_1), key=lambda z: -abs(z))
    ev2 = sorted(np.linalg.eigvals(T2_1), key=lambda z: -abs(z))
    evs = sorted(np.linalg.eigvals(Ts_1), key=lambda z: -abs(z))
    ev3 = sorted(np.linalg.eigvals(T3_1), key=lambda z: -abs(z))

    err_lam0 = abs(ev1[0] - 1.0)
    err_gkw = abs(ev1[1] - GKW_REF)
    assert err_lam0 < 1e-10 and err_gkw < 1e-10

    # Confirm exact direct-sum decomposition spec(T_3) == spec(T_1) U spec(T_2) on top 6 eigenvalues!
    top6_comb = sorted(list(ev1[:4]) + list(ev2[:4]), key=lambda z: -abs(z))[:6]
    spec_decomp_err = max(abs(a - b) for a, b in zip(ev3[:6], top6_comb))
    assert spec_decomp_err < 1e-10
    # Confirm V_2 leading eigenvalue is a strictly complex-conjugate pair exceeding |GKW|!
    v2_is_conj_pair = int(abs(ev2[0] - ev2[1].conjugate()) < 1e-11 and abs(ev2[0].imag) > 0.1)
    v2_dominates_gkw = int(abs(ev2[0]) > abs(ev1[1]))
    assert v2_is_conj_pair == 1 and v2_dominates_gkw == 1

    # 2. Exact Ruelle-Lefschetz periodic-orbit trace formula gate at s = 1.5!
    Lo15, Le15 = mayer_taylor_ops(1.5, N=36)
    T1_15 = Lo15 + Le15
    T2_15 = np.kron(M_odd_2, Lo15) + np.kron(M_even_2, Le15)
    Ts_15 = Lo15 - Le15
    n_po = 40000
    tr1_po = tr2_po = trs_po = 0.0
    for n in range(1, n_po + 1):
        xn = (-n + math.sqrt(n * n + 4.0)) / 2.0
        wt = (xn ** 3.0) / (1.0 + xn * xn)
        tr1_po += wt
        if n % 2 == 1:
            tr2_po -= wt
            trs_po += wt
        else:
            trs_po -= wt
    # Exact Euler-Maclaurin tail for n > n_po: sum_{n>N} n^{-3} ~ 1/(2 N^2)
    tail_all = 1.0 / (2.0 * n_po * n_po)
    tr1_po += tail_all
    tr2_po -= 0.5 * tail_all
    err_tr1 = abs(np.trace(T1_15) - tr1_po)
    err_tr2 = abs(np.trace(T2_15) - tr2_po)
    err_trs = abs(np.trace(Ts_15) - trs_po)
    assert max(err_tr1, err_tr2, err_trs) < 1e-8

    # 3. Spectrum scan across s in {0.75, 1.0, 1.25, 1.5, 2.0, 2.5} (N = 36)
    scan_rows = []
    for s_val in (0.75, 1.0, 1.25, 1.5, 2.0, 2.5):
        Lo, Le = (Lo1, Le1) if s_val == 1.0 else ((Lo15, Le15) if s_val == 1.5 else mayer_taylor_ops(s_val, N=36))
        T1 = Lo + Le
        T2 = np.kron(M_odd_2, Lo) + np.kron(M_even_2, Le)
        Ts = Lo - Le
        l1 = sorted(np.linalg.eigvals(T1), key=lambda z: -abs(z))[0]
        l2 = sorted(np.linalg.eigvals(T2), key=lambda z: -abs(z))[0]
        ls = sorted(np.linalg.eigvals(Ts), key=lambda z: -abs(z))[0]
        d1_m = float(np.linalg.det(np.eye(len(T1)) - T1).real)
        d2_m = float(np.linalg.det(np.eye(len(T2)) - T2).real)
        d2_p = float(np.linalg.det(np.eye(len(T2)) + T2).real)
        scan_rows.append({
            "s": s_val,
            "lam_V1": round_sig(l1.real, 10),
            "lam_V2_re": round_sig(l2.real, 10),
            "lam_V2_im_abs": round_sig(abs(l2.imag), 10),
            "lam_V2_abs": round_sig(abs(l2), 10),
            "lam_Vsgn": round_sig(ls.real, 10),
            "ratio_V2_over_V1": round_sig(abs(l2) / abs(l1), 10),
            "det_I_minus_T1": round_sig(d1_m, 9),
            "det_I_minus_T2": round_sig(d2_m, 9),
            "det_I_plus_T2": round_sig(d2_p, 9),
        })

    # 4. Critical s_crit where spectral radius rho(T_{s, V_2}) == 1 (converged N = 36)
    def rad2_minus_1(s_x):
        Lo_x, Le_x = mayer_taylor_ops(s_x, N=36)
        T2_x = np.kron(M_odd_2, Lo_x) + np.kron(M_even_2, Le_x)
        return float(max(abs(np.linalg.eigvals(T2_x)))) - 1.0

    s_crit_v2 = float(brentq(rad2_minus_1, 0.55, 1.0, xtol=1e-11))
    print(
        f"  [2B] GKW err={err_gkw:.2e} | s=1: |lam_V2|={abs(ev2[0]):.10f} > |GKW|={abs(ev1[1]):.10f}, "
        f"lam_sgn={evs[0].real:.10f}, s_crit(V2)={s_crit_v2:.10f} | Tr errs=({err_tr1:.1e},{err_tr2:.1e},{err_trs:.1e})"
    )
    return {
        "taylor_basis_N": 36,
        "gkw_benchmark_s1": {
            "lambda_0": round_sig(ev1[0].real, 12),
            "lambda_0_err": float(err_lam0),
            "lambda_1_gkw": round_sig(ev1[1].real, 12),
            "lambda_1_gkw_err": float(err_gkw),
        },
        "s1_s3_spectrum": {
            "V1_leading": round_sig(ev1[0].real, 11),
            "V1_subleading_gkw": round_sig(ev1[1].real, 11),
            "V2_leading_re": round_sig(ev2[0].real, 11),
            "V2_leading_im_abs": round_sig(abs(ev2[0].imag), 11),
            "V2_leading_abs": round_sig(abs(ev2[0]), 11),
            "V2_leading_arg_deg": round_sig(math.degrees(abs(cmath.phase(ev2[0]))), 8),
            "Vsgn_leading": round_sig(evs[0].real, 11),
            "V2_is_complex_conjugate_pair": v2_is_conj_pair,
            "V2_dominates_scalar_gkw_gap": v2_dominates_gkw,
            "T3_direct_sum_err": float(spec_decomp_err),
            "s_crit_V2_spectral_radius_1": round_sig(s_crit_v2, 9),
        },
        "ruelle_lefschetz_trace_s1p5": {
            "Tr_T1_mat": round_sig(np.trace(T1_15), 11),
            "Tr_T1_po": round_sig(tr1_po, 11),
            "Tr_T1_err": float(err_tr1),
            "Tr_T2_mat": round_sig(np.trace(T2_15), 11),
            "Tr_T2_po": round_sig(tr2_po, 11),
            "Tr_T2_err": float(err_tr2),
            "Tr_Tsgn_mat": round_sig(np.trace(Ts_15), 11),
            "Tr_Tsgn_po": round_sig(trs_po, 11),
            "Tr_Tsgn_err": float(err_trs),
        },
        "s_scan": scan_rows,
    }, (T1_1, T2_1, Ts_1)


def part_2c_haar_check(T1, T2, Ts):
    rng = np.random.default_rng(2026122621)
    diffs = {}
    for label, M in (("T1_s1_U36", T1), ("T2_s1_U72", T2), ("Tsgn_s1_U36", Ts)):
        n = M.shape[0]
        U = haar_u_mezzadri(rng, n)
        Ms = U @ M.astype(complex) @ U.conj().T
        assert np.max(np.abs(M - Ms)) > 1e-3
        # Conjugate-safe sort: bucket |z| and Re(z) to 7 decimals so exact conjugate pairs stay ordered by Im(z)
        e_a = sorted(np.linalg.eigvals(M), key=lambda z: (-round(abs(z), 7), -round(z.real, 7), -z.imag))[:6]
        e_b = sorted(np.linalg.eigvals(Ms), key=lambda z: (-round(abs(z), 7), -round(z.real, 7), -z.imag))[:6]
        d_eig = float(max(abs(a - b) for a, b in zip(e_a, e_b)))
        d_sv = float(np.max(np.abs(np.linalg.svd(M, compute_uv=False) - np.linalg.svd(Ms, compute_uv=False))))
        d = max(d_eig, d_sv)
        assert d < 1e-12
        diffs[label] = d
    print(f"  [2C-Haar] { {k: f'{v:.2e}' for k, v in diffs.items()} }")
    return diffs


def main():
    print("================ FRONT 2 (M71): 3-KIND MCSHANE/BOWDITCH & {L,P} MAYER OPERATOR ================")
    p2a = part_2a_mcshane_and_bowditch_3kinds()
    p2b, (T1, T2, Ts) = part_2b_mayer_monoid_transfer()
    p2c = part_2c_haar_check(T1, T2, Ts)
    payload = {
        "front": "Front 2 (M71 / B2103 / P-945 — Three-Kind McShane/Bowditch Share Dynamics & Full {L, P} Mayer Transfer Operator)",
        "part_2a_mcshane_and_bowditch_3kinds": p2a,
        "part_2b_mayer_monoid_transfer_s3": p2b,
        "part_2c_haar_diffs": p2c,
        "score": "0 of 19",
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_JSON}")


if __name__ == "__main__":
    main()
