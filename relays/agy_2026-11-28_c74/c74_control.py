#!/usr/bin/env python3
"""Standalone failing control for Card AGY-C74 (0 AST floats/complex; exits 1 with 0 traceback).

Applies two deliberate mathematical mutations to C74's algebraic claims:
  1. Asserts that the uncurved m = 0 bundle on O_27 already splits q = 1 from q = 2 (false: both quotients equal 1);
  2. Tightens the step-16 mod-3125 rational Gelfand cap from 197 / 100 to 19 / 10 against max 5 * ||(W_+ Pi)^16||_1 = 238456.
"""
from collections import deque
import sys
import sympy as sp


def _comp(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def main():
    # Mutation 1: check whether plain orbit B_{0, 0} on O_27 has distinct q = 1 and q = 2 spectra under W_6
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
    # Mirror swap tau(x, y, z) = (y, x, z) preserves O_27 and conjugates C -> C^-1 while commuting with W_6, locking q=1 and q=2!
    pC = tuple(idx[(u[1], u[2], u[0])] for u in pts)
    pTau = tuple(idx[(u[1], u[0], u[2])] for u in pts)
    tau_conjugates_c = _comp(pTau, _comp(pC, pTau)) == _comp(pC, pC)
    mut1_splits_q1_q2 = not tau_conjugates_c

    # Mutation 2: test tightened bound 238456 / 5 < (19 / 10)^16
    mut2_bound_ok = sp.Rational(238456, 5) < sp.Rational(19, 10) ** 16

    verdict = mut1_splits_q1_q2 and mut2_bound_ok
    print(
        "CONTROL_FAILED: mutated C74 claims evaluated to mut1_splits_q1_q2=%s, mut2_bound_ok=%s"
        % (mut1_splits_q1_q2, mut2_bound_ok)
    )
    return 0 if verdict else 1


if __name__ == "__main__":
    sys.exit(main())
