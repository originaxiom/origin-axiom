#!/usr/bin/env python3
"""Card AGY-C115 Producer (Refiles Q0030 per M51 — High-Precision Computation Split, kind: computation; 0 of 19).

Splits the numerical 52-digit computation part of Q0030 (AGY-C70) onto its own single-kind
computation card with all three explicit 10^12-scaled integer initial seed coordinates z_0
for k_0 in {6, 2, 2} stated verbatim (zero heuristic angle-grid search):
1. E1 (Bronze 52-digit Curved-Moser 2-Jet Cancellation):
   Analytic 2-jet Wirtinger propagation on RRRLLL in unit-norm eigenbasis (e_+/||e_+||, e_-/||e_-||)
   verifying max(|d^2/(d xi d eta)|, |d^2/(d xi d conj(eta))|) > 1 for linear Phi_lin vs < 10^(-45)
   for curved Moser Phi.
2. E2 (Explicitly Seeded 5-Term Neck-Spliced Volume Asymptotics Across Golden, Silver, Bronze):
   Seeds W_{k_0} = H P^{k_0} directly from explicit 10^12-scaled integer z_0 at k_0 in {6, 2, 2}
   (LLR (LR)^k for k = 6..14; LLLR (LLRR)^k for k = 2..11; LLLLRR (LLLRRR)^k for k = 2..9),
   Newton-polishes to residual < 10^(-38), splices one base P-cycle at index floor((k-1)/2)|P|,
   and fits Delta V_k = C_0 + C_1 lam^-k + D_1 k lam^-k + C_2 lam^-2k + D_2 k lam^-2k on the
   penultimate 5 values of k, verifying |D_1| < 10^(-15), |D_2| > 10^(-5), final-k residual < 10^(-22),
   and > 10^3 residual degradation when omitting D_2 k lam^-2k across all 3 families.

Standalone execution: python3 <path> [optional_output_json]
"""

import ast
import json
import pathlib
import sys

import mpmath as mp
import sympy as sp


def audit_own_ast():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Forbidden float/complex literal in c115 producer AST")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Forbidden lambda in c115 producer AST")


def op_uv_mp(ch, uv):
    u, v = uv
    if ch == "L":
        d = v * v + mp.mpf(1)
        return [u / d, (u * v) / d], (v * v) / d
    d = u * u + mp.mpf(1)
    return [(u * v) / d, v / d], mp.mpf(1) / d


def op_uv_step_and_jac(ch, uv):
    u, v = uv
    if ch == "L":
        d = v * v + mp.mpf(1)
        d2 = d * d
        return (
            [u / d, (u * v) / d],
            (v * v) / d,
            [[mp.mpf(1) / d, -mp.mpf(2) * u * v / d2], [v / d, u * (mp.mpf(1) - v * v) / d2]],
        )
    d = u * u + mp.mpf(1)
    d2 = d * d
    return (
        [(u * v) / d, v / d],
        mp.mpf(1) / d,
        [[v * (mp.mpf(1) - u * u) / d2, u / d], [-mp.mpf(2) * u * v / d2, mp.mpf(1) / d]],
    )


def bloch_wigner_mp(w):
    return mp.im(mp.polylog(2, w)) + mp.arg(mp.mpf(1) - w) * mp.log(abs(w))


