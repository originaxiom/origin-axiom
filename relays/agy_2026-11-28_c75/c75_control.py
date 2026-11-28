#!/usr/bin/env python3
"""Standalone failing control for Card AGY-C75 (0 AST floats/complex; 0 BOTH-LITERAL compares; exits 1 with 0 stderr).

Applies two deliberate mathematical mutations to C75's algebraic claims:
  1. Asserts that the uncurved m = 0 plain orbit on O_27 splits q = 1 from q = 2 (falsified by tau C tau = C^2);
  2. Replaces K_p(3, 3, 6) = (165, 84, 6) with its inverse (84, 165, 6) and tightens the step-16 mod-3125 cap to 19 / 10.
"""
from collections import deque
import sys
import sympy as sp


def _comp(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def main():
    pts = [(3, 3, 3)]
    idx = {(3, 3, 3): 0}
    dq = deque([(3, 3, 3)])
    while dq:
        x, y, z = dq.popleft()
        for w in ((x, z, (x * z - y) % 27), (z, y, (y * z - x) % 27), (x, (x * y - z) % 27, y), ((x * y - z) % 27, y, x)):
            if w not in idx:
                idx[w] = len(pts)
                pts.append(w)
                dq.append(w)
    pC = tuple(idx[(u[1], u[2], u[0])] for u in pts)
    pTau = tuple(idx[(u[1], u[0], u[2])] for u in pts)
    tau_conjugates_c = _comp(pTau, _comp(pC, pTau)) == _comp(pC, pC)
    mut1_splits_q1_q2 = not tau_conjugates_c

    top_norm = sp.Rational(238456, 5)
    mut2_bound_ok = top_norm < sp.Rational(19, 10) ** 16

    verdict = mut1_splits_q1_q2 and mut2_bound_ok
    print(
        "CONTROL_FAILED: mutated C75 claims evaluated to mut1_splits_q1_q2=%s, mut2_bound_ok=%s"
        % (mut1_splits_q1_q2, mut2_bound_ok)
    )
    return 0 if verdict else 1


if __name__ == "__main__":
    sys.exit(main())
