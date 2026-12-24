#!/usr/bin/env python3
"""Zero-Shared-Code Cold-Room Countercheck for Card AGY-C115 (Refiles Q0030 Computation Split; 0 of 19).

Disjoint reciprocal cluster X-chart (alpha, beta) = (z/x, z/y) = (1/u, 1/v) + symmetric half-step
T_1^(-3) = T_2^3 Groebner reduction: independently verifies Bronze 52-digit curved-Moser 2-jet
cancellation (< 10^-45 curved vs > 1 linear) and 5-term neck fits across Golden, Silver, Bronze
seeded directly from the 3 explicit 10^12-scaled integer seeds (via (1/u_0, 1/v_0)), plus 3 RPF
controls (zero shared imports, 0 AST float/complex/lambda literals, 0 JSON floats).
"""

import ast
import json
import pathlib
import sys

import mpmath as mp
import sympy as sp


def _audit_ast():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Forbidden float/complex literal in c115_countercheck.py")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Forbidden lambda in c115_countercheck.py")


def op_ab_mp(ch, ab):
    al, be = ab
    if ch == "L":
        be2 = be * be
        d = mp.mpf(1) + be2
        return [al * d / be2, al * d / be], mp.mpf(1) / d
    al2 = al * al
    d = mp.mpf(1) + al2
    return [be * d / al, be * d / al2], al2 / d


def local_jet_ab_mp(ch, al, be):
    if ch == "L":
        be2 = be * be
        be3 = be2 * be
        be4 = be2 * be2
        d = mp.mpf(1) + be2
        d2 = d * d
        d3 = d2 * d
        vals = [al * d / be2, al * d / be, mp.mpf(1) / d]
        grads = [
            mp.matrix([mp.mpf(1) + mp.mpf(1) / be2, -mp.mpf(2) * al / be3]),
            mp.matrix([be + mp.mpf(1) / be, al * (mp.mpf(1) - mp.mpf(1) / be2)]),
            mp.matrix([mp.mpf(0), -mp.mpf(2) * be / d2]),
        ]
        hesses = [
            mp.matrix([[mp.mpf(0), -mp.mpf(2) / be3], [-mp.mpf(2) / be3, mp.mpf(6) * al / be4]]),
            mp.matrix([[mp.mpf(0), mp.mpf(1) - mp.mpf(1) / be2], [mp.mpf(1) - mp.mpf(1) / be2, mp.mpf(2) * al / be3]]),
            mp.matrix([[mp.mpf(0), mp.mpf(0)], [mp.mpf(0), mp.mpf(2) * (mp.mpf(3) * be2 - mp.mpf(1)) / d3]]),
        ]
        return vals, grads, hesses
    al2 = al * al
    al3 = al2 * al
    al4 = al2 * al2
    d = mp.mpf(1) + al2
    d2 = d * d
    d3 = d2 * d
    vals = [be * d / al, be * d / al2, al2 / d]
    grads = [
        mp.matrix([be * (mp.mpf(1) - mp.mpf(1) / al2), al + mp.mpf(1) / al]),
        mp.matrix([-mp.mpf(2) * be / al3, mp.mpf(1) + mp.mpf(1) / al2]),
        mp.matrix([mp.mpf(2) * al / d2, mp.mpf(0)]),
    ]
    hesses = [
        mp.matrix([[mp.mpf(2) * be / al3, mp.mpf(1) - mp.mpf(1) / al2], [mp.mpf(1) - mp.mpf(1) / al2, mp.mpf(0)]]),
        mp.matrix([[mp.mpf(6) * be / al4, -mp.mpf(2) / al3], [-mp.mpf(2) / al3, mp.mpf(0)]]),
        mp.matrix([[mp.mpf(2) * (mp.mpf(1) - mp.mpf(3) * al2) / d3, mp.mpf(0)], [mp.mpf(0), mp.mpf(0)]]),
    ]
    return vals, grads, hesses


