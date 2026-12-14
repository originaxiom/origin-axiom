#!/usr/bin/env python3
"""3-Fault Planted-Control for PEER_Q0231 (Exits 1, 0 stderr).

Fault 1: Assuming a single fixed shear L moves parents without direction dependence fails against distinct Sylow-5 P_i.
Fault 2: Assuming universal exponent a = 2 agrees across distinct directions fails already at mod 5.
Fault 3: Assuming inner twist J^4 = c conjugation acts trivially on (u, v) fails at mod 25.

0 of 19.
"""

import ast
import pathlib
import sys
from typing import FrozenSet, Tuple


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


def mm(A, B, mod: int):
    return (
        ((A[0][0] * B[0][0] + A[0][1] * B[1][0]) % mod, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % mod),
        ((A[1][0] * B[0][0] + A[1][1] * B[1][0]) % mod, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % mod),
    )


def mpw(A, e: int, mod: int):
    res = ((1, 0), (0, 1))
    cur = A
    k = e
    while k > 0:
        if k & 1:
            res = mm(res, cur, mod)
        cur = mm(cur, cur, mod)
        k >>= 1
    return res


def mi(A, mod: int):
    return ((A[1][1] % mod, (-A[0][1]) % mod), ((-A[1][0]) % mod, A[0][0] % mod))


def conj(g, x, mod: int):
    return mm(g, mm(x, mi(g, mod), mod), mod)


def conj_set(g, s: FrozenSet, mod: int) -> FrozenSet:
    return frozenset(conj(g, x, mod) for x in s)


def sort_set_key(s: FrozenSet) -> Tuple:
    return tuple(sorted(s))


def gen_sl2_5():
    L = ((1, 1), (0, 1))
    R = ((1, 0), (1, 1))
    I5 = ((1, 0), (0, 1))
    seen = {I5}
    stk = [I5]
    while stk:
        g = stk.pop()
        for s in (L, R):
            nxt = mm(s, g, 5)
            if nxt not in seen:
                seen.add(nxt)
                stk.append(nxt)
    return sorted(seen)


def q8_support(mod: int) -> FrozenSet:
    if mod == 5:
        i = ((2, 0), (0, 3))
        j = ((0, 4), (1, 0))
    else:
        raise ValueError(f"unsupported mod {mod}")
    k = mm(i, j, mod)
    grp = set()
    cur = ((1, 0), (0, 1))
    for _ in range(4):
        grp.add(cur)
        grp.add(mm(j, cur, mod))
        cur = mm(i, cur, mod)
    assert len(grp) == 8 and mm(k, k, mod) == ((mod - 1, 0), (0, mod - 1))
    return frozenset(grp)


def main() -> int:
    check_ast_hygiene(pathlib.Path(__file__).resolve())
    sl5 = gen_sl2_5()
    o5 = q8_support(5)
    I5 = ((1, 0), (0, 1))
    sylow5 = sorted(
        {frozenset(mpw(g, k, 5) for k in range(5)) for g in sl5 if g != I5 and mpw(g, 5, 5) == I5},
        key=sort_set_key,
    )
    failures = []

    # Fault 1: Moving o5 -> conj(L, o5) depends on choice among 6 Sylow-5 directions
    L = ((1, 1), (0, 1))
    target_y = conj_set(L, o5, 5)
    elems_moving = []
    for P in sylow5:
        u = [g for g in P if conj_set(g, o5, 5) == target_y][0]
        elems_moving.append(u)
    if len(set(elems_moving)) > 1:
        failures.append("FAULT1_DETECTED: moving between fixed parents depends on the choice among 6 directions")

    # Fault 2: Universal power a = 2 fails cross-direction agreement mod 5
    imgs_a2 = {conj_set(mpw(u, 2, 5), o5, 5) for u in elems_moving}
    if len(imgs_a2) > 1:
        failures.append("FAULT2_DETECTED: universal exponent a = 2 disagrees across Sylow-5 directions mod 5")

    # Fault 3: Inner twist commutator c = [L, R^5] conjugates L non-trivially mod 25
    L25 = ((1, 1), (0, 1))
    R5_25 = mpw(((1, 0), (1, 1)), 5, 25)
    c25 = mm(mi(L25, 25), mm(mi(R5_25, 25), mm(L25, R5_25, 25), 25), 25)
    L_conj = mm(c25, mm(L25, mi(c25, 25), 25), 25)
    if L_conj != L25:
        failures.append("FAULT3_DETECTED: J^4 inner twist shifts L non-trivially modulo 25")

    for msg in failures:
        print(msg)
    return 1 if len(failures) == 3 else 2


if __name__ == "__main__":
    sys.exit(main())
