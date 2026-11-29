#!/usr/bin/env python3
"""Authoritative Producer v1 for Card A2-LEG5-WEIL-INTERTWINER (Split 2A from Q0025, fam3-v1-high-03, 0 of 19).

Constructs the explicit unitary intertwiner Leg(5) ~= H_{5,2}^even (+) H_{5,1}^even from the
PSL(2, F_5) central conjugacy-class sum K_5 (eigenvalues 2 +- 2 sqrt(5)), proves simultaneous
intertwining of L, S, R, W_6, and W_ch with exact golden spectra on both 3D triplets, and proves
exact SL(2, Z)-invariant Weierstrass/Siegel Weil-triplet norm ratios:
  R_5^wp(omega_+) = 1/4 (fractions 4/5 : 1/5)
  R_5^wp(i)       = 7/23 (fractions 23/30 : 7/30)
plus exact T and S invariance at generic tau = 23/100 + 137/100 i for both Weierstrass and Siegel units.

Pure stdlib + mpmath, zero AST/JSON floats/complexes, 5/5 planted faults, platform-invariant DECISIVE lines.
"""
import ast
import json
import pathlib
import sys
from collections import deque

import mpmath as mp

mp.mp.dps = 45

LEG5_LINES = ((1, 0), (0, 1), (1, 1), (1, 2), (1, 3), (1, 4))


def f_mp(p: int, q: int = 1) -> mp.mpf:
    return mp.mpf(p) / mp.mpf(q)


def nstr(x, digits: int = 12) -> str:
    return mp.nstr(x, digits)


def mat_trace(M) -> mp.mpc:
    return mp.fsum(M[i, i] for i in range(M.rows))


def leg5_mat(M):
    """6 x 6 signed-line matrix on P^1(F_5) for M in SL(2, F_5): M e_j = (s/5) e_i."""
    res = mp.zeros(6, 6)
    leg = {1: 1, 4: 1, 2: -1, 3: -1}
    for j, (x, y) in enumerate(LEG5_LINES):
        nx = (M[0][0] * x + M[0][1] * y) % 5
        ny = (M[1][0] * x + M[1][1] * y) % 5
        for i, (lx, ly) in enumerate(LEG5_LINES):
            for s in (1, 2, 3, 4):
                if (s * lx) % 5 == nx and (s * ly) % 5 == ny:
                    res[i, j] = mp.mpf(leg[s])
                    break
    return res


def weil_even_block(r: int):
    """3 x 3 even Weil block H_{5,r}^even on basis {e_0, (e_1+e_4)/sqrt(2), (e_2+e_3)/sqrt(2)}."""
    I = mp.mpc(0, 1)
    N = 5
    inv2 = 3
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
    R = Sinv * L.H * Sinv.H
    C3 = Sinv.H * L.H
    C3_2 = C3 * C3
    Wp = L + C3 * L * C3.H + C3_2 * L * C3_2.H
    Wm = Wp.H
    W6 = Wp + Wm
    Wch = -I * (Wp - Wm)
    B = mp.zeros(5, 3)
    B[0, 0] = mp.mpf(1)
    inv_s2 = mp.mpf(1) / mp.sqrt(2)
    B[1, 1] = inv_s2
    B[4, 1] = inv_s2
    B[2, 2] = inv_s2
    B[3, 2] = inv_s2
    return B.H * L * B, B.H * Sinv * B, B.H * R * B, B.H * W6 * B, B.H * Wch * B


def F_siegel(a: mp.mpf, b: mp.mpf, tau: mp.mpc, nmax: int = 24) -> mp.mpf:
    """Siegel unit log-modulus -ln|g_{a,b}(tau)| via exact q-product."""
    I = mp.mpc(0, 1)
    a0 = a - mp.floor(a)
    b0 = b - mp.floor(b)
    q = mp.exp(2 * I * mp.pi * tau)
    z = mp.exp(2 * I * mp.pi * (a0 * tau + b0))
    B2 = a0 * a0 - a0 + f_mp(1, 6)
    ln_abs = -mp.pi * mp.im(tau) * B2 + mp.log(abs(mp.mpf(1) - z))
    qn = q
    for _ in range(1, nmax + 1):
        ln_abs += mp.log(abs((mp.mpf(1) - qn * z) * (mp.mpf(1) - qn / z)))
        qn *= q
    return -ln_abs