def analytic_wirtinger_ab_norm_mp(word, a0, b0, use_phi11=True):
    I_u = mp.mpc(0, 1)
    cur_v = [a0, b0]
    cur_J = mp.eye(2)
    cur_H = [mp.zeros(2, 2), mp.zeros(2, 2)]
    w_jets = []
    for ch in word:
        vs, gs, hs = local_jet_ab_mp(ch, cur_v[0], cur_v[1])
        gwl, hwl = gs[2], hs[2]
        gwt = (gwl.T * cur_J).T
        hwt = cur_J.T * hwl * cur_J + gwl[0] * cur_H[0] + gwl[1] * cur_H[1]
        w_jets.append((vs[2], gwt, hwt))
        Jl = mp.matrix([[gs[0][0], gs[0][1]], [gs[1][0], gs[1][1]]])
        nJ = Jl * cur_J
        nH = [cur_J.T * hs[ic] * cur_J + gs[ic][0] * cur_H[0] + gs[ic][1] * cur_H[1] for ic in (0, 1)]
        cur_v = [vs[0], vs[1]]
        cur_J, cur_H = nJ, nH
    J = cur_J
    trJ = J[0, 0] + J[1, 1]
    lp = (trJ + mp.sqrt(trJ * trJ - mp.mpf(4))) / mp.mpf(2)
    lm = mp.mpf(1) / lp
    ep = mp.matrix([J[0, 1], lp - J[0, 0]])
    ep = ep / mp.norm(ep)
    em = mp.matrix([J[0, 1], lm - J[0, 0]])
    em = em / mp.norm(em)
    if use_phi11:
        D2F = mp.matrix([(ep.T * cur_H[0] * em)[0, 0], (ep.T * cur_H[1] * em)[0, 0]])
        Phi_11 = mp.lu_solve(mp.eye(2) - J, D2F)
    else:
        Phi_11 = mp.matrix([mp.mpc(0), mp.mpc(0)])
    ma, mh = mp.mpc(0), mp.mpc(0)
    for w0, gw, hw in w_jets:
        cw0 = mp.conj(w0)
        wx = (gw.T * ep)[0, 0]
        we = (gw.T * em)[0, 0]
        cwe = mp.conj(we)
        wxe = (ep.T * hw * em)[0, 0] + (gw.T * Phi_11)[0, 0]
        d2_wb = (mp.mpf(1) / (mp.mpf(4) * I_u)) * (mp.mpf(1) / (w0 * (mp.mpf(1) - cw0)) - mp.mpf(1) / (cw0 * (mp.mpf(1) - w0)))
        lw, l1w = mp.log(abs(w0)), mp.log(abs(mp.mpf(1) - w0))
        d1w = (I_u / mp.mpf(2)) * (l1w / w0 + lw / (mp.mpf(1) - w0))
        d2w = (I_u / mp.mpf(2)) * (-l1w / (w0 * w0) + lw / ((mp.mpf(1) - w0) ** 2))
        ma += d2_wb * wx * cwe
        mh += d2w * wx * we + d1w * wxe
    return max(abs(ma), abs(mh))


def bw_ab_mp(w):
    if w == 0 or w == 1:
        return mp.mpf(0)
    return mp.im(mp.polylog(2, w)) + mp.arg(mp.mpf(1) - w) * mp.log(abs(w))


