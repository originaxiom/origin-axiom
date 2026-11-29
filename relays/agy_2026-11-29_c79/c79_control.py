#!/usr/bin/env python3
"""Standalone Self-Contained Failing Control for Card AGY-C79 (Zero sys.path / Sibling Imports):
Tests two deliberate mutations on SL(2, Z) and O_27 (x) Weil(3, 1):
1. Mutates g = L^(-1) R^2 to g_bad = L R^2, checking g_bad^4 == I_2 (fails: g_bad is infinite order).
2. Replaces forward double tick L R with the arrowless symmetric sum T_sym = L R + (L R)^(-1) on
   O_27 (x) Weil(3, 1), checking sqrt(3) * X_bundle * Y_bundle(T_sym, C_tot) == -18 (fails: gives 0).
Prints diagnostics to stdout (0 stderr) and exits 1 when the mutated claims fail.
"""

import sys
import sympy as sp


def mul_q_omega(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0] - u[1] * v[1])


def main():
    L = sp.Matrix([[1, 1], [0, 1]])
    R = sp.Matrix([[1, 0], [1, 1]])
    I2 = sp.eye(2)
    g_bad = L * R * R
    g_order4_holds = ((g_bad ** 4) == I2)

    # Build O_27 (72 states) from (3, 3, 3) mod 27
    m = 27
    orb = [(3, 3, 3)]
    seen = {(3, 3, 3)}
    qi = 0
    while qi < len(orb):
        x, y, z = orb[qi]
        qi += 1
        for nu in ((x, z, (x * z - y) % m), (z, y, (y * z - x) % m), (x, (x * y - z) % m, y), ((y * x - z) % m, y, x)):
            if nu not in seen:
                seen.add(nu)
                orb.append(nu)
    orb.sort()
    idx = {v: i for i, v in enumerate(orb)}
    pL = [idx[(x, z, (x * z - y) % m)] for x, y, z in orb]
    pR = [idx[(z, y, (y * z - x) % m)] for x, y, z in orb]
    pRi = [0] * len(orb)
    for i, j in enumerate(pR):
        pRi[j] = i
    pC = [pL[pRi[j]] for j in range(len(orb))]
    pCi = [0] * len(orb)
    for i, j in enumerate(pC):
        pCi[j] = i
    pLR = [pL[pR[j]] for j in range(len(orb))]
    pLRi = [0] * len(orb)
    for i, j in enumerate(pLR):
        pLRi[j] = i

    fix_C = sum(1 for j in range(len(orb)) if pC[j] == j)
    fix_LR = sum(1 for j in range(len(orb)) if pLR[j] == j)
    fix_LRi = sum(1 for j in range(len(orb)) if pLRi[j] == j)
    fix_LRC = sum(1 for j in range(len(orb)) if pLR[pC[j]] == j)
    fix_LRCi = sum(1 for j in range(len(orb)) if pLR[pCi[j]] == j)
    fix_LRiC = sum(1 for j in range(len(orb)) if pLRi[pC[j]] == j)
    fix_LRiCi = sum(1 for j in range(len(orb)) if pLRi[pCi[j]] == j)

    # Exact Weil(3, 1) traces in Q(omega): w = exp(2*pi*i/3), G = 1 + 2*w
    wp = [(1, 0), (0, 1), (-1, -1)]
    r_mat = [[mul_q_omega((1, 2), wp[(2 * (a - c) * (a - c)) % 3]) for c in range(3)] for a in range(3)]
    c_mat = [[mul_q_omega((1, 2), wp[((-a * c - 2 * c * c) % 3)]) for c in range(3)] for a in range(3)]
    ci_mat = [[(c_mat[c][a][0] - c_mat[c][a][1], -c_mat[c][a][1]) for c in range(3)] for a in range(3)]
    lr_mat = [[mul_q_omega(wp[(2 * a * a) % 3], r_mat[a][c]) for c in range(3)] for a in range(3)]
    lri_mat = [[(lr_mat[c][a][0] - lr_mat[c][a][1], -lr_mat[c][a][1]) for c in range(3)] for a in range(3)]

    def tr3_prod(A, B, denom):
        sa, sb = 0, 0
        for i in range(3):
            for k in range(3):
                pr = mul_q_omega(A[i][k], B[k][i])
                sa += pr[0]
                sb += pr[1]
        return sp.Rational(sa, denom), sp.Rational(sb, denom)

    eye3 = [[(1, 0) if a == c else (0, 0) for c in range(3)] for a in range(3)]
    tr_C = tr3_prod(c_mat, eye3, 3)
    tr_Ci = tr3_prod(ci_mat, eye3, 3)
    tr_LR = tr3_prod(lr_mat, eye3, 3)
    tr_LRi = tr3_prod(lri_mat, eye3, 3)
    tr_LRC = tr3_prod(lr_mat, c_mat, 9)
    tr_LRCi = tr3_prod(lr_mat, ci_mat, 9)
    tr_LRiC = tr3_prod(lri_mat, c_mat, 9)
    tr_LRiCi = tr3_prod(lri_mat, ci_mat, 9)

    # Bundle index X_bundle for C_tot = pC (x) C_3:
    b_c = (fix_C * tr_C[0], fix_C * tr_C[1])
    b_ci = (fix_C * tr_Ci[0], fix_C * tr_Ci[1])
    d1 = (sp.Integer(216) + b_c[1] - b_c[0] - b_ci[1]) / sp.Integer(3)
    d2 = (sp.Integer(216) + b_ci[1] - b_ci[0] - b_c[1]) / sp.Integer(3)
    x_bun = d1 - d2

    # Arrowless symmetric tick T_sym = (LR)_tot + (LR)^(-1)_tot:
    t_im_b = fix_LR * tr_LR[1] + fix_LRi * tr_LRi[1]
    tk_im_b = fix_LRC * tr_LRC[1] + fix_LRiC * tr_LRiC[1]
    tk2_im_b = fix_LRCi * tr_LRCi[1] + fix_LRiCi * tr_LRiCi[1]
    sqrt3_y_sym = sp.Rational(3, 2) * (sp.Integer(2) * t_im_b - tk_im_b - tk2_im_b) / sp.Integer(3)
    sqrt3_xy_sym = x_bun * sqrt3_y_sym
    bundle_law_holds = (sqrt3_xy_sym == -18)

    verdict = bool(g_order4_holds and bundle_law_holds)
    print(f"CONTROL_FAILED: g_bad_order4={g_order4_holds} X_bun={int(x_bun)} sqrt3_XY_sym={int(sqrt3_xy_sym)} verdict={verdict}")
    sys.exit(0 if verdict else 1)


if __name__ == "__main__":
    main()
