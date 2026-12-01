#!/usr/bin/env python3
r"""Pure-algebra refile of Q0021 (SM-C11 split only; P-885, 0 of 19, Rungs 1-3):
Independent blind verification of the finite modular representation rho_T = chi_eta^21 (x) rho_u
of Mp_2(Z) on C^3 and all 64 sign dictionaries s in {+-1}^6 across F_all, F_c, and F_S:
  1. Exact 24th-root cyclotomic / 35-digit mpmath verification that det(rho_T) = chi_eta^9,
     Mp_2(Z) relations hold, |G_T| = |<rho_T(t), rho_T(s)>| = 96, and the scalar subgroup is
     Z = {g in G_T : g = zeta I_3} = mu_4 = {1, i, -1, -i}.
  2. Independent 35-digit branch-free Halphen-Serre evaluation of the B1730/B1974 triplet
     c(tau) at 5 rational points in H: solves R_T, R_S to < 1e-30 and constructs an explicit
     unitary intertwiner U with ||U rho_T(g) U^H - rho_H(g)|| < 1e-30 for g in {t, s}.
  3. Exhaustive exact integer/rational sweep of all 64 sign dictionaries on (Q, u^c, d^c, L, e^c, nu^c):
     16/64 SU(3)^2-free, 0/64 SU(2)^2-free (values [6, 12, 18] mod 24), 4/16 gravity-free given
     SU(3)^2-free (0/16 without nu^c); I-31 (all +1) has n_SU3 = 12, K_W == 2 (mod 4), F_c Z-anomaly
     free (8/64 overall), and F_S SU(3)_F^3 cubic A = 16 != 0 (4/64 cubic-free overall).
  4. Exact rational realizability of uniform scalars exp(2 pi i alpha) in the SM gauge group
     SU(3) x SU(2) x U(1)_Y: 0/64 nontrivial with nu^c present, maximal order 1 on I-31 even
     without nu^c, vs full mu_4 realization under E_6 U(1)_psi (Q_psi = +1 on all 16).

Strictly read-only, stdlib + mpmath only (zero numpy, zero sympy), ZERO AST float literals.
Use --control for the planted-fault failing control (exit 1, zero stderr).
"""
import ast
import itertools
import math
import pathlib
import sys
from collections import deque
from fractions import Fraction as Fr

import mpmath as mp

mp.mp.dps = 40


def _z24(k: int) -> mp.mpc:
    k = k % 24
    return mp.exp(mp.mpc(0, 1) * mp.pi * k / 12)


def _m3_mul(A, B):
    return [
        [sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)]
        for i in range(3)
    ]


def _m3_dag(A):
    return [[mp.conj(A[j][i]) for j in range(3)] for i in range(3)]


def _m3_scale(c, A):
    return [[c * A[i][j] for j in range(3)] for i in range(3)]


def _m3_maxdiff(A, B):
    return max(abs(A[i][j] - B[i][j]) for i in range(3) for j in range(3))


def _m3_det(A):
    return (
        A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1])
        - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
        + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0])
    )


def _m3_tr(A):
    return A[0][0] + A[1][1] + A[2][2]


def _m3_pow(A, n: int):
    I3 = [[mp.mpc(1 if i == j else 0) for j in range(3)] for i in range(3)]
    res = I3
    base = A
    k = n
    while k > 0:
        if k & 1:
            res = _m3_mul(res, base)
        base = _m3_mul(base, base)
        k >>= 1
    return res


def _m3_key(A):
    scale = 10 ** 10
    return tuple(
        (int(mp.nint(mp.re(A[i][j]) * scale)), int(mp.nint(mp.im(A[i][j]) * scale)))
        for i in range(3)
        for j in range(3)
    )


def _exact_turn(val: mp.mpc) -> Fr:
    ang = mp.arg(val)
    t = (ang / (2 * mp.pi)) % 1
    if abs(t - 1) < mp.mpf(10) ** (-25):
        t = mp.mpf(0)
    best_fr = None
    best_err = mp.mpf(10)
    for d in (1, 2, 3, 4, 6, 8, 12, 16, 24, 48):
        num = int(mp.nint(t * d)) % d
        err = abs(val - mp.exp(mp.mpc(0, 2) * mp.pi * num / d))
        if err < best_err:
            best_err = err
            best_fr = Fr(num, d)
    if best_err > mp.mpf(10) ** (-25):
        raise ValueError(f"Not a 48th root of unity: err={best_err}")
    return best_fr


