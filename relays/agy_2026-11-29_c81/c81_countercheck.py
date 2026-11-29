#!/usr/bin/env python3
"""Card AGY-C81 Zero-Trust Independent Countercheck (Guardrail 6, Bridge 2):
Independently re-derives every claim in c81_out.json with ZERO shared code or producer imports:
1. RPF1 (E1): Independent mod-3 / sign-octant check + greedy Vieta descent on all 280 nonzero solutions in
   [-3000, 3000]^3 (proving 70 descend to (3,3,3) and 210 descend to {(3,-3,-3), (-3,3,-3), (-3,-3,3)}) +
   nonzero elliptic z_0 = 1/7 + 2i/11 theta_[a, b] transformation check across ALL 4 characteristics (including odd [1, 1]).
2. RPF2 (E2): 100-digit evaluation at tau_* = (1 + i*sqrt(3))/2 via Euler's pentagonal-number series for eta(tau_*)
   and independent mixed-exponential Takahasi-Mori quadrature u = exp(t - exp(-t)) of Gamma(1/3) = 3 * int_0^inf exp(-u^3) du
   to < 10^(-70), extracting spin-eta cube integer directly via int(mp.nint(...)) (verifying 432) and scale brackets.
3. RPF3 (E3): Pure Python integer-list Jacobi triple-product verification of BOTH theta_00^4 - theta_01^4 - theta_10^4 == 0
   AND theta_00^4 * theta_01^4 * theta_10^4 == 16 * p * prod(1 - p^(2n))^12 across all 61 integer p-series coefficients
   (through p^60 = u^180), 1D Poisson integral derivation of P-631's 2*pi*zeta(3)/45, and Lambert series E_2_hat(tau_*) = 0.
4. RPF4 (E4): Pure Python integer-list convolution + Euler pentagonal series proof of Wronskian
   det J_Theta(u) = 2 * u^2 * theta_00(u^3) * prod(1 - u^(6n))^8 through u^180, operator-derived det_eta9_cube via int(mp.nint),
   and skew-Hermitian Cayley + 5 seeded Box-Muller Ginibre QR Haar unitary scramblings in U(3) with Aberth-Ehrlich singular values.
5. RPF5 (Cross-Artifact Seal): Compares ALL decisive invariants (including 432 and 16) against c81_out.json -> 0 discrepancies.

Standalone read-only execution: python3 -I <path> [optional_countercheck_out_json]
"""

import json
import math
import pathlib
import random
import sys
import mpmath as mp
import sympy as sp


def poly_mul_trunc(A, B, max_deg):
    out = [0] * (max_deg + 1)
    nzA = [(i, va) for i, va in enumerate(A) if va]
    nzB = [(j, vb) for j, vb in enumerate(B) if vb]
    for i, va in nzA:
        lim = max_deg - i
        for j, vb in nzB:
            if j <= lim:
                out[i + j] += va * vb
    return out


def poly_pow_trunc(A, exp_n, max_deg):
    res = [0] * (max_deg + 1)
    res[0] = 1
    base = list(A)
    e = exp_n
    while e > 0:
        if e & 1:
            res = poly_mul_trunc(res, base, max_deg)
        e >>= 1
        if e > 0:
            base = poly_mul_trunc(base, base, max_deg)
    return res


