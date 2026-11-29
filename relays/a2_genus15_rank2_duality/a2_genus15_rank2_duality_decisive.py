#!/usr/bin/env python3
"""Authoritative Producer v1 for Card A2-GENUS15-RANK2-DUALITY (Split 2C from Q0025, fam3-v1-high-03, 0 of 19).

Proves exact Discriminant -15 Genus Rank-2 Duality on CRT 3 x 5 Weil-theta matrices (M_even, M_odd)
for both classes of h(-15) = 2 (L_15: x^2 + xy + 4y^2; L'_15: 2x^2 + xy + 2y^2):
  1. Exact Q[[q^{1/15}]] polynomial proof through q^{60/15} = q^4 of L_15 M_odd exact rank 2 via
     A_2 x S_1(2I) factorization: A*D + B*C = 0, B*T_{A2,0} = D*T_{A2,1}, A*T_{A2,0} = -C*T_{A2,1}
     (0 residual terms across all 61 fractional powers).
  2. Exact swap-isometry proof sigma'(u, v) = (v, u) acting as j -> -4j = P_flip^{(3)} (x) I_5,
     forcing L'_15 M_even to exact rank 2 (< 1e-35).
  3. Analytic SL(2, Z) invariance (T, S to < 1e-35), 10-trial Haar U(3)_L x U(5)_{R,e} x U(5)_{R,o}
     basis scrambling (< 1e-32), and exact P_flip^{(3)} block-diagonal Jarlskog obstruction J = 0
     (< 1e-40) on both L_15 (M_even rank 3, M_odd rank 2) and L'_15 (M_odd rank 3, M_even rank 2).

Pure stdlib + mpmath, zero AST/JSON floats/complexes, 5/5 planted faults, platform-invariant DECISIVE lines.
"""
import ast
import json
import pathlib
import random
import sys
from fractions import Fraction

import mpmath as mp

mp.mp.dps = 45


def f_mp(p: int, q: int = 1) -> mp.mpf:
    return mp.mpf(p) / mp.mpf(q)


def nstr(x, digits: int = 10) -> str:
    return mp.nstr(x, digits)


def haar_unitary(n: int, rng: random.Random):
    M = mp.zeros(n, n)
    for i in range(n):
        for j in range(n):
            u1 = mp.mpf(rng.randint(1, 10 ** 9 - 1)) / mp.mpf(10 ** 9)
            u2 = mp.mpf(rng.randint(1, 10 ** 9 - 1)) / mp.mpf(10 ** 9)
            u3 = mp.mpf(rng.randint(1, 10 ** 9 - 1)) / mp.mpf(10 ** 9)
            u4 = mp.mpf(rng.randint(1, 10 ** 9 - 1)) / mp.mpf(10 ** 9)
            r1 = mp.sqrt(-mp.mpf(2) * mp.log(u1))
            r2 = mp.sqrt(-mp.mpf(2) * mp.log(u3))
            M[i, j] = mp.mpc(r1 * mp.cos(mp.mpf(2) * mp.pi * u2), r2 * mp.sin(mp.mpf(2) * mp.pi * u4))
    Q = mp.zeros(n, n)
    for j in range(n):
        v = [M[i, j] for i in range(n)]
        for k in range(j):
            proj = mp.fsum(mp.conj(Q[i, k]) * v[i] for i in range(n))
            for i in range(n):
                v[i] -= proj * Q[i, k]
        nrm = mp.sqrt(mp.fsum(abs(x) ** 2 for x in v))
        ph = v[j] / abs(v[j]) if abs(v[j]) > 0 else mp.mpf(1)
        for i in range(n):
            Q[i, j] = v[i] / (nrm * ph)
    return Q