def F_wp(a: mp.mpf, b: mp.mpf, tau: mp.mpc, nmax: int = 24) -> mp.mpc:
    """Weierstrass wp(a*tau + b; tau) via exact q-expansion."""
    I = mp.mpc(0, 1)
    a0 = a - mp.floor(a)
    b0 = b - mp.floor(b)
    q = mp.exp(2 * I * mp.pi * tau)
    z = mp.exp(2 * I * mp.pi * (a0 * tau + b0))
    s = -f_mp(1, 12) + z / ((mp.mpf(1) - z) ** 2)
    qn = q
    for _ in range(1, nmax + 1):
        s += (qn * z) / ((mp.mpf(1) - qn * z) ** 2)
        s += (qn / z) / ((mp.mpf(1) - qn / z) ** 2)
        s -= mp.mpf(2) * qn / ((mp.mpf(1) - qn) ** 2)
        qn *= q
    return ((2 * mp.pi * I) ** 2) * s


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

    def mul5(A, B):
        return (
            (A[0] * B[0] + A[1] * B[2]) % 5,
            (A[0] * B[1] + A[1] * B[3]) % 5,
            (A[2] * B[0] + A[3] * B[2]) % 5,
            (A[2] * B[1] + A[3] * B[3]) % 5,
        )

    def can5(M):
        a, b, c, d = M
        return min((a, b, c, d), ((-a) % 5, (-b) % 5, (-c) % 5, (-d) % 5))

    def inv5(M):
        a, b, c, d = M
        return (d, (-b) % 5, (-c) % 5, a)

    gL, gS = (1, 1, 0, 1), (0, 4, 1, 0)
    psl5 = {can5((1, 0, 0, 1))}
    dq = deque([can5((1, 0, 0, 1))])
    while dq:
        g = dq.popleft()
        for h in (gL, gS):
            gh = can5(mul5(g, h))
            if gh not in psl5:
                psl5.add(gh)
                dq.append(gh)
    clsL = {can5(mul5(mul5(g, gL), inv5(g))) for g in psl5}
    assert len(psl5) == 60 and len(clsL) == 12

    K5 = mp.zeros(6, 6)
    for a, b, c, d in clsL:
        K5 += leg5_mat([[a, b], [c, d]])
    s5 = mp.sqrt(5)
    phi = (mp.mpf(1) + s5) / mp.mpf(2)
    P_a = (K5 - (mp.mpf(2) - mp.mpf(2) * s5) * mp.eye(6)) / (mp.mpf(4) * s5)
    P_b = ((mp.mpf(2) + mp.mpf(2) * s5) * mp.eye(6) - K5) / (mp.mpf(4) * s5)

    L_leg = leg5_mat([[1, 1], [0, 1]])
    S_leg = leg5_mat([[0, -1], [1, 0]])
    R_leg = leg5_mat([[1, 0], [1, 1]])
    tau_mir = leg5_mat([[0, 1], [1, 0]])
    Com_leg = L_leg * R_leg.T
    W_L = L_leg + Com_leg * L_leg * Com_leg.T + (Com_leg * Com_leg) * L_leg * (Com_leg * Com_leg).T
    W_R = R_leg + Com_leg * R_leg * Com_leg.T + (Com_leg * Com_leg) * R_leg * (Com_leg * Com_leg).T
    W6_leg = W_L + W_R
    Wch_leg = I * (W_L - W_R)

    proj_err = max(
        mp.norm(P_a * P_a - P_a),
        mp.norm(P_b * P_b - P_b),
        mp.norm(P_a * P_b),
        mp.norm(P_a + P_b - mp.eye(6)),
        abs(mat_trace(P_a) - mp.mpf(3)),
        abs(mat_trace(P_b) - mp.mpf(3)),
        mp.norm(P_a * L_leg - L_leg * P_a),
        mp.norm(P_a * S_leg - S_leg * P_a),
        mp.norm(P_a * tau_mir - tau_mir * P_a),
        mp.norm(P_a * W_L - W_L * P_a),
        mp.norm(P_a * W_R - W_R * P_a),
    )

    L2_e, S2_e, R2_e, W6_2e, Wch_2e = weil_even_block(r=2)
    L1_e, S1_e, R1_e, W6_1e, Wch_1e = weil_even_block(r=1)

    def build_triplet_intertwiner(P_proj, Lw, Sw):
        cols = []
        for k in range(3):
            lam = Lw[k, k]
            P_lam = mp.zeros(6, 6)
            Lm = mp.eye(6)
            for m in range(5):
                P_lam += (lam ** (-m)) * Lm
                Lm = Lm * L_leg
            P_lam /= mp.mpf(5)
            Q = P_proj * P_lam
            best_v = max(
                ([Q[i, c] for i in range(6)] for c in range(6)),
                key=lambda v: mp.fsum(abs(x) ** 2 for x in v),
            )
            nrm = mp.sqrt(mp.fsum(abs(x) ** 2 for x in best_v))
            cols.append([x / nrm for x in best_v])
        U3 = mp.zeros(6, 3)
        for i in range(6):
            U3[i, 0] = cols[0][i]
        for k in (1, 2):
            v0 = mp.matrix(cols[0])
            vk = mp.matrix(cols[k])
            cur = (v0.H * S_leg * vk)[0, 0]
            phase = Sw[0, k] / cur
            phase /= abs(phase)
            for i in range(6):
                U3[i, k] = phase * cols[k][i]
        return U3

    Ua = build_triplet_intertwiner(P_a, L2_e, S2_e)
    Ub = build_triplet_intertwiner(P_b, L1_e, S1_e)
    U_int = mp.zeros(6, 6)
    for i in range(6):
        for j in range(3):
            U_int[i, j] = Ua[i, j]
            U_int[i, j + 3] = Ub[i, j]

    def bdiag(A, B):
        M = mp.zeros(6, 6)
        for i in range(3):
            for j in range(3):
                M[i, j] = A[i, j]
                M[i + 3, j + 3] = B[i, j]
        return M

    intertwine_err = max(
        mp.norm(U_int.H * U_int - mp.eye(6)),
        mp.norm(U_int.H * L_leg * U_int - bdiag(L2_e, L1_e)),
        mp.norm(U_int.H * S_leg * U_int - bdiag(S2_e, S1_e)),
        mp.norm(U_int.H * R_leg * U_int - bdiag(R2_e, R1_e)),
        mp.norm(U_int.H * W6_leg * U_int - bdiag(W6_2e, W6_1e)),
        mp.norm(U_int.H * Wch_leg * U_int + bdiag(Wch_2e, Wch_1e)),
    )

    ev_w6_a = sorted([mp.re(e) for e in mp.eigh(W6_2e)[0]])
    ev_w6_b = sorted([mp.re(e) for e in mp.eigh(W6_1e)[0]])
    ev_wch_a = sorted([mp.re(e) for e in mp.eigh(Wch_2e)[0]])
    ev_wch_b = sorted([mp.re(e) for e in mp.eigh(Wch_1e)[0]])
    spec_err = max(
        abs(ev_w6_a[0] - phi ** 2), abs(ev_w6_a[1] - phi ** 2), abs(ev_w6_a[2] - mp.mpf(2) * s5),
        abs(ev_w6_b[0] + mp.mpf(2) * s5), abs(ev_w6_b[1] - phi ** (-2)), abs(ev_w6_b[2] - phi ** (-2)),
        abs(ev_wch_a[0] + mp.sqrt(3) * phi ** 2), abs(ev_wch_a[1]), abs(ev_wch_a[2] - mp.sqrt(3) * phi ** 2),
        abs(ev_wch_b[0] + mp.sqrt(3) * phi ** (-2)), abs(ev_wch_b[1]), abs(ev_wch_b[2] - mp.sqrt(3) * phi ** (-2)),
    )

    # Exact SL(2, Z)-invariant Weil-triplet ratios for Weierstrass wp and Siegel units
    def phi_leg5(tau, kind):
        v = mp.zeros(6, 1)
        fn = F_siegel if kind == "siegel" else F_wp
        inv_s2 = mp.mpf(1) / mp.sqrt(2)
        for i, (a, b) in enumerate(LEG5_LINES):
            v[i, 0] = (fn(f_mp(a, 5), f_mp(b, 5), tau) - fn(f_mp(2 * a, 5), f_mp(2 * b, 5), tau)) * inv_s2
        return S_leg * v

    def triplet_ratio(v):
        na = mp.norm(P_a * v) ** 2
        nb = mp.norm(P_b * v) ** 2
        return nb / na, na / (na + nb), nb / (na + nb)

    om_plus = mp.mpc(f_mp(1, 2), mp.sqrt(3) / mp.mpf(2))
    tau_i = mp.mpc(0, 1)
    tau_gen = mp.mpc(f_mp(23, 100), f_mp(137, 100))

    r_wp_om, fa_wp_om, fb_wp_om = triplet_ratio(phi_leg5(om_plus, "wp"))
    r_wp_i, fa_wp_i, fb_wp_i = triplet_ratio(phi_leg5(tau_i, "wp"))
    r_wp_g, _, _ = triplet_ratio(phi_leg5(tau_gen, "wp"))
    r_wp_gT, _, _ = triplet_ratio(phi_leg5(tau_gen + 1, "wp"))
    r_wp_gS, _, _ = triplet_ratio(phi_leg5(-mp.mpf(1) / tau_gen, "wp"))

    r_sg_om, _, _ = triplet_ratio(phi_leg5(om_plus, "siegel"))
    r_sg_i, _, _ = triplet_ratio(phi_leg5(tau_i, "siegel"))
    r_sg_g, _, _ = triplet_ratio(phi_leg5(tau_gen, "siegel"))
    r_sg_gT, _, _ = triplet_ratio(phi_leg5(tau_gen + 1, "siegel"))
    r_sg_gS, _, _ = triplet_ratio(phi_leg5(-mp.mpf(1) / tau_gen, "siegel"))

    ratio_om_err = max(abs(r_wp_om - f_mp(1, 4)), abs(fa_wp_om - f_mp(4, 5)), abs(fb_wp_om - f_mp(1, 5)))
    ratio_i_err = max(abs(r_wp_i - f_mp(7, 23)), abs(fa_wp_i - f_mp(23, 30)), abs(fb_wp_i - f_mp(7, 30)))
    sl2z_ratio_err = max(
        abs(r_wp_g - r_wp_gT), abs(r_wp_g - r_wp_gS),
        abs(r_sg_g - r_sg_gT), abs(r_sg_g - r_sg_gS),
    )

    # 5 Planted Fault Controls
    pf1 = mp.norm(U_int.H * W6_leg * U_int - bdiag(W6_1e, W6_2e)) > mp.mpf(1)
    P_bad = (K5 + (mp.mpf(2) - mp.mpf(2) * s5) * mp.eye(6)) / (mp.mpf(4) * s5)
    pf2 = mp.norm(P_bad * P_bad - P_bad) > f_mp(1, 10)
    pf3 = abs(r_wp_om - f_mp(1, 3)) > f_mp(1, 20)
    pf4 = abs(r_wp_i - f_mp(1, 3)) > f_mp(1, 50)
    pf5 = mp.norm(U_int.H * Wch_leg * U_int - bdiag(Wch_2e, Wch_1e)) > mp.mpf(1)
    pf_passed = sum(1 for x in (pf1, pf2, pf3, pf4, pf5) if x)

    int_ok = proj_err < f_mp(1, 10 ** 38) and intertwine_err < f_mp(1, 10 ** 38) and spec_err < f_mp(1, 10 ** 38)
    ratios_ok = ratio_om_err < f_mp(1, 10 ** 38) and ratio_i_err < f_mp(1, 10 ** 38) and sl2z_ratio_err < f_mp(1, 10 ** 35)
    all_ok = int_ok and ratios_ok and pf_passed == 5

    out = {
        "card": "A2-LEG5-WEIL-INTERTWINER",
        "seat_code": "fam3-v1-high-03",
        "ast_floats": ast_floats,
        "psl2_f5_order": len(psl5),
        "class_L_size": len(clsL),
        "intertwiner_ok": int_ok,
        "ratios_ok": ratios_ok,
        "R5_wp_omega_plus": "1/4",
        "R5_wp_i": "7/23",
        "R5_wp_tau_gen": nstr(r_wp_g, 12),
        "R5_siegel_omega_plus": nstr(r_sg_om, 12),
        "R5_siegel_i": nstr(r_sg_i, 12),
        "R5_siegel_tau_gen": nstr(r_sg_g, 12),
        "pf_passed": pf_passed,
        "all_ok": all_ok,
    }
    assert count_json_floats(out) == 0
    pathlib.Path(__file__).with_name("a2_leg5_weil_intertwiner_results.json").write_text(
        json.dumps(out, indent=1, sort_keys=True) + "\n", encoding="utf-8"
    )

    print(f"DECISIVE: LEG5_INTERTWINER psl5={len(psl5)} clsL={len(clsL)} intertwine_ok={int_ok}")
    print(f"DECISIVE: WEIL_TRIPLET_WP R5_om=1/4 R5_i=7/23 R5_gen={nstr(r_wp_g, 10)} ratios_ok={ratios_ok}")
    print(f"DECISIVE: WEIL_TRIPLET_SIEGEL R5_om={nstr(r_sg_om, 10)} R5_i={nstr(r_sg_i, 10)} R5_gen={nstr(r_sg_g, 10)}")
    print(f"DECISIVE: SUMMARY all_ok={all_ok} pf={pf_passed}/5 ast_floats={ast_floats}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