def solve_neck_chain_seeded(head, period_word, base_cycle, V_per, k_list, seed_z0_1e12):
    rev_head = list(reversed(head))
    rev_per = list(reversed(period_word))
    plen = len(rev_per)
    tol_f = mp.mpf(10) ** (-38)

    def newton_polish(letters, init_pts):
        n = len(letters)
        pts = [list(p) for p in init_pts]
        for _ in range(45):
            f_list, S_list = [], []
            nrm_sq = mp.mpf(0)
            for j in range(n):
                nj = (j + 1) % n
                img, _, Sj = op_uv_step_and_jac(letters[j], pts[j])
                f0, f1 = img[0] - pts[nj][0], img[1] - pts[nj][1]
                f_list.append((f0, f1))
                S_list.append(Sj)
                nrm_sq += abs(f0) ** 2 + abs(f1) ** 2
            nrm = mp.sqrt(nrm_sq)
            if nrm < tol_f:
                return pts, nrm
            a00, a01, a10, a11 = mp.mpf(1), mp.mpf(0), mp.mpf(0), mp.mpf(1)
            b0, b1 = mp.mpf(0), mp.mpf(0)
            for j in range(n):
                Sj, fj = S_list[j], f_list[j]
                a00, a01, a10, a11, b0, b1 = (
                    Sj[0][0] * a00 + Sj[0][1] * a10,
                    Sj[0][0] * a01 + Sj[0][1] * a11,
                    Sj[1][0] * a00 + Sj[1][1] * a10,
                    Sj[1][0] * a01 + Sj[1][1] * a11,
                    Sj[0][0] * b0 + Sj[0][1] * b1 + fj[0],
                    Sj[1][0] * b0 + Sj[1][1] * b1 + fj[1],
                )
            m00, m01, m10, m11 = mp.mpf(1) - a00, -a01, -a10, mp.mpf(1) - a11
            det_m = m00 * m11 - m01 * m10
            if abs(det_m) < mp.mpf(10) ** (-42):
                return pts, nrm
            dxs = [((m11 * b0 - m01 * b1) / det_m, (-m10 * b0 + m00 * b1) / det_m)]
            for j in range(n - 1):
                Sj, fj = S_list[j], f_list[j]
                px0, px1 = dxs[-1]
                dxs.append((Sj[0][0] * px0 + Sj[0][1] * px1 + fj[0], Sj[1][0] * px0 + Sj[1][1] * px1 + fj[1]))
            step = mp.mpf(1)
            improved = False
            while step >= mp.mpf(1) / mp.mpf(512):
                cand = [[pts[j][0] + step * dxs[j][0], pts[j][1] + step * dxs[j][1]] for j in range(n)]
                cn_sq = mp.mpf(0)
                for j in range(n):
                    nj = (j + 1) % n
                    im, _ = op_uv_mp(letters[j], cand[j])
                    cn_sq += abs(im[0] - cand[nj][0]) ** 2 + abs(im[1] - cand[nj][1]) ** 2
                if mp.sqrt(cn_sq) < nrm:
                    pts = cand
                    improved = True
                    break
                step /= mp.mpf(2)
            if not improved:
                return pts, nrm
        return pts, nrm

    k0 = k_list[0]
    letters0 = rev_per * k0 + rev_head
    scale = mp.mpf(10) ** 12
    ur, ui, vr, vi = seed_z0_1e12
    cur = [mp.mpc(mp.mpf(ur) / scale, mp.mpf(ui) / scale), mp.mpc(mp.mpf(vr) / scale, mp.mpf(vi) / scale)]
    init_orbit = []
    for ch in letters0:
        init_orbit.append(list(cur))
        cur, _ = op_uv_mp(ch, cur)
    best_pts, err0 = newton_polish(letters0, init_orbit)
    if err0 >= mp.mpf(10) ** (-34) or not all(abs(p[0]) > mp.mpf(10) ** (-10) for p in best_pts):
        raise AssertionError(f"Explicit seed failed Newton polish for {head} on {period_word}")
    tets0 = [op_uv_mp(letters0[j], best_pts[j])[1] for j in range(len(letters0))]
    tot_v0 = mp.fsum([bloch_wigner_mp(w) for w in tets0])
    ref_v0 = mp.mpf(k0) * V_per
    if not (
        tot_v0 > ref_v0 - mp.mpf(1) / mp.mpf(2)
        and abs(tot_v0 - ref_v0) > mp.mpf(10) ** (-6)
        and all(mp.im(tets0[j]) > mp.mpf(0) for j in range((k0 - 1) * plen))
    ):
        raise AssertionError(f"Explicit seed missed geometric neck branch for {head} on {period_word}")

    out = []
    pts_prev = best_pts
    for idx, k in enumerate(k_list):
        letters_k = rev_per * k + rev_head
        if idx == 0:
            pts_k = pts_prev
        else:
            mid = ((k - 1) // 2) * plen
            splice_seed = pts_prev[:mid] + [list(base_cycle[(mid + j) % plen]) for j in range(plen)] + pts_prev[mid:]
            pts_k, err_k = newton_polish(letters_k, splice_seed)
            if err_k >= mp.mpf(10) ** (-34):
                raise AssertionError(f"Newton residual >= 1e-34 at k={k}")
        pts_prev = pts_k
        tets_k = [op_uv_mp(letters_k[j], pts_k[j])[1] for j in range(len(letters_k))]
        ex_v = mp.fsum([bloch_wigner_mp(w) for w in tets_k]) - mp.mpf(k) * V_per
        out.append((k, ex_v))
    return out


def analytic_wirtinger_moser_norm_mp(word, u0, v0, include_phi11=True):
    I_u = mp.mpc(0, 1)

    def local_jet_uv(ch, uu, vv):
        if ch == "L":
            d = vv * vv + mp.mpf(1)
            d2 = d * d
            d3 = d2 * d
            vals = [uu / d, (uu * vv) / d, (vv * vv) / d]
            grads = [
                mp.matrix([mp.mpf(1) / d, -mp.mpf(2) * uu * vv / d2]),
                mp.matrix([vv / d, uu * (mp.mpf(1) - vv * vv) / d2]),
                mp.matrix([mp.mpf(0), mp.mpf(2) * vv / d2]),
            ]
            hesses = [
                mp.matrix([[mp.mpf(0), -mp.mpf(2) * vv / d2], [-mp.mpf(2) * vv / d2, mp.mpf(2) * uu * (mp.mpf(3) * vv * vv - mp.mpf(1)) / d3]]),
                mp.matrix([[mp.mpf(0), (mp.mpf(1) - vv * vv) / d2], [(mp.mpf(1) - vv * vv) / d2, mp.mpf(2) * uu * vv * (vv * vv - mp.mpf(3)) / d3]]),
                mp.matrix([[mp.mpf(0), mp.mpf(0)], [mp.mpf(0), mp.mpf(2) * (mp.mpf(1) - mp.mpf(3) * vv * vv) / d3]]),
            ]
            return vals, grads, hesses
        d = uu * uu + mp.mpf(1)
        d2 = d * d
        d3 = d2 * d
        vals = [(uu * vv) / d, vv / d, mp.mpf(1) / d]
        grads = [
            mp.matrix([vv * (mp.mpf(1) - uu * uu) / d2, uu / d]),
            mp.matrix([-mp.mpf(2) * uu * vv / d2, mp.mpf(1) / d]),
            mp.matrix([-mp.mpf(2) * uu / d2, mp.mpf(0)]),
        ]
        hesses = [
            mp.matrix([[mp.mpf(2) * uu * vv * (uu * uu - mp.mpf(3)) / d3, (mp.mpf(1) - uu * uu) / d2], [(mp.mpf(1) - uu * uu) / d2, mp.mpf(0)]]),
            mp.matrix([[mp.mpf(2) * vv * (mp.mpf(3) * uu * uu - mp.mpf(1)) / d3, -mp.mpf(2) * uu / d2], [-mp.mpf(2) * uu / d2, mp.mpf(0)]]),
            mp.matrix([[mp.mpf(2) * (mp.mpf(3) * uu * uu - mp.mpf(1)) / d3, mp.mpf(0)], [mp.mpf(0), mp.mpf(0)]]),
        ]
        return vals, grads, hesses

    cur_val = [u0, v0]
    cur_J = mp.eye(2)
    cur_H = [mp.zeros(2), mp.zeros(2)]
    w_jets = []
    for ch in word:
        vals, grads, hesses = local_jet_uv(ch, cur_val[0], cur_val[1])
        g_w = (grads[2].T * cur_J).T
        H_w = cur_J.T * hesses[2] * cur_J + grads[2][0] * cur_H[0] + grads[2][1] * cur_H[1]
        w_jets.append((vals[2], g_w, H_w))
        J_loc = mp.matrix([[grads[0][0], grads[0][1]], [grads[1][0], grads[1][1]]])
        new_J = J_loc * cur_J
        new_H = [
            cur_J.T * hesses[0] * cur_J + grads[0][0] * cur_H[0] + grads[0][1] * cur_H[1],
            cur_J.T * hesses[1] * cur_J + grads[1][0] * cur_H[0] + grads[1][1] * cur_H[1],
        ]
        cur_val = [vals[0], vals[1]]
        cur_J = new_J
        cur_H = new_H

    trJ = cur_J[0, 0] + cur_J[1, 1]
    disc = mp.sqrt(trJ * trJ - mp.mpf(4))
    lam_p = (trJ + disc) / mp.mpf(2)
    lam_m = (trJ - disc) / mp.mpf(2)
    ep = mp.matrix([cur_J[0, 1], lam_p - cur_J[0, 0]])
    em = mp.matrix([cur_J[0, 1], lam_m - cur_J[0, 0]])
    ep = ep / mp.sqrt(abs(ep[0]) ** 2 + abs(ep[1]) ** 2)
    em = em / mp.sqrt(abs(em[0]) ** 2 + abs(em[1]) ** 2)

    if include_phi11:
        b_vec = mp.matrix([(ep.T * cur_H[0] * em)[0], (ep.T * cur_H[1] * em)[0]])
        phi11 = mp.lu_solve(mp.eye(2) - cur_J, b_vec)
    else:
        phi11 = mp.matrix([mp.mpf(0), mp.mpf(0)])

    d2_xi_eta = mp.mpc(0, 0)
    d2_xi_bareta = mp.mpc(0, 0)
    for w0, g_w, H_w in w_jets:
        w_xi = (g_w.T * ep)[0]
        w_eta = (g_w.T * em)[0]
        w_xe = (ep.T * H_w * em)[0] + (g_w.T * phi11)[0]
        r_abs = abs(w0)
        omw_abs = abs(mp.mpf(1) - w0)
        p_w = mp.mpf(1) / (mp.mpf(2) * I_u) * (mp.log(omw_abs) / w0 + mp.log(r_abs) / (mp.mpf(1) - w0))
        q_ww = mp.mpf(1) / (mp.mpf(2) * I_u) * (
            -mp.log(omw_abs) / (w0 * w0)
            - mp.mpf(1) / (mp.mpf(2) * w0 * (mp.mpf(1) - w0))
            + mp.log(r_abs) / ((mp.mpf(1) - w0) ** 2)
            + mp.mpf(1) / (mp.mpf(2) * (mp.mpf(1) - w0) * w0)
        )
        q_wwb = mp.mpf(1) / (mp.mpf(4) * I_u) * (
            -mp.mpf(1) / (w0 * (mp.mpf(1) - mp.conj(w0)))
            + mp.mpf(1) / ((mp.mpf(1) - w0) * mp.conj(w0))
        )
        d2_xi_eta += p_w * w_xe + q_ww * w_xi * w_eta
        d2_xi_bareta += q_wwb * w_xi * mp.conj(w_eta)
    return max(abs(d2_xi_eta), abs(d2_xi_bareta))


def T1_sym(trp):
    return (trp[2], trp[1], trp[2] * trp[1] - trp[0])


def T2_sym(trp):
    return (trp[0], trp[2], trp[0] * trp[2] - trp[1])


def main():
    audit_own_ast()
    mp.mp.dps = 52
    I_u = mp.mpc(0, 1)

    # Golden base cycle & explicitly seeded chain LLR (LR)^k for k = 6..14
    u0_gm = (mp.mpf(1) - I_u * mp.sqrt(3)) / mp.mpf(2)
    gold_cyc = [[u0_gm, mp.mpf(1)]]
    nx1, tw0 = op_uv_mp("R", gold_cyc[0])
    gold_cyc.append(nx1)
    _, tw1 = op_uv_mp("L", nx1)
    V_gold = bloch_wigner_mp(tw0) + bloch_wigner_mp(tw1)
    lam_gold = (mp.mpf(5) + mp.sqrt(21)) / mp.mpf(2)
    seed_gold_k6 = (490534293383, -939999756981, 952985224324, -174745960605)
    g_chain = solve_neck_chain_seeded("LLR", "LR", gold_cyc, V_gold, list(range(6, 15)), seed_gold_k6)

    # Silver base cycle & explicitly seeded chain LLLR (LLRR)^k for k = 2..11
    z2_m = mp.sqrt(2) * (mp.mpf(1) + I_u)
    y2_m = mp.sqrt(mp.mpf(2) + mp.mpf(2) * I_u)
    x2_m = -y2_m * (z2_m ** 3) / mp.mpf(8)
    sil_cyc = [[x2_m / z2_m, y2_m / z2_m]]
    sil_tets = []
    for ch in "RRLL":
        nx, tw = op_uv_mp(ch, sil_cyc[-1])
        sil_tets.append(tw)
        sil_cyc.append(nx)
    V_sil = mp.fsum([bloch_wigner_mp(w) for w in sil_tets])
    lam_sil = mp.mpf(9) + mp.mpf(4) * mp.sqrt(5)
    seed_sil_k2 = (356251674185, -805532277159, 745889731504, -443392924755)
    s_chain = solve_neck_chain_seeded("LLLR", "LLRR", sil_cyc[:4], V_sil, list(range(2, 12)), seed_sil_k2)

    # Bronze base cycle via Groebner degree-8 factor on S_{kappa=-2}
    x_b, y_b, z_b = sp.symbols("x y z")
    vb_xyz = T1_sym(T1_sym(T1_sym(T2_sym(T2_sym(T2_sym((x_b, y_b, z_b)))))))
    gb3 = sp.groebner(
        [vb_xyz[0] - x_b, vb_xyz[1] - y_b, vb_xyz[2] - z_b, x_b ** 2 + y_b ** 2 + z_b ** 2 - x_b * y_b * z_b],
        x_b, y_b, z_b, order="lex",
    )
    fac8 = [f for f, _ in sp.factor_list(gb3[-1])[1] if sp.degree(f, z_b) == 8][0]
    p0_z, p1_z = sp.Poly(gb3[0], x_b), sp.Poly(gb3[1], y_b)

    def eval_pz(pe, zv):
        p = sp.Poly(pe, z_b)
        d = p.degree()
        return mp.fsum([mp.mpf(int(c)) * (zv ** (d - idx)) for idx, c in enumerate(p.all_coeffs())])

    rts8 = mp.polyroots([int(c) for c in sp.Poly(fac8, z_b).all_coeffs()], maxsteps=300, extraprec=60)
    brz_cycle, V_brz = None, None
    for zb in rts8:
        xb = eval_pz(-p0_z.nth(0), zb) / eval_pz(p0_z.nth(1), zb)
        yb = eval_pz(-p1_z.nth(0), zb) / eval_pz(p1_z.nth(1), zb)
        cyc = [[xb / zb, yb / zb]]
        tets = []
        for ch in "RRRLLL":
            nx, tw = op_uv_mp(ch, cyc[-1])
            tets.append(tw)
            cyc.append(nx)
        if all(mp.im(w) > mp.mpf(0) for w in tets):
            brz_cycle = cyc[:6]
            V_brz = mp.fsum([bloch_wigner_mp(w) for w in tets])
            break

    brz_lin_norm = analytic_wirtinger_moser_norm_mp("RRRLLL", brz_cycle[0][0], brz_cycle[0][1], include_phi11=False)
    brz_mos_norm = analytic_wirtinger_moser_norm_mp("RRRLLL", brz_cycle[0][0], brz_cycle[0][1], include_phi11=True)
    brz_moser_cancel_ok = bool(brz_lin_norm > mp.mpf(1) and brz_mos_norm < mp.mpf(10) ** (-45))

    u_brz = mp.mpf(54)
    q_c = [mp.mpf(c) for c in (1, -114, 4264, -58910, 192359)]
    for _ in range(25):
        fu = (((q_c[0] * u_brz + q_c[1]) * u_brz + q_c[2]) * u_brz + q_c[3]) * u_brz + q_c[4]
        dfu = ((mp.mpf(4) * q_c[0] * u_brz + mp.mpf(3) * q_c[1]) * u_brz + mp.mpf(2) * q_c[2]) * u_brz + q_c[3]
        u_brz = u_brz - fu / dfu
    lam_brz = (u_brz + mp.sqrt(u_brz * u_brz - mp.mpf(4))) / mp.mpf(2)
    seed_brz_k2 = (349975519057, -695930555716, 614137267646, -504843837449)
    b_chain = solve_neck_chain_seeded("LLLLRR", "LLLRRR", brz_cycle, V_brz, list(range(2, 10)), seed_brz_k2)

    def fit_five_term(chain, lam_val):
        fit_rows = chain[-6:-1]
        test_k, test_y = chain[-1]
        M = mp.matrix([[mp.mpf(1), lam_val ** (-k), mp.mpf(k) * (lam_val ** (-k)), lam_val ** (-2 * k), mp.mpf(k) * (lam_val ** (-2 * k))] for k, _ in fit_rows])
        sol = mp.lu_solve(M, mp.matrix([y for _, y in fit_rows]))
        pred_y = sol[0] + sol[1] * (lam_val ** (-test_k)) + sol[2] * mp.mpf(test_k) * (lam_val ** (-test_k)) + sol[3] * (lam_val ** (-2 * test_k)) + sol[4] * mp.mpf(test_k) * (lam_val ** (-2 * test_k))
        res_5 = abs(test_y - pred_y)
        fit3 = chain[-4:-1]
        M3 = mp.matrix([[mp.mpf(1), lam_val ** (-k), lam_val ** (-2 * k)] for k, _ in fit3])
        sol3 = mp.lu_solve(M3, mp.matrix([y for _, y in fit3]))
        pred_3 = sol3[0] + sol3[1] * (lam_val ** (-test_k)) + sol3[2] * (lam_val ** (-2 * test_k))
        res_3 = abs(test_y - pred_3)
        return {
            "D1_abs_lt_1e_minus_15": bool(abs(sol[2]) < mp.mpf(10) ** (-15)),
            "D2_abs_gt_1e_minus_5": bool(abs(sol[4]) > mp.mpf(10) ** (-5)),
            "out_of_sample_res_lt_1e_minus_22": bool(res_5 < mp.mpf(10) ** (-22)),
            "twist_improves_over_no_twist_by_gt_1e3": bool(res_3 / res_5 > mp.mpf(10) ** 3),
            "D2_floor_1e12": int(mp.floor(sol[4] * (mp.mpf(10) ** 12))),
        }

    fit_gold = fit_five_term(g_chain, lam_gold)
    fit_sil = fit_five_term(s_chain, lam_sil)
    fit_brz = fit_five_term(b_chain, lam_brz)

    d1_zero_d2_nz = bool(
        fit_gold["D1_abs_lt_1e_minus_15"]
        and fit_sil["D1_abs_lt_1e_minus_15"]
        and fit_brz["D1_abs_lt_1e_minus_15"]
        and fit_gold["D2_abs_gt_1e_minus_5"]
        and fit_sil["D2_abs_gt_1e_minus_5"]
        and fit_brz["D2_abs_gt_1e_minus_5"]
        and fit_gold["out_of_sample_res_lt_1e_minus_22"]
        and fit_sil["out_of_sample_res_lt_1e_minus_22"]
        and fit_brz["out_of_sample_res_lt_1e_minus_22"]
    )
    no_twist_degrades = bool(
        fit_gold["twist_improves_over_no_twist_by_gt_1e3"]
        and fit_sil["twist_improves_over_no_twist_by_gt_1e3"]
        and fit_brz["twist_improves_over_no_twist_by_gt_1e3"]
    )
    if not (brz_moser_cancel_ok and d1_zero_d2_nz and no_twist_degrades):
        raise AssertionError("One or more C115 numerical assertions failed")

    payload = {
        "card": "AGY-C115",
        "refiles": "Q0030",
        "kind": "computation",
        "zero_of_nineteen": True,
        "explicit_seeds_1e12": {
            "golden_LLR_k6": list(seed_gold_k6),
            "silver_LLLR_k2": list(seed_sil_k2),
            "bronze_LLLLRR_k2": list(seed_brz_k2),
        },
        "bronze_curved_moser_cancellation_verified": brz_moser_cancel_ok,
        "five_term_secular_D1_zero_and_D2_nonzero_verified": d1_zero_d2_nz,
        "omitting_D2_twist_degrades_gt_1e3_all_3": no_twist_degrades,
        "asymptotic_fits": {
            "golden": fit_gold,
            "silver": fit_sil,
            "bronze": fit_brz,
        },
    }
    if len(sys.argv) > 1:
        pathlib.Path(sys.argv[1]).write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        f"DECISIVE: AGY-C115 E1 BRONZE_MOSER_52DPS brz_moser_ok={brz_moser_cancel_ok}"
    )
    print(
        f"DECISIVE: AGY-C115 E2 SEEDED_NECK_5TERM_FITS D1_zero_D2_nonzero={d1_zero_d2_nz} "
        f"no_twist_degrades_gt_1e3={no_twist_degrades} "
        f"D2_floor_1e12=[{fit_gold['D2_floor_1e12']},{fit_sil['D2_floor_1e12']},{fit_brz['D2_floor_1e12']}]"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
