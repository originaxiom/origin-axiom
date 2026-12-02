#!/usr/bin/env python3
"""Post hoc, after run 2 of q0181_check.py printed H4 False: on the column x = 0 the cusp area A rose from y = 4 to 8
(gap 1.16 to 1.53) and L_2 converged slowly, while x = 1/2 converged at a ratio near 0.3. Information only; it changes
nothing in the check or its verdict. The cause, by hand: on Re tau = 0 the lattice is its own mirror image, so the traces
of M_a and M_b are real for every real c, and the check's solve_c, which asks only those two traces to be real, returned
its starting value c = 0 at once; c = 0 is Fuchsian only at y = 1 (the same pitfall as this seat's P-589 (c) of November
and PEER_Q0147's first post hoc). This script repeats H4 with a solver that asks all three traces (M_a, M_b, M_a M_b) to
be real (Gauss-Newton on the three imaginary parts), and prints for each point the fixed points' spread (one invariant
line) under both solvers, then H4's monotonicity and gaps.

    python3 relays/chat1_2026-12-02_peer_q0181/q0181_posthoc_h4.py
"""
import mpmath as mpm

import q0181_check as C


def solve_c3(T, c0=0):
    tol = mpm.mpf(10) ** -(mpm.mp.dps - 6)
    c = mpm.mpc(c0)
    B0 = -(1 + T.tau) / 2
    h = mpm.mpf(10) ** -12

    def trs(cc):
        Pa = T.transport(cc, B0, B0 + 1)
        Pb = T.transport(cc, B0, B0 + T.tau)
        P = Pa * Pb
        return [Pa[0, 0] + Pa[1, 1], Pb[0, 0] + Pb[1, 1], P[0, 0] + P[1, 1]]
    for _ in range(60):
        t = trs(c)
        if max(abs(mpm.im(v)) for v in t) < tol:
            return c
        t2 = trs(c + h)
        d = [(b - a) / h for a, b in zip(t, t2)]
        J = mpm.matrix([[mpm.im(v), mpm.re(v)] for v in d])
        r = mpm.matrix([-mpm.im(v) for v in t])
        step = mpm.lu_solve(J.T * J, J.T * r)
        dc = mpm.mpc(step[0], step[1])
        if abs(dc) > mpm.mpf(1) / 4:
            dc = dc / abs(dc) / 4
        c = c + dc
    return None


mpm.mp.dps = C.DPS_U
lim = {"L2": mpm.pi - mpm.log(8 / mpm.pi), "Lmax": mpm.pi / 2 - mpm.log(8 / mpm.pi), "A": mpm.mpf(4)}
ys = [mpm.mpf(v) for v in ("1.25", "1.5", "2", "3", "4", "6", "8")]
mono = True
for x in (mpm.mpf(0), mpm.mpf(1) / 2):
    c2 = c3 = mpm.mpc(0)
    rows = []
    for y in ys:
        tau = mpm.mpc(x, y)
        T = C.Torus(tau)
        c2 = C.solve_c(T, c2)
        s2 = C.uniformise(T, c2)["spread"]
        c3 = solve_c3(T, c3)
        U = C.uniformise(T, c3)
        rows.append({k: U[k] for k in ("L2", "Lmax", "A")} | {"Lt": C.tilde(U["L2"], tau), "spread": U["spread"]})
        print("x = %s, y = %s: spread with the check's solver %.1e, with all three traces %.1e"
              % (float(x), float(y), float(s2), float(U["spread"])), flush=True)
    for k in ("L2", "Lmax", "A"):
        dec = all(rows[i][k] > rows[i + 1][k] for i in range(len(rows) - 1)) and all(r[k] > lim[k] for r in rows)
        mono = mono and dec
        print("x = %s, %s: decreasing and above the limit %s; gap at y = 4 %.3e, at y = 8 %.3e, ratio %.3f"
              % (float(x), k, dec, float(rows[4][k] - lim[k]), float(rows[6][k] - lim[k]),
                 float((rows[6][k] - lim[k]) / (rows[4][k] - lim[k]))), flush=True)
    inc = all(rows[i]["Lt"] < rows[i + 1]["Lt"] for i in range(len(rows) - 1))
    mono = mono and inc
    print("x = %s: L~_2 increasing %s" % (float(x), inc), flush=True)
print("H4's second clause with all three traces real: %s" % mono, flush=True)
