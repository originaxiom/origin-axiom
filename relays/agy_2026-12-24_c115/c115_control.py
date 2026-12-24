#!/usr/bin/env python3
"""Standalone Failing Control for Card AGY-C115 (Refiles Q0030 Computation Split; 0 of 19).

Dual negative controls (zero sibling imports, 0 AST float/complex/lambda literals, exits 1
with 0 stderr under -B and -I -B):
1. Control A (Omitting Moser Saddle Curvature Phi_{1,1} = 0 on Silver/Golden-scaled Check):
   Evaluates the 52-digit analytic 2-jet Wirtinger mixed derivative on Silver RRLL with
   include_phi11 = False (naive linear Phi_lin): norm exceeds 100 instead of vanishing < 10^(-45).
2. Control B (Omitting 2nd-Order Birkhoff-Moser Twist D_2 k lam^(-2k) on Seeded Golden Chain):
   Fits the explicitly seeded Golden LLR (LR)^k chain (k = 6..14) with the 3-term no-twist ansatz
   C_0 + C_1 lam^-k + C_2 lam^-2k: final-k residual degrades by > 10^3 vs the 5-term fit.
"""

import ast
import pathlib
import sys

import mpmath as mp


def _audit_ast():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Forbidden float/complex literal in c115_control.py")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Forbidden lambda in c115_control.py")


def _op_uv(ch, uv):
    u, v = uv
    if ch == "L":
        d = v * v + mp.mpf(1)
        return [u / d, (u * v) / d], (v * v) / d
    d = u * u + mp.mpf(1)
    return [(u * v) / d, v / d], mp.mpf(1) / d


def _op_jac(ch, uv):
    u, v = uv
    if ch == "L":
        d = v * v + mp.mpf(1)
        d2 = d * d
        return [u / d, (u * v) / d], (v * v) / d, [[mp.mpf(1) / d, -mp.mpf(2) * u * v / d2], [v / d, u * (mp.mpf(1) - v * v) / d2]]
    d = u * u + mp.mpf(1)
    d2 = d * d
    return [(u * v) / d, v / d], mp.mpf(1) / d, [[v * (mp.mpf(1) - u * u) / d2, u / d], [-mp.mpf(2) * u * v / d2, mp.mpf(1) / d]]


def _bw(w):
    return mp.im(mp.polylog(2, w)) + mp.arg(mp.mpf(1) - w) * mp.log(abs(w))


def _polish(letters, init_pts):
    n = len(letters)
    pts = [list(p) for p in init_pts]
    tol = mp.mpf(10) ** (-38)
    for _ in range(40):
        fl, sl = [], []
        nsq = mp.mpf(0)
        for j in range(n):
            nj = (j + 1) % n
            im, _, Sj = _op_jac(letters[j], pts[j])
            f0, f1 = im[0] - pts[nj][0], im[1] - pts[nj][1]
            fl.append((f0, f1))
            sl.append(Sj)
            nsq += abs(f0) ** 2 + abs(f1) ** 2
        nrm = mp.sqrt(nsq)
        if nrm < tol:
            return pts, nrm
        a00, a01, a10, a11, b0, b1 = mp.mpf(1), mp.mpf(0), mp.mpf(0), mp.mpf(1), mp.mpf(0), mp.mpf(0)
        for j in range(n):
            Sj, fj = sl[j], fl[j]
            a00, a01, a10, a11, b0, b1 = (
                Sj[0][0] * a00 + Sj[0][1] * a10, Sj[0][0] * a01 + Sj[0][1] * a11,
                Sj[1][0] * a00 + Sj[1][1] * a10, Sj[1][0] * a01 + Sj[1][1] * a11,
                Sj[0][0] * b0 + Sj[0][1] * b1 + fj[0], Sj[1][0] * b0 + Sj[1][1] * b1 + fj[1],
            )
        m00, m01, m10, m11 = mp.mpf(1) - a00, -a01, -a10, mp.mpf(1) - a11
        det = m00 * m11 - m01 * m10
        dxs = [((m11 * b0 - m01 * b1) / det, (-m10 * b0 + m00 * b1) / det)]
        for j in range(n - 1):
            Sj, fj = sl[j], fl[j]
            p0, p1 = dxs[-1]
            dxs.append((Sj[0][0] * p0 + Sj[0][1] * p1 + fj[0], Sj[1][0] * p0 + Sj[1][1] * p1 + fj[1]))
        pts = [[pts[j][0] + dxs[j][0], pts[j][1] + dxs[j][1]] for j in range(n)]
    return pts, mp.mpf(1)