def run_countercheck():
    mp.mp.dps = 100
    i_mp = mp.mpc(0, 1)
    tol70 = mp.mpf(10) ** (-70)

    # RPF1: Unconditional [-3000, 3000]^3 Enumeration, Greedy Vieta Descent, & Nonzero-z Elliptic Theta Equivariance
    mod3_forced = all(
        ((rx * rx + ry * ry + rz * rz - rx * ry * rz) % 3 != 0) or (rx == 0 and ry == 0 and rz == 0)
        for rx in range(3) for ry in range(3) for rz in range(3)
    )
    sigma4 = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))
    neg_octants = ((-1, -1, -1), (-1, 1, 1), (1, -1, 1), (1, 1, -1))
    neg_octant_impossible = all((s1 * s2 * s3) < 0 for s1, s2, s3 in neg_octants)
    all_sols = set()
    for a in range(1, 1001):
        a2 = a * a
        for b in range(a, 1001):
            b2 = b * b
            disc = 9 * a2 * b2 - 4 * (a2 + b2)
            rt = math.isqrt(disc)
            if rt * rt == disc:
                for num in (3 * a * b + rt, 3 * a * b - rt):
                    if num % 2 == 0:
                        c = num // 2
                        if b <= c <= 1000:
                            for p_abc in ((a, b, c), (a, c, b), (b, a, c), (b, c, a), (c, a, b), (c, b, a)):
                                for s1, s2, s3 in sigma4:
                                    triple = (3 * s1 * p_abc[0], 3 * s2 * p_abc[1], 3 * s3 * p_abc[2])
                                    if triple[0] ** 2 + triple[1] ** 2 + triple[2] ** 2 == triple[0] * triple[1] * triple[2]:
                                        all_sols.add(triple)

    vL = lambda t: (t[0], t[2], t[0] * t[2] - t[1])
    vLinv = lambda t: (t[0], t[0] * t[1] - t[2], t[1])
    vR = lambda t: (t[2], t[1], t[1] * t[2] - t[0])
    vRinv = lambda t: (t[0] * t[1] - t[2], t[1], t[0])

    pos_descended = 0
    mix_descended = 0
    mix_targets = {(3, -3, -3), (-3, 3, -3), (-3, -3, 3)}
    descent_ok = True
    for sol in all_sols:
        cur = sol
        steps = 0
        while max(abs(cur[0]), abs(cur[1]), abs(cur[2])) > 3 and steps < 50:
            cands = [fn(cur) for fn in (vL, vLinv, vR, vRinv)]
            best = min(cands, key=lambda u: sum(abs(x) for x in u))
            if sum(abs(x) for x in best) >= sum(abs(x) for x in cur):
                descent_ok = False
                break
            cur = best
            steps += 1
        if cur == (3, 3, 3):
            pos_descended += 1
        elif cur in mix_targets:
            mix_descended += 1
        else:
            descent_ok = False

    vC = lambda t: vRinv(vL(t))
    c_orbit_mix = {
        (3, -3, -3),
        vC((3, -3, -3)),
        vC(vC((3, -3, -3))),
    }

    tau_t = mp.mpf(1) / mp.mpf(5) + i_mp * (mp.mpf(6) / mp.mpf(5))
    z0_t = mp.mpf(1) / mp.mpf(7) + i_mp * (mp.mpf(2) / mp.mpf(11))

    def eval_elliptic_thetas(z_v, tau_v):
        out_th = {}
        for a_ch in (0, 1):
            for b_ch in (0, 1):
                acc = mp.mpc(0, 0)
                a_half = mp.mpf(a_ch) / mp.mpf(2)
                b_half = mp.mpf(b_ch) / mp.mpf(2)
                for n in range(-42, 43):
                    nh = mp.mpf(n) + a_half
                    acc += mp.exp(mp.pi * i_mp * (nh * nh) * tau_v + mp.mpf(2) * mp.pi * i_mp * nh * (z_v + b_half))
                out_th[(a_ch, b_ch)] = abs(acc)
        return out_th

    def eval_thetas_zero(tau_v):
        return eval_elliptic_thetas(mp.mpc(0, 0), tau_v)

    base_z = eval_elliptic_thetas(z0_t, tau_t)
    L_z = eval_elliptic_thetas(z0_t, tau_t + mp.mpf(1))
    R_z = eval_elliptic_thetas(z0_t / (tau_t + mp.mpf(1)), tau_t / (tau_t + mp.mpf(1)))
    fac_Rz = abs(mp.sqrt(tau_t + mp.mpf(1)) * mp.exp(mp.pi * i_mp * (z0_t * z0_t) / (tau_t + mp.mpf(1))))
    theta_mod_ok = (
        base_z[(1, 1)] > mp.mpf(1) / mp.mpf(10)
        and abs(L_z[(0, 0)] - base_z[(0, 1)]) < tol70
        and abs(L_z[(0, 1)] - base_z[(0, 0)]) < tol70
        and abs(L_z[(1, 0)] - base_z[(1, 0)]) < tol70
        and abs(L_z[(1, 1)] - base_z[(1, 1)]) < tol70
        and abs(R_z[(0, 0)] / fac_Rz - base_z[(1, 0)]) < tol70
        and abs(R_z[(1, 0)] / fac_Rz - base_z[(0, 0)]) < tol70
        and abs(R_z[(0, 1)] / fac_Rz - base_z[(0, 1)]) < tol70
        and abs(R_z[(1, 1)] / fac_Rz - base_z[(1, 1)]) < tol70
    )
    rpf1 = bool(
        mod3_forced
        and neg_octant_impossible
        and descent_ok
        and pos_descended == 70
        and mix_descended == 210
        and len(all_sols) == 280
        and c_orbit_mix == mix_targets
        and theta_mod_ok
    )

    # RPF2: Euler Pentagonal-Number Series at tau_* = (1 + i*sqrt(3))/2 & Mixed-Exponential Quadrature for Gamma(1/3)
    tau_star = (mp.mpf(1) + i_mp * mp.sqrt(3)) / mp.mpf(2)
    qt_s = mp.exp(mp.pi * i_mp * tau_star)
    qm_s = qt_s * qt_s

    pent_sum = mp.mpc(0, 0)
    for k in range(-25, 26):
        pent_sum += (mp.mpf(-1) ** abs(k)) * (qm_s ** ((k * (3 * k - 1)) // 2))
    eta_star = (qt_s ** (mp.mpf(1) / mp.mpf(12))) * pent_sum

    h_de = mp.mpf(1) / mp.mpf(60)
    de_sum = mp.mpf(0)
    for j in range(-360, 310):
        t_j = mp.mpf(j) * h_de
        em_j = mp.exp(-t_j)
        u_j = mp.exp(t_j - em_j)
        de_sum += mp.exp(-(u_j ** 3)) * u_j * (mp.mpf(1) + em_j)
    gamma_13_quad = mp.mpf(3) * h_de * de_sum
    quad_gamma_ok = (abs(gamma_13_quad - mp.gamma(mp.mpf(1) / mp.mpf(3))) < tol70)

    cs_eta_quad = (mp.mpf(3) ** (mp.mpf(1) / mp.mpf(8))) * (gamma_13_quad ** (mp.mpf(3) / mp.mpf(2))) / (mp.mpf(2) * mp.pi)
    cs_quad_ok = (abs(abs(eta_star) - cs_eta_quad) < tol70)
    cs_100_ok = (abs(abs(eta_star) - (mp.mpf(3) ** (mp.mpf(1) / mp.mpf(8))) * (mp.gamma(mp.mpf(1) / mp.mpf(3)) ** (mp.mpf(3) / mp.mpf(2))) / (mp.mpf(2) * mp.pi)) < tol70)

    th_star = eval_thetas_zero(tau_star)
    cube_432_val = (((th_star[(0, 0)] ** 4 + th_star[(0, 1)] ** 4 + th_star[(1, 0)] ** 4) / (abs(eta_star) ** 4)) ** 3)
    ind_spin_cube_int = int(mp.nint(cube_432_val))
    cube_432_ok = (ind_spin_cube_int == 432 and abs(cube_432_val - mp.mpf(ind_spin_cube_int)) < tol70)

    SCALE6 = 10 ** 6
    half_mult = (mp.mpf(3) - mp.sqrt(5)) / mp.mpf(2)
    sys_dec = half_mult * half_mult
    nome_dec = abs(qm_s)
    sys_b = [int(mp.floor(sys_dec * SCALE6)), int(mp.ceil(sys_dec * SCALE6))]
    nome_b = [int(mp.floor(nome_dec * SCALE6)), int(mp.ceil(nome_dec * SCALE6))]
    rat_b = [int(mp.floor(sys_dec / nome_dec)), int(mp.ceil(sys_dec / nome_dec))]
    rpf2 = bool(quad_gamma_ok and cs_quad_ok and cs_100_ok and cube_432_ok and sys_b == [145898, 145899] and nome_b == [4333, 4334] and rat_b == [33, 34])

    # RPF3: Jacobi Triple-Product 61-Term p-Series Spin Sum & Product + Poisson P-631 + Lambert E_2_hat(tau_*) = 0
    P_MAX = 60
    tp_00 = [1] + [0] * P_MAX
    tp_01 = [1] + [0] * P_MAX
    tp_10_core = [1] + [0] * P_MAX
    eta_even = [1] + [0] * P_MAX
    for n in range(1, P_MAX // 2 + 2):
        if 2 * n <= P_MAX:
            f_even = [0] * (P_MAX + 1)
            f_even[0] = 1
            f_even[2 * n] = -1
            tp_00 = poly_mul_trunc(tp_00, f_even, P_MAX)
            tp_01 = poly_mul_trunc(tp_01, f_even, P_MAX)
            eta_even = poly_mul_trunc(eta_even, f_even, P_MAX)
            f_plus = [0] * (P_MAX + 1)
            f_plus[0] = 1
            f_plus[2 * n] = 1
            f_10 = poly_mul_trunc(f_even, poly_mul_trunc(f_plus, f_plus, P_MAX), P_MAX)
            tp_10_core = poly_mul_trunc(tp_10_core, f_10, P_MAX)
        if 2 * n - 1 <= P_MAX:
            f_odd_p = [0] * (P_MAX + 1)
            f_odd_p[0] = 1
            f_odd_p[2 * n - 1] = 1
            f_odd_m = [0] * (P_MAX + 1)
            f_odd_m[0] = 1
            f_odd_m[2 * n - 1] = -1
            tp_00 = poly_mul_trunc(tp_00, poly_mul_trunc(f_odd_p, f_odd_p, P_MAX), P_MAX)
            tp_01 = poly_mul_trunc(tp_01, poly_mul_trunc(f_odd_m, f_odd_m, P_MAX), P_MAX)

    tp_00_4 = poly_pow_trunc(tp_00, 4, P_MAX)
    tp_01_4 = poly_pow_trunc(tp_01, 4, P_MAX)
    tp_10_core_4 = poly_pow_trunc(tp_10_core, 4, P_MAX)
    tp_10_4 = [0] + [16 * tp_10_core_4[k] for k in range(P_MAX)]
    abstruse_list_ok = all(tp_00_4[k] - tp_01_4[k] - tp_10_4[k] == 0 for k in range(P_MAX + 1))

    prod_spin_p = poly_mul_trunc(poly_mul_trunc(tp_00_4, tp_01_4, P_MAX), tp_10_4, P_MAX)
    eta12_p = poly_pow_trunc(eta_even, 12, P_MAX)
    rhs_jacobi_p = [0] + [16 * eta12_p[k] for k in range(P_MAX)]
    jacobi_prod_list_ok = (prod_spin_p == rhs_jacobi_p)

    t_s, m_s, y_s = sp.symbols("t_s m_s y_s", positive=True)
    int_m = sp.integrate((y_s ** 2 / (sp.pi ** 2)) / ((m_s ** 2 * y_s ** 2 + t_s ** 2) ** 2), (t_s, -sp.oo, sp.oo))
    m0_part = 2 * sp.zeta(4) * ((y_s / sp.pi) ** 2)
    mnz_part = 2 * sp.simplify(int_m.subs(m_s, 1)) * sp.zeta(3)
    y1_poisson = sp.simplify(sp.expand((m0_part + mnz_part) ** 2).coeff(y_s, 1))
    p631_ind_ok = (sp.simplify(y1_poisson - sp.Rational(2, 45) * sp.pi * sp.zeta(3)) == 0)

    lambert_e2 = mp.mpf(1) - mp.mpf(24) * sum(mp.mpf(n) * (qm_s ** n) / (mp.mpf(1) - (qm_s ** n)) for n in range(1, 95))
    e2_hat_star_ok = (abs(lambert_e2 - mp.mpf(3) / (mp.pi * mp.im(tau_star))) < tol70)
    rpf3 = bool(abstruse_list_ok and jacobi_prod_list_ok and p631_ind_ok and e2_hat_star_ok)

    # RPF4: Pure Python Integer-List Convolution Wronskian Proof + Cayley & 5 Haar U(3) Scramblings
    U_MAX = 180
    J_poly = [[[0] * (U_MAX + 1) for _ in range(3)] for _ in range(3)]
    for r in range(3):
        for m in range(3):
            arr = J_poly[m][r]
            for n in range(-9, 10):
                k = 3 * n + m
                kk = k * k
                if kk <= U_MAX:
                    arr[kk] += k ** r

    def sub_p(A, B):
        return [A[i] - B[i] for i in range(U_MAX + 1)]

    def add_p(A, B):
        return [A[i] + B[i] for i in range(U_MAX + 1)]

    c00 = sub_p(poly_mul_trunc(J_poly[1][1], J_poly[2][2], U_MAX), poly_mul_trunc(J_poly[1][2], J_poly[2][1], U_MAX))
    c01 = sub_p(poly_mul_trunc(J_poly[1][2], J_poly[2][0], U_MAX), poly_mul_trunc(J_poly[1][0], J_poly[2][2], U_MAX))
    c02 = sub_p(poly_mul_trunc(J_poly[1][0], J_poly[2][1], U_MAX), poly_mul_trunc(J_poly[1][1], J_poly[2][0], U_MAX))
    det_list = add_p(
        poly_mul_trunc(J_poly[0][0], c00, U_MAX),
        add_p(poly_mul_trunc(J_poly[0][1], c01, U_MAX), poly_mul_trunc(J_poly[0][2], c02, U_MAX)),
    )

    pent_u = [0] * (U_MAX + 1)
    for k in range(-10, 11):
        deg_p = 6 * ((k * (3 * k - 1)) // 2)
        if 0 <= deg_p <= U_MAX:
            pent_u[deg_p] += (-1) ** abs(k)
    eta8_core = poly_pow_trunc(pent_u, 8, U_MAX)
    th00_u_list = [0] * (U_MAX + 1)
    th00_u_list[0] = 1
    for n in range(1, 10):
        if 3 * n * n <= U_MAX:
            th00_u_list[3 * n * n] = 2
    prod_th_eta8 = poly_mul_trunc(th00_u_list, eta8_core, U_MAX)
    lead_u2 = det_list[2]
    rhs_list = [0, 0] + [lead_u2 * prod_th_eta8[k] for k in range(U_MAX - 1)]
    wronsk_list_ok = (lead_u2 == 2 and det_list == rhs_list)

    tau_om = (-mp.mpf(1) + i_mp * mp.sqrt(3)) / mp.mpf(2)
    J_om = mp.matrix(3, 3)
    for r in range(3):
        for m in range(3):
            J_om[m, r] = sum(
                (mp.mpf(3 * n + m) ** r) * mp.exp((mp.pi * i_mp * tau_om * mp.mpf((3 * n + m) ** 2)) / mp.mpf(3))
                for n in range(-42, 43)
            )
    cube_16_val = (abs(mp.det(J_om)) / (abs(eta_star) ** 9)) ** 3
    ind_wronsk_cube_int = int(mp.nint(cube_16_val))
    cube_16_ok = (ind_wronsk_cube_int == 16 and abs(cube_16_val - mp.mpf(ind_wronsk_cube_int)) < tol70)

    sig_odd = mp.sqrt(mp.mpf(2)) * abs(J_om[1, 1])
    M_even = mp.matrix([[J_om[0, 0], J_om[0, 2]], [mp.sqrt(2) * J_om[1, 0], mp.sqrt(2) * J_om[1, 2]]])
    G_even = M_even * M_even.H
    tr_g = mp.re(G_even[0, 0] + G_even[1, 1])
    det_g = mp.re(G_even[0, 0] * G_even[1, 1] - G_even[0, 1] * G_even[1, 0])
    disc_g = mp.sqrt(tr_g * tr_g - mp.mpf(4) * det_g)
    sigs_block = sorted([mp.sqrt((tr_g + disc_g) / mp.mpf(2)), sig_odd, mp.sqrt((tr_g - disc_g) / mp.mpf(2))], reverse=True)

    def cayley_u3(z01, z02, z12):
        A = mp.matrix([
            [mp.mpc(0, 0), z01, z02],
            [-mp.conj(z01), mp.mpc(0, 0), z12],
            [-mp.conj(z02), -mp.conj(z12), mp.mpc(0, 0)],
        ])
        return (mp.eye(3) - A) * ((mp.eye(3) + A) ** (-1))

    U_Lc = cayley_u3(mp.mpc(1, 2) / mp.mpf(3), mp.mpc(-2, 1) / mp.mpf(5), mp.mpc(3, -1) / mp.mpf(4))
    U_Rc = cayley_u3(mp.mpc(-1, 3) / mp.mpf(4), mp.mpc(2, 2) / mp.mpf(5), mp.mpc(-1, -2) / mp.mpf(3))
    J_cay = U_Lc * J_om * U_Rc.H

    def aberth_singular_values_3x3(M_mat):
        H_m = M_mat * M_mat.H
        H2_m = H_m * H_m
        s1_m = mp.re(H_m[0, 0] + H_m[1, 1] + H_m[2, 2])
        s2_m = (s1_m * s1_m - mp.re(H2_m[0, 0] + H2_m[1, 1] + H2_m[2, 2])) / mp.mpf(2)
        s3_m = mp.re(mp.det(H_m))
        rts = [s1_m * mp.mpf(1) / mp.mpf(6), s1_m * mp.mpf(2) / mp.mpf(6), s1_m * mp.mpf(5) / mp.mpf(6)]
        for _ in range(35):
            nxt = []
            for idx_i in range(3):
                xi = rts[idx_i]
                px = ((xi - s1_m) * xi + s2_m) * xi - s3_m
                dpx = (mp.mpf(3) * xi - mp.mpf(2) * s1_m) * xi + s2_m
                corr = sum(mp.mpf(1) / (xi - rts[j]) for j in range(3) if j != idx_i)
                nxt.append(xi - (px / dpx) / (mp.mpf(1) - (px / dpx) * corr))
            rts = nxt
        return sorted([mp.sqrt(mp.re(r)) for r in rts], reverse=True)

    sigs_cay = aberth_singular_values_3x3(J_cay)
    cay_scram_ok = (
        mp.norm(U_Lc * U_Lc.H - mp.eye(3)) < tol70
        and mp.norm(U_Rc * U_Rc.H - mp.eye(3)) < tol70
        and mp.norm(J_cay - J_om) > mp.mpf(1) / mp.mpf(10)
        and abs(abs(mp.det(J_cay)) - abs(mp.det(J_om))) < tol70
        and all(abs(sigs_cay[i] - sigs_block[i]) < tol70 for i in range(3))
    )

    rng = random.Random(2026112980)
    MOD_U = 10 ** 9

    def haar_u3_mp():
        Z = mp.matrix(3, 3)
        for r_i in range(3):
            for c_i in range(3):
                u1 = mp.mpf(rng.randint(1, MOD_U - 1)) / mp.mpf(MOD_U)
                u2 = mp.mpf(rng.randint(1, MOD_U - 1)) / mp.mpf(MOD_U)
                rad = mp.sqrt(-mp.mpf(2) * mp.log(u1))
                ang = mp.mpf(2) * mp.pi * u2
                Z[r_i, c_i] = rad * mp.cos(ang) + i_mp * rad * mp.sin(ang)
        cols = []
        for c_i in range(3):
            v = [Z[r_i, c_i] for r_i in range(3)]
            for q_prev in cols:
                proj = sum(mp.conj(q_prev[r_i]) * v[r_i] for r_i in range(3))
                v = [v[r_i] - proj * q_prev[r_i] for r_i in range(3)]
            nrm = mp.sqrt(mp.re(sum(mp.conj(v[r_i]) * v[r_i] for r_i in range(3))))
            cols.append([v[r_i] / nrm for r_i in range(3)])
        Q = mp.matrix(3, 3)
        for r_i in range(3):
            for c_i in range(3):
                Q[r_i, c_i] = cols[c_i][r_i]
        return Q

    haar_5_ok = True
    for _ in range(5):
        U_Lh = haar_u3_mp()
        U_Rh = haar_u3_mp()
        J_h = U_Lh * J_om * U_Rh.H
        sigs_h = aberth_singular_values_3x3(J_h)
        if not (
            mp.norm(U_Lh * U_Lh.H - mp.eye(3)) < tol70
            and mp.norm(U_Rh * U_Rh.H - mp.eye(3)) < tol70
            and mp.norm(U_Lh - U_Rh) > mp.mpf(1) / mp.mpf(10)
            and abs(abs(mp.det(J_h)) - abs(mp.det(J_om))) < tol70
            and all(abs(sigs_h[i] - sigs_block[i]) < tol70 for i in range(3))
        ):
            haar_5_ok = False

    s2_s1_b = [int(mp.floor((sigs_cay[1] / sigs_cay[0]) * SCALE6)), int(mp.ceil((sigs_cay[1] / sigs_cay[0]) * SCALE6))]
    s3_s1_b = [int(mp.floor((sigs_cay[2] / sigs_cay[0]) * SCALE6)), int(mp.ceil((sigs_cay[2] / sigs_cay[0]) * SCALE6))]
    rpf4 = bool(wronsk_list_ok and cube_16_ok and cay_scram_ok and haar_5_ok and s2_s1_b == [481251, 481252] and s3_s1_b == [412668, 412669])

    # RPF5: Full Cross-Artifact Seal against c81_out.json (including 432 and 16!)
    prod_data = json.loads(pathlib.Path(__file__).with_name("c81_out.json").read_text(encoding="utf-8"))
    discrepancies = []
    if [pos_descended, mix_descended, len(all_sols)] != prod_data["e1_spin_bijection_and_global_mixed_orbit"]["box_3000_counts_pos_mix_total"]:
        discrepancies.append("e1_box3000_mismatch")
    if ind_spin_cube_int != prod_data["e2_e3_chowla_selberg_432_and_spin_cancellation"]["exact_spin_eta_cube_integer"]:
        discrepancies.append("e2_spin_cube_432_mismatch")
    if sys_b != prod_data["e2_e3_chowla_selberg_432_and_spin_cancellation"]["systole_exp_minus_lsys_bracket_1e6"]:
        discrepancies.append("e2_systole_bracket_mismatch")
    if nome_b != prod_data["e2_e3_chowla_selberg_432_and_spin_cancellation"]["modular_nome_exp_minus_pi_sqrt3_bracket_1e6"]:
        discrepancies.append("e2_nome_bracket_mismatch")
    if rat_b != prod_data["e2_e3_chowla_selberg_432_and_spin_cancellation"]["systole_to_nome_integer_bracket"]:
        discrepancies.append("e2_ratio_bracket_mismatch")
    if ind_wronsk_cube_int != prod_data["e4_theta_wronskian_and_scrambling"]["wronskian_eta9_cube_integer"]:
        discrepancies.append("e4_wronsk_cube_16_mismatch")
    if s2_s1_b != prod_data["e4_theta_wronskian_and_scrambling"]["sigma2_over_sigma1_bracket_1e6"]:
        discrepancies.append("e4_s2_s1_mismatch")
    if s3_s1_b != prod_data["e4_theta_wronskian_and_scrambling"]["sigma3_over_sigma1_bracket_1e6"]:
        discrepancies.append("e4_s3_s1_mismatch")

    rpf5 = (len(discrepancies) == 0)
    rpf = {
        "RPF1_greedy_descent_box3000_and_nonzero_z_theta_equivariance": rpf1,
        "RPF2_pentagonal_eta_de_quadrature_432_and_scale_brackets": rpf2,
        "RPF3_triple_product_abstruse_jacobi_p60_poisson_p631_and_E2hat": rpf3,
        "RPF4_list_convolution_wronskian_cayley_and_5_haar_scramblings": rpf4,
        "RPF5_zero_discrepancies_against_c81_out_json": rpf5,
    }
    return {
        "card": "AGY-C81-COUNTERCHECK",
        "all_rpf_pass": bool(all(rpf.values())),
        "discrepancy_count": len(discrepancies),
        "discrepancies": discrepancies,
        "rpf_gates": rpf,
        "independent_results": {
            "box3000_greedy_descent_pos_mix_total": [pos_descended, mix_descended, len(all_sols)],
            "spin_eta_cube": ind_spin_cube_int,
            "systole_1e6_bracket": sys_b,
            "nome_1e6_bracket": nome_b,
            "systole_nome_ratio_bracket": rat_b,
            "wronskian_eta9_cube": ind_wronsk_cube_int,
            "sigma2_sigma1_1e6_bracket": s2_s1_b,
            "sigma3_sigma1_1e6_bracket": s3_s1_b,
        },
    }


def main():
    out = run_countercheck()
    ind = out["independent_results"]
    print(
        f"COUNTERCHECK DECISIVE: RPF_all={out['all_rpf_pass']} discrepancies={out['discrepancy_count']} "
        f"box3000={ind['box3000_greedy_descent_pos_mix_total']} cubes=[{ind['spin_eta_cube']}, {ind['wronskian_eta9_cube']}] "
        f"sys={ind['systole_1e6_bracket']} nome={ind['nome_1e6_bracket']} s2_s1={ind['sigma2_sigma1_1e6_bracket']} "
        f"s3_s1={ind['sigma3_sigma1_1e6_bracket']}"
    )
    if len(sys.argv) > 1:
        pathlib.Path(sys.argv[1]).write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if not out["all_rpf_pass"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
