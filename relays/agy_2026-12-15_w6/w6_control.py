#!/usr/bin/env python3
"""3-Fault Planted-Control for AGY-W6 (Exits 1, 0 stderr).

Fault 1: Treating (b_weil, b_gal) as independent on trace spectra fails because g_Gal merges (0, 0) <-> (1, 1).
Fault 2: Ignoring the P C P^-1 = C^-1 relation between b_hand and b_tick inflates Regime I orbits from 24 to 48.
Fault 3: Claiming Aut_joint acts transitively (1 orbit / 0 irreducible bits) fails against invariant b_par (16 vs 24).

0 of 19.
"""

import ast
import pathlib
import sys
from collections import deque
from itertools import product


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


def compose_aut(a, b):
    return (a[0] ^ b[0], a[1] ^ b[1], a[2] ^ b[2], a[3] ^ b[3], a[4] ^ b[4], a[5] ^ b[5])


def apply_aut(g, s):
    return (
        s[0] ^ g[0],
        s[1] ^ g[1],
        s[2] ^ g[2],
        s[3] ^ g[3],
        s[4],
        s[5] ^ g[4],
        ((-s[6]) % 3) if g[5] else s[6],
    )


def gen_group(gens):
    ident = (0, 0, 0, 0, 0, 0)
    seen = {ident}
    dq = deque([ident])
    while dq:
        cur = dq.popleft()
        for g in gens:
            nx = compose_aut(g, cur)
            if nx not in seen:
                seen.add(nx)
                dq.append(nx)
    return sorted(seen)


def count_orbits(states, G):
    tot = sum(sum(1 for s in states if apply_aut(g, s) == s) for g in G)
    assert tot % len(G) == 0
    return tot // len(G)


def main() -> int:
    check_ast_hygiene(pathlib.Path(__file__).resolve())
    failures = []
    # Reduced carrier (without b_dir, already transitive under SL(2,F5)): 2^6 * 3 = 192 states
    states = list(product((0, 1), (0, 1), (0, 1), (0, 1), (0, 1), (0, 1), (0, 1, 2)))
    g_P = (1, 1, 0, 0, 0, 1)
    g_Gal = (0, 0, 1, 1, 0, 0)
    g_J = (0, 0, 0, 0, 1, 0)

    G_true = gen_group([g_P, g_Gal, g_J])
    true_orbits = count_orbits(states, G_true)
    assert true_orbits == 24

    # Fault 1: Treating (b_weil, b_gal) as independent (dropping g_Gal) fails against g_Gal((0,0)) == (1,1)
    s_a = (0, 0, 0, 0, 0, 0, 0)
    s_b = (0, 0, 1, 1, 0, 0, 0)
    if apply_aut(g_Gal, s_a) == s_b:
        failures.append("FAULT1_DETECTED: g_Gal merges (b_weil=0,b_gal=0) with (1,1), refuting independent counting")

    # Fault 2: Dropping g_P (ignoring P C P^-1 = C^-1 & section negation) inflates orbits from 24 to 48
    G_no_P = gen_group([g_Gal, g_J])
    orbs_no_P = count_orbits(states, G_no_P)
    if orbs_no_P != true_orbits:
        failures.append(f"FAULT2_DETECTED: dropping P-involution inflates Regime I orbit count ({orbs_no_P} != {true_orbits})")

    # Fault 3: Claiming Aut_joint is transitive (1 orbit) fails because b_par is strictly fixed by every g in G_true
    s_par0 = (0, 0, 0, 0, 0, 0, 0)
    s_par1 = (0, 0, 0, 0, 1, 0, 0)
    if all(apply_aut(g, s_par0) != s_par1 for g in G_true):
        failures.append("FAULT3_DETECTED: Aut_joint cannot map b_par=0 to b_par=1 (refuting 0-bit transitivity)")

    for msg in failures:
        print(msg)
    return 1 if len(failures) == 3 else 2


if __name__ == "__main__":
    sys.exit(main())
