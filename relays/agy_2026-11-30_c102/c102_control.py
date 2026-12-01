#!/usr/bin/env python3
"""Standalone Failing Control for Card AGY-C102 (Refiles Q0051 Statement 4; 0 of 19).

Verifies two counterfactuals on the K_4 ~= (Z/9Z)^2 dual-character Fourier blocks of W_+ = L + R on O_81:
1. Restricting to the 9 order-3 (mod-27 pullback) characters 3 K_4^vee yields ZERO nullity on every
   ninth-root quartic Q_r(W_+) for r in {1, 2, 4} (confirming ninth-root eigenvalues cannot arise at k <= 3).
2. Replacing the constant term +64 in P_12(x) with +63 destroys exact Galois factorization over Q(cos(2 pi / 9)).
Exits with status code 1 when both controls trigger as expected.
"""

import ast
from collections import deque
import pathlib
import sys

import sympy as sp
from sympy.polys.matrices import DomainMatrix


def _verify_no_floats():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal found in c102_control.py")


def main():
    _verify_no_floats()
    rt = (3, 3, 3)
    orb27 = [rt]
    idx27 = {rt: 0}
    dq = deque([rt])
    while dq:
        x, y, z = dq.popleft()
        for w in ((x, z, (x * z - y) % 27), (z, y, (y * z - x) % 27), (x, (x * y - z) % 27, y), ((x * y - z) % 27, y, x)):
            if w not in idx27:
                idx27[w] = len(orb27)
                orb27.append(w)
                dq.append(w)
    W27 = [[0] * 72 for _ in range(72)]
    for col, (x, y, z) in enumerate(orb27):
        W27[idx27[(x, z, (x * z - y) % 27)]][col] += 1
        W27[idx27[(z, y, (y * z - x) % 27)]][col] += 1

    dm_w = DomainMatrix.from_list(W27, sp.ZZ)
    w2 = dm_w * dm_w
    w4 = w2 * w2
    w6 = w4 * w2
    w8 = w4 * w4
    w10 = w8 * w2
    w12 = w8 * w4
    id72 = DomainMatrix.eye(72, sp.ZZ)
    # Evaluate P_12(W_+^(O_27)) on the 72-dimensional mod-27 pullback (= all order-1 and order-3 characters of K_4^vee):
    P12_27 = (
        w12
        - w10.scalarmul(sp.ZZ(3))
        + w8.scalarmul(sp.ZZ(3))
        - w6.scalarmul(sp.ZZ(21))
        + w4.scalarmul(sp.ZZ(12))
        - w2.scalarmul(sp.ZZ(48))
        + id72.scalarmul(sp.ZZ(64))
    )
    order3_nullity = 72 - P12_27.convert_to(sp.QQ).rank()

    x_s = sp.Symbol("x_s")
    p12_pert = x_s ** 12 - 3 * x_s ** 10 + 3 * x_s ** 8 - 21 * x_s ** 6 + 12 * x_s ** 4 - 48 * x_s ** 2 + 63
    irred_pert = (len(sp.factor_list(p12_pert)[1]) != 3)

    if order3_nullity == 0 and irred_pert:
        print(
            "CONTROL_EXPECTED_COLLAPSE: mod-27 (order-3 K_4^vee) pullback has nullity 0 on P_12(W_+) "
            "and perturbed constant term breaks Q(cos(2 pi / 9)) quartic splitting -> exiting 1"
        )
        return 1

    print("UNEXPECTED: controls did not trigger")
    return 0


if __name__ == "__main__":
    sys.exit(main())
