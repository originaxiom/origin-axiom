#!/usr/bin/env python3
"""Failing Control for Card AGY-C117 (Refiles Q0104 E3 split; 0 of 19).

1. Lowering the mod-243 new-fiber ceiling from 35 to 32 fails exact integer trace (32^32 < Delta_64 < 35^32).
2. Perturbing g_new(v) constant term 180361 -> 180360 breaks exact Z-kernel vanishing on the 513-dim tau_+ block
   (nullity drops from 18 to 0 mod p_ctrl and g_pert(v) no longer vanishes on the witness mode).
"""
import ast
import importlib.util
import pathlib
import sys

import sympy as sp


def main():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)):
            raise AssertionError("Float literal forbidden")
        if isinstance(n, ast.Lambda):
            raise AssertionError("Lambda literal forbidden")
    spec = importlib.util.spec_from_file_location(
        "c117_p", pathlib.Path(__file__).resolve().parent / "c117_b2015_mod243_new_fiber_ceiling_producer.py"
    )
    prod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(prod)
    _, _, _, _, _, Sp81, Sm81 = prod.build_bipartite_tau_blocks(81)
    _, _, _, _, _, Sp243, Sm243 = prod.build_bipartite_tau_blocks(243)

    def tr32(M):
        M16 = M * M
        M16 = M16 * M16
        M16 = M16 * M16
        M16 = M16 * M16
        L = M16.to_list()
        n = len(L)
        return int(sum(L[i][j] * L[j][i] for i in range(n) for j in range(n)))

    d32 = (tr32(Sp243) + tr32(Sm243)) - (tr32(Sp81) + tr32(Sm81))
    fault1 = (d32 > (32 ** 32)) and (d32 < (35 ** 32))

    # Fault 2: Perturb g_new(v) constant term 180361 -> 180360; check nullity of f_pert(Sp243) vanishes!
    g_pert = list(prod.G_NEW_V_COEFFS)
    g_pert[-1] -= 1
    deg_g = len(g_pert) - 1
    u_pert = [g_pert[i] * (4 ** i) for i in range(deg_g + 1)]
    p_ctrl = int(sp.nextprime(1 << 60))
    Fp_list = [[int(x) for x in row] for row in prod.poly_eval_dm_bsgs(Sp243, u_pert).to_list()]
    ns_pert = prod.nullspace_rref_mod_p(Fp_list, p_ctrl)
    fault2 = (len(ns_pert) == 0)

    if fault1 and fault2:
        print(
            "CONTROL_EXPECTED_COLLAPSE: ceiling 35->32 fails exact trace (32^32 < Delta_64 < 35^32) "
            f"and perturbing 180361->180360 collapses tau_+ nullity to {len(ns_pert)} (!=18) -> exiting 1"
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