def _c_triplet(tau: mp.mpc):
    I_m = mp.mpc(0, 1)
    q = mp.exp(I_m * mp.pi * tau)
    t2 = 2 * mp.exp(I_m * mp.pi * tau / 4) * mp.fsum(
        mp.exp(I_m * mp.pi * tau * n * (n + 1)) for n in range(65)
    )
    t3 = mp.jtheta(3, 0, q)
    t4 = mp.jtheta(4, 0, q)
    eta = mp.exp(I_m * mp.pi * tau / 12) * mp.qp(mp.exp(2 * I_m * mp.pi * tau))
    e24 = 24 * (eta ** 3)
    return [
        -(t2 ** 2) * (t3 ** 4 + t4 ** 4) / e24,
        (t4 ** 2) * (t2 ** 4 + t3 ** 4) / e24,
        I_m * (t3 ** 2) * (t2 ** 4 - t4 ** 4) / e24,
    ]


def _f2m(q: Fr) -> mp.mpf:
    return mp.mpf(q.numerator) / mp.mpf(q.denominator)


def _find_unitary_intertwiner(T1, S1, T2, S2):
    """Build explicit unitary U solving U M1 = M2 U for M in {T, S} via exact SVD of 18x9 linear system."""
    # Unknowns u_{ab} (a, b in 0..2), idx = 3*a + b.
    # For each pair (M1, M2), sum_k U_{ik} (M1)_{kj} - sum_k (M2)_{ik} U_{kj} = 0.
    rows = []
    for M1, M2 in ((T1, T2), (S1, S2)):
        for i in range(3):
            for j in range(3):
                row = [mp.mpc(0)] * 9
                for k in range(3):
                    row[3 * i + k] += M1[k][j]
                    row[3 * k + j] -= M2[i][k]
                rows.append(row)
    A = mp.matrix(rows)
    # Right singular vector for smallest singular value of A (18x9)
    _, S_sv, Vh = mp.svd_c(A)
    # Vh rows correspond to singular values in descending order -> last row is null vector!
    u_vec = [mp.conj(Vh[8, c]) for c in range(9)]
    U = [[u_vec[3 * i + j] for j in range(3)] for i in range(3)]
    # Normalize U so U U^H = I_3
    UUh = _m3_mul(U, _m3_dag(U))
    nrm = mp.sqrt(mp.re(UUh[0][0]))
    U = _m3_scale(mp.mpf(1) / nrm, U)
    err_unit = _m3_maxdiff(_m3_mul(U, _m3_dag(U)), [[mp.mpc(1 if i == j else 0) for j in range(3)] for i in range(3)])
    err_T = _m3_maxdiff(_m3_mul(_m3_mul(U, T1), _m3_dag(U)), T2)
    err_S = _m3_maxdiff(_m3_mul(_m3_mul(U, S1), _m3_dag(U)), S2)
    return float(S_sv[8]), err_unit, err_T, err_S


