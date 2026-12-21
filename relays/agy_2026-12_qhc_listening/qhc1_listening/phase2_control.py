#!/usr/bin/env python3
"""QHC-1 Phase-2 Standalone Pure-Stdlib 3-Fault Control.

Zero imports from producer; passes python3 -B and python3 -I -B; exits 1 with 0 stderr.
Zero AST float/complex/BoolOp-bool/lambda.
"""

import ast
import pathlib
import sys

SCRIPT_PATH = pathlib.Path(__file__).resolve()


def check_ast_hygiene(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden")
        if isinstance(node, ast.BoolOp) and any(
            isinstance(val, ast.Constant) and isinstance(val.value, bool) for val in node.values
        ):
            raise AssertionError("BoolOp bool constant forbidden")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Lambda forbidden")


def test_fault_1_origin_survives_tm() -> bool:
    """Fault 1: Claiming Markoff quaternion point (0,0,0) (I=-4) survives Thue-Morse (P_TM != 0)."""
    x, y, z = 0, 0, 0
    p_tm = x * x + y * y - x * y * z
    # Planted false claim: p_tm == 1; true value is 0 (1-step annihilation to I=0):
    return p_tm == 0


def test_fault_2_0l_preserves_chi4() -> bool:
    """Fault 2: Claiming 0L Fibonacci (a->ab, b->a) preserves chiral charge chi_4 != 0."""
    seed = "aababb"  # chi_4 = +1
    w1 = "".join("ab" if ch == "a" else "a" for ch in seed)
    ww = w1 + w1[:3]
    c_aaba = sum(1 for i in range(len(w1)) if ww[i : i + 4] == "aaba")
    c_abaa = sum(1 for i in range(len(w1)) if ww[i : i + 4] == "abaa")
    # Planted false claim: c_aaba - c_abaa != 0; true value is 0 (annihilated in 1 step):
    return (c_aaba - c_abaa) == 0


def test_fault_3_cyclic_trigram_chirality() -> bool:
    """Fault 3: Claiming a cyclic binary word of length 1..10 can have #aab != #baa."""
    mismatch_found = 0
    for n in range(3, 11):
        for mask in range(1 << n):
            w = "".join("a" if ((mask >> i) & 1) == 0 else "b" for i in range(n))
            ww = w + w[:2]
            c_aab = sum(1 for i in range(n) if ww[i : i + 3] == "aab")
            c_baa = sum(1 for i in range(n) if ww[i : i + 3] == "baa")
            if c_aab != c_baa:
                mismatch_found += 1
    # Planted false claim: mismatch_found > 0; true value is 0 across all 2,040 cyclic words:
    return mismatch_found == 0


def main() -> int:
    check_ast_hygiene(SCRIPT_PATH)
    caught = 0
    if test_fault_1_origin_survives_tm():
        caught += 1
        print("FAULT_1_CAUGHT: P_TM(0,0,0) = 0 annihilates I=-4 to I=0 in 1 step")
    if test_fault_2_0l_preserves_chi4():
        caught += 1
        print("FAULT_2_CAUGHT: 0L Fibonacci annihilates chi_4(aababb)=+1 to 0 in 1 step")
    if test_fault_3_cyclic_trigram_chirality():
        caught += 1
        print("FAULT_3_CAUGHT: #aab == #baa identically across all 2,040 cyclic binary words of len 3..10")
    print(f"QHC-1 PHASE-2 CONTROL SUMMARY: {caught}/3 planted faults caught; exiting 1")
    return 1 if caught == 3 else 2


if __name__ == "__main__":
    sys.exit(main())
