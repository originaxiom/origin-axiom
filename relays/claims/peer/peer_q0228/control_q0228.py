#!/usr/bin/env python3
"""3-Fault Planted-Control for PEER_Q0228 (Exits 1, 0 stderr).

Fault 1: Covariant reversible interior edge swap plant (swapping (a,b) and remaining nonzero pair) fails braid L r L = r L r.
Fault 2: Restricting move cocycles D(g, x) to A_4 (even permutations only) drops all 3 faithful laws and leaves only flat ones.
Fault 3: Assuming idempotent P_p^2 = P_p at p = 2/3 has a stochastic inverse violates determinant != 0 (rank 1 < 3).

0 of 19.
"""

import ast
import pathlib
import sys
from fractions import Fraction
from typing import Dict, List, Set, Tuple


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


def p_mul(a: Tuple[int, ...], b: Tuple[int, ...]) -> Tuple[int, ...]:
    return tuple(a[b[i]] for i in range(len(a)))


def p_order(a: Tuple[int, ...]) -> int:
    cur = a
    k = 1
    ident = tuple(range(len(a)))
    while cur != ident:
        cur = p_mul(a, cur)
        k += 1
    return k


def generate_group(gens: List[Tuple[int, ...]], n: int) -> List[Tuple[int, ...]]:
    ident = tuple(range(n))
    seen: Set[Tuple[int, ...]] = {ident}
    stack = [ident]
    while stack:
        g = stack.pop()
        for s in gens:
            nxt = p_mul(s, g)
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return sorted(seen)


def main() -> int:
    check_ast_hygiene(pathlib.Path(__file__).resolve())
    # PGL(2, 5) / PSL(2, 5) action on 5 Sylow-2 / Q_8 supports:
    perm_L = (1, 2, 3, 4, 0)
    perm_R = (3, 2, 0, 4, 1)
    A5 = generate_group([perm_L, perm_R], 5)
    H = [g for g in A5 if g[0] == 0]
    ident = tuple(range(5))
    failures = []

    # Fault 1: Reversible covariant interior double-transposition plant breaks braid L r L = r L r!
    def double_swap(a: int, b: int) -> Tuple[int, ...]:
        rem = [x for x in (1, 2, 3, 4) if x not in (a, b)]
        mp = list(range(5))
        mp[a], mp[b] = b, a
        mp[rem[0]], mp[rem[1]] = rem[1], rem[0]
        return tuple(mp)

    E_plant: Dict[Tuple[int, int], Tuple[int, ...]] = {}
    for a in range(5):
        for b in range(5):
            if a == b or a == 0 or b == 0:
                E_plant[(a, b)] = ident
            else:
                E_plant[(a, b)] = double_swap(a, b)

    e_LrL = p_mul(E_plant[(1, 2)], p_mul(E_plant[(2, 1)], E_plant[(1, 2)]))
    e_rLr = p_mul(E_plant[(0, 2)], p_mul(E_plant[(4, 0)], E_plant[(1, 4)]))
    if e_LrL != e_rLr:
        failures.append("FAULT1_DETECTED: reversible covariant double-swap plant violates braid L r L = r L r")

    # Fault 2: Off 0, crossing cocycle s_1 must swap 0 <-> 1 via an odd permutation
    s_1_base = (1, 0, 2, 3, 4)
    cyc01 = [h for h in H if h[0] == 0 and h[1] == 1 and p_order(h) == 3][0]
    odd_count = 0
    for k in range(3):
        pk = ident
        for _ in range(k):
            pk = p_mul(cyc01, pk)
        s1 = p_mul(s_1_base, pk)
        inv_cnt = sum(1 for i in range(5) for j in range(i + 1, 5) if s1[i] > s1[j])
        if inv_cnt % 2 == 1:
            odd_count += 1
    if odd_count == 3:
        failures.append("FAULT2_DETECTED: restricting receiver moves to even permutations eliminates all 3 faithful laws")

    # Fault 3: P_{2/3} is uniform rank-1 projector (det = 0), hence non-invertible on probability simplex
    p = Fraction(2, 3)
    row0 = [1 - p, p / 2, p / 2]
    row1 = [p / 2, 1 - p, p / 2]
    if row0 == row1:
        failures.append("FAULT3_DETECTED: idempotent cyclic kernel p = 2/3 collapses to rank-1 projection (non-invertible)")

    for msg in failures:
        print(msg)
    return 1 if len(failures) == 3 else 2


if __name__ == "__main__":
    sys.exit(main())
