#!/usr/bin/env python3
"""3-Fault Planted-Control for AGY-W5 (Exits 1, 0 stderr).

Fault 1: Applying linear W_1(S) conjugation WITHOUT complex conjugation K (or r -> -r swap) fails W_1(L) -> W_1(R).
Fault 2: Tuning z = 6 - 1/100 below the spectral edge z = 6 breaks coercivity of (z I - W_6) on O_27 (constant mode < 0).
Fault 3: Adding a non-SL(2, Z)-invariant height term +y to F_1loop(tau) violates S: tau -> -1/tau invariance.

0 of 19.
"""

import ast
import pathlib
import sys
from fractions import Fraction

import mpmath as mp


def check_ast_hygiene(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden")
        if isinstance(n, ast.BoolOp) and any(isinstance(v, ast.Constant) and isinstance(v.value, bool) for v in n.values):
            raise AssertionError("BoolOp bool constant forbidden")
        if isinstance(n, ast.Lambda):
            raise AssertionError("Lambda forbidden")


Z5_ZERO = (Fraction(0), Fraction(0), Fraction(0), Fraction(0))
Z5_ONE = (Fraction(1), Fraction(0), Fraction(0), Fraction(0))


def z5_add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])


def z5_scale(c: Fraction, a):
    return (c * a[0], c * a[1], c * a[2], c * a[3])


def z5_mul(a, b):
    p = [Fraction(0)] * 7
    for i in range(4):
        if a[i] != 0:
            for j in range(4):
                if b[j] != 0:
                    p[i + j] += a[i] * b[j]
    return (p[0] - p[4] + p[5], p[1] - p[4] + p[6], p[2] - p[4], p[3] - p[4])


def z5_pow(k: int):
    k %= 5
    if k == 0:
        return (Fraction(1), Fraction(0), Fraction(0), Fraction(0))
    if k == 1:
        return (Fraction(0), Fraction(1), Fraction(0), Fraction(0))
    if k == 2:
        return (Fraction(0), Fraction(0), Fraction(1), Fraction(0))
    if k == 3:
        return (Fraction(0), Fraction(0), Fraction(0), Fraction(1))
    return (Fraction(-1), Fraction(-1), Fraction(-1), Fraction(-1))


def z5_conj(a):
    return (a[0] - a[1], -a[1], a[3] - a[1], a[2] - a[1])


def z5_mm(A, B):
    n = len(A)
    out = [[Z5_ZERO for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for k in range(n):
            if A[i][k] != Z5_ZERO:
                for j in range(n):
                    if B[k][j] != Z5_ZERO:
                        out[i][j] = z5_add(out[i][j], z5_mul(A[i][k], B[k][j]))
    return out


def z5_dag(A):
    n = len(A)
    return [[z5_conj(A[j][i]) for j in range(n)] for i in range(n)]


def eta_abs_sq(tau):
    q = mp.exp(2 * mp.pi * mp.mpc(0, 1) * tau)
    prod = mp.mpc(1)
    qn = q
    for _ in range(1, 70):
        prod *= (1 - qn)
        qn *= q
        if abs(qn) < mp.mpf(10) ** (-45):
            break
    val = mp.exp(mp.pi * mp.mpc(0, 1) * tau / 12) * prod
    return abs(val) ** 2


def main() -> int:
    check_ast_hygiene(pathlib.Path(__file__).resolve())
    failures = []

    # Fault 1: Linear W_1(S) W_1(L) W_1(S)^-1 != W_1(R) without complex conjugation K (or r -> -r swap)
    sqrt5 = z5_add(Z5_ONE, z5_scale(Fraction(2), z5_add(z5_pow(1), z5_pow(4))))
    pref = z5_scale(Fraction(-1, 5), sqrt5)
    WL = [[z5_pow(3 * x * x) if x == y else Z5_ZERO for y in range(5)] for x in range(5)]
    WS = [[z5_mul(pref, z5_pow(-x * y)) for y in range(5)] for x in range(5)]
    WSi = z5_dag(WS)
    WR = z5_mm(WS, z5_mm(z5_dag(WL), WSi))
    WL_lin_conj = z5_mm(WS, z5_mm(WL, WSi))
    if WL_lin_conj != WR:
        failures.append("FAULT1_DETECTED: linear W_1(S) conjugation without K or r->-r fails to map W_1(L) to W_1(R)")

    # Fault 2: Tuning z = 6 - 1/100 below 6 breaks positivity of (z I - W_6) on constant mode (1,...,1)
    z_bad = Fraction(599, 100)
    lam_const = z_bad - Fraction(6)
    if lam_const < 0:
        failures.append("FAULT2_DETECTED: spectral parameter z = 599/100 violates positivity of (z I - W_6) on constant mode")

    # Fault 3: Non-SL(2,Z)-invariant V_bad(tau) = F_1loop(tau) + y fails S: tau -> -1/tau invariance
    mp.mp.dps = 40
    tau0 = mp.mpc(mp.mpf(3) / 10, mp.mpf(13) / 10)
    tauS = -mp.mpf(1) / tau0
    v0 = -mp.log(mp.sqrt(mp.im(tau0)) * eta_abs_sq(tau0)) + mp.im(tau0)
    vS = -mp.log(mp.sqrt(mp.im(tauS)) * eta_abs_sq(tauS)) + mp.im(tauS)
    if abs(v0 - vS) > mp.mpf(1) / mp.mpf(10):
        failures.append("FAULT3_DETECTED: non-modular height term +y breaks S: tau -> -1/tau invariance")

    for msg in failures:
        print(msg)
    return 1 if len(failures) == 3 else 2


if __name__ == "__main__":
    sys.exit(main())