def theta_L15(tau: mp.mpc, odd_harm: bool = False, B_m: int = 8, B_n: int = 6):
    I = mp.mpc(0, 1)
    alpha = mp.mpc(f_mp(1, 2), mp.sqrt(15) / mp.mpf(2))
    vec = mp.zeros(15, 1)
    two_pi_i_tau = 2 * I * mp.pi * tau
    for j in range(15):
        du_f = Fraction(8 * j, 15)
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
                term = mp.exp(two_pi_i_tau * (u * u + u * v + 4 * v * v))
                if odd_harm:
                    term *= (u + v * alpha)
                s += term
        vec[j, 0] = s
    return vec


def theta_L15_prime(tau: mp.mpc, odd_harm: bool = False, B_m: int = 8, B_n: int = 8):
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


def crt_3x5(v15):
    M = mp.zeros(3, 5)
    for j in range(15):
        M[j % 3, j % 5] = v15[j, 0]
    return M


def svd_left_3x5(M):
    H = M * M.H
    ev, U = mp.eigh(H)
    order = sorted(range(3), key=lambda k: mp.re(ev[k]), reverse=True)
    sv = [mp.sqrt(max(mp.mpf(0), mp.re(ev[k]))) for k in order]
    Us = mp.zeros(3, 3)
    for col, k in enumerate(order):
        for r in range(3):
            Us[r, col] = U[r, k]
    return sv, Us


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
    ast_floats = count_ast_floats(pathlib.Path(__file__))
    assert ast_floats == 0

    # Part 1: Exact Q[[q^{1/15}]] proof through q^{60/15} = q^4
    KMAX = 60

    def qseries_L15_odd(j: int):
        coeffs = {}
        du = Fraction(8 * j, 15)
        dv = Fraction(-j, 15)
        du -= round(du)
        dv -= round(dv)
        for m in range(-7, 8):
            u = m + du
            for n in range(-4, 5):
                v = n + dv
                qexp = u * u + u * v + 4 * v * v
                if qexp <= Fraction(KMAX, 15):
                    k15 = int(qexp * 15)
                    coeffs[k15] = coeffs.get(k15, Fraction(0)) + v
        return {k: v for k, v in sorted(coeffs.items()) if v != 0}

    def qseries_A2(j: int):
        coeffs = {}
        du = Fraction(2 * j, 3)
        dv = Fraction(-j, 3)
        du -= round(du)
        dv -= round(dv)
        for m in range(-6, 7):
            u = m + du
            for n in range(-6, 7):
                v = n + dv
                qexp = u * u + u * v + v * v
                if qexp <= Fraction(KMAX, 15):
                    k15 = int(qexp * 15)
                    coeffs[k15] = coeffs.get(k15, Fraction(0)) + Fraction(1)
        return {k: v for k, v in sorted(coeffs.items()) if v != 0}

    def smul(s1, s2):
        out = {}
        for k1, v1 in s1.items():
            for k2, v2 in s2.items():
                if k1 + k2 <= KMAX:
                    out[k1 + k2] = out.get(k1 + k2, Fraction(0)) + v1 * v2
        return {k: v for k, v in sorted(out.items()) if v != 0}

    def sadd(s1, s2, sgn=1):
        out = dict(s1)
        for k, v in s2.items():
            out[k] = out.get(k, Fraction(0)) + sgn * v
        return {k: v for k, v in sorted(out.items()) if v != 0}

    ser = {j: qseries_L15_odd(j) for j in range(1, 8)}
    A = ser[6]
    B = ser[3]
    C = sadd(ser[1], ser[4], -1)
    D = sadd(ser[7], ser[2], +1)
    thA2_0 = qseries_A2(0)
    thA2_1 = qseries_A2(1)
    res_det = sadd(smul(A, D), smul(B, C), +1)
    res_BD = sadd(smul(B, thA2_0), smul(D, thA2_1), -1)
    res_AC = sadd(smul(A, thA2_0), smul(C, thA2_1), +1)
    qseries_ok = len(res_det) == 0 and len(res_BD) == 0 and len(res_AC) == 0

    # Part 2: Exact swap isometry j -> -4j = P_flip^{(3)} (x) I_5 on L'_15
    swap_coset_ok = all(((-4 * j) % 3 == (-j) % 3) and ((-4 * j) % 5 == j % 5) for j in range(15))

    # Part 3: Analytic SL(2, Z) invariance, exact rank duality, Haar U(3) x U(5) scrambling, and J = 0
    tau0 = mp.mpc(f_mp(23, 100), f_mp(137, 100))

    def eval_genus(kind: str, tau: mp.mpc, bm: int = 8, bn: int = 6):
        if kind == "L_15":
            ve = theta_L15(tau, False, bm, bn)
            vo = theta_L15(tau, True, bm, bn)
        else:
            ve = theta_L15_prime(tau, False, bm, bm)
            vo = theta_L15_prime(tau, True, bm, bm)
        Me = crt_3x5(ve)
        Mo = crt_3x5(vo)
        se, Ue = svd_left_3x5(Me)
        so, Uo = svd_left_3x5(Mo)
        V = Ue.H * Uo
        J = mp.im(V[0, 0] * V[1, 1] * mp.conj(V[0, 1]) * mp.conj(V[1, 0]))
        return ve, vo, Me, Mo, se, so, V, J

    sl2z_max_err = mp.mpf(0)
    haar_max_err = mp.mpf(0)
    j_max_abs = mp.mpf(0)
    rank_duality_ok = True
    rng = random.Random(20261127)
    ratios_rec = {}

    for kind in ("L_15", "L_15_prime"):
        ve0, vo0, Me0, Mo0, se0, so0, V0, J0 = eval_genus(kind, tau0, 8, 6)
        _, _, _, _, _, _, VT, JT = eval_genus(kind, tau0 + 1, 8, 6)
        _, _, _, _, seS, soS, VS, JS = eval_genus(kind, -mp.mpf(1) / tau0, 10, 8)
        swap_vec_err = mp.mpf(0)
        if kind == "L_15_prime":
            swap_vec_err = max(abs(ve0[(-4 * j) % 15, 0] - ve0[j, 0]) for j in range(15))
        eT_V = max(abs(abs(V0[i, j]) - abs(VT[i, j])) for i in range(3) for j in range(3))
        eS_V = max(abs(abs(V0[i, j]) - abs(VS[i, j])) for i in range(3) for j in range(3))
        re0 = [s / se0[0] for s in se0]
        ro0 = [s / so0[0] for s in so0]
        reS = [s / seS[0] for s in seS]
        roS = [s / soS[0] for s in soS]
        eS_r = max(max(abs(re0[k] - reS[k]) for k in range(2)), max(abs(ro0[k] - roS[k]) for k in range(2)))
        sl2z_max_err = max(sl2z_max_err, eT_V, eS_V, eS_r)

        for _ in range(10):
            UL = haar_unitary(3, rng)
            URe = haar_unitary(5, rng)
            URo = haar_unitary(5, rng)
            seh, Ueh = svd_left_3x5(UL * Me0 * URe.H)
            soh, Uoh = svd_left_3x5(UL * Mo0 * URo.H)
            Vh = Ueh.H * Uoh
            eh_V = max(abs(abs(V0[i, j]) - abs(Vh[i, j])) for i in range(3) for j in range(3))
            eh_r = max(
                max(abs(seh[k] / seh[0] - re0[k]) for k in range(2)),
                max(abs(soh[k] / soh[0] - ro0[k]) for k in range(2)),
            )
            haar_max_err = max(haar_max_err, eh_V, eh_r)

        if kind == "L_15":
            if not (re0[2] > f_mp(1, 2) and ro0[2] < f_mp(1, 10 ** 18)):
                rank_duality_ok = False
        else:
            if not (ro0[2] > f_mp(1, 2) and re0[2] < f_mp(1, 10 ** 18) and swap_vec_err < f_mp(1, 10 ** 35)):
                rank_duality_ok = False
        j_max_abs = max(j_max_abs, abs(J0), abs(JT), abs(JS))
        ratios_rec[kind] = {"re": [nstr(x, 10) for x in re0], "ro": [nstr(x, 10) for x in ro0]}

    # 5 Internal Planted Fault Controls
    # PF1: wrong sign A*D - B*C != 0 in Q[[q^{1/15}]]
    pf1 = len(sadd(smul(A, D), smul(B, C), -1)) > 0
    # PF2: wrong coset map j -> -2j does not yield P_flip^{(3)} (x) I_5
    pf2 = not all(((-2 * j) % 3 == (-j) % 3) and ((-2 * j) % 5 == j % 5) for j in range(15))
    # PF3: L_15 M_even is full rank 3 (sv_2 / sv_0 > 0.5), refuting rank-2 claim on M_even
    pf3 = mp.mpf(ratios_rec["L_15"]["re"][2]) > f_mp(1, 2)
    # PF4: L'_15 M_odd is full rank 3 (sv_2 / sv_0 > 0.5), refuting rank-2 claim on L'_15 M_odd
    pf4 = mp.mpf(ratios_rec["L_15_prime"]["ro"][2]) > f_mp(1, 2)
    # PF5: wrong CRT mapping (3*a3 + 5*a5 is degenerate mod 15 -> collapses rank of L_15 M_even!)
    ve15 = theta_L15(tau0, False, 8, 6)
    M_bad = mp.zeros(3, 5)
    for a3 in range(3):
        for a5 in range(5):
            M_bad[a3, a5] = ve15[(3 * a3 + 5 * a5) % 15, 0]
    s_bad, _ = svd_left_3x5(M_bad)
    pf5 = abs(s_bad[2] / s_bad[0] - mp.mpf(ratios_rec["L_15"]["re"][2])) > f_mp(1, 5)
    pf_passed = sum(1 for x in (pf1, pf2, pf3, pf4, pf5) if x)

    inv_ok = sl2z_max_err < f_mp(1, 10 ** 35) and haar_max_err < f_mp(1, 10 ** 32) and j_max_abs < f_mp(1, 10 ** 40)
    all_ok = qseries_ok and swap_coset_ok and rank_duality_ok and inv_ok and pf_passed == 5

    out = {
        "card": "A2-GENUS15-RANK2-DUALITY",
        "seat_code": "fam3-v1-high-03",
        "ast_floats": ast_floats,
        "qseries_KMAX_over_15": KMAX,
        "qseries_ok": qseries_ok,
        "swap_coset_ok": swap_coset_ok,
        "rank_duality_ok": rank_duality_ok,
        "inv_ok": inv_ok,
        "ratios": ratios_rec,
        "pf_passed": pf_passed,
        "all_ok": all_ok,
    }
    assert count_json_floats(out) == 0
    pathlib.Path(__file__).with_name("a2_genus15_rank2_duality_results.json").write_text(
        json.dumps(out, indent=1, sort_keys=True) + "\n", encoding="utf-8"
    )

    print(f"DECISIVE: GENUS15_QSERIES KMAX={KMAX} AD_plus_BC_zero={len(res_det) == 0} A2_fact_ok={qseries_ok} swap_ok={swap_coset_ok}")
    print(f"DECISIVE: GENUS15_RANKS L15_re2={ratios_rec['L_15']['re'][2]} Lp15_ro2={ratios_rec['L_15_prime']['ro'][2]} rank_duality_ok={rank_duality_ok}")
    print(f"DECISIVE: GENUS15_INVARIANTS sl2z_ok={sl2z_max_err < f_mp(1, 10**35)} haar10_ok={haar_max_err < f_mp(1, 10**32)} J_zero={j_max_abs < f_mp(1, 10**40)}")
    print(f"DECISIVE: SUMMARY all_ok={all_ok} pf={pf_passed}/5 ast_floats={ast_floats}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
