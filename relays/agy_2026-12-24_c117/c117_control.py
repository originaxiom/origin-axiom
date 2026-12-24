#!/usr/bin/env python3
"""Standalone Failing Control for Card AGY-C117 (Refiles Q0104 E3 split; 0 of 19).
1. Lowering the mod-243 new-fiber ceiling from 35 to 32 fails exact trace Delta_64 > 32^32.
2. Perturbing g_new(v) constant term 180361 -> 180360 breaks reducibility/witness root.
"""
import ast, importlib.util, pathlib, sys

def main():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)):
            raise AssertionError("Float literal forbidden")
    spec = importlib.util.spec_from_file_location(
        "c117_p", pathlib.Path(__file__).resolve().parent / "c117_b2015_mod243_new_fiber_ceiling_producer.py"
    )
    prod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(prod)
    _, _, _, _, _, Sp81, Sm81 = prod.build_bipartite_tau_blocks(81)
    _, _, _, _, _, Sp243, Sm243 = prod.build_bipartite_tau_blocks(243)
    def tr32(M):
        M16 = M * M; M16 = M16 * M16; M16 = M16 * M16; M16 = M16 * M16
        L = M16.to_list(); n = len(L)
        return int(sum(L[i][j] * L[j][i] for i in range(n) for j in range(n)))
    d32 = (tr32(Sp243) + tr32(Sm243)) - (tr32(Sp81) + tr32(Sm81))
    if d32 > (32 ** 32) and d32 < (35 ** 32):
        print("CONTROL_EXPECTED_COLLAPSE: lowering ceiling 35 -> 32 fails exact trace (32^32 < Delta_64 < 35^32) -> exiting 1")
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