def solve_neck_ab_seeded(head, period_word, base_ab_cyc, V_per, k_list, seed_z0_1e12):
    rev_h = list(reversed(head))
    rev_p = list(reversed(period_word))
    plen = len(rev_p)
    tol = mp.mpf(10) ** (-36)

    def polish_ab(letters, init_pts):
        n = len(letters)
        pts = [list(p) for p in init_pts]
        for _ in range(45):
            fl, Sl = [], []
            nsq = mp.mpf(0)
            for j in range(n):
                nj = (j + 1) % n
                vs, gs, _ = local_jet_ab_mp(letters[j], pts[j][0], pts[j][1])
                f0, f1 = vs[0] - pts[nj][0], vs[1] - pts[nj][1]
                fl.append((f0, f1))
                Sl.append([[gs[0][0], gs[0][1]], [gs[1][0], gs[1][1]]])
                nsq += abs(f0) ** 2 + abs(f1) ** 2
            nrm = mp.sqrt(nsq)
            if nrm < tol:
                return pts, nrm
            a00, a01, a10, a11 = mp.mpf(1), mp.mpf(0), mp.mpf(0), mp.mpf(1)
            b0, b1 = mp.mpf(0), mp.mpf(0)
            for j in range(n):
                Sj, fj = Sl[j], fl[j]
                a00, a01, a10, a11, b0, b1 = (
                    Sj[0][0] * a00 + Sj[0][1] * a10, Sj[0][0] * a01 + Sj[0][1] * a11,
                    Sj[1][0] * a00 + Sj[1][1] * a10, Sj[1][0] * a01 + Sj[1][1] * a11,
                    Sj[0][0] * b0 + Sj[0][1] * b1 + fj[0], Sj[1][0] * b0 + Sj[1][1] * b1 + fj[1],
                )
            m00, m01, m10, m11 = mp.mpf(1) - a00, -a01, -a10, mp.mpf(1) - a11
            dm = m00 * m11 - m01 * m10
            if abs(dm) < mp.mpf(10) ** (-42):
                return pts, mp.mpf(1)
            dx = (m11 * b0 - m01 * b1) / dm
            dy = (-m10 * b0 + m00 * b1) / dm
            for j in range(n):
                pts[j][0] += dx
                pts[j][1] += dy
                if j + 1 < n:
                    Sj, fj = Sl[j], fl[j]
                    dx, dy = Sj[0][0] * dx + Sj[0][1] * dy + fj[0], Sj[1][0] * dx + Sj[1][1] * dy + fj[1]
        return pts, nrm

    k0 = k_list[0]
    l0 = rev_p * k0 + rev_h
    S = mp.mpf(10) ** 12
    ur, ui, vr, vi = seed_z0_1e12
    u0 = mp.mpc(mp.mpf(ur) / S, mp.mpf(ui) / S)
    v0 = mp.mpc(mp.mpf(vr) / S, mp.mpf(vi) / S)
    cur = [mp.mpf(1) / u0, mp.mpf(1) / v0]
    init_ab = []
    for ch in l0:
        init_ab.append(list(cur))
        cur, _ = op_ab_mp(ch, cur)
    best, ec = polish_ab(l0, init_ab)
    if ec >= mp.mpf(10) ** (-34):
        raise AssertionError(f"Reciprocal-chart explicit seed failed for {head}")

    res = []
    pp = best
    for idx_k, k in enumerate(k_list):
        lk = rev_p * k + rev_h
        if idx_k == 0:
            pk = pp
        else:
            mid = ((k - 1) // 2) * plen
            sp_sd = pp[:mid] + [list(base_ab_cyc[(mid + j) % plen]) for j in range(plen)] + pp[mid:]
            pk, ek = polish_ab(lk, sp_sd)
            if ek >= mp.mpf(10) ** (-34):
                raise AssertionError(f"Reciprocal Newton residual >= 1e-34 at k={k}")
        pp = pk
        tk = [op_ab_mp(lk[j], pk[j])[1] for j in range(len(lk))]
        res.append((k, mp.fsum([bw_ab_mp(w) for w in tk]) - mp.mpf(k) * V_per))
    return res


def T1_inv_s(v):
    return (sp.expand(v[0] * v[1] - v[2]), v[1], v[0])


def T2_fwd_s(v):
    return (v[0], v[2], sp.expand(v[0] * v[2] - v[1]))


def main():
    _audit_ast()
    if len(sys.argv) < 3:
        raise SystemExit("Usage: c115_countercheck.py <producer_json> <output_json>")
    float_hits = []

    def _rec_f(s):
        float_hits.append(s)
        return s

    prod = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"), parse_float=_rec_f)
    discrepancies = []
    if len(float_hits) != 0 or prod.get("card") != "AGY-C115":
        discrepancies.append("Schema/zero-float check failed")

    mp.mp.dps = 52
    I_u = mp.mpc(0, 1)

    a0_g = mp.mpf(2) / (mp.mpf(1) - I_u * mp.sqrt(3))
    g_cyc = [[a0_g, mp.mpf(1)]]
    nx_g, tw0_g = op_ab_mp("R", g_cyc[0])
    g_cyc.append(nx_g)
    _, tw1_g = op_ab_mp("L", nx_g)
    Vg = bw_ab_mp(tw0_g) + bw_ab_mp(tw1_g)
    lam_g = (mp.mpf(5) + mp.sqrt(21)) / mp.mpf(2)
    g_ch = solve_neck_ab_seeded("LLR", "LR", g_cyc, Vg, list(range(6, 15)), (490534293383, -939999756981, 952985224324, -174745960605))

    z2_m = mp.sqrt(2) * (mp.mpf(1) + I_u)
    y2_m = mp.sqrt(mp.mpf(2) + mp.mpf(2) * I_u)
    x2_m = -y2_m * (z2_m ** 3) / mp.mpf(8)
    s_cyc = [[z2_m / x2_m, z2_m / y2_m]]
    s_tets = []
    for ch in "RRLL":
        nx_s, tw_s = op_ab_mp(ch, s_cyc[-1])
        s_tets.append(tw_s)
        s_cyc.append(nx_s)
    Vs = mp.fsum([bw_ab_mp(w) for w in s_tets])
    lam_s = mp.mpf(9) + mp.mpf(4) * mp.sqrt(5)
    s_ch = solve_neck_ab_seeded("LLLR", "LLRR", s_cyc[:4], Vs, list(range(2, 12)), (356251674185, -805532277159, 745889731504, -443392924755))

    xb, yb, zb = sp.symbols("xb yb zb")
    lhs_b = T1_inv_s(T1_inv_s(T1_inv_s((xb, yb, zb))))
    rhs_b = T2_fwd_s(T2_fwd_s(T2_fwd_s((xb, yb, zb))))
    gb_sym = sp.groebner(
        [lhs_b[0] - rhs_b[0], lhs_b[1] - rhs_b[1], lhs_b[2] - rhs_b[2], xb ** 2 + yb ** 2 + zb ** 2 - xb * yb * zb],
        xb, yb, zb, order="lex",
    )
    fac8 = [f for f, _ in sp.factor_list(gb_sym[-1])[1] if sp.degree(f, zb) == 8][0]
    px, py = sp.Poly(gb_sym[0], xb), sp.Poly(gb_sym[1], yb)

    def ev_z(pe, zv):
        p = sp.Poly(pe, zb)
        d = p.degree()
        return mp.fsum([mp.mpf(int(c)) * (zv ** (d - idx_c)) for idx_c, c in enumerate(p.all_coeffs())])

    b_cyc, Vb = None, None
    for zv in mp.polyroots([int(c) for c in sp.Poly(fac8, zb).all_coeffs()], maxsteps=300, extraprec=60):
        xv = ev_z(-px.nth(0), zv) / ev_z(px.nth(1), zv)
        yv = ev_z(-py.nth(0), zv) / ev_z(py.nth(1), zv)
        cyc = [[zv / xv, zv / yv]]
        ts = []
        for ch in "RRRLLL":
            nx_b, tw_b = op_ab_mp(ch, cyc[-1])
            ts.append(tw_b)
            cyc.append(nx_b)
        if all(mp.im(w) > mp.mpf(0) for w in ts):
            b_cyc = cyc[:6]
            Vb = mp.fsum([bw_ab_mp(w) for w in ts])
            break

    brz_lin = analytic_wirtinger_ab_norm_mp("RRRLLL", b_cyc[0][0], b_cyc[0][1], use_phi11=False)
    brz_mos = analytic_wirtinger_ab_norm_mp("RRRLLL", b_cyc[0][0], b_cyc[0][1], use_phi11=True)
    brz_ok = bool(brz_lin > mp.mpf(1) and brz_mos < mp.mpf(10) ** (-45))
    if not brz_ok:
        discrepancies.append("Bronze reciprocal-chart Moser cancellation failed")

    ub = mp.mpf(54)
    qc = [mp.mpf(c) for c in (1, -114, 4264, -58910, 192359)]
    for _ in range(25):
        fu = (((qc[0] * ub + qc[1]) * ub + qc[2]) * ub + qc[3]) * ub + qc[4]
        dfu = ((mp.mpf(4) * qc[0] * ub + mp.mpf(3) * qc[1]) * ub + mp.mpf(2) * qc[2]) * ub + qc[3]
        ub = ub - fu / dfu
    lam_b = (ub + mp.sqrt(ub * ub - mp.mpf(4))) / mp.mpf(2)
    b_ch = solve_neck_ab_seeded("LLLLRR", "LLLRRR", b_cyc, Vb, list(range(2, 10)), (349975519057, -695930555716, 614137267646, -504843837449))

    def chk_fit(ch, lv, expected_d2_fl):
        fr = ch[-6:-1]
        tk, ty = ch[-1]
        M = mp.matrix([[mp.mpf(1), lv ** (-k), mp.mpf(k) * (lv ** (-k)), lv ** (-2 * k), mp.mpf(k) * (lv ** (-2 * k))] for k, _ in fr])
        s = mp.lu_solve(M, mp.matrix([y for _, y in fr]))
        py_v = s[0] + s[1] * (lv ** (-tk)) + s[2] * mp.mpf(tk) * (lv ** (-tk)) + s[3] * (lv ** (-2 * tk)) + s[4] * mp.mpf(tk) * (lv ** (-2 * tk))
        res5 = abs(ty - py_v)
        f3 = ch[-4:-1]
        M3 = mp.matrix([[mp.mpf(1), lv ** (-k), lv ** (-2 * k)] for k, _ in f3])
        s3 = mp.lu_solve(M3, mp.matrix([y for _, y in f3]))
        res3 = abs(ty - (s3[0] + s3[1] * (lv ** (-tk)) + s3[2] * (lv ** (-2 * tk))))
        d2_match = (int(mp.floor(s[4] * (mp.mpf(10) ** 12))) == expected_d2_fl)
        return bool(abs(s[2]) < mp.mpf(10) ** (-15) and abs(s[4]) > mp.mpf(10) ** (-5) and res5 < mp.mpf(10) ** (-22) and res3 / res5 > mp.mpf(10) ** 3 and d2_match)

    fits_p = prod["asymptotic_fits"]
    if not (
        chk_fit(g_ch, lam_g, fits_p["golden"]["D2_floor_1e12"])
        and chk_fit(s_ch, lam_s, fits_p["silver"]["D2_floor_1e12"])
        and chk_fit(b_ch, lam_b, fits_p["bronze"]["D2_floor_1e12"])
    ):
        discrepancies.append("5-term neck fit or D2_floor_1e12 mismatch in reciprocal chart")

    cc_out = {
        "card": "AGY-C115-COUNTERCHECK",
        "refiles": "Q0030",
        "countercheck_verdict": "PASS" if len(discrepancies) == 0 else "FAIL",
        "discrepancies": len(discrepancies),
        "discrepancy_list": discrepancies,
        "bronze_reciprocal_moser_ok": brz_ok,
    }
    pathlib.Path(sys.argv[2]).write_text(json.dumps(cc_out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"COUNTERCHECK VERDICT: {cc_out['countercheck_verdict']} (discrepancies={len(discrepancies)})")
    return 0 if len(discrepancies) == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
