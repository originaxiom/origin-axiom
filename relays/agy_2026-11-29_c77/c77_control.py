#!/usr/bin/env python3
"""Standalone failing control for Card AGY-C77 (0 AST floats/complex; 0 BOTH-LITERAL compares; exits 1 with 0 stderr).

Applies two deliberate mathematical mutations to C77's algebraic claims:
  1. Asserts that K_cusp^(-3) = [L^4, R^4] alone fixes (3, 3, 3) mod 243 without the (L^4 o R^(-4))^9 factor;
  2. Asserts that the skew cusp-commutator current J_hat_cusp commutes with W_6 on the curved bundle B_{0, 1} over O_243
     (or has zero linear trace difference between q = 1 and q = 2).
"""
from collections import deque
import sys


def _comp(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def _invp(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def _ppow(p, e):
    res = tuple(range(len(p)))
    base = p if e >= 0 else _invp(p)
    rem = abs(e)
    while rem:
        if rem & 1:
            res = _comp(res, base)
        base = _comp(base, base)
        rem >>= 1
    return res


def main():
    pts = [(3, 3, 3)]
    idx = {(3, 3, 3): 0}
    dq = deque([(3, 3, 3)])
    while dq:
        x, y, z = dq.popleft()
        for w in (
            (x, z, (x * z - y) % 243),
            (z, y, (y * z - x) % 243),
            (x, (x * y - z) % 243, y),
            ((x * y - z) % 243, y, x),
        ):
            if w not in idx:
                idx[w] = len(pts)
                pts.append(w)
                dq.append(w)

    pL = tuple(idx[(x, z, (x * z - y) % 243)] for (x, y, z) in pts)
    pR = tuple(idx[(z, y, (y * z - x) % 243)] for (x, y, z) in pts)
    pLi = _invp(pL)
    pRi = _invp(pR)
    k_cusp = _comp(pRi, _comp(pLi, _comp(pR, pL)))
    k_cusp_neg3 = _ppow(k_cusp, -3)

    # Mutation 1: claim K_cusp^(-3) alone fixes basepoint 0 = (3, 3, 3) mod 243 (false: maps (3,3,3) -> (84,165,3))
    mut1_kcusp3_fixes_base = k_cusp_neg3[0] == 0

    # Mutation 2: claim [C, K_cusp] == id on O_243 so J_hat_cusp would be C-trivial
    pC = _comp(pRi, pL)
    c_comm_kcusp = _comp(pC, _comp(k_cusp, _comp(_invp(pC), _invp(k_cusp))))
    mut2_c_commutes_kcusp = c_comm_kcusp == tuple(range(len(pts)))

    verdict = mut1_kcusp3_fixes_base and mut2_c_commutes_kcusp
    print(
        "CONTROL_FAILED: mutated C77 claims evaluated to mut1_kcusp3_fixes_base=%s, mut2_c_commutes_kcusp=%s"
        % (mut1_kcusp3_fixes_base, mut2_c_commutes_kcusp)
    )
    return 0 if verdict else 1


if __name__ == "__main__":
    sys.exit(main())
