#!/usr/bin/env python3
"""Post hoc to PEER_Q0017's check (written after its run 1, outside its condition): why T2's Pauli identity failed.

The run found [W_L, W_R] = 0, E_{phi^2} of dimension 2 and tau_mir-invariant, the gauge e_-4 = e_-5, and the identity
i(W_L - W_R)|E = sqrt(3) phi^2 sigma_y false in the card's basis. Asked before this script's run: what is the 2 x 2
matrix A = (e_a^T i(W_L - W_R) e_b) in that basis, and does the identity hold (i) up to sign, (ii) with Leg(5) built
from the transposed action (row vectors, l M), (iii) with e_+ and e_- in the other order? This script reuses the
check's own functions unchanged (imported) and prints A for each reading.

    python3 relays/chat1_2026-12-02_peer_q0017/q0017_posthoc_t2.py
"""
import sympy as sp

import q0017_check as Q


def leg_matrix(M, transpose=False):
    if transpose:
        M = (M[0], M[2], M[1], M[3])
    return Q.smat5(M)


def walks(transpose=False):
    Ci = Q.minv(Q.C_om)
    WL = sum((leg_matrix(Q.mmul(Q.mpow(Q.C_om, j), Q.mmul(Q.Lm, Q.mpow(Ci, j))), transpose) for j in range(3)),
             sp.zeros(6, 6))
    WR = sum((leg_matrix(Q.mmul(Q.mpow(Q.C_om, j), Q.mmul(Q.Rm, Q.mpow(Ci, j))), transpose) for j in range(3)),
             sp.zeros(6, 6))
    return WL, WR


def basis(WL, WR, transpose=False):
    phi = (1 + sp.sqrt(5)) / 2
    E = (WL + WR - sp.expand(phi ** 2) * sp.eye(6)).nullspace(simplify=True)
    T = leg_matrix(Q.TAU, transpose)
    Em = sp.Matrix.hstack(*E)
    out = {}
    for sgn in (1, -1):
        c = sp.symbols("c0 c1")
        v = Em * sp.Matrix(c)
        sol = sp.solve(list(sp.simplify(T * v - sgn * v)), c, dict=True)
        for s_ in sol:
            vv = sp.simplify(v.subs(s_))
            free = [x for x in c if vv.has(x)]
            if free:
                vv = sp.simplify(vv.subs({free[0]: 1, **{x: 0 for x in free[1:]}}))
            if vv != sp.zeros(6, 1):
                out[sgn] = vv / sp.sqrt(sp.simplify((vv.T * vv)[0]))
    ep, em = out[1], out[-1]
    if sp.simplify(ep[5]) < 0:
        ep = -ep
    if sp.simplify(em[3]) < 0:
        em = -em
    return ep, em, phi


def main():
    for transpose in (False, True):
        WL, WR = walks(transpose)
        ep, em, phi = basis(WL, WR, transpose)
        K = sp.I * (WL - WR)
        target = sp.sqrt(3) * sp.expand(phi ** 2) * sp.Matrix([[0, -sp.I], [sp.I, 0]])
        for order in ((ep, em), (em, ep)):
            A = sp.Matrix(2, 2, lambda a, b: sp.nsimplify(sp.simplify((order[a].T * K * order[b])[0])))
            print("reading: %s action, basis %s: A = %s; A = +target %s, A = -target %s; e_-4 = e_-5 %s"
                  % ("transposed" if transpose else "column", "(e_+, e_-)" if order[0] is ep else "(e_-, e_+)",
                     A.tolist(), sp.simplify(A - target) == sp.zeros(2, 2), sp.simplify(A + target) == sp.zeros(2, 2),
                     sp.simplify(em[3] - em[4]) == 0))


if __name__ == "__main__":
    main()