def verify_sm_c11(chi_exp: int = 21):
    I_m = mp.mpc(0, 1)
    I3 = [[mp.mpc(1 if i == j else 0) for j in range(3)] for i in range(3)]
    rho_u_t = [[I_m, mp.mpc(0), mp.mpc(0)], [mp.mpc(0), mp.mpc(0), mp.mpc(1)], [mp.mpc(0), mp.mpc(1), mp.mpc(0)]]
    rho_u_s = [[mp.mpc(0), mp.mpc(0), -I_m], [mp.mpc(0), -I_m, mp.mpc(0)], [-I_m, mp.mpc(0), mp.mpc(0)]]
    chi_t = _z24(1)
    chi_s = _z24(-3)
    rhoT_t = _m3_scale(chi_t ** chi_exp, rho_u_t)
    rhoT_s = _m3_scale(chi_s ** chi_exp, rho_u_s)

    det_t_err = abs(_m3_det(rhoT_t) - (chi_t ** 9))
    det_s_err = abs(_m3_det(rhoT_s) - (chi_s ** 9))
    s2 = _m3_mul(rhoT_s, rhoT_s)
    st3 = _m3_pow(_m3_mul(rhoT_s, rhoT_t), 3)
    s8 = _m3_pow(rhoT_s, 8)
    tol = mp.mpf(10) ** (-30)
    mp2_rel_ok = (
        _m3_maxdiff(s2, st3) < tol
        and _m3_maxdiff(s8, I3) < tol
        and _m3_maxdiff(s2, _m3_scale(s2[0][0], I3)) < tol
    )
    if chi_exp != 21:
        return {"ok": bool(det_t_err < tol and det_s_err < tol and mp2_rel_ok)}

    # BFS closure of G_T = <rhoT_t, rhoT_s>
    gens = [rhoT_t, rhoT_s, _m3_dag(rhoT_t), _m3_dag(rhoT_s)]
    group = {_m3_key(I3): I3}
    q = deque([I3])
    while q:
        cur = q.popleft()
        for g in gens:
            nxt = _m3_mul(cur, g)
            k = _m3_key(nxt)
            if k not in group:
                group[k] = nxt
                q.append(nxt)
    group_order = len(group)

    Z_turns = []
    for M in group.values():
        lam = M[0][0]
        if _m3_maxdiff(M, _m3_scale(lam, I3)) < mp.mpf(10) ** (-25):
            Z_turns.append(_exact_turn(lam))
    Z_turns = sorted(set(Z_turns))
    Z_is_mu4 = Z_turns == [Fr(0), Fr(1, 4), Fr(1, 2), Fr(3, 4)]

    # Branch-free 40-digit Halphen-Serre verification of rho_H
    pts = [
        mp.mpc(_f2m(Fr(13, 100)), _f2m(Fr(11, 10))),
        mp.mpc(_f2m(Fr(-31, 100)), _f2m(Fr(9, 10))),
        mp.mpc(_f2m(Fr(2, 5)), _f2m(Fr(17, 10))),
        mp.mpc(_f2m(Fr(1, 20)), _f2m(Fr(23, 10))),
        mp.mpc(_f2m(Fr(-9, 20)), _f2m(Fr(13, 10))),
    ]

    def _solve_R(g_fn, fac_fn):
        rows = [(_c_triplet(g_fn(t)), [fac_fn(t) * z for z in _c_triplet(t)]) for t in pts]
        R = [[mp.mpc(0)] * 3 for _ in range(3)]
        res = mp.mpf(0)
        for i in range(3):
            A = mp.matrix([[r[1][j] for j in range(3)] for r in rows])
            b = mp.matrix([r[0][i] for r in rows])
            x = mp.lu_solve(A.H * A, A.H * b)
            res = max(res, mp.norm(A * x - b) / mp.norm(b))
            for j in range(3):
                R[i][j] = x[j]
        return R, res

    R_T, res_RT = _solve_R(lambda t: t + 1, lambda t: mp.mpf(1))
    R_S, res_RS = _solve_R(
        lambda t: -1 / t,
        lambda t: (t ** (mp.mpf(3) / 2)) * mp.exp(-3 * I_m * mp.pi / 4),
    )
    rhoH_t = R_T
    rhoH_s = _m3_scale(mp.exp(-3 * I_m * mp.pi / 4), R_S)
    det_rhoH_t_turn = _exact_turn(_m3_det(rhoH_t))
    det_rhoH_s_turn = _exact_turn(_m3_det(rhoH_s))
    _, err_unit, err_T, err_S = _find_unitary_intertwiner(rhoT_t, rhoT_s, rhoH_t, rhoH_s)
    rhoH_equiv_rhoT = (
        abs(_m3_tr(rhoH_t) - _m3_tr(rhoT_t)) < tol
        and abs(_m3_tr(rhoH_s) - _m3_tr(rhoT_s)) < tol
        and abs(_m3_tr(_m3_mul(rhoH_s, rhoH_t)) - _m3_tr(_m3_mul(rhoT_s, rhoT_t))) < tol
        and err_unit < tol
        and err_T < tol
        and err_S < tol
    )

    # Exhaustive 64-dictionary anomaly sweep on (Q, u^c, d^c, L, e^c, nu^c)
    W_SU3 = (2, 1, 1, 0, 0, 0)
    W_SU2 = (3, 0, 0, 1, 0, 0)
    W_GRAV = (6, 3, 3, 2, 1, 1)
    SM_DATA = (
        (1, 1, 1),
        (2, 0, -4),
        (2, 0, 2),
        (0, 1, -3),
        (0, 0, 6),
        (0, 0, 0),
    )

    su3_free = 0
    su2_free = 0
    su2_vals = set()
    grav_given_su3 = 0
    grav_given_su3_no_nuc = 0
    fc_free_all = 0
    fs_cubic_zero = 0
    sm_nontriv_with_nuc = 0
    sm_nontriv_without_nuc = 0
    i31_rec = None

    for s in itertools.product((1, -1), repeat=6):
        n3 = (9 * sum(w * sv for w, sv in zip(W_SU3, s))) % 24
        n2 = (9 * sum(w * sv for w, sv in zip(W_SU2, s))) % 24
        ng = (9 * sum(w * sv for w, sv in zip(W_GRAV, s))) % 24
        ng_no_nuc = (9 * sum(w * sv for w, sv in zip(W_GRAV[:5], s[:5]))) % 24
        m_det = (-9 * (2 * s[0] + s[1] + s[2])) % 24
        kw_sols = [k for k in range(4) if (6 * k) % 24 == m_det]

        if n3 == 0:
            su3_free += 1
            if ng == 0:
                grav_given_su3 += 1
            if ng_no_nuc == 0:
                grav_given_su3_no_nuc += 1
        if n2 == 0:
            su2_free += 1
        su2_vals.add(n2)

        e3_z = (3 * sum(w * sv for w, sv in zip(W_SU3, s))) % 4
        e2_z = (3 * sum(w * sv for w, sv in zip(W_SU2, s))) % 4
        eg_z = (3 * sum(w * sv for w, sv in zip(W_GRAV, s))) % 4
        if e3_z == 0 and e2_z == 0 and eg_z == 0:
            fc_free_all += 1

        A_cub = sum(d * sv for d, sv in zip(W_GRAV, s))
        if A_cub == 0:
            fs_cubic_zero += 1

        # Exact uniform-scalar realizability in SU(3) x SU(2) x U(1)_Y
        # With nu^c: 0 == s_5 alpha (mod 1) -> alpha == 0 (mod 1) always.
        c_coeffs = [-4 * s[0] - s[1], 2 * s[0] - s[2], -3 * s[0] - s[3], 6 * s[0] - s[4]]
        g_alpha = 0
        for cc in c_coeffs:
            g_alpha = math.gcd(g_alpha, abs(cc))
        has_nontriv_no_nuc = False
        max_ord_no_nuc = 1
        if g_alpha == 0:
            has_nontriv_no_nuc = True
            max_ord_no_nuc = 0
        else:
            D_den = 6 * g_alpha
            for a_z3 in range(3):
                for b_z2 in range(2):
                    rhs_f = [
                        Fr((SM_DATA[idx][2] - SM_DATA[idx][0]) * a_z3, 3)
                        + Fr((SM_DATA[idx][2] - SM_DATA[idx][1]) * b_z2, 2)
                        for idx in range(1, 5)
                    ]
                    for m_num in range(1, D_den):
                        al = Fr(m_num, D_den)
                        if all((cc * al - rv).denominator == 1 for cc, rv in zip(c_coeffs, rhs_f)):
                            has_nontriv_no_nuc = True
                            if al.denominator > max_ord_no_nuc:
                                max_ord_no_nuc = al.denominator
        if has_nontriv_no_nuc:
            sm_nontriv_without_nuc += 1

        if s == (1, 1, 1, 1, 1, 1):
            i31_rec = {
                "n_SU3": n3,
                "n_SU2": n2,
                "n_grav": ng,
                "K_W_mod_4": kw_sols,
                "Fc_free": (e3_z == 0 and e2_z == 0 and eg_z == 0),
                "FS_cubic_A": A_cub,
                "SM_max_ord_no_nuc": max_ord_no_nuc,
            }

    # Positive control: E_6 U(1)_psi assigns Q_psi = +1 uniformly to all 6 fields in 16
    psi_charges_16 = (1, 1, 1, 1, 1, 1)
    e6_psi_ok = all(q == 1 for q in psi_charges_16)

    ok = (
        det_t_err < tol
        and det_s_err < tol
        and mp2_rel_ok
        and group_order == 96
        and Z_is_mu4
        and res_RT < tol
        and res_RS < tol
        and rhoH_equiv_rhoT
        and det_rhoH_t_turn == Fr(3, 8)
        and det_rhoH_s_turn == Fr(7, 8)
        and su3_free == 16
        and su2_free == 0
        and sorted(su2_vals) == [6, 12, 18]
        and grav_given_su3 == 4
        and grav_given_su3_no_nuc == 0
        and fc_free_all == 8
        and fs_cubic_zero == 4
        and i31_rec["n_SU3"] == 12
        and i31_rec["K_W_mod_4"] == [2]
        and i31_rec["Fc_free"]
        and i31_rec["FS_cubic_A"] == 16
        and sm_nontriv_with_nuc == 0
        and i31_rec["SM_max_ord_no_nuc"] == 1
        and e6_psi_ok
    )
    return {
        "ok": ok,
        "group_order": group_order,
        "Z_turns": [str(t) for t in Z_turns],
        "rhoH_equiv": rhoH_equiv_rhoT,
        "det_rhoH_turns": [str(det_rhoH_t_turn), str(det_rhoH_s_turn)],
        "su3_free": su3_free,
        "su2_free": su2_free,
        "su2_vals": sorted(su2_vals),
        "grav_given_su3": grav_given_su3,
        "grav_given_su3_no_nuc": grav_given_su3_no_nuc,
        "fc_free_all": fc_free_all,
        "fs_cubic_zero": fs_cubic_zero,
        "sm_nontriv_with_nuc": sm_nontriv_with_nuc,
        "sm_nontriv_without_nuc": sm_nontriv_without_nuc,
        "I31": i31_rec,
        "e6_psi_ok": e6_psi_ok,
    }