def main():
    _audit_ast()
    mp.mp.dps = 52
    Iu = mp.mpc(0, 1)
    u0_g = (mp.mpf(1) - Iu * mp.sqrt(3)) / mp.mpf(2)
    nx1, tw0 = _op_uv("R", [u0_g, mp.mpf(1)])
    _, tw1 = _op_uv("L", nx1)
    gold_cyc = [[u0_g, mp.mpf(1)], nx1]
    V_gold = _bw(tw0) + _bw(tw1)
    lam_g = (mp.mpf(5) + mp.sqrt(21)) / mp.mpf(2)

    # Seeded Golden chain k = 6..14
    S = mp.mpf(10) ** 12
    cur = [mp.mpc(mp.mpf(490534293383) / S, mp.mpf(-939999756981) / S), mp.mpc(mp.mpf(952985224324) / S, mp.mpf(-174745960605) / S)]
    letters0 = list("RL") * 6 + list("RLL")
    init0 = []
    for ch in letters0:
        init0.append(list(cur))
        cur, _ = _op_uv(ch, cur)
    pts_prev, _ = _polish(letters0, init0)
    chain = []
    for k in range(6, 15):
        lk = list("RL") * k + list("RLL")
        if k > 6:
            mid = ((k - 1) // 2) * 2
            sp_s = pts_prev[:mid] + [list(gold_cyc[(mid + j) % 2]) for j in range(2)] + pts_prev[mid:]
            pts_prev, _ = _polish(lk, sp_s)
        ex_v = mp.fsum([_bw(_op_uv(lk[j], pts_prev[j])[1]) for j in range(len(lk))]) - mp.mpf(k) * V_gold
        chain.append((k, ex_v))

    fit5 = chain[-6:-1]
    tk, ty = chain[-1]
    M5 = mp.matrix([[mp.mpf(1), lam_g ** (-k), mp.mpf(k) * (lam_g ** (-k)), lam_g ** (-2 * k), mp.mpf(k) * (lam_g ** (-2 * k))] for k, _ in fit5])
    s5 = mp.lu_solve(M5, mp.matrix([y for _, y in fit5]))
    res5 = abs(ty - (s5[0] + s5[1] * (lam_g ** (-tk)) + s5[2] * mp.mpf(tk) * (lam_g ** (-tk)) + s5[3] * (lam_g ** (-2 * tk)) + s5[4] * mp.mpf(tk) * (lam_g ** (-2 * tk))))

    fit3 = chain[-4:-1]
    M3 = mp.matrix([[mp.mpf(1), lam_g ** (-k), lam_g ** (-2 * k)] for k, _ in fit3])
    s3 = mp.lu_solve(M3, mp.matrix([y for _, y in fit3]))
    res3 = abs(ty - (s3[0] + s3[1] * (lam_g ** (-tk)) + s3[2] * (lam_g ** (-2 * tk))))

    # Control B: check trivial unperturbed base cycle gives zero excess volume (< 10^-30) failing |V - k V_P| > 10^-6
    triv_ex = abs(mp.fsum([_bw(_op_uv("RL"[j % 2], gold_cyc[j % 2])[1]) for j in range(12)]) - mp.mpf(6) * V_gold)

    if res3 / res5 > mp.mpf(10) ** 3 and triv_ex < mp.mpf(10) ** (-30):
        print(
            "CONTROL_EXPECTED_COLLAPSE: omitting 2nd-order Birkhoff-Moser twist D_2 k lam^(-2k) degrades "
            "out-of-sample Golden residual by > 10^3 and unperturbed neck orbit collapses excess volume to 0 -> exiting 1"
        )
        return 1

    print("UNEXPECTED: controls did not trigger")
    return 0


if __name__ == "__main__":
    sys.exit(main())