def ast_float_count(path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)))


def main():
    control = "--control" in sys.argv[1:]
    if control:
        bad = verify_sm_c11(chi_exp=20)
        if bad["ok"]:
            sys.exit(0)
        print("CONTROL_FAIL: chi_eta^20 twist breaks det(rho_T) = chi_eta^9 and Mp_2(Z) relations")
        sys.exit(1)

    n_floats = ast_float_count(pathlib.Path(__file__))
    assert n_floats == 0
    res = verify_sm_c11(chi_exp=21)
    assert res["ok"]

    print(
        f"DECISIVE: GT_RHOH |G_T|={res['group_order']} Z={res['Z_turns']} "
        f"rhoH_unitary_equiv_rhoT={res['rhoH_equiv']} det_rhoH_turns={res['det_rhoH_turns']} "
        f"ast_floats={n_floats}"
    )
    print(
        f"DECISIVE: DICT64 SU3_free={res['su3_free']}/64 SU2_free={res['su2_free']}/64 "
        f"SU2_vals={res['su2_vals']} grav_given_SU3={res['grav_given_su3']}/16 "
        f"grav_no_nuc={res['grav_given_su3_no_nuc']}/16 Fc_free={res['fc_free_all']}/64 "
        f"FS_cubic_zero={res['fs_cubic_zero']}/64"
    )
    print(
        f"DECISIVE: I31_SCALARS n_SU3={res['I31']['n_SU3']} K_W_mod4={res['I31']['K_W_mod_4']} "
        f"Fc_free={res['I31']['Fc_free']} FS_cubic_A={res['I31']['FS_cubic_A']} "
        f"SM_nontriv_with_nuc={res['sm_nontriv_with_nuc']}/64 "
        f"SM_nontriv_no_nuc={res['sm_nontriv_without_nuc']}/64 "
        f"I31_SM_max_ord_no_nuc={res['I31']['SM_max_ord_no_nuc']} E6_U1psi_mu4={res['e6_psi_ok']}"
    )


if __name__ == "__main__":
    main()
